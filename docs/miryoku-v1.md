# Eyelash Sofle — Miryoku v1

Eksperyment dla **Eyelash Sofle** z `zmk-sofle`, nie dla dowolnej Sofle ani przyszłej klawiatury Keebart. Colemak-DH działa w firmware; na Macu wybierz źródło **Polski Pro**, nie drugi układ Colemak. ZMK, płytki, nice!view i wariant Studio pozostały na dotychczasowej konfiguracji. Przypięto SHA modułu producenta, wcześniej pobieranego z `main`.

## Co jest z Miryoku, a co jest nasze?

To **adaptacja Miryoku**, nie instalacja upstreamowego Miryoku ZMK. Źródłem prawdy jest [nasza keymapa](../config/eyelash_sofle.keymap). Nie potrzebujesz generatora ani modułu Miryoku.

| Obszar | Oryginalne Miryoku ZMK | Ta konfiguracja dla Sofle |
|---|---|---|
| Rdzeń | 3 × 5 + 3 kciuki na stronę (36 pozycji); domyślnie Colemak-DH z apostrofem na prawym małym palcu | Taki sam rdzeń i te same litery. Krawędzie nie mają znaków do pisania; na BASE wysyłają skróty Hyper dla aplikacji. Apostrof jest wewnątrz prawej piątki. Górny rząd to F13–F24 na każdej warstwie. |
| Kciuki i warstwy | Od zewnątrz do środka z lewej: Esc, Space, Tab. Od środka na zewnątrz z prawej: Enter, Backspace, Delete. | Lewa strona jak w Miryoku. Prawa: Backspace, Enter, Delete, żeby **spacja i Enter były na środku** trójek. Pary tap/hold bez zmian. |
| Modyfikatory | Lustrzane Gui/Alt/Ctrl/Shift, `RALT` jako hold na `X` i kropce. | Lustrzane **CAGS**: Ctrl/Alt/Gui/Shift od zewnątrz do środka. `RALT` jest na `X` i `.` oraz na obu dodatkowych kciukach. |
| NAV | Cztery strzałki obok siebie, z opcją schowka dla Maca. | `N E I O` = `← ↓ ↑ →`, schowek macOS w rzędzie nad strzałkami. `M` uruchamia Caps Word, z Shiftem daje Caps Lock. |
| NUM / FUN | Numpad z lewej, F1–F9 w tych samych miejscach co 1–9, F10 obok F1. | Przywrócone oryginalne akcje po lewej (także symbole i kciuki). Prawa strona nadal ma modyfikatory i przypisania tej adaptacji Sofle. |
| SYM | Mapa przesuniętych symboli powiązana z pozycjami warstwy NUM (np. `&` w miejscu `7`). | Przywrócona oryginalna mapa symboli. Własną mapę do kodu odkładamy: najpierw sprawdź, które znaki faktycznie wybijają z rytmu. |
| Dodatki | BUTTON, EXTRA i TAP, blokowanie warstw, bootloader i sterowanie sprzętem. | Te trzy warstwy są dodane. Blokadę wybierasz z BUTTON lub warstwy przeciwnej. MEDIA ma RGB, zasilanie akcesoriów, BT i USB/BLE. Funkcje ryzykowne i zmiana trybu wymagają dwóch tapów. |

## Ściąga

| Od zewnątrz do środka, lewa strona | Tap | Hold | Główna część warstwy |
|---|---|---|---|
| 1 | Esc | MEDIA | Prawa: głośność, utwory, wyjście USB/BLE, profile BT |
| 2 | Space | NAV | Prawa: strzałki, nawigacja macOS i schowek |
| 3 | Tab | MOUSE | Prawa: ruch, scroll, kliknięcia kciukami |

| Od środka do zewnątrz, prawa strona | Tap | Hold | Główna część warstwy |
|---|---|---|---|
| 1 | Backspace | NUM | Lewa: `7 8 9 / 4 5 6 / 1 2 3`, zero pod środkowym lewym kciukiem |
| 2 | Enter | SYM | Lewa: symbole Miryoku, nawiasy `()` pod kciukami |
| 3 | Delete | FUN | Lewa: F1–F9 w geometrii NUM, F10 na lewo od F1 |

Do pisania są cztery klawisze kciukowe na stronę. Na BASE, od lewej do prawej: `Hyper+F7 AltGr Esc Space Tab | Backspace Enter Delete AltGr Hyper+F8`. Piąte kciuki są nieaktywne poza BASE. Przycisk lewego enkodera jest osobny.

- **NAV:** `N E I O` → ← ↓ ↑ →; `H` i `/` → początek/koniec linii, `,` i `.` → Page Down/Up. `R` na NAV daje zwykłe Option do skoków po słowach. Żeby włączyć **Caps Word**, przytrzymaj Space i naciśnij `M`; puść NAV i wpisz `moja_zmienna`. Caps Word kończy się m.in. po spacji; zwykły Caps Lock to Shift + ten sam klawisz na NAV.
- **Polski:** tap `X` albo `.` daje zwykły znak, hold daje `RALT`. AltGr ma osobne zachowanie bez wymogu przerwy po poprzednim klawiszu; nadal używa `balanced`, 280 ms, quick-tap 175 ms i filtra przeciwnej ręki. Przytrzymaj `.` i naciśnij `A` → `ą` albo przytrzymaj `X` i naciśnij `L` → `ł`. Do `ź` lub gdy wolisz uniknąć hold-tap, użyj zwykłego `RALT` pod kciukiem.
- **CAGS:** na BASE `A R S T` → Ctrl/Option/Cmd/Shift, `N E I O` → Shift/Cmd/Option/Ctrl. Na warstwach te mody są zwykłymi klawiszami po stronie aktywującej.
- **Górny rząd:** od lewej `F13 F14 F15 F16 F17 F18 | F19 F20 F21 F22 F23 F24`. Firmware wysyła klawisze F; akcje przypisujesz w aplikacjach lub narzędziu do skrótów na Macu. Dodatkowa wewnętrzna pozycja matrycy nie dostaje przypisania.

**Dodatkowe skróty tylko na BASE:** Hyper to `Ctrl+Option+Shift+Cmd`. Lewa krawędź pod górnym rzędem wysyła `Hyper+F1–F3` od góry do dołu, prawa `Hyper+F4–F6`. Zewnętrzny kciuk obok AltGr to `Hyper+F7` po lewej i `Hyper+F8` po prawej. Na pozostałych warstwach te osiem pozycji nic nie wysyła.

Po wgraniu w BetterTouchTool dodaj `Keyboard Shortcut` w `All Apps` albo dla konkretnej aplikacji i nagraj wybrany klawisz. Możesz przypisać np. wyciszenie mikrofonu, jeśli wybrana akcja lub aplikacja je obsługuje. Zmiany akcji nie wymagają flashowania. Enkoder zachowuje dotychczasowe wyciszanie dźwięku wyjściowego.

Lewa ręka, pięć głównych klawiszy w każdym rzędzie. Ostatni wiersz to trzy kciuki od zewnątrz do środka. Pozostałe klawisze Sofle są na [pełnym SVG](../build/miryoku-drawings/eyelash_sofle.svg) (lokalny plik w `build/`, nie w Git).

```text
BASE    NUM           SYM           FUN
QWFPB   [  7  8  9 ]   {  &  *  ( }   F12  F7  F8  F9   Print Screen
ARSTG   ;  4  5  6 =   :  $  %  ^ +   F11  F4  F5  F6   Scroll Lock
ZXCDV   `  1  2  3 \   ~  !  @  # |   F10  F1  F2  F3   Pause
kciuki  .     0    -   (     )    _   Menu     Space    Tab
```

## MOUSE: co robi każda pozycja?

Trzymaj **lewy kciuk Tab**. Tap nadal wysyła Tab. Poniżej kolejność fizyczna od lewej do prawej. Nagłówki rzędów podają główne litery z BASE, żeby łatwiej znaleźć klawisze. `—` oznacza brak akcji. Przezroczyste klawisze wypisałem według ich efektu przy aktywnej tylko warstwie MOUSE.

| Rząd | Lewa połówka | Wewn. pozycja po prawej | Prawa połówka |
|---|---|---|---|
| Górny fizyczny | F13–F18 | — | F19–F24 |
| `QWFPB` / `JLUY'` | — · Bootloader² · TAP² · EXTRA² · BASE² · — | — | Ponów · Wklej · Kopiuj · Wytnij · Cofnij · — |
| `ARSTG` / `MNEIO` | — · Ctrl (A) · Option (R) · Cmd (S) · Shift (T) · — | — | — · **ruch ← (N)** · **↓ (E)** · **↑ (I)** · **→ (O)** · — |
| `ZXCDV` / `KH,./` | — · — · AltGr (X) · Zablokuj SYM² · — · — | — | — · **scroll ← (H)** · **↓ (,)** · **↑ (.)** · **→ (/)** · — |
| Kciuki i przycisk enkodera | Mute (enkoder) · — · AltGr · Esc · Spacja · **trzymany Tab/MOUSE** | — | **Prawy klik** · **lewy klik** · **środkowy klik** · AltGr · — |

² Dwa szybkie tapy. Obrót lewego enkodera przewija pionowo. Do przeciągania, na MOUSE trzymaj **środkowy prawy kciuk** i użyj kierunku; puść przycisk przed puszczeniem warstwy. ZMK wysyła zwykłe zdarzenia myszy. Ruch przyspiesza przez 500 ms; zacznij test przez USB.

### Ta sama czynność w Neru na Macu

| Cel | MOUSE w firmware | Neru — domyślne skróty macOS |
|---|---|---|
| Kliknij widoczny przycisk | Przytrzymaj Tab → dojedź kursorem → lewy klik kciukiem | `⌘⇧Spacja` → wpisz etykietę przycisku → `⇧L`. Możesz też ustawić automatyczne kliknięcie po wyborze etykiety. |
| Traf w punkt bez etykiety, np. na płótnie | Przytrzymaj Tab → ruch `N/E/I/O` → klik | `⌘⇧C` → wybieraj coraz mniejsze pola siatki → `⇧L`. `⌘⇧G` otwiera zwykłą siatkę. |
| Przewiń | Przytrzymaj Tab → `H , . /` albo obrót enkodera | `⌘⇧S` → `J/K` w dół/górę, `U/D` większe kroki, `H/L` w poziomie. `Esc` kończy tryb. |
| Użyj na innym komputerze | Skróty zapisane w klawiaturze; nie wymagają instalacji | Neru musi działać na hoście i mieć uprawnienia dostępności na macOS. Domyślne skróty można zmienić, np. jeśli `⌘⇧S` koliduje z „Zapisz jako”. |

Praktycznie: do scrolla i drobnego przesuwania używaj MOUSE. Do klikania odległych celów na Macu zacznij od **Hints** w Neru, a do miejsc bez etykiet użyj siatki. Neru działa niezależnie od firmware, więc możesz go wypróbować przed flashowaniem. Zobacz [skróty i tryby Neru](https://github.com/y3owk1n/neru#modes) oraz [pierwsze uruchomienie](https://github.com/y3owk1n/neru/blob/main/docs/guide/getting-started.md).

## Rzadziej używane funkcje Miryoku

- **BASE / EXTRA / TAP:** na NAV, MOUSE lub MEDIA z lewej strony dwuklik `P` wraca do BASE, `F` wybiera QWERTY z warstwami, `W` wybiera Colemak-DH bez hold-tap. Na NUM, SYM lub FUN odpowiedniki po prawej to `L`, `U`, `Y`. Z TAP wracasz dwuklikiem **przycisku lewego enkodera** (nie obracaj pokrętła).
- **BUTTON:** przytrzymaj `Z` albo `/` przez 200 ms; wcześniejszy tap wpisuje znak. Kciuki to przyciski myszy, rząd nad środkowym ma schowek macOS, a home row to zwykłe CAGS. Bez automatycznego aktywowania ruchem: ta konfiguracja nie ma zintegrowanego trackballa/trackpada.
- **Blokada warstwy:** na BUTTON dwuklik `X/C/D` → MEDIA/NAV/MOUSE, `H/,/.` → NUM/SYM/FUN. Po zablokowaniu wróć przez dwuklik BASE (`P` lub `L`, jak wyżej). Dostępne są też skróty z warstwy przeciwnej: `C` na NAV/MOUSE/MEDIA blokuje NUM/SYM/FUN; `,` na NUM/SYM/FUN blokuje NAV/MOUSE/MEDIA. Blokowanie własnej chwilowej warstwy nie jest przypięte do klawisza na tej warstwie: w ZMK 0.3 puszczenie `&mo` wyłącza tę samą warstwę.
- **MEDIA:** prawy rząd `J/L/U/Y/'` to RGB: zasilanie podświetlenia, efekt, barwa, nasycenie i jasność. `M` przełącza zasilanie akcesoriów, `K` przełącza USB/BT, `Z` wybiera USB, `D` wybiera BLE. `H , . /` wybierają profile BT 0–3, a `V` wybiera profil 4. Dwuklik `B` czyści tylko aktywny profil; nie jest to normalna procedura rollbacku.
- **Bootloader:** celowy dwuklik `Q` na NAV/MOUSE/MEDIA albo `'` na NUM/SYM/FUN. Do dostania się do bootloadera obu połówek najpewniejszy nadal jest fizyczny reset każdej połowy.

Nie wszystkie puste miejsca upstream mają akcję. Nie kopiujemy opcjonalnych wariantów generatora Miryoku ani wszystkich jego funkcji Shift na MEDIA (np. Shift+profil = wybierz i usuń parowanie); usuwanie parowania ma osobne zabezpieczenie.

## Co oznaczają ustawienia hold-tap?

| Ustawienie | Home Row Mods (`hrm_left`, `hrm_right`) | Kciuki (`thumb_lt`) |
|---|---|---|
| Tap / hold | Litera / modyfikator | Znak / chwilowa warstwa (`&mo`, znika po puszczeniu) |
| `flavor` | `balanced`, w stylu Timeless HRM | Osobny `balanced` |
| `tapping-term-ms` | 280 ms | 200 ms |
| `quick-tap-ms` | 175 ms | 150 ms |
| `require-prior-idle-ms` | 150 ms | Brak: celowo możesz włączyć warstwę w trakcie pisania |
| `hold-trigger-key-positions` + `hold-trigger-on-release` | Pozycje przeciwnej połówki. Wczesne puszczenie klawisza z tej samej ręki jako pierwszego przerwania sprzyja literze; ocena przy puszczeniu pozwala też łączyć mody tej samej ręki. | Brak filtra pozycji |

- **`balanced` nie oznacza „czekaj zawsze 200 lub 280 ms”.** Jeśli drugi klawisz naciśniesz i puścisz, wciąż trzymając pierwszy, ZMK może uznać pierwszy za hold wcześniej. W bazowym Miryoku ZMK oba zachowania mają `tap-preferred` i 200 ms: naciśnięcie drugiego klawisza nie przyspiesza decyzji.
- **NUM nie wymaga podwójnego naciskania.** Trzymaj prawy Backspace, naciśnij i puść `S` (na NUM to `5`), dopiero potem puść Backspace. Jeśli puścisz Backspace jako pierwszy, zanim minie limit, możesz dostać tap zamiast warstwy.
- **Quick-tap** chroni powtarzanie: gdy szybko tapniesz Backspace i od razu naciśniesz ponownie (w oknie 150 ms liczonym między naciśnięciami), ZMK zachowa Backspace, nawet przy przytrzymaniu. Minusem jest to, że wtedy drugi nacisk nie uruchomi NUM.
- **Prior-idle** pomaga przy szybkich zbitkach liter: HRM naciśnięty tuż po zwykłym znaku może od razu stać się literą. Jeśli celowy `Cmd` z home row tuż po napisaniu tekstu nie zadziała, zrób krótką pauzę albo po testach zmniejsz 150 ms.

Źródła: [Miryoku Reference Manual](https://github.com/manna-harbour/miryoku/blob/master/docs/reference/readme.org), [zachowania Miryoku ZMK](https://github.com/manna-harbour/miryoku_zmk/blob/master/miryoku/miryoku_behaviors.dtsi), [urob/zmk-config](https://github.com/urob/zmk-config), [ZMK v0.3: Hold-Tap](https://v0-3-branch.zmk.dev/docs/keymaps/behaviors/hold-tap).

## Zanim wgrasz firmware

1. **Zabezpiecz działającą parę UF2** ze starego układu, jeśli masz ją lokalnie. Punktem odniesienia źródeł jest `4b92b24`; ostatni udany build `main` był na `d81aec7`, po czym zmieniły się tylko rysunki. Artefakt tego buildu nie jest już dostępny. Jeśli nie masz działających UF2, uruchom ręcznie **Build ZMK firmware** na niezmienionym `main` i pobierz `firmware`. Przebudowa nie jest identyczną kopią starego binarium: bazowy manifest śledzi zmienną gałąź modułu. Jeśli build bazowy dziś zawiedzie, zatrzymaj się przed flashowaniem eksperymentu.
2. Sprawdź statycznie: `python3 scripts/check-miryoku.py`. Zmiany są w zwykłym katalogu `zmk-sofle` na lokalnej gałęzi `experiment/miryoku-v1`. Do buildu w Actions potrzebny będzie commit i push **tej gałęzi**, nie merge do `main`; na razie zmiany są niezacommitowane. Draw Keymap narysuje `config/eyelash_sofle.keymap` z tej gałęzi i opublikuje SVG/YAML jako `miryoku-drawings`, bez automatycznych commitów. Lokalny aktualny diagram jest w `build/miryoku-drawings/`, poprzedni szkic w `../zmk-sofle-recovery/miryoku-v1-draft/`, a śledzone pliki `keymap-drawer/` to nadal **baseline**.
3. Przechowuj oba zestawy osobno, poza katalogiem roboczym i poza wygasającymi artefaktami Actions, np. w `zmk-sofle-recovery/<commit>/`. Nazwij je według połówek: `eyelash_sofle_studio_left.uf2` i `nice_view-eyelash_sofle_right-zmk.uf2`. Dopisz SHA commita, numer runu i datę; skopiuj katalog na drugi nośnik. To są różne pliki, nie zamieniaj ich miejscami. `settings_reset` nie jest obrazem rollbacku.

   W każdym katalogu z parą, jeśli nie ma jeszcze `UF2.SHA256`:

   ```sh
   shasum -a 256 eyelash_sofle_studio_left.uf2 nice_view-eyelash_sofle_right-zmk.uf2 > UF2.SHA256
   shasum -a 256 -c UF2.SHA256
   ```

4. Dopiero po zapisaniu działającej pary przetestuj eksperyment na USB. Najpierw litery, spacja i szybkie `test123`; potem `() => {}`, F5, Cmd+L/C/V, zaznaczanie Shift+strzałka na NAV oraz `Zażółć gęślą jaźń`. Na końcu sprawdź obie połówki i Bluetooth. Przy problemie wróć do zapisanych UF2 po stronie lewej i prawej; nie zaczynaj od kasowania ustawień ani profili BT.

Jeżeli masz własne remapy zapisane w **ZMK Studio**, kopia źródeł ani UF2 ich nie obejmuje, a zapisane ustawienia mogą nadpisać domyślne przypisania firmware. Zapisz te zmiany osobno przed próbą i nie kasuj ich w ciemno.

## Strojenie po pierwszej próbie

Najpierw naucz się NUM i NAV, potem SYM i FUN, a HRM testuj na kilku realnych skrótach. Jeśli po szybkim pisaniu `Cmd` z HRM zmienia się w literę, spróbuj zwykłego Cmd albo obniżaj prior-idle małymi krokami. Jeżeli spacja czasem włącza NAV, obserwuj kolejność puszczania; dostrajaj tylko `thumb_lt`, bez jednoczesnych zmian w HRM. Użyj górnego rzędu na skróty dopiero po ustabilizowaniu podstaw.
