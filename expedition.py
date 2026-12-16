"""Ceny nagrod z okna Runeshape Combinations (ekspedycja w PoE2).

Nagrod z tego okna nie da sie skopiowac do schowka, wiec czytamy ich nazwy
z ekranu. GGG pozwala na odczyt ekranu tylko na reczne zadanie gracza:
JEDNO nacisniecie skrotu = JEDEN odczyt. Nie dodawac tu obserwowania ekranu
w tle (https://www.pathofexile.com/developer/docs, "overlay rules").
"""

import re
import threading
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from difflib import SequenceMatcher

import requests

API = "https://poepricecheck.eu/api/economy"
NINJA = "https://poe.ninja/poe2/api/economy/exchange/current/overview"
CATEGORIES = ("Currency", "Runes", "Expedition", "Verisium", "UncutGems",
              "LineageSupportGems", "Fragments", "Essences", "SoulCores",
              # Sagi ("Olroth's Saga") poe.ninja trzyma w Ritual.
              "Ritual", "Abyss", "Breach", "Delirium", "Idols")
REFRESH_SECONDS = 1800
TIMEOUT = 8

# Wszystkie polozenia dla wysokosci okna 1440 px. Interfejs gry skaluje sie
# z wysokoscia, a panel jest przyklejony do lewej krawedzi.
BASE_HEIGHT = 1440
PANEL = (60, 140, 680, 795)      # lewo, gora, szerokosc, wysokosc
HEADER_BOTTOM = 70               # do tej wysokosci naglowek, nizej nagrody
NAMES_X = 180                    # nazwy zaczynaja sie na prawo od tej linii
ROW_RIGHT = 655                  # prawa krawedz nazw, wzgledem PANEL
ROW_TOLERANCE = 15
ROW_GAP = 20                     # wiersze sa co najmniej 60 px od siebie
TAG_X = 790                      # tu zaczynaja sie etykiety z cenami
LIST = (60, 140, 665, 795)       # sama lista: bez krzyzyka i paska przewijania

HEADER_TEXT = "runeshape combinations"
# Ozdobna czcionke naglowka OCR czyta z bledami ("Zuweshape CoOiwat10M").
HEADER_MIN_RATIO = 0.5
WORD_MIN_RATIO = 0.7
NAME_MIN_RATIO = 0.9
# Ponizej tylu sprzedanych sztuk cena z gieldy to raczej czyjes zyczenie.
THIN_MARKET_UNITS = 10

# OCR myli jedynke z I oraz l: "1x" wychodzi jako "IX" albo "Ix".
_QUANTITY_RE = re.compile(r"(?:^|\s)([0-9Il|]{1,3})\s?[xX×]\s+(.+)$")
_KIND_RE = re.compile(r"^(?:skill|support|spirit)\s*:\s*", re.IGNORECASE)


@dataclass
class Reward:
    text: str                    # nazwa z gry, a nierozpoznana - tak jak z OCR
    quantity: int | None         # None = gra nie podaje ilosci
    y: float                     # srodek wiersza, w ukladzie 1440 px
    unit: float | None = None    # cena sztuki w divine
    thin: bool = False
    best: bool = False

    @property
    def total(self) -> float | None:
        return None if self.unit is None else self.unit * (self.quantity or 1)


def _plain(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).lower()
    return " ".join(re.sub(r"[^a-z0-9 ]", "", text).split())


def parse_line(text: str) -> tuple[int | None, str]:
    match = _QUANTITY_RE.search(text)
    if not match:
        return None, text.strip()
    digits = re.sub(r"[Il|]", "1", match.group(1))
    return int(digits), match.group(2).strip()


def best_name(text: str, names: dict[str, str]) -> str | None:
    """Najblizsza znana nazwa. names: postac uproszczona -> nazwa z gry.

    Liczby musza sie zgadzac co do cyfry: Uncut Skill Gem (Level 19) i
    (Level 20) roznia sie jednym znakiem, a cena wielokrotnie.
    """
    wanted = _plain(_KIND_RE.sub("", text))
    if wanted in names:
        return names[wanted]
    numbers = re.findall(r"\d+", wanted)
    best, best_ratio = None, NAME_MIN_RATIO
    for plain, name in names.items():
        if re.findall(r"\d+", plain) != numbers:
            continue
        matcher = SequenceMatcher(None, wanted, plain, autojunk=False)
        # Dwa pierwsze warunki to tanie gorne ograniczenia - bez nich pelne
        # porownanie z setkami nazw trwaloby ponad pol sekundy.
        if (matcher.real_quick_ratio() >= best_ratio
                and matcher.quick_ratio() >= best_ratio
                and matcher.ratio() >= best_ratio):
            best, best_ratio = name, matcher.ratio()
    return best


def format_price(divine: float, exalted_rate: float) -> str:
    if divine >= 1 or not exalted_rate:
        return f"{divine:.3g} div"
    exalted = divine * exalted_rate
    return f"{exalted:.0f} ex" if exalted >= 10 else f"{exalted:.2g} ex"


class PriceBook:
    """Ceny gieldowe ligi, trzymane w pamieci i odswiezane co pol godziny."""

    def __init__(self, league: str, user_agent: str) -> None:
        self.league = league
        self.prices: dict[str, tuple[float, bool]] = {}   # nazwa -> (divine, cienki rynek)
        self.exalted_rate = 0.0
        self._headers = {"User-Agent": user_agent}
        self._loaded_at = 0.0
        self._lock = threading.Lock()

    def _category(self, category: str) -> tuple[dict, list[tuple]]:
        params = {"game": "poe2", "league": self.league, "type": category}
        try:
            response = requests.get(API, params=params, headers=self._headers, timeout=TIMEOUT)
            response.raise_for_status()
            data = response.json()
            return data["rates"], [(i["name"], i["value"], i["volume"])
                                   for i in data["items"]]
        except (requests.RequestException, ValueError, KeyError):
            # Nasza strona moze nie znac jeszcze tej kategorii albo nie dzialac.
            response = requests.get(
                NINJA, params={"league": self.league, "type": category},
                headers=self._headers, timeout=TIMEOUT)
            response.raise_for_status()
            data = response.json()
            names = {item["id"]: item["name"] for item in data["items"]}
            return data["core"]["rates"], [
                (names.get(line["id"], line["id"]), line.get("primaryValue") or 0,
                 line.get("volumePrimaryValue") or 0) for line in data["lines"]]

    def load(self) -> None:
        with self._lock:
            if time.time() - self._loaded_at < REFRESH_SECONDS:
                return
            started = time.perf_counter()
            # Stare ceny zostaja, gdy ktorejs kategorii nie uda sie odswiezyc.
            prices = dict(self.prices)
            loaded = 0
            # Rownolegle: po kolei trwalo to kilka sekund nawet na szybkim laczu.
            with ThreadPoolExecutor(len(CATEGORIES)) as pool:
                jobs = {name: pool.submit(self._category, name) for name in CATEGORIES}
            for category, job in jobs.items():
                try:
                    rates, items = job.result()
                except (requests.RequestException, ValueError, KeyError) as exc:
                    print(f"[ekspedycja] brak cen {category}: {type(exc).__name__}")
                    continue
                loaded += 1
                self.exalted_rate = rates.get("exalted") or self.exalted_rate
                for name, value, volume in items:
                    if value > 0:
                        prices[name] = (value, volume / value < THIN_MARKET_UNITS)
            if loaded:
                self.prices = prices
                self._loaded_at = time.time()
            print(f"[ekspedycja] ceny: {loaded}/{len(CATEGORIES)} kategorii, "
                  f"{time.perf_counter() - started:.1f} s")

    def ensure(self) -> None:
        """Pierwszy raz czeka na ceny, potem odswieza je w tle."""
        if not self.prices:
            self.load()
        elif time.time() - self._loaded_at >= REFRESH_SECONDS:
            threading.Thread(target=self.load, daemon=True).start()


class RewardReader:
    """Jeden odczyt okna nagrod. screen: modul z client_area/Snapshot/recognize."""

    def __init__(self, book: PriceBook, known_names=None, screen=None) -> None:
        if screen is None:
            import screen_windows as screen
        self.book = book
        self._screen = screen
        # Pelna lista nazw z gieldy. Bez niej przedmiot, ktorego nikt teraz nie
        # sprzedaje, dopasowalby sie do podobnie nazwanego i dostal jego cene.
        self._known_names = known_names or (lambda: ())

    def warm_up(self) -> None:
        """Wszystko, na co pierwszy odczyt musialby czekac: ceny, nazwy, OCR."""
        self._screen.recognize(bytes(64 * 64 * 4), 64, 64)
        self._known_names()
        self.book.load()

    def _lines(self, shot, scale: float, box, zoom: int) -> list[tuple]:
        x, y, w, h = box
        pixels = shot.pixels(round(x * scale), round(y * scale), round(w * scale),
                             round(h * scale), w * zoom, h * zoom)
        return [(text, a / zoom + x, b / zoom + y, c / zoom + x, d / zoom + y)
                for text, a, b, c, d
                in self._screen.recognize(pixels, w * zoom, h * zoom)]

    @staticmethod
    def _is_header(line: tuple) -> bool:
        text = _plain(line[0])
        if line[4] > HEADER_BOTTOM or not text:
            return False
        return (SequenceMatcher(None, text, HEADER_TEXT).ratio() >= HEADER_MIN_RATIO
                or SequenceMatcher(None, text.split()[0],
                                   HEADER_TEXT.split()[0]).ratio() >= WORD_MIN_RATIO)

    def read(self, hwnd: int, on_wait=None) -> list[Reward] | None:
        """Nagrody z cenami, albo None, gdy okno nagrod nie jest otwarte.

        on_wait: wolane, gdy okno jest otwarte, ale ceny dopiero sie pobieraja.
        """
        started = time.perf_counter()
        left, top, _width, height = self._screen.client_area(hwnd)
        if height < 600:
            return None
        scale = height / BASE_HEIGHT
        x, y, w, h = PANEL
        with self._screen.Snapshot(round(left + x * scale), round(top + y * scale),
                                   round(w * scale), round(h * scale)) as shot:
            whole = (0, 0, w, h)
            lines = self._lines(shot, scale, whole, 1)
            if not any(map(self._is_header, lines)) and not any(map(
                    self._is_header,
                    self._lines(shot, scale, (0, 0, w, HEADER_BOTTOM), 2))):
                return None
            if not self.book.prices and on_wait:
                on_wait()
            waiting = time.perf_counter()
            self.book.ensure()
            names = {_plain(name): name
                     for name in (*self._known_names(), *self.book.prices)}
            waiting = time.perf_counter() - waiting
            # OCR potrafi zgubic cale slowo: "Greater Chaos Orb" czytane jako
            # "Chaos Orb" dostaloby po cichu cudza cene. Dlatego czytamy ten sam
            # zrzut w dwoch powiekszeniach i bierzemy pelniejszy wariant wiersza.
            # Drugi raz juz bez rysunkow run po lewej - to najdrozszy krok.
            lines += self._lines(shot, scale, (NAMES_X, 0, w - NAMES_X, h), 2)
            rewards = [self._reward(shot, scale, row, names)
                       for row in self._rows(lines)]

        priced = [reward for reward in rewards if reward.total is not None]
        if priced:
            max(priced, key=lambda reward: reward.total).best = True
        # Slad do diagnozy zgloszen "ceny pokazuja sie z opoznieniem".
        print(f"[ekspedycja] {len(rewards)} nagrod, "
              f"{(time.perf_counter() - started) * 1000:.0f} ms, w tym "
              f"{waiting * 1000:.0f} ms czekania na dane")
        return rewards

    @staticmethod
    def _rows(lines: list[tuple]) -> list[list[tuple]]:
        """Linie nagrod pogrupowane w wiersze: kazdy to warianty odczytu."""
        rows: list[list[tuple]] = []
        for line in sorted(lines, key=lambda line: line[2] + line[4]):
            # Reszta to rysunki run albo obca nakladka (np. Discord).
            if line[4] <= HEADER_BOTTOM or abs(line[3] - ROW_RIGHT) > ROW_TOLERANCE:
                continue
            if rows and line[2] + line[4] - rows[-1][0][2] - rows[-1][0][4] < 2 * ROW_GAP:
                rows[-1].append(line)
            else:
                rows.append([line])
        return rows

    def _reward(self, shot, scale: float, variants: list[tuple],
                names: dict[str, str]) -> Reward:
        def best_of(lines: list[tuple]) -> tuple[int | None, str, str | None]:
            # Oba odczyty zwykle sa zgodne - bez powtorzen liczymy raz.
            parsed = list(dict.fromkeys(parse_line(line[0]) for line in lines))
            found = [(quantity, label, best_name(label, names))
                     for quantity, label in parsed]
            # Najpierw rozpoznane, potem najdluzsze, potem te z iloscia.
            return max(found, key=lambda f: (f[2] is not None, len(f[2] or f[1]),
                                             f[0] is not None))

        top, bottom = variants[0][2], variants[0][4]
        quantity, label, name = best_of(variants)
        # Nieznana nazwa, ale oba odczyty zgodne: to nagroda spoza gieldy
        # (np. "Skill: ..."), a nie blad OCR - trzeci odczyt nic nie da.
        agreed = len(variants) > 1 and len({_plain(line[0]) for line in variants}) == 1
        if (name is None and not agreed) or (quantity is None and name in self.book.prices):
            box = (NAMES_X, round(top - 10), PANEL[2] - NAMES_X, round(bottom - top + 20))
            variants = [*variants, *self._lines(shot, scale, box, 3)]
            quantity, label, name = best_of(variants)
        if quantity is None:
            quantity = next((found for found, _label in
                             (parse_line(line[0]) for line in variants)
                             if found is not None), None)
        unit, thin = self.book.prices.get(name, (None, False))
        return Reward(name or label, quantity, (top + bottom) / 2 + PANEL[1], unit, thin)
