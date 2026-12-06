# Eyelash Sofle — Miryoku v2

V2 opiera się na [układzie v1](miryoku-v1.md). Pozostałe warstwy i skróty są bez zmian.

| Warstwa (przytrzymaj lewym kciukiem) | Q | W | F | P | B | D |
|---|---|---|---|---|---|---|
| NAV (Space) | Cofnij `⌘Z` | Wytnij `⌘X` | Kopiuj `⌘C` | Wklej `⌘V` | Początek pliku `⌘↑` | Enter |
| MOUSE (Tab) | Cofnij `⌘Z` | Wytnij `⌘X` | Kopiuj `⌘C` | Wklej `⌘V` | Ponów `⌘⇧Z` | bez zmian |

Skróty schowka po prawej nie zmieniają się.

Początek i koniec linii na NAV: `H` = `⌘←`, `/` = `⌘→`. Koniec pliku: `G` = `⌘↓`. Powrót do BASE/QWERTY/TAP i bootloader na MEDIA oraz odpowiedniki na NUM/SYM/FUN pozostają bez zmian.

Na BASE `Hyper+F7` pozostaje bez zmian; skrót Wispr Flow nie został ustalony.

Sprawdzenie lokalne: `python3 scripts/check-miryoku.py`. Do zbudowania firmware w GitHub Actions potrzebny będzie Twój commit i push gałęzi `experiment/miryoku-v2`.
