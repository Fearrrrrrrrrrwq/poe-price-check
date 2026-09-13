"""Tresc strony we wszystkich jezykach.

Klucze musza byc identyczne w kazdym jezyku - build.py to sprawdza i przerywa,
gdy czegos brakuje. Lepiej nie zbudowac strony niz wypuscic ja z dziura.
"""

LANGS = {
    "en": "English",
    "pl": "Polski",
    "de": "Deutsch",
    "es": "Español",
    "pt": "Português",
    "ru": "Русский",
}

# Kod jezyka -> pelny kod dla hreflang i og:locale.
LOCALES = {"en": "en_US", "pl": "pl_PL", "de": "de_DE",
           "es": "es_ES", "pt": "pt_BR", "ru": "ru_RU"}

DEFAULT = "en"

C: dict[str, dict] = {}

C["en"] = {
    "dir": "ltr",
    "shot_result_alt": "The result panel showing an item's estimated value, matched mods and current trade listings",
    "shot_status_alt": "The main window with the app running and its keyboard shortcuts",
    "eyebrow_problem": "The problem",
    "eyebrow_how": "Setup",
    "eyebrow_features": "Capabilities",
    "eyebrow_faq": "FAQ",
    "title": "PoE Price Check – Free Price Checker for Path of Exile 1 & 2",
    "description": "Free price checker for Path of Exile 1 and 2. Hover an item, press one hotkey and "
                   "get live prices from the official trade site. Works on PC and on Boosteroid.",
    "keywords": "path of exile price check, boosteroid, cloud gaming, poe trade, "
                "poe overlay, price checker",
    "skip": "Skip to content",
    "nav_how": "How it works",
    "nav_features": "Features",
    "nav_faq": "FAQ",
    "nav_mapregex": "PoE1 Regex",
    "nav_regex": "PoE2 Regex",
    "nav_instill": "PoE2 Instill",
    "nav_economy": "Economy",
    "nav_download": "Download",
    "hero_badge": "Free · Open source · No account",
    "hero_title": "Price check any item in Path of Exile 1 & 2\non your PC or in the cloud",
    "hero_lead": "Hover an item and press one hotkey: every mod is matched to the official trade site "
                 "and you see real listings in seconds. It also works on Boosteroid, where other price "
                 "checkers can't read the clipboard.",
    "hero_cta": "Download for Windows",
    "hero_note": "Windows 10/11 · 16 MB · no installer",
    "problem_title": "Why the usual tools fail",
    "problem_body": "Awakened PoE Trade and the rest read your clipboard. When the "
                    "game runs on a machine in Warsaw and you sit in front of a "
                    "browser, that clipboard is not yours. Boosteroid only syncs it "
                    "one way, so nothing ever comes back.",
    "problem_solution": "This tool routes the item text out of the session through a "
                        "document you own, then asks the official trade API. You "
                        "press one key and see the price.",
    "how_title": "Three steps, once",
    "how_cloud_note": "Steps 1 and 2 are only for cloud gaming (Boosteroid, "
                      "GeForce NOW). On a normal PC, skip straight to step 3 - "
                      "the setup wizard asks first and skips the bridge "
                      "entirely if you're not in the cloud.",
    "how_1_t": "Create a bridge document",
    "how_1_b": "An ordinary Google Doc. The setup wizard walks you through sharing "
               "it and checks it works.",
    "how_2_t": "Point Steam at it",
    "how_2_b": "Set the overlay shortcut to F7 and the browser home page to your "
               "document. The wizard gives you the exact address to copy.",
    "how_3_t": "Press Ctrl+D in game",
    "how_3_b": "Hover an item, press the hotkey, read the price. Mods, tiers and "
               "filters are all there.",
    "features_title": "What you get",
    "f1_t": "Real mod matching",
    "f1_b": "Every mod mapped to the official trade stat, with tiers, ranges and "
            "local variants handled properly. 99.7% of the stat dictionary "
            "round-trips correctly.",
    "f2_t": "Pseudo totals",
    "f2_b": "Total elemental resistance, total life, attributes - computed and "
            "searchable, the way experienced traders actually price items.",
    "f3_t": "Divine conversion",
    "f3_b": "Prices converted using live exchange rates taken from the official "
            "bulk exchange, with outliers filtered out.",
    "f4_t": "Everything, not just rares",
    "f4_b": "Uniques, rares, magic items, gems, flasks, jewels, maps - plus "
            "currency, cards and fragments through the bulk exchange.",
    "f5_t": "Windows and macOS",
    "f5_b": "The same hotkey and matching engine run natively on both - macOS "
            "support is new and experimental, Apple Silicon included.",
    "f6_t": "One shortcut, either way",
    "f6_b": "A toggle switches the main hotkey between the Boosteroid bridge and "
            "your local clipboard - no need to remember two shortcuts.",
    "f7_t": "Know the ceiling before you craft",
    "f7_b": "One button checks what the base itself is worth on the market, "
            "before you commit currency to modifying it.",
    "privacy_title": "About your data",
    "privacy_body": "The program sends an anonymous counter: version, language, "
                    "league, number of checks. Never items, prices, account names "
                    "or your document. You can switch it off in one line of the "
                    "config file.",
    "faq_title": "Questions",
    "faq_1_q": "Is this allowed?",
    "faq_1_a": "It reads your own screen and clipboard and queries the public trade "
               "site, the same category as every other price checking tool. There "
               "is no gameplay automation of any kind.",
    "faq_2_q": "Does it work outside Boosteroid?",
    "faq_2_a": "Yes. On a normal PC it reads the clipboard directly, so you skip the "
               "bridge document entirely and just press the hotkey.",
    "faq_3_q": "Why does Windows warn me?",
    "faq_3_a": "The file is not code-signed, and the program installs a keyboard hook "
               "to catch the hotkey during a game - antivirus heuristics dislike "
               "both. The source is public if you would rather build it yourself.",
    "faq_4_q": "Does it work with Path of Exile 2?",
    "faq_4_a": "Yes, with both games. Pick Path of Exile 1 or Path of Exile 2 in the setup wizard. "
               "Mods are matched using the game's own stat data - implicits, crafted, fractured, "
               "rune and desecrated mods included - and searched on the matching official trade "
               "site.",
    "faq_5_q": "Can I just use Awakened PoE Trade instead?",
    "faq_5_a": "Not on Boosteroid or any other cloud gaming service - Awakened PoE "
               "Trade reads your local clipboard, and cloud gaming only syncs the "
               "clipboard one way (local to cloud, never back). That's the whole "
               "reason this tool exists: same trade data, same official API, but "
               "it pulls the item text out of the cloud session instead of "
               "assuming your clipboard has it.",
    "faq_6_q": "Does this work on GeForce NOW too?",
    "faq_6_a": "You probably don't need it there - GeForce NOW syncs the "
               "clipboard in both directions, so Awakened PoE Trade already "
               "works directly on GFN. This tool's bridge step is built for "
               "services where the clipboard only goes one way (local to "
               "cloud), like Boosteroid. On a different cloud service and not "
               "sure which kind it is? Copy something locally, then try "
               "pasting it inside the cloud session - if it shows up, you "
               "don't need this.",
    "faq_7_q": "Why doesn't my clipboard work in Path of Exile on Boosteroid?",
    "faq_7_a": "Because Boosteroid only syncs the clipboard one way, from your "
               "machine into the cloud session, never back out. Copying an "
               "item's text inside the game has nowhere to go - your local "
               "clipboard never receives it, which is why Ctrl+C followed by "
               "pasting into a price checker on your own PC comes up empty. "
               "This tool sidesteps that by routing the item text out through "
               "a document instead of the clipboard.",
    "download_title": "Get it",
    "download_body": "One file. Run it, the wizard does the rest.",
    "download_cta": "Download for Windows",
    "download_mac_cta": "Download for macOS",
    "download_mac_note": "Experimental and unsigned - macOS will warn about an "
                         "unidentified developer. Right-click the app -> Open -> "
                         "Open (once) to run it. See the README for details and "
                         "current limitations.",
    "download_alt": "Source code",
    "discord_cta": "Join the Discord",
    "discord_body": "Questions, bug reports and news about new versions - the Discord is the fastest way to reach me.",
    "footer_disclaimer": "This product isn't affiliated with or endorsed by Grinding "
                         "Gear Games in any way.",
    "tools_eyebrow": "Free web tools",
    "tools_title": "More for your league, no download needed",
    "tools_lead": "Stash search strings, instill recipes and live prices, right in the browser.",
    "tool_poe1_t": "PoE Regex Builder",
    "tool_poe1_b": "Search strings for rare maps (T17 included), levelling vendor items with sockets, "
                 "Heist Contracts and Expedition Logbooks.",
    "tool_poe2_t": "PoE2 Regex Builder",
    "tool_poe2_b": "Highlight Waystones, Precursor Tablets and vendor items with the stats you want, "
                 "within the 250 character limit.",
    "tool_instill_t": "PoE2 Instill Calculator",
    "tool_instill_b": "Every Distilled Emotion recipe: which three emotions, in which order, allocate the "
                    "notable you need.",
    "tool_economy_t": "PoE Economy",
    "tool_economy_b": "Live currency, unique and scarab prices for PoE 1 and 2 with 24h, 7 day and 30 day "
                    "change and league price history.",
    "footer_lang": "Language",
}

C["pl"] = {
    "dir": "ltr",
    "shot_result_alt": "Panel wyniku z szacowaną wartością przedmiotu, dopasowanymi modami i aktualnymi ofertami z rynku",
    "shot_status_alt": "Okno główne z działającą aplikacją i listą skrótów klawiszowych",
    "eyebrow_problem": "Problem",
    "eyebrow_how": "Konfiguracja",
    "eyebrow_features": "Możliwości",
    "eyebrow_faq": "Pytania",
    "title": "PoE Price Check – darmowy price checker do Path of Exile 1 i 2",
    "description": "Darmowy price checker do Path of Exile 1 i 2. Najedź na przedmiot, wciśnij jeden "
                   "skrót i zobacz aktualne ceny z oficjalnej strony trade. Działa na PC i na "
                   "Boosteroidzie.",
    "keywords": "path of exile wycena, poe price check, boosteroid, granie w chmurze, "
                "poe trade, poe overlay",
    "skip": "Przejdź do treści",
    "nav_how": "Jak to działa",
    "nav_features": "Możliwości",
    "nav_faq": "Pytania",
    "nav_mapregex": "PoE1 Regex",
    "nav_regex": "PoE2 Regex",
    "nav_instill": "PoE2 Instill",
    "nav_economy": "Ekonomia",
    "nav_download": "Pobierz",
    "hero_badge": "Za darmo · Otwarty kod · Bez konta",
    "hero_title": "Wyceniaj przedmioty w Path of Exile 1 i 2\nna PC albo w chmurze",
    "hero_lead": "Najedź na przedmiot i wciśnij jeden skrót: każdy mod zostaje dopasowany do "
                 "oficjalnej strony trade, a po chwili widzisz prawdziwe oferty. Działa też na "
                 "Boosteroidzie, gdzie inne price checkery nie mają dostępu do schowka.",
    "hero_cta": "Pobierz na Windows",
    "hero_note": "Windows 10/11 · 16 MB · bez instalatora",
    "problem_title": "Dlaczego zwykłe narzędzia zawodzą",
    "problem_body": "Awakened PoE Trade i reszta czytają twój schowek. Gdy gra "
                    "chodzi na maszynie w Warszawie, a ty siedzisz przed "
                    "przeglądarką, ten schowek nie jest twój. Boosteroid "
                    "synchronizuje go tylko w jedną stronę, więc nic nie wraca.",
    "problem_solution": "Ten program wyprowadza opis przedmiotu z sesji przez "
                        "dokument, który należy do ciebie, a potem pyta oficjalne "
                        "API rynku. Wciskasz jeden klawisz i widzisz cenę.",
    "how_title": "Trzy kroki, raz",
    "how_cloud_note": "Kroki 1 i 2 dotyczą tylko grania w chmurze (Boosteroid, "
                      "GeForce NOW). Na zwykłym PC możesz przejść od razu do "
                      "kroku 3 - kreator konfiguracji pyta o to na starcie i "
                      "całkowicie pomija most, jeśli nie grasz w chmurze.",
    "how_1_t": "Utwórz dokument-most",
    "how_1_b": "Zwykły dokument Google. Kreator przeprowadzi cię przez "
               "udostępnienie i sprawdzi, czy działa.",
    "how_2_t": "Wskaż go Steamowi",
    "how_2_b": "Ustaw skrót nakładki na F7, a dokument jako stronę startową "
               "przeglądarki. Kreator poda gotowy adres do skopiowania.",
    "how_3_t": "Wciśnij Ctrl+D w grze",
    "how_3_b": "Najedź na przedmiot, wciśnij skrót, przeczytaj cenę. Mody, tiery "
               "i filtry są na miejscu.",
    "features_title": "Co dostajesz",
    "f1_t": "Prawdziwe dopasowanie modów",
    "f1_b": "Każdy mod mapowany na oficjalną statystykę rynku, z tierami, zakresami "
            "i obsługą wariantów lokalnych. 99,7% słownika statystyk wraca "
            "poprawnie w teście.",
    "f2_t": "Sumy pseudo",
    "f2_b": "Łączna odporność żywiołowa, łączne życie, atrybuty - wyliczane i "
            "wyszukiwalne, tak jak wyceniają doświadczeni handlarze.",
    "f3_t": "Przeliczanie na diviny",
    "f3_b": "Ceny przeliczane po aktualnym kursie z oficjalnej giełdy wymiany, "
            "z odsianiem skrajnych ofert.",
    "f4_t": "Wszystko, nie tylko rzadkie",
    "f4_b": "Unikaty, rzadkie, magiczne, kamienie, flaszki, klejnoty, mapy - a "
            "waluta, karty i fragmenty przez giełdę wymiany.",
    "f5_t": "Windows i macOS",
    "f5_b": "Ten sam skrót i silnik dopasowania działają natywnie na obu - "
            "wsparcie macOS jest nowe i eksperymentalne, także na Apple Silicon.",
    "f6_t": "Jeden skrót, dwa tryby",
    "f6_b": "Przełącznik zmienia zachowanie głównego skrótu między mostem "
            "Boosteroid a lokalnym schowkiem - nie trzeba pamiętać dwóch "
            "różnych skrótów.",
    "f7_t": "Sufit ceny, zanim zaczniesz craftować",
    "f7_b": "Jeden przycisk sprawdza, ile warta jest sama baza na rynku, "
            "zanim zainwestujesz w nią walutę na modyfikacje.",
    "privacy_title": "O twoich danych",
    "privacy_body": "Program wysyła anonimowy licznik: wersja, język, liga, liczba "
                    "wycen. Nigdy przedmiotów, cen, nazw kont ani twojego "
                    "dokumentu. Wyłączysz to jedną linijką w pliku konfiguracji.",
    "faq_title": "Pytania",
    "faq_1_q": "Czy to jest dozwolone?",
    "faq_1_a": "Czyta twój własny ekran i schowek oraz odpytuje publiczny serwis "
               "rynku - ta sama kategoria co każde inne narzędzie do wyceny. "
               "Nie ma tu żadnej automatyzacji rozgrywki.",
    "faq_2_q": "Czy działa poza Boosteroidem?",
    "faq_2_a": "Tak. Na zwykłym komputerze czyta schowek wprost, więc dokument-most "
               "w ogóle nie jest potrzebny - wciskasz sam skrót.",
    "faq_3_q": "Dlaczego Windows ostrzega?",
    "faq_3_a": "Plik nie jest podpisany cyfrowo, a program zakłada hook klawiatury, "
               "żeby złapać skrót w trakcie gry - heurystyki antywirusów nie lubią "
               "obu tych rzeczy. Kod źródłowy jest jawny, jeśli wolisz zbudować "
               "go samodzielnie.",
    "faq_4_q": "Czy działa z Path of Exile 2?",
    "faq_4_a": "Tak, z obiema grami. Wybierz Path of Exile 1 albo Path of Exile 2 w kreatorze. Mody "
               "są dopasowywane na podstawie danych samej gry - łącznie z implicitami, craftem, "
               "fractured, runami i modami desecrated - i wyszukiwane na właściwej oficjalnej "
               "stronie trade.",
    "faq_5_q": "Czy nie prościej użyć Awakened PoE Trade?",
    "faq_5_a": "Nie na Boosteroidzie ani żadnej innej chmurze - Awakened PoE Trade "
               "czyta lokalny schowek, a przy graniu w chmurze schowek "
               "synchronizuje się tylko w jedną stronę (lokalnie → chmura, "
               "nigdy z powrotem). To cały powód, dla którego to narzędzie "
               "istnieje: te same dane rynkowe, to samo oficjalne API, tylko "
               "tekst przedmiotu wyciągnięty z sesji chmurowej zamiast "
               "zakładania, że jest w schowku.",
    "faq_6_q": "Czy to działa też na GeForce NOW?",
    "faq_6_a": "Prawdopodobnie tam tego nie potrzebujesz - GeForce NOW "
               "synchronizuje schowek w obie strony, więc Awakened PoE Trade "
               "działa tam wprost. Most w tym narzędziu jest zrobiony pod "
               "usługi, gdzie schowek leci tylko w jedną stronę (lokalnie → "
               "chmura), jak Boosteroid. Grasz w innej usłudze chmurowej i "
               "nie wiesz, która to wersja? Skopiuj coś lokalnie i spróbuj "
               "wkleić w sesji chmurowej - jeśli się pojawi, tego narzędzia "
               "nie potrzebujesz.",
    "faq_7_q": "Dlaczego schowek nie działa w Path of Exile na Boosteroidzie?",
    "faq_7_a": "Bo Boosteroid synchronizuje schowek tylko w jedną stronę - z "
               "Twojego komputera do sesji w chmurze, nigdy z powrotem. "
               "Skopiowanie tekstu przedmiotu w grze nie ma dokąd trafić - "
               "Twój lokalny schowek nigdy go nie dostaje, dlatego Ctrl+C i "
               "wklejenie do price checkera na własnym PC daje pustkę. To "
               "narzędzie omija ten problem, przesyłając tekst przedmiotu "
               "przez dokument zamiast przez schowek.",
    "download_title": "Pobierz",
    "download_body": "Jeden plik. Uruchom, resztą zajmie się kreator.",
    "download_cta": "Pobierz na Windows",
    "download_mac_cta": "Pobierz na macOS",
    "download_mac_note": "Eksperymentalne i niepodpisane - macOS ostrzeże o "
                         "nieznanym deweloperze. Kliknij prawym na aplikację -> "
                         "Otwórz -> Otwórz (raz), żeby uruchomić. Szczegóły i "
                         "obecne ograniczenia są w README.",
    "download_alt": "Kod źródłowy",
    "discord_cta": "Wbij na Discorda",
    "discord_body": "Pytania, zgłoszenia błędów i informacje o nowych wersjach - na Discordzie złapiesz mnie najszybciej.",
    "footer_disclaimer": "This product isn't affiliated with or endorsed by Grinding "
                         "Gear Games in any way.",
    "tools_eyebrow": "Darmowe narzędzia online",
    "tools_title": "Więcej na ligę, bez instalowania",
    "tools_lead": "Teksty wyszukiwania do skrytki, przepisy instill i aktualne ceny - prosto w "
                "przeglądarce.",
    "tool_poe1_t": "Kreator regexów PoE",
    "tool_poe1_b": "Teksty wyszukiwania dla rzadkich map (z T17), przedmiotów u vendora przy levelowaniu "
                 "z gniazdami, kontraktów Heist i Expedition Logbooków.",
    "tool_poe2_t": "Kreator regexów PoE2",
    "tool_poe2_b": "Podświetl Waystone, Precursor Tablet i przedmioty u vendora z potrzebnymi "
                 "statystykami, w limicie 250 znaków.",
    "tool_instill_t": "Kalkulator Instill PoE2",
    "tool_instill_b": "Wszystkie przepisy z Distilled Emotions: które trzy emocje i w jakiej kolejności "
                    "dają potrzebny notable.",
    "tool_economy_t": "Ekonomia PoE",
    "tool_economy_b": "Aktualne ceny walut, unikatów i skarabeuszy w PoE 1 i 2 ze zmianą z 24 godzin, 7 i "
                    "30 dni oraz historią ceny z ligi.",
    "footer_lang": "Język",
}

C["de"] = {
    "dir": "ltr",
    "shot_result_alt": "Das Ergebnisfenster mit dem geschätzten Wert, den zugeordneten Mods und aktuellen Angeboten",
    "shot_status_alt": "Das Hauptfenster mit laufendem Programm und den Tastenkürzeln",
    "eyebrow_problem": "Das Problem",
    "eyebrow_how": "Einrichtung",
    "eyebrow_features": "Funktionen",
    "eyebrow_faq": "Fragen",
    "title": "PoE Price Check – kostenloser Preis-Checker für Path of Exile 1 & 2",
    "description": "Kostenloser Preis-Checker für Path of Exile 1 und 2. Item anvisieren, eine Taste "
                   "drücken und aktuelle Preise der offiziellen Trade-Seite sehen. Am PC und auf "
                   "Boosteroid.",
    "keywords": "path of exile preisabfrage, poe price check, boosteroid, cloud "
                "gaming, poe trade, poe overlay",
    "skip": "Zum Inhalt springen",
    "nav_how": "So funktioniert es",
    "nav_features": "Funktionen",
    "nav_faq": "Fragen",
    "nav_mapregex": "PoE1 Regex",
    "nav_regex": "PoE2 Regex",
    "nav_instill": "PoE2 Instill",
    "nav_economy": "Wirtschaft",
    "nav_download": "Herunterladen",
    "hero_badge": "Kostenlos · Quelloffen · Ohne Konto",
    "hero_title": "Preise für jedes Item in Path of Exile 1 & 2\nam PC oder in der Cloud",
    "hero_lead": "Item anvisieren, eine Taste drücken: Jeder Mod wird der offiziellen Trade-Seite "
                 "zugeordnet und du siehst in Sekunden echte Angebote. Funktioniert auch auf "
                 "Boosteroid, wo andere Preis-Checker die Zwischenablage nicht lesen können.",
    "hero_cta": "Für Windows herunterladen",
    "hero_note": "Windows 10/11 · 16 MB · ohne Installer",
    "problem_title": "Warum die üblichen Tools scheitern",
    "problem_body": "Awakened PoE Trade und der Rest lesen deine Zwischenablage. Wenn "
                    "das Spiel auf einem Rechner in Warschau läuft und du vor einem "
                    "Browser sitzt, gehört diese Zwischenablage nicht dir. Boosteroid "
                    "überträgt sie nur in eine Richtung, es kommt nichts zurück.",
    "problem_solution": "Dieses Programm leitet den Gegenstandstext über ein Dokument "
                        "aus der Sitzung, das dir gehört, und fragt dann die "
                        "offizielle Handels-API. Eine Taste, ein Preis.",
    "how_title": "Drei Schritte, einmalig",
    "how_cloud_note": "Schritt 1 und 2 gelten nur für Cloud-Gaming "
                      "(Boosteroid, GeForce NOW). Auf einem normalen PC "
                      "kannst du direkt zu Schritt 3 springen - der "
                      "Einrichtungsassistent fragt das zu Beginn ab und "
                      "überspringt die Brücke komplett, wenn du nicht in der "
                      "Cloud spielst.",
    "how_1_t": "Brücken-Dokument anlegen",
    "how_1_b": "Ein gewöhnliches Google-Dokument. Der Assistent führt dich durch die "
               "Freigabe und prüft, ob es funktioniert.",
    "how_2_t": "Steam darauf zeigen lassen",
    "how_2_b": "Overlay-Kürzel auf F7, Dokument als Browser-Startseite. Der Assistent "
               "liefert die fertige Adresse zum Kopieren.",
    "how_3_t": "Im Spiel Strg+D drücken",
    "how_3_b": "Über den Gegenstand fahren, Taste drücken, Preis lesen. Mods, Tiers "
               "und Filter sind alle da.",
    "features_title": "Was du bekommst",
    "f1_t": "Echte Mod-Zuordnung",
    "f1_b": "Jeder Mod auf die offizielle Handelsstatistik abgebildet, mit Tiers, "
            "Spannen und korrekt behandelten lokalen Varianten. 99,7% des "
            "Statistik-Wörterbuchs laufen im Test sauber durch.",
    "f2_t": "Pseudo-Summen",
    "f2_b": "Gesamte Elementarresistenz, gesamtes Leben, Attribute - berechnet und "
            "durchsuchbar, so wie erfahrene Händler tatsächlich bepreisen.",
    "f3_t": "Umrechnung in Divine",
    "f3_b": "Preise umgerechnet zum aktuellen Kurs aus dem offiziellen Massenhandel, "
            "Ausreißer werden herausgefiltert.",
    "f4_t": "Alles, nicht nur Raritäten",
    "f4_b": "Uniques, Raritäten, magische Gegenstände, Gems, Fläschchen, Juwelen, "
            "Karten - Währung, Divinationskarten und Fragmente über den Massenhandel.",
    "f5_t": "Windows und macOS",
    "f5_b": "Derselbe Shortcut und dieselbe Abgleich-Engine laufen nativ auf "
            "beiden - die macOS-Unterstützung ist neu und experimentell, auch "
            "auf Apple Silicon.",
    "f6_t": "Ein Shortcut, zwei Modi",
    "f6_b": "Ein Schalter wechselt den Haupt-Shortcut zwischen der "
            "Boosteroid-Brücke und der lokalen Zwischenablage - kein Merken von "
            "zwei verschiedenen Tastenkürzeln nötig.",
    "f7_t": "Die Preisobergrenze vor dem Craften kennen",
    "f7_b": "Ein Knopf prüft, was die Basis selbst auf dem Markt wert ist, "
            "bevor du Währung in ihre Veränderung investierst.",
    "privacy_title": "Zu deinen Daten",
    "privacy_body": "Das Programm sendet einen anonymen Zähler: Version, Sprache, "
                    "Liga, Anzahl der Abfragen. Niemals Gegenstände, Preise, "
                    "Kontonamen oder dein Dokument. Abschaltbar mit einer Zeile in "
                    "der Konfigurationsdatei.",
    "faq_title": "Fragen",
    "faq_1_q": "Ist das erlaubt?",
    "faq_1_a": "Es liest deinen eigenen Bildschirm und deine Zwischenablage und fragt "
               "die öffentliche Handelsseite ab - dieselbe Kategorie wie jedes andere "
               "Preis-Tool. Es gibt keinerlei Spielautomatisierung.",
    "faq_2_q": "Funktioniert es außerhalb von Boosteroid?",
    "faq_2_a": "Ja. Auf einem normalen PC wird die Zwischenablage direkt gelesen, das "
               "Brücken-Dokument entfällt komplett.",
    "faq_3_q": "Warum warnt mich Windows?",
    "faq_3_a": "Die Datei ist nicht signiert, und das Programm setzt einen "
               "Tastatur-Hook, um das Kürzel im Spiel abzufangen - beides mögen "
               "Virenscanner-Heuristiken nicht. Der Quellcode ist offen, falls du "
               "lieber selbst baust.",
    "faq_4_q": "Funktioniert es mit Path of Exile 2?",
    "faq_4_a": "Ja, mit beiden Spielen. Wähle Path of Exile 1 oder Path of Exile 2 im "
               "Einrichtungsassistenten. Mods werden anhand der Wertedaten des Spiels zugeordnet - "
               "inklusive Implicits, gecrafteter, fractured, Runen- und Desecrated-Mods - und auf "
               "der passenden offiziellen Trade-Seite gesucht.",
    "faq_5_q": "Kann ich nicht einfach Awakened PoE Trade nutzen?",
    "faq_5_a": "Nicht bei Boosteroid oder einem anderen Cloud-Gaming-Dienst - "
               "Awakened PoE Trade liest die lokale Zwischenablage, und beim "
               "Cloud-Gaming wird die Zwischenablage nur in eine Richtung "
               "synchronisiert (lokal → Cloud, nie zurück). Genau deshalb gibt es "
               "dieses Tool: gleiche Handelsdaten, gleiche offizielle API, nur "
               "wird der Item-Text aus der Cloud-Sitzung geholt statt "
               "anzunehmen, dass er in der Zwischenablage steht.",
    "faq_6_q": "Funktioniert das auch mit GeForce NOW?",
    "faq_6_a": "Dort brauchst du es wahrscheinlich nicht - GeForce NOW "
               "synchronisiert die Zwischenablage in beide Richtungen, "
               "Awakened PoE Trade funktioniert dort also direkt. Der "
               "Brücken-Schritt dieses Tools ist für Dienste gedacht, bei "
               "denen die Zwischenablage nur in eine Richtung geht (lokal → "
               "Cloud), wie bei Boosteroid. Bist du auf einem anderen "
               "Cloud-Dienst und weißt nicht, welche Art das ist: kopiere "
               "lokal etwas und versuche es in der Cloud-Sitzung einzufügen "
               "- erscheint es dort, brauchst du dieses Tool nicht.",
    "faq_7_q": "Warum funktioniert die Zwischenablage in Path of Exile auf "
               "Boosteroid nicht?",
    "faq_7_a": "Weil Boosteroid die Zwischenablage nur in eine Richtung "
               "synchronisiert - von deinem Rechner in die Cloud-Sitzung, "
               "nie zurück. Der kopierte Item-Text hat nirgendwo hin - deine "
               "lokale Zwischenablage bekommt ihn nie, weshalb Strg+C und "
               "Einfügen in einen Price-Checker auf dem eigenen PC leer "
               "bleibt. Dieses Tool umgeht das, indem es den Item-Text über "
               "ein Dokument statt über die Zwischenablage schleust.",
    "download_title": "Holen",
    "download_body": "Eine Datei. Starten, den Rest macht der Assistent.",
    "download_cta": "Für Windows herunterladen",
    "download_mac_cta": "Für macOS herunterladen",
    "download_mac_note": "Experimentell und unsigniert - macOS warnt vor einem "
                         "nicht verifizierten Entwickler. Rechtsklick auf die App "
                         "-> Öffnen -> Öffnen (einmalig), um sie zu starten. "
                         "Details und aktuelle Einschränkungen stehen im README.",
    "download_alt": "Quellcode",
    "discord_cta": "Discord beitreten",
    "discord_body": "Fragen, Fehlermeldungen und Neuigkeiten zu neuen Versionen - über Discord erreichst du mich am schnellsten.",
    "footer_disclaimer": "This product isn't affiliated with or endorsed by Grinding "
                         "Gear Games in any way.",
    "tools_eyebrow": "Kostenlose Web-Tools",
    "tools_title": "Mehr für deine Liga, ohne Download",
    "tools_lead": "Suchtexte für die Truhe, Instill-Rezepte und aktuelle Preise - direkt im Browser.",
    "tool_poe1_t": "PoE Regex Builder",
    "tool_poe1_b": "Suchtexte für seltene Maps (inkl. T17), Händler-Items beim Leveln mit Sockeln, "
                 "Heist-Kontrakte und Expedition-Logbücher.",
    "tool_poe2_t": "PoE2 Regex Builder",
    "tool_poe2_b": "Hebe Waystones, Precursor Tablets und Händler-Items mit den gewünschten Werten "
                 "hervor, innerhalb von 250 Zeichen.",
    "tool_instill_t": "PoE2 Instill-Rechner",
    "tool_instill_b": "Alle Rezepte mit Distilled Emotions: welche drei Emotionen in welcher Reihenfolge "
                    "das gesuchte Notable geben.",
    "tool_economy_t": "PoE Wirtschaft",
    "tool_economy_b": "Aktuelle Preise für Währung, Uniques und Skarabäen in PoE 1 und 2 mit Änderung über "
                    "24 Stunden, 7 und 30 Tage und Preisverlauf der Liga.",
    "footer_lang": "Sprache",
}

C["es"] = {
    "dir": "ltr",
    "shot_result_alt": "El panel de resultados con el valor estimado, los mods reconocidos y las ofertas actuales del mercado",
    "shot_status_alt": "La ventana principal con la aplicación en marcha y sus atajos de teclado",
    "eyebrow_problem": "El problema",
    "eyebrow_how": "Configuración",
    "eyebrow_features": "Funciones",
    "eyebrow_faq": "Preguntas",
    "title": "PoE Price Check – comprobador de precios gratis para Path of Exile 1 y 2",
    "description": "Comprobador de precios gratis para Path of Exile 1 y 2. Pasa el cursor por un "
                   "objeto, pulsa una tecla y ve precios reales del sitio oficial de trade. En PC y en "
                   "Boosteroid.",
    "keywords": "path of exile precios, poe price check, boosteroid, juego en la nube, "
                "poe trade, poe overlay",
    "skip": "Saltar al contenido",
    "nav_how": "Cómo funciona",
    "nav_features": "Funciones",
    "nav_faq": "Preguntas",
    "nav_mapregex": "PoE1 Regex",
    "nav_regex": "PoE2 Regex",
    "nav_instill": "PoE2 Instill",
    "nav_economy": "Economía",
    "nav_download": "Descargar",
    "hero_badge": "Gratis · Código abierto · Sin cuenta",
    "hero_title": "Consulta el precio de cualquier objeto en Path of Exile 1 y 2\nen tu PC o en la nube",
    "hero_lead": "Pasa el cursor por un objeto y pulsa una tecla: cada mod se asigna al sitio oficial "
                 "de trade y ves ofertas reales en segundos. También funciona en Boosteroid, donde "
                 "otros comprobadores no pueden leer el portapapeles.",
    "hero_cta": "Descargar para Windows",
    "hero_note": "Windows 10/11 · 16 MB · sin instalador",
    "problem_title": "Por qué fallan las herramientas habituales",
    "problem_body": "Awakened PoE Trade y las demás leen tu portapapeles. Cuando el "
                    "juego corre en una máquina en Varsovia y tú estás frente a un "
                    "navegador, ese portapapeles no es tuyo. Boosteroid solo lo "
                    "sincroniza en un sentido, así que nunca vuelve nada.",
    "problem_solution": "Este programa saca el texto del objeto de la sesión a través "
                        "de un documento que es tuyo y luego consulta la API oficial "
                        "del mercado. Pulsas una tecla y ves el precio.",
    "how_title": "Tres pasos, una vez",
    "how_cloud_note": "Los pasos 1 y 2 son solo para juego en la nube "
                      "(Boosteroid, GeForce NOW). En un PC normal puedes ir "
                      "directo al paso 3 - el asistente de configuración lo "
                      "pregunta al principio y omite el puente por completo "
                      "si no juegas en la nube.",
    "how_1_t": "Crea un documento puente",
    "how_1_b": "Un documento de Google corriente. El asistente te guía para "
               "compartirlo y comprueba que funciona.",
    "how_2_t": "Apunta Steam hacia él",
    "how_2_b": "Pon el atajo de la superposición en F7 y el documento como página de "
               "inicio del navegador. El asistente te da la dirección lista.",
    "how_3_t": "Pulsa Ctrl+D en el juego",
    "how_3_b": "Pasa el ratón por el objeto, pulsa el atajo, lee el precio. Mods, "
               "tiers y filtros están todos ahí.",
    "features_title": "Qué obtienes",
    "f1_t": "Coincidencia real de mods",
    "f1_b": "Cada mod mapeado a la estadística oficial del mercado, con tiers, rangos "
            "y variantes locales bien tratadas. El 99,7% del diccionario de "
            "estadísticas vuelve correctamente en la prueba.",
    "f2_t": "Totales pseudo",
    "f2_b": "Resistencia elemental total, vida total, atributos - calculados y "
            "buscables, como realmente valoran los comerciantes con experiencia.",
    "f3_t": "Conversión a divine",
    "f3_b": "Precios convertidos con el cambio actual del intercambio masivo oficial, "
            "descartando ofertas atípicas.",
    "f4_t": "Todo, no solo raros",
    "f4_b": "Únicos, raros, mágicos, gemas, frascos, joyas, mapas - y moneda, cartas "
            "y fragmentos por el intercambio masivo.",
    "f5_t": "Windows y macOS",
    "f5_b": "El mismo atajo y el mismo motor de coincidencia funcionan de forma "
            "nativa en ambos - el soporte de macOS es nuevo y experimental, "
            "también en Apple Silicon.",
    "f6_t": "Un atajo, dos modos",
    "f6_b": "Un interruptor cambia el atajo principal entre el puente de "
            "Boosteroid y el portapapeles local - sin tener que recordar dos "
            "atajos distintos.",
    "f7_t": "Conoce el techo antes de craftear",
    "f7_b": "Un botón comprueba cuánto vale la base en sí en el mercado, antes "
            "de invertir moneda en modificarla.",
    "privacy_title": "Sobre tus datos",
    "privacy_body": "El programa envía un contador anónimo: versión, idioma, liga y "
                    "número de consultas. Nunca objetos, precios, nombres de cuenta "
                    "ni tu documento. Se apaga con una línea del archivo de "
                    "configuración.",
    "faq_title": "Preguntas",
    "faq_1_q": "¿Está permitido?",
    "faq_1_a": "Lee tu propia pantalla y portapapeles y consulta el sitio público de "
               "comercio - la misma categoría que cualquier otra herramienta de "
               "precios. No hay ninguna automatización del juego.",
    "faq_2_q": "¿Funciona fuera de Boosteroid?",
    "faq_2_a": "Sí. En un PC normal lee el portapapeles directamente, así que el "
               "documento puente no hace falta en absoluto.",
    "faq_3_q": "¿Por qué me avisa Windows?",
    "faq_3_a": "El archivo no está firmado y el programa instala un hook de teclado "
               "para capturar el atajo durante el juego - a las heurísticas de "
               "antivirus no les gusta ninguna de las dos cosas. El código es "
               "público si prefieres compilarlo tú.",
    "faq_4_q": "¿Funciona con Path of Exile 2?",
    "faq_4_a": "Sí, con los dos juegos. Elige Path of Exile 1 o Path of Exile 2 en el asistente de "
               "configuración. Los mods se asignan con los datos de estadísticas del propio juego - "
               "implícitos, crafteados, fractured, runas y mods desecrated incluidos - y se buscan "
               "en el sitio oficial de trade correspondiente.",
    "faq_5_q": "¿No puedo simplemente usar Awakened PoE Trade?",
    "faq_5_a": "No en Boosteroid ni en ningún otro servicio de juego en la nube - "
               "Awakened PoE Trade lee el portapapeles local, y al jugar en la "
               "nube el portapapeles solo se sincroniza en un sentido (local → "
               "nube, nunca al revés). Por eso existe esta herramienta: los "
               "mismos datos de mercado, la misma API oficial, pero el texto del "
               "objeto se saca de la sesión en la nube en vez de asumir que está "
               "en el portapapeles.",
    "faq_6_q": "¿Esto funciona también en GeForce NOW?",
    "faq_6_a": "Ahí probablemente no lo necesites - GeForce NOW sincroniza el "
               "portapapeles en ambas direcciones, así que Awakened PoE Trade "
               "ya funciona directamente. El paso del puente de esta "
               "herramienta está pensado para servicios donde el "
               "portapapeles solo va en un sentido (local → nube), como "
               "Boosteroid. ¿Usas otro servicio en la nube y no sabes de qué "
               "tipo es? Copia algo localmente e intenta pegarlo dentro de "
               "la sesión en la nube - si aparece, no necesitas esta "
               "herramienta.",
    "faq_7_q": "¿Por qué no funciona el portapapeles en Path of Exile en "
               "Boosteroid?",
    "faq_7_a": "Porque Boosteroid sincroniza el portapapeles solo en un "
               "sentido - de tu máquina hacia la sesión en la nube, nunca al "
               "revés. El texto del objeto copiado no tiene adónde ir - tu "
               "portapapeles local nunca lo recibe, por eso Ctrl+C y pegar en "
               "un price checker en tu propio PC no trae nada. Esta "
               "herramienta evita eso enviando el texto del objeto a través "
               "de un documento en lugar del portapapeles.",
    "download_title": "Descárgalo",
    "download_body": "Un archivo. Ejecútalo y el asistente hace el resto.",
    "download_cta": "Descargar para Windows",
    "download_mac_cta": "Descargar para macOS",
    "download_mac_note": "Experimental y sin firmar - macOS avisará sobre un "
                         "desarrollador no identificado. Clic derecho en la "
                         "app -> Abrir -> Abrir (una vez) para ejecutarla. Más "
                         "detalles y limitaciones actuales en el README.",
    "download_alt": "Código fuente",
    "discord_cta": "Únete al Discord",
    "discord_body": "Preguntas, informes de errores y novedades sobre nuevas versiones: en Discord me localizas más rápido.",
    "footer_disclaimer": "This product isn't affiliated with or endorsed by Grinding "
                         "Gear Games in any way.",
    "tools_eyebrow": "Herramientas web gratuitas",
    "tools_title": "Más para tu liga, sin descargar nada",
    "tools_lead": "Textos de búsqueda para el alijo, recetas de instill y precios en vivo, en el "
                "navegador.",
    "tool_poe1_t": "Generador de regex PoE",
    "tool_poe1_b": "Textos de búsqueda para mapas raros (incluido T17), objetos de vendedor al subir de "
                 "nivel con engarces, contratos de Heist y Expedition Logbooks.",
    "tool_poe2_t": "Generador de regex PoE2",
    "tool_poe2_b": "Resalta Waystones, Precursor Tablets y objetos de vendedor con las estadísticas que "
                 "quieres, dentro del límite de 250 caracteres.",
    "tool_instill_t": "Calculadora Instill PoE2",
    "tool_instill_b": "Todas las recetas de Distilled Emotions: qué tres emociones, y en qué orden, asignan "
                    "el notable que necesitas.",
    "tool_economy_t": "Economía PoE",
    "tool_economy_b": "Precios en vivo de monedas, únicos y escarabajos de PoE 1 y 2 con variación en 24 "
                    "horas, 7 y 30 días e historial de la liga.",
    "footer_lang": "Idioma",
}

C["pt"] = {
    "dir": "ltr",
    "shot_result_alt": "O painel de resultado com o valor estimado, os mods reconhecidos e as ofertas atuais do mercado",
    "shot_status_alt": "A janela principal com o programa rodando e seus atalhos de teclado",
    "eyebrow_problem": "O problema",
    "eyebrow_how": "Configuração",
    "eyebrow_features": "Recursos",
    "eyebrow_faq": "Perguntas",
    "title": "PoE Price Check – verificador de preços grátis para Path of Exile 1 e 2",
    "description": "Verificador de preços grátis para Path of Exile 1 e 2. Passe o cursor num item, "
                   "aperte uma tecla e veja preços atuais do site oficial de trade. No PC e no "
                   "Boosteroid.",
    "keywords": "path of exile preços, poe price check, boosteroid, jogo em nuvem, "
                "poe trade, poe overlay",
    "skip": "Ir para o conteúdo",
    "nav_how": "Como funciona",
    "nav_features": "Recursos",
    "nav_faq": "Perguntas",
    "nav_mapregex": "PoE1 Regex",
    "nav_regex": "PoE2 Regex",
    "nav_instill": "PoE2 Instill",
    "nav_economy": "Economia",
    "nav_download": "Baixar",
    "hero_badge": "Grátis · Código aberto · Sem conta",
    "hero_title": "Veja o preço de qualquer item em Path of Exile 1 e 2\nno PC ou na nuvem",
    "hero_lead": "Passe o cursor num item e aperte uma tecla: cada mod é associado ao site oficial de "
                 "trade e você vê ofertas reais em segundos. Também funciona no Boosteroid, onde "
                 "outros verificadores não conseguem ler a área de transferência.",
    "hero_cta": "Baixar para Windows",
    "hero_note": "Windows 10/11 · 16 MB · sem instalador",
    "problem_title": "Por que as ferramentas comuns falham",
    "problem_body": "Awakened PoE Trade e as demais leem sua área de transferência. "
                    "Quando o jogo roda numa máquina em Varsóvia e você está diante "
                    "de um navegador, essa área não é sua. O Boosteroid só sincroniza "
                    "numa direção, então nada volta.",
    "problem_solution": "Este programa tira o texto do item da sessão por um documento "
                        "que é seu e depois consulta a API oficial do mercado. Você "
                        "aperta uma tecla e vê o preço.",
    "how_title": "Três passos, uma vez",
    "how_cloud_note": "Os passos 1 e 2 são apenas para jogo em nuvem "
                      "(Boosteroid, GeForce NOW). Em um PC normal, você pode "
                      "ir direto para o passo 3 - o assistente de "
                      "configuração pergunta isso logo no início e pula a "
                      "ponte por completo se você não jogar na nuvem.",
    "how_1_t": "Crie um documento ponte",
    "how_1_b": "Um documento comum do Google. O assistente orienta o "
               "compartilhamento e verifica se funciona.",
    "how_2_t": "Aponte a Steam para ele",
    "how_2_b": "Defina o atalho do overlay como F7 e o documento como página inicial "
               "do navegador. O assistente entrega o endereço pronto.",
    "how_3_t": "Aperte Ctrl+D no jogo",
    "how_3_b": "Passe o mouse no item, aperte o atalho, leia o preço. Mods, tiers e "
               "filtros estão todos lá.",
    "features_title": "O que você ganha",
    "f1_t": "Correspondência real de mods",
    "f1_b": "Cada mod mapeado para a estatística oficial do mercado, com tiers, "
            "faixas e variantes locais tratadas corretamente. 99,7% do dicionário "
            "de estatísticas volta certo no teste.",
    "f2_t": "Totais pseudo",
    "f2_b": "Resistência elemental total, vida total, atributos - calculados e "
            "pesquisáveis, do jeito que os traders experientes realmente precificam.",
    "f3_t": "Conversão para divine",
    "f3_b": "Preços convertidos pela cotação atual da troca em massa oficial, com "
            "ofertas fora da curva descartadas.",
    "f4_t": "Tudo, não só raros",
    "f4_b": "Únicos, raros, mágicos, gemas, frascos, joias, mapas - e moeda, cartas "
            "e fragmentos pela troca em massa.",
    "f5_t": "Windows e macOS",
    "f5_b": "O mesmo atalho e o mesmo mecanismo de correspondência rodam "
            "nativamente em ambos - o suporte a macOS é novo e experimental, "
            "incluindo Apple Silicon.",
    "f6_t": "Um atalho, dois modos",
    "f6_b": "Um alternador muda o atalho principal entre a ponte do Boosteroid "
            "e a área de transferência local - sem precisar lembrar dois "
            "atalhos diferentes.",
    "f7_t": "Saiba o teto de preço antes de craftar",
    "f7_b": "Um botão verifica quanto a própria base vale no mercado, antes de "
            "você investir moeda para modificá-la.",
    "privacy_title": "Sobre seus dados",
    "privacy_body": "O programa envia um contador anônimo: versão, idioma, liga e "
                    "número de consultas. Nunca itens, preços, nomes de conta ou seu "
                    "documento. Dá para desligar com uma linha no arquivo de "
                    "configuração.",
    "faq_title": "Perguntas",
    "faq_1_q": "Isso é permitido?",
    "faq_1_a": "Ele lê a sua própria tela e área de transferência e consulta o site "
               "público de trade - a mesma categoria de qualquer outra ferramenta de "
               "preços. Não há nenhuma automação de jogabilidade.",
    "faq_2_q": "Funciona fora do Boosteroid?",
    "faq_2_a": "Sim. Num PC comum ele lê a área de transferência direto, então o "
               "documento ponte nem é necessário.",
    "faq_3_q": "Por que o Windows me avisa?",
    "faq_3_a": "O arquivo não é assinado e o programa instala um hook de teclado para "
               "capturar o atalho durante o jogo - as heurísticas de antivírus não "
               "gostam de nenhum dos dois. O código é aberto, se preferir compilar.",
    "faq_4_q": "Funciona com Path of Exile 2?",
    "faq_4_a": "Sim, com os dois jogos. Escolha Path of Exile 1 ou Path of Exile 2 no assistente de "
               "configuração. Os mods são associados com os dados de atributos do próprio jogo - "
               "implícitos, craftados, fractured, runas e mods desecrated incluídos - e buscados no "
               "site oficial de trade correspondente.",
    "faq_5_q": "Não dá pra simplesmente usar o Awakened PoE Trade?",
    "faq_5_a": "Não no Boosteroid nem em outro serviço de jogo em nuvem - o "
               "Awakened PoE Trade lê a área de transferência local, e ao jogar "
               "na nuvem a área de transferência só sincroniza em um sentido "
               "(local → nuvem, nunca de volta). É exatamente por isso que essa "
               "ferramenta existe: os mesmos dados de mercado, a mesma API "
               "oficial, só que o texto do item é retirado da sessão na nuvem "
               "em vez de presumir que está na área de transferência.",
    "faq_6_q": "Isso funciona também no GeForce NOW?",
    "faq_6_a": "Ali você provavelmente não precisa dele - o GeForce NOW "
               "sincroniza a área de transferência nos dois sentidos, então "
               "o Awakened PoE Trade já funciona diretamente lá. A etapa de "
               "ponte desta ferramenta foi feita para serviços em que a "
               "área de transferência só vai em um sentido (local → nuvem), "
               "como o Boosteroid. Usa outro serviço em nuvem e não sabe "
               "qual é o tipo? Copie algo localmente e tente colar dentro "
               "da sessão na nuvem - se aparecer, você não precisa desta "
               "ferramenta.",
    "faq_7_q": "Por que a área de transferência não funciona no Path of Exile "
               "no Boosteroid?",
    "faq_7_a": "Porque o Boosteroid sincroniza a área de transferência só em "
               "um sentido - da sua máquina para a sessão na nuvem, nunca de "
               "volta. O texto do item copiado não tem para onde ir - sua "
               "área de transferência local nunca o recebe, por isso Ctrl+C e "
               "colar num price checker no seu próprio PC não traz nada. Esta "
               "ferramenta contorna isso enviando o texto do item por um "
               "documento em vez da área de transferência.",
    "download_title": "Baixe",
    "download_body": "Um arquivo. Execute e o assistente faz o resto.",
    "download_cta": "Baixar para Windows",
    "download_mac_cta": "Baixar para macOS",
    "download_mac_note": "Experimental e sem assinatura - o macOS vai avisar "
                         "sobre um desenvolvedor não identificado. Clique com o "
                         "botão direito no app -> Abrir -> Abrir (uma vez) para "
                         "executar. Detalhes e limitações atuais no README.",
    "download_alt": "Código-fonte",
    "discord_cta": "Entre no Discord",
    "discord_body": "Dúvidas, relatos de erros e novidades sobre novas versões - no Discord você me encontra mais rápido.",
    "footer_disclaimer": "This product isn't affiliated with or endorsed by Grinding "
                         "Gear Games in any way.",
    "tools_eyebrow": "Ferramentas web grátis",
    "tools_title": "Mais para a sua liga, sem baixar nada",
    "tools_lead": "Textos de busca para o baú, receitas de instill e preços ao vivo, direto no "
                "navegador.",
    "tool_poe1_t": "Gerador de regex PoE",
    "tool_poe1_b": "Textos de busca para mapas raros (com T17), itens de vendedor para upar com "
                 "encaixes, contratos de Heist e Expedition Logbooks.",
    "tool_poe2_t": "Gerador de regex PoE2",
    "tool_poe2_b": "Destaque Waystones, Precursor Tablets e itens de vendedor com os atributos que você "
                 "quer, dentro do limite de 250 caracteres.",
    "tool_instill_t": "Calculadora de Instill PoE2",
    "tool_instill_b": "Todas as receitas de Distilled Emotions: quais três emoções, e em que ordem, alocam "
                    "o notable de que você precisa.",
    "tool_economy_t": "Economia PoE",
    "tool_economy_b": "Preços ao vivo de moedas, únicos e escaravelhos do PoE 1 e 2 com variação em 24 "
                    "horas, 7 e 30 dias e histórico da liga.",
    "footer_lang": "Idioma",
}

C["ru"] = {
    "dir": "ltr",
    "shot_result_alt": "Окно результата с оценочной стоимостью, распознанными модами и актуальными предложениями рынка",
    "shot_status_alt": "Главное окно с работающей программой и списком сочетаний клавиш",
    "eyebrow_problem": "Проблема",
    "eyebrow_how": "Настройка",
    "eyebrow_features": "Возможности",
    "eyebrow_faq": "Вопросы",
    "title": "PoE Price Check – бесплатная оценка предметов в Path of Exile 1 и 2",
    "description": "Бесплатная оценка предметов в Path of Exile 1 и 2. Наведите курсор на предмет, "
                   "нажмите одну клавишу и получите актуальные цены с официального сайта trade. На ПК и "
                   "в Boosteroid.",
    "keywords": "path of exile оценка, poe price check, boosteroid, облачный гейминг, "
                "poe trade, poe overlay",
    "skip": "Перейти к содержимому",
    "nav_how": "Как это работает",
    "nav_features": "Возможности",
    "nav_faq": "Вопросы",
    "nav_mapregex": "PoE1 Regex",
    "nav_regex": "PoE2 Regex",
    "nav_instill": "PoE2 Instill",
    "nav_economy": "Экономика",
    "nav_download": "Скачать",
    "hero_badge": "Бесплатно · Открытый код · Без аккаунта",
    "hero_title": "Оценка любого предмета в Path of Exile 1 и 2\nна ПК или в облаке",
    "hero_lead": "Наведите курсор на предмет и нажмите одну клавишу: каждый мод сопоставляется с "
                 "официальным сайтом trade, и через секунды вы видите реальные лоты. Работает и в "
                 "Boosteroid, где другие программы не могут прочитать буфер обмена.",
    "hero_cta": "Скачать для Windows",
    "hero_note": "Windows 10/11 · 16 МБ · без установщика",
    "problem_title": "Почему обычные инструменты не работают",
    "problem_body": "Awakened PoE Trade и остальные читают ваш буфер обмена. Когда "
                    "игра идёт на машине в Варшаве, а вы сидите перед браузером, этот "
                    "буфер не ваш. Boosteroid синхронизирует его только в одну "
                    "сторону, поэтому ничего не возвращается.",
    "problem_solution": "Эта программа выводит описание предмета из сессии через "
                        "документ, который принадлежит вам, и затем обращается к "
                        "официальному API рынка. Нажимаете клавишу - видите цену.",
    "how_title": "Три шага, один раз",
    "how_cloud_note": "Шаги 1 и 2 нужны только для облачного гейминга "
                      "(Boosteroid, GeForce NOW). На обычном ПК можно сразу "
                      "переходить к шагу 3 - мастер настройки спрашивает об "
                      "этом в самом начале и полностью пропускает мост, если "
                      "вы не играете в облаке.",
    "how_1_t": "Создайте документ-мост",
    "how_1_b": "Обычный документ Google. Мастер настройки проведёт через открытие "
               "доступа и проверит, что всё работает.",
    "how_2_t": "Укажите его Steam",
    "how_2_b": "Поставьте сочетание оверлея на F7, а документ - домашней страницей "
               "браузера. Мастер даёт готовый адрес для копирования.",
    "how_3_t": "Нажмите Ctrl+D в игре",
    "how_3_b": "Наведите на предмет, нажмите сочетание, читайте цену. Моды, тиры и "
               "фильтры - всё на месте.",
    "features_title": "Что вы получаете",
    "f1_t": "Настоящее сопоставление модов",
    "f1_b": "Каждый мод сопоставлен с официальной статистикой рынка, с тирами, "
            "диапазонами и корректной обработкой локальных вариантов. 99,7% словаря "
            "статистик проходит проверку без ошибок.",
    "f2_t": "Псевдо-суммы",
    "f2_b": "Суммарное сопротивление стихиям, суммарное здоровье, атрибуты - "
            "вычисляются и ищутся так, как на самом деле оценивают опытные торговцы.",
    "f3_t": "Пересчёт в divine",
    "f3_b": "Цены пересчитываются по актуальному курсу с официальной биржи обмена, "
            "с отсевом выбросов.",
    "f4_t": "Всё, а не только редкие",
    "f4_b": "Уникальные, редкие, магические, камни, фляги, самоцветы, карты - а "
            "валюта, карты гадания и фрагменты через биржу обмена.",
    "f5_t": "Windows и macOS",
    "f5_b": "Тот же хоткей и тот же движок сопоставления работают нативно на "
            "обеих системах - поддержка macOS новая и экспериментальная, "
            "включая Apple Silicon.",
    "f6_t": "Один хоткей, два режима",
    "f6_b": "Переключатель меняет поведение основного хоткея между мостом "
            "Boosteroid и локальным буфером обмена - не нужно запоминать два "
            "разных хоткея.",
    "f7_t": "Узнайте потолок цены перед крафтом",
    "f7_b": "Одна кнопка показывает, сколько стоит сама база на рынке, прежде "
            "чем вы вложите в неё валюту на модификацию.",
    "privacy_title": "О ваших данных",
    "privacy_body": "Программа отправляет анонимный счётчик: версия, язык, лига и "
                    "число оценок. Никогда - предметы, цены, имена аккаунтов или ваш "
                    "документ. Отключается одной строкой в файле настроек.",
    "faq_title": "Вопросы",
    "faq_1_q": "Это разрешено?",
    "faq_1_a": "Программа читает ваш собственный экран и буфер обмена и обращается к "
               "публичному сайту торговли - та же категория, что и любой другой "
               "инструмент оценки. Никакой автоматизации игрового процесса нет.",
    "faq_2_q": "Работает ли вне Boosteroid?",
    "faq_2_a": "Да. На обычном ПК буфер обмена читается напрямую, поэтому "
               "документ-мост вообще не нужен.",
    "faq_3_q": "Почему Windows предупреждает?",
    "faq_3_a": "Файл не подписан цифровой подписью, а программа ставит клавиатурный "
               "хук, чтобы поймать сочетание во время игры - эвристики антивирусов не "
               "любят ни то, ни другое. Исходный код открыт, если предпочитаете "
               "собрать сами.",
    "faq_4_q": "Работает ли с Path of Exile 2?",
    "faq_4_a": "Да, с обеими играми. Выберите Path of Exile 1 или Path of Exile 2 в мастере "
               "настройки. Моды сопоставляются по данным характеристик самой игры - включая "
               "имплиситы, крафт, fractured, руны и моды desecrated - и ищутся на соответствующем "
               "официальном сайте trade.",
    "faq_5_q": "Разве нельзя просто использовать Awakened PoE Trade?",
    "faq_5_a": "Не на Boosteroid и не на других облачных сервисах - Awakened PoE "
               "Trade читает локальный буфер обмена, а при облачном гейминге "
               "буфер обмена синхронизируется только в одну сторону (локально → "
               "облако, никогда обратно). Именно поэтому существует этот "
               "инструмент: те же торговые данные, тот же официальный API, но "
               "текст предмета берётся из облачной сессии, а не из "
               "предположения, что он в буфере обмена.",
    "faq_6_q": "Работает ли это с GeForce NOW?",
    "faq_6_a": "Там это, скорее всего, не нужно - GeForce NOW синхронизирует "
               "буфер обмена в обе стороны, поэтому Awakened PoE Trade там "
               "уже работает напрямую. Мост в этом инструменте сделан для "
               "сервисов, где буфер обмена идёт только в одну сторону "
               "(локально → облако), как в Boosteroid. Играете в другом "
               "облачном сервисе и не знаете, какой у него тип? Скопируйте "
               "что-нибудь локально и попробуйте вставить внутри облачной "
               "сессии - если появилось, этот инструмент вам не нужен.",
    "faq_7_q": "Почему буфер обмена не работает в Path of Exile на "
               "Boosteroid?",
    "faq_7_a": "Потому что Boosteroid синхронизирует буфер обмена только в "
               "одну сторону - с вашего компьютера в облачную сессию, "
               "никогда обратно. Скопированному тексту предмета некуда "
               "деваться - ваш локальный буфер обмена его никогда не "
               "получает, поэтому Ctrl+C и вставка в прайс-чекер на своём ПК "
               "дают пустоту. Эта программа обходит это, передавая текст "
               "предмета через документ вместо буфера обмена.",
    "download_title": "Скачать",
    "download_body": "Один файл. Запустите - остальное сделает мастер.",
    "download_cta": "Скачать для Windows",
    "download_mac_cta": "Скачать для macOS",
    "download_mac_note": "Экспериментально и без подписи - macOS предупредит о "
                         "неопознанном разработчике. Правый клик по приложению "
                         "-> Открыть -> Открыть (один раз), чтобы запустить. "
                         "Подробности и текущие ограничения - в README.",
    "download_alt": "Исходный код",
    "discord_cta": "Зайти в Discord",
    "discord_body": "Вопросы, сообщения об ошибках и новости о новых версиях - в Discord ответ придёт быстрее всего.",
    "footer_disclaimer": "This product isn't affiliated with or endorsed by Grinding "
                         "Gear Games in any way.",
    "tools_eyebrow": "Бесплатные веб-инструменты",
    "tools_title": "Больше для вашей лиги, без установки",
    "tools_lead": "Строки поиска для тайника, рецепты instill и актуальные цены - прямо в браузере.",
    "tool_poe1_t": "Конструктор regex PoE",
    "tool_poe1_b": "Строки поиска для редких карт (включая T17), товаров торговца при прокачке с "
                 "гнёздами, контрактов Heist и Expedition Logbook.",
    "tool_poe2_t": "Конструктор regex PoE2",
    "tool_poe2_b": "Подсвечивайте Waystone, Precursor Tablet и товары торговца с нужными "
                 "характеристиками в пределах 250 символов.",
    "tool_instill_t": "Калькулятор Instill PoE2",
    "tool_instill_b": "Все рецепты Distilled Emotions: какие три эмоции и в каком порядке дают нужный "
                    "notable.",
    "tool_economy_t": "Экономика PoE",
    "tool_economy_b": "Актуальные цены валюты, уников и скарабеев в PoE 1 и 2 с изменением за 24 часа, 7 и "
                    "30 дней и историей цены за лигу.",
    "footer_lang": "Язык",
}
