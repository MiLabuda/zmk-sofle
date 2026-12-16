# Eyelash Sofle — Miryoku v3

V3 opiera się na [układzie v2](miryoku-v2.md).

## Warstwa BUTTON pod kciukami

Na BASE warstwę **BUTTON** uruchamia przytrzymanie jednego ze skrajnych klawiszy kciukowych obok AltGr:

| Klawisz | Krótkie naciśnięcie | Przytrzymanie |
|---|---|---|
| Skrajny lewy kciuk | `Hyper+F7` | BUTTON |
| Skrajny prawy kciuk | `Hyper+F8` | BUTTON |

`Z` i `/` na BASE są zwykłymi klawiszami. Skróty NAV i MOUSE są opisane w [ściądze v2](miryoku-v2.md).

Sprawdzenie lokalne: `python3 scripts/check-miryoku.py`. Workflow GitHub Actions buduje firmware po pushu zmian w keymapie na `experiment/miryoku-v3`.
