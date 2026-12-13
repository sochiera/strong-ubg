# strong-ubg — rozpoznanie: konkordancja Stronga dla Uwspółcześnionej Biblii Gdańskiej

Etap 1 (rozpoznanie danych) projektu elektronicznej konkordancji numerów
Stronga dla **Uwspółcześnionej Biblii Gdańskiej (UBG)**. Repozytorium zawiera
analizę, inwentarz źródeł, ocenę praw, skrypty weryfikacyjne i małą próbkę.
**Nie zawiera tekstu UBG ani cudzych zbiorów danych** — są wskazane
odnośnikami i pobierane lokalnie przez `scripts/fetch_sources.sh`.

## TL;DR

| Pytanie | Odpowiedź |
|---|---|
| Czy jest dostępny tekst UBG? | **Tak** — eBible.org, USFM/OSIS/USFX, 66 ksiąg, 31 102 wersety (wersyfikacja KJV), ~615 tys. słów, słowa dodane oznaczone `\add`. © 2018 Fundacja Wrota Nadziei, **CC BY-ND 4.0** |
| Czy istnieje gotowe mapowanie słów UBG → Strong? | **Nie znaleziono.** Moduły SWORD UBG i BG nie mają numerów Stronga. Istnieje drukowana *Biblia Gdańska w systemie Stronga* („Na Straży”, NT 1996, ST 2004) — ale dla BG 1632, nie UBG, i z zastrzeżonymi prawami |
| Czy są otwarte źródła numeracji? | **Tak** — OSHB (CC BY 4.0), STEPBible TAHOT/TAGNT (CC BY 4.0, z oznaczeniem słów TR), KJV-Strong (PD), słowniki Stronga (PD / CC BY-SA) |
| Czy wolno opublikować konkordancję UBG? | **Niepotwierdzone → blokada wdrożenia.** Klauzula ND może obejmować adnotacje; licencje eBible i CrossWire się różnią. Potrzebna zgoda Fundacji Wrota Nadziei ([docs/prawa.md](docs/prawa.md)) |
| Czy da się zweryfikować przypisania? | **Tak, częściowo automatycznie** — próbka 82 słów, 4 kontrole, kontrola negatywna wykrywa 5/5 błędów ([docs/metoda.md](docs/metoda.md)) |

**Status:** rozpoznanie zakończone. Implementacja (tworzenie mapowania) może
ruszyć lokalnie, ale **publikacja wyników jest zablokowana** do czasu zgody
wydawcy UBG.

## Struktura

```
README.md                 analiza i plan (ten plik)
docs/zrodla.md            inwentarz źródeł tekstu i numeracji (licencje, formaty, pokrycie, co zweryfikowano)
docs/prawa.md             analiza warunków użycia + projekt zapytania do wydawcy
docs/metoda.md            metoda weryfikacji i jej ograniczenia
scripts/fetch_sources.sh  pobiera źródła do cache/ (nie commitowane)
scripts/verify_sample.py  tokeny UBG, kontrola przypisań, raport
sample/                   ręczna anotacja 6 wersetów, kontrola negatywna, raporty
NOTICE.md                 atrybucje cytatów i źródeł
```

## Analiza

### Tekst UBG
Jedyne źródło z jawną licencją i pełnym tekstem do pobrania to eBible.org
(CC BY-ND 4.0). Tekst jest technicznie dobry do konkordancji: USFM z
oznaczonymi słowami dodanymi przez tłumaczy (12,4 tys. słów w `\add`),
wersyfikacja zgodna z KJV, co ułatwia łączenie z KJV-Strong. Szczegóły i
pozostałe źródła: [docs/zrodla.md](docs/zrodla.md).

### Mapowanie Stronga — dlaczego trzeba je zbudować
Nie ma cyfrowego, otwartego mapowania dla UBG ani dla BG. UBG to uwspółcześniona
BG 1632, tłumaczona z tekstu masoreckiego i Textus Receptus — tej samej bazy co
KJV, którą Strong opracował. To daje dwie „kotwice”:

1. **Tekst źródłowy z numerami** — OSHB (ST) i TAGNT ograniczony do słów TR (NT):
   każdy werset ma znany zbiór lematów Stronga.
2. **KJV-Strong** — ten sam werset, ta sama wersyfikacja, gotowe przypisanie
   angielskich słów; przydatny jako most i kontrola różnic numeracji.

### Droga uzyskania mapowania (wykonalna)

1. **Przygotowanie** — zamrożenie wersji UBG (SHA-256), tokenizacja, mapowanie
   wersyfikacji (tytuły psalmów — kilkadziesiąt psalmów), normalizacja numeracji
   (STEP rozszerzony ↔ klasyczny, TBESH/TBESG).
2. **Automatyczne kandydaty** — statystyczne dopasowanie słów na poziomie wersetu
   (np. `eflomal` / `fast_align`, otwarte narzędzia) między tokenami UBG
   (zlematyzowanymi, np. Morfeusz 2 / spaCy `pl_core_news`) a lematami
   OSHB/TAGNT; drugi kanał przez KJV-Strong (UBG↔KJV + KJV→Strong). Zgodność
   obu kanałów = wysoka pewność. Ograniczenie kandydatów do numerów z danego
   wersetu eliminuje większość błędów „spoza wersetu”.
3. **Reguły deterministyczne** — `\add` → brak numeru; spójniki z prefiksu וְ,
   przyimki z בְּ/לְ/מִ wg przyjętej konwencji; nazwy własne przez transliterację.
4. **Przegląd ręczny** — tylko par o niskiej pewności i rzadkich; wytyczne
   anotacyjne (patrz ograniczenia w [docs/metoda.md](docs/metoda.md)); podwójna
   anotacja ~5% wersetów do pomiaru zgodności.
5. **Walidacja** — `verify_sample.py` rozszerzony do całości: kontrole T/S/K/A,
   pokrycie, słownik polskich odpowiedników na numer, raport odchyleń.

**Szacunek pracy** (do skalibrowania na pilocie):

| Zakres | Słowa UBG | Automat + przegląd | Ręcznie od zera |
|---|---|---|---|
| Pilot: Ewangelia Jana | 15,8 tys. | ~25–40 h | ~100 h |
| NT (27 ksiąg) | 146 tys. | ~200–350 h | ~1000 h |
| ST (39 ksiąg) | 469 tys. | ~700–1200 h (hebrajski trudniejszy: prefiksy, sufiksy) | ~3500 h |
| Narzędzia (pipeline, walidacja, eksport) | – | ~40–80 h jednorazowo | – |

Założenia: przegląd ~500–800 słów/h przy dobrych kandydatach (60–75% pewnych
automatycznie), ~150 słów/h przy anotacji od zera. To szacunki, nie pomiary —
pilot ma je zweryfikować.

## Propozycja zakresu i formatu wersji 1

**Zakres:** Nowy Testament, zaczynając od pilota — **Ewangelia Jana**
(średnia objętość, prosty grecki, dużo powtórzeń — dobre do kalibracji),
potem reszta NT. Uzasadnienie: NT to 24% słów, TAGNT ma jawne oznaczenie
wariantów TR, mniej problemów morfologicznych niż hebrajski. ST w wersji 2.

**Format:**

1. **Plik danych (podstawowy)** — TSV/JSON Lines, jeden wiersz na słowo:
   `ref, idx, surface, strong[], source_word_ids[], confidence, method, note`
   + `NOTICE` z atrybucjami + suma kontrolna wersji UBG. Opcjonalnie eksport
   do USFM `\w …|strong="…"\w*` (zgodny z ekosystemem eBible/Paratext/SWORD).
2. **Wyszukiwarka (pochodna)** — statyczna strona (bez backendu): wyszukaj
   numer/hasło/słowo polskie → lista wersetów UBG z podświetleniem + polskie
   odpowiedniki i ich częstości. Generowana z pliku danych.

Kolejność: najpierw plik danych (jest weryfikowalny i potrzebny do wszystkiego),
wyszukiwarka dopiero po zgodzie wydawcy na publikację.

## Plan etapów

| Etap | Wynik | Warunek wejścia |
|---|---|---|
| 0. Rozpoznanie (ten repo) | inwentarz, analiza praw, metoda, próbka | ✔ zrobione |
| 1. Zgoda wydawcy | pisemna zgoda / warunki Fundacji Wrota Nadziei | decyzja Jana o wysłaniu zapytania ([projekt](docs/prawa.md#4-projekt-zapytania-do-fundacji-wrota-nadziei)) |
| 2. Pipeline + pilot J | mapowanie Ewangelii Jana, zmierzona precyzja i czas | może iść równolegle z 1 (lokalnie, bez publikacji) |
| 3. NT | plik danych NT v1 | pilot ≥ 98% zgodności w podwójnej anotacji |
| 4. Publikacja v1 | dane + wyszukiwarka | **zgoda z etapu 1** |
| 5. ST | plik danych ST | decyzja o konwencji prefiksów, mapowanie wersyfikacji |

## Ryzyka

| Ryzyko | Wpływ | Mitygacja |
|---|---|---|
| Brak zgody wydawcy / ND obejmuje adnotacje | publikacja niemożliwa | zapytać przed dużymi nakładami; plan B: konkordancja dla BG 1881 (PD, SWORD `PolGdanska`) |
| Zmiana tekstu UBG przez wydawcę | przesunięcia tokenów | zamrożenie wersji + kontrola T, skrypt migracji |
| Niska jakość automatycznego dopasowania dla polskiej fleksji | więcej pracy ręcznej | lematyzacja, ograniczenie do numerów z wersetu, kanał KJV |
| Różnice numeracji (STEP/KJV) | niespójne hasła | tabela normalizacji, ostrzeżenia K |
| Niejednolite decyzje anotatorów | niespójna konkordancja | wytyczne, podwójna anotacja, słownik odpowiedników |
| Licencja CC BY-SA glos Open Scriptures | „zaraża” część danych | używać XML (PD) lub TBESH/TBESG (CC BY 4.0) |

## Licencja

Własna treść tego repozytorium: kod (`scripts/`) — MIT, dokumentacja i
anotacje — CC BY 4.0 (patrz `LICENSE`). Cytaty UBG w `sample/` są niezmienione
i pozostają na CC BY-ND 4.0 © 2018 Fundacja Wrota Nadziei — patrz `NOTICE.md`.
Repozytorium jest publiczne, bo zawiera wyłącznie materiały dopuszczone do
redystrybucji.
