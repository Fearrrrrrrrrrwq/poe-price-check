"""Statystyki odwiedzin: Umami na serwerze ilezostalo.pl (wspolny z drugim projektem).

Skrypt i zbieranie wizyt ida bezposrednio do https://ilezostalo.pl/s/ (nginx -> Umami),
dlatego ta domena jest w script-src i connect-src w build.headers(). Bez ciasteczek,
adres IP sluzy tylko do dziennego skrotu i nie jest zapisywany. data-domains: podglady
na pages.dev i lokalny build nic nie licza. Jak hit.js - szanuje Do Not Track.

Identyfikator strony nie jest tajny (i tak trafia do kodu strony).
"""

UMAMI_ORIGIN = "https://ilezostalo.pl"
UMAMI_WEBSITE_ID = "5e1346ea-538c-4abc-9ef6-417eaf504c36"

UMAMI_TAG = (
    f'<script defer src="{UMAMI_ORIGIN}/s/script.js" '
    f'data-website-id="{UMAMI_WEBSITE_ID}" data-host-url="{UMAMI_ORIGIN}/s" '
    'data-domains="poepricecheck.eu" data-do-not-track="true" '
    'data-exclude-search="true"></script>'
)
