"""Etykiety z cenami obok okna nagrod ekspedycji.

Osobne, przezroczyste okno nad gra: nie przyjmuje klikniec ani fokusu, wiec
gra dziala pod nim tak, jakby go nie bylo.
"""

import ctypes
import ctypes.wintypes
import tkinter as tk

from expedition import BASE_HEIGHT, LIST, TAG_X, Reward, format_price
from i18n import t
from screen_windows import client_area, physical_pixels
from theme import BG_PANEL, FG, FG_ACCENT, FG_MUTED
from winutil import foreground_hwnd

user32 = ctypes.WinDLL("user32")

_KEY = "#010203"             # ten kolor jest dziura w oknie
_WIDTH, _TAG_HEIGHT = 900, 40
_SHOW_MS = 20000
_NOTICE_MS, _NOTICE_Y = 2500, 230
_POLL_MS = 50
_CLICKS = {0x01, 0x02, 0x04}              # lewy, prawy, srodkowy
_MODIFIERS = {0x10, 0x11, 0x12, *range(0xA0, 0xA6)}   # same niczego nie zamykaja
_KEYS = tuple(key for key in range(0x01, 0xFF) if key not in _MODIFIERS)

_GWL_EXSTYLE = -20
_EX_CLICK_THROUGH = 0x20 | 0x80 | 0x80000 | 0x08000000  # TRANSPARENT|TOOLWINDOW|LAYERED|NOACTIVATE


class ExpeditionOverlay:
    def __init__(self, parent: tk.Misc) -> None:
        # Okno utworzone w tym bloku na zawsze liczy w prawdziwych pikselach.
        with physical_pixels():
            self.window = tk.Toplevel(parent)
            self.window.withdraw()
            self.window.overrideredirect(True)
            self.window.attributes("-topmost", True)
            self.window.attributes("-transparentcolor", _KEY)
            self.canvas = tk.Canvas(self.window, bg=_KEY, highlightthickness=0)
            self.canvas.pack(fill="both", expand=True)
            self.window.update_idletasks()
            hwnd = user32.GetParent(self.window.winfo_id()) or self.window.winfo_id()
            style = user32.GetWindowLongW(hwnd, _GWL_EXSTYLE)
            user32.SetWindowLongW(hwnd, _GWL_EXSTYLE, style | _EX_CLICK_THROUGH)
        self._game = 0
        self._held: set[int] = set()
        self._left_ms = 0
        self._job = None

    def notice(self, hwnd: int, text: str, for_ms: int = _SHOW_MS) -> None:
        """Krotki napis w miejscu cen."""
        self._open(hwnd, for_ms,
                   lambda scale: self._draw(text, _NOTICE_Y, FG, False, scale))

    def show(self, hwnd: int, rewards: list[Reward] | None, exalted_rate: float) -> None:
        if rewards is None:
            self.notice(hwnd, t("exp.no_panel"), _NOTICE_MS)
            return

        def draw(scale: float) -> None:
            for reward in rewards:
                self._tag(reward, exalted_rate, scale)

        self._open(hwnd, _SHOW_MS, draw)

    def _open(self, hwnd: int, for_ms: int, draw) -> None:
        self.hide()
        left, top, _width, height = client_area(hwnd)
        scale = height / BASE_HEIGHT
        self.canvas.delete("all")
        draw(scale)
        with physical_pixels():
            self.window.geometry(
                f"{round(_WIDTH * scale)}x{height}"
                f"+{left + round(TAG_X * scale)}+{top}")
            self.window.deiconify()
            self.window.attributes("-topmost", True)
            self.window.update_idletasks()
        self._game = hwnd
        # Ten odczyt kasuje tez stukniecia sprzed pokazania cen.
        self._held = {key for key in _KEYS if user32.GetAsyncKeyState(key) & 0x8000}
        self._left_ms = for_ms
        self._job = self.window.after(_POLL_MS, self._watch)

    def _tag(self, reward: Reward, exalted_rate: float, scale: float) -> None:
        if reward.total is None:
            text, colour = "—", FG_MUTED
        else:
            text = format_price(reward.total, exalted_rate)
            if reward.thin:
                text = f"~{text}"
            if reward.quantity is None:
                text = f"{text} ×?"
            colour = FG_ACCENT if reward.best else FG
        self._draw(text, reward.y, colour, reward.best, scale)

    def _draw(self, text: str, y: float, colour: str, framed: bool,
              scale: float) -> None:
        # Ujemny rozmiar czcionki = piksele, niezaleznie od skalowania Windows.
        font = ("Segoe UI Semibold", -round(24 * scale))
        half, pad = _TAG_HEIGHT * scale / 2, 12 * scale
        y *= scale
        label = self.canvas.create_text(pad, y, text=text, font=font, fill=colour,
                                        anchor="w")
        right = self.canvas.bbox(label)[2] + pad
        box = self.canvas.create_rectangle(
            1, y - half, right, y + half, fill=BG_PANEL,
            outline=FG_ACCENT if framed else BG_PANEL,
            width=max(1, round(2 * scale)))
        self.canvas.tag_lower(box, label)

    def hide(self) -> None:
        if self._job is not None:
            self.window.after_cancel(self._job)
            self._job = None
        self.window.withdraw()

    def _watch(self) -> None:
        """Chowa ceny razem z oknem nagrod - bez patrzenia na ekran.

        Okno nagrod zamyka sie na wiele sposobow (Esc, krzyzyk, ruch postaci,
        inny panel), a klikniecie innego remnanta podmienia liste. Dlatego ceny
        znikaja po kazdym klawiszu i kliknieciu poza lista - lepiej wcisnac
        skrot drugi raz, niz patrzec na ceny, ktore juz niczego nie dotycza.
        """
        self._job = None
        self._left_ms -= _POLL_MS
        if (self._left_ms <= 0 or foreground_hwnd() != self._game
                or self._dismissed()):
            self.hide()
            return
        self._job = self.window.after(_POLL_MS, self._watch)

    def _dismissed(self) -> bool:
        pressed = set()
        for key in _KEYS:
            # Niezerowy wynik to takze klawisz stukniety miedzy odczytami.
            state = user32.GetAsyncKeyState(key)
            if key in self._held:
                # Skrot, ktorym wywolano ceny, bywa tu jeszcze wcisniety.
                if not state & 0x8000:
                    self._held.discard(key)
            elif state:
                pressed.add(key)
        if pressed - _CLICKS:
            return True
        return bool(pressed) and not self._over_list()

    def _over_list(self) -> bool:
        left, top, _width, height = client_area(self._game)
        scale = height / BASE_HEIGHT
        point = ctypes.wintypes.POINT()
        with physical_pixels():
            user32.GetCursorPos(ctypes.byref(point))
        x, y, w, h = LIST
        return (0 <= (point.x - left) / scale - x <= w
                and 0 <= (point.y - top) / scale - y <= h)
