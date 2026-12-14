# strong-ubg — konkordancja Stronga dla Uwspółcześnionej Biblii Gdańskiej

Projekt elektronicznej konkordancji numerów Stronga dla **Uwspółcześnionej
Biblii Gdańskiej (UBG)**. Repozytorium zawiera wyniki rozpoznania (etap 0),
materiały źródłowe (w tym **pełny, niezmieniony tekst UBG**), skrypty
weryfikacyjne, próbkę oraz projekt mechanizmu budowy konkordancji.

## TL;DR

| Pytanie | Odpowiedź |
|---|---|
| Skąd tekst UBG? | eBible.org, USFM, 66 ksiąg, 31 102 wersety (wersyfikacja KJV), ~615 tys. słów, słowa dodane oznaczone `\add`. © 2018 Fundacja Wrota Nadziei, **CC BY-ND 4.0**. Kopia bajtowa w [`sources/ubg/`](sources/ubg/SOURCE.md) |
| Czy istnieje gotowe mapowanie UBG → Strong? | **Nie.** Moduły SWORD UBG i BG nie mają numerów Stronga; drukowana *Biblia Gdańska w systemie Stronga* („Na Straży”) dotyczy BG 1632 i ma zastrzeżone prawa. Mapowanie budujemy sami |
| Z czego bierzemy numery Stronga? | OSHB (ST, CC BY 4.0), STEPBible TAGNT z oznaczeniem słów TR (NT, CC BY 4.0), KJV-Strong (PD), słowniki Stronga XML (PD) — wszystkie w [`sources/`](NOTICE.md) |
| Czy wolno publikować? | **Tak** — decyzja z 14.12.2026: tekst UBG nie jest zmieniany, mapowanie to osobna warstwa ([docs/prawa.md](docs/prawa.md)) |
| Kto zbuduje konkordancję? | **Skrypty** (deterministyczne reguły + statystyczne dopasowanie) robią większość; **LLM** rozstrzyga tylko przypadki niepewne, w ramach zamkniętej listy numerów z danego wersetu; **walidator** (skrypt) sprawdza każde przypisanie, a **człowiek** przegląda to, co walidator odrzuci lub oznaczy — patrz [Jak powstaje konkordancja](#jak-powstaje-konkordancja) |
| Jak weryfikujemy przypisania? | Kontrole T/S/K/A + pokrycie; próbka 82 słów bez błędów, kontrola negatywna 5/5 ([docs/metoda.md](docs/metoda.md)) |

## Struktura

```
README.md                  analiza, mechanizm, plan (ten plik)
NOTICE.md                  atrybucje: co, czyje, na jakiej licencji, czy zmienione
LICENSE, LICENSES/         licencje: MIT (kod), CC BY 4.0, CC BY-ND 4.0 (pełne teksty)
docs/zrodla.md             inwentarz źródeł (licencje, formaty, pokrycie, co zweryfikowano)
docs/prawa.md              decyzja o publikacji, zasady, licencje źródeł
docs/metoda.md             metoda weryfikacji i jej ograniczenia
sources/SHA256SUMS         sumy kontrolne wszystkich plików źródłowych
sources/ubg/               UBG – USFM z eBible, bajt w bajt (CC BY-ND 4.0)
sources/kjv-strong/        KJV 1769 z numerami Stronga (PD)
sources/oshb/              Open Scriptures Hebrew Bible, wlc/ (CC BY 4.0)
sources/stepbible/         TAGNT (CC BY 4.0)
sources/strongs/           słowniki Stronga XML (PD)
scripts/fetch_sources.sh   kontrola SHA-256; --upstream: porównanie z aktualnymi wersjami u źródła
scripts/verify_sample.py   tokeny UBG, kontrola przypisań, raport
sample/                    ręczna anotacja 6 wersetów, kontrola negatywna, raporty
```

Szybki start (bez instalacji, sam Python 3):

```bash
scripts/fetch_sources.sh                                   # integralność źródeł
python3 -I scripts/verify_sample.py --tokens John.3.16      # tokeny + numery ze źródeł
python3 -I scripts/verify_sample.py sample/annotations.tsv  # raport weryfikacji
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
   każdy werset ma znany, zamknięty zbiór numerów Stronga.
2. **KJV-Strong** — ten sam werset, ta sama wersyfikacja, gotowe przypisanie
   angielskich słów; przydatny jako drugi kanał dopasowania i kontrola różnic numeracji.

Zamknięty zbiór numerów na werset to klucz całego projektu: zadanie nie brzmi
„jaki numer Stronga ma to polskie słowo?”, tylko „któremu z 5–30 słów
oryginału w tym wersecie odpowiada to polskie słowo?”. To czyni je
sprawdzalnym automatycznie.

## Jak powstaje konkordancja

> **Stan (14.12.2026): mechanizm jest zaprojektowany, ale jeszcze nie
> zaimplementowany.** W repo nie ma jeszcze komendy, która zbuduje całą
> konkordancję — powstanie w etapie 1 planu (`scripts/build/`, wynik w
> `data/mapping/`). Dziś działają tylko:
> `scripts/fetch_sources.sh` (integralność źródeł) i
> `scripts/verify_sample.py` (tokeny UBG, numery Stronga ze źródeł dla wersetu,
> walidacja ręcznych przypisań — zalążek kroku 6 poniżej).
> Ręczne przypisanie jednego wersetu już teraz:
> `python3 -I scripts/verify_sample.py --tokens Rom.8.28` → dopisz wiersze do
> TSV jak w `sample/annotations.tsv` → `python3 -I scripts/verify_sample.py plik.tsv`.

**Odpowiedź w skrócie:** hybryda. Skrypty robią wszystko, co da się zrobić
deterministycznie lub statystycznie; LLM jest jednym z „proponentów” dla
przypadków niepewnych; **o przyjęciu każdego przypisania decyduje walidator
(skrypt) i — gdy trzeba — człowiek, nigdy sam LLM.**

### Pipeline

```
sources/ ──► [1] ingest ──► [2] lematyzacja PL ──► [3] reguły ──► [4] dopasowanie statystyczne (2 kanały)
                                                                         │
                                         pewne (zgodne kanały) ◄─────────┤
                                                                         ▼
                                                            [5] LLM tylko dla niepewnych
                                                                         │
   data/mapping/*.tsv ◄── [8] eksport ◄── [7] przegląd ludzki ◄── [6] walidator (T/S/K/A + spójność)
        └──► USFM \w…|strong, indeks JSON, statyczna wyszukiwarka
```

| Krok | Kto | Wejście → wyjście | Szczegóły |
|---|---|---|---|
| 1. Ingest | skrypt (Python, stdlib) | `sources/` → `work/tokens.tsv`, `work/source_words.tsv` | Tokenizacja UBG zamrożona (wersja tokenizera + SHA-256 tekstu), `\add` jako flaga, offsety znakowe (do podświetlania bez ruszania tekstu). Słowa źródłowe: id słowa OSHB/TAGNT, numer Stronga (znormalizowany do klasycznego, TBESH/TBESG), morfologia, glosa; w NT tylko słowa obecne w TR. Mapowanie wersyfikacji z `sources/oshb/wlc/VerseMap.xml` (tytuły psalmów) |
| 2. Lematyzacja | skrypt + biblioteka (Morfeusz 2 lub spaCy `pl_core_news`; licencje do sprawdzenia przed dołączeniem jako zależność) | token → lemat, część mowy | „Boga/Bogiem/Bóg” → „bóg”; bez tego statystyka rozprasza się na formy fleksyjne |
| 3. Reguły | skrypt | → przypisania `method=rule` | `\add` → brak numeru; spójniki z prefiksu וְ / przyimki z בְּ לְ מִ wg konwencji z wytycznych; nazwy własne przez transliterację (Dawid ↔ H1732 *Dâvid*); liczebniki; słownik pewnych par (np. „Pan” w ST ↔ H3068) |
| 4. Dopasowanie statystyczne | skrypt + [eflomal](https://github.com/robertostling/eflomal) (lub fast_align) | → kandydaci z prawdopodobieństwem | Korpus równoległy 31 102 wersetów: lematy PL ↔ numery Stronga (kanał A) oraz UBG ↔ KJV + numery z KJV (kanał B). Uczenie bez nadzoru na całej Biblii, symetryzacja obu kierunków. Kandydat dopuszczalny tylko, jeśli numer jest w zbiorze wersetu. Pewność = zgodność kanałów A i B + prawdopodobieństwo + częstość pary lemat↔numer w całym korpusie |
| 5. LLM | model Claude przez Message Batches API | tylko tokeny o niskiej pewności (szac. 20–40% słów) → propozycja JSON | Patrz niżej |
| 6. Walidator | skrypt (rozszerzony `verify_sample.py`) | każde przypisanie → `accepted` / `flagged` / `rejected` | T (forma = oryginał), S (numer w źródle wersetu), K (zgodność z KJV), A (`\add` bez numeru), pokrycie wersetu, rzadkie pary lemat↔numer, niezgodność LLM z oboma kanałami → `flagged` |
| 7. Przegląd | człowiek | `flagged` → decyzja | Kolejka w TSV (lub prosty formularz HTML): werset UBG, słowa oryginału z glosami, kandydaci; decyzja trafia do `data/` z `method=human`. Podwójna anotacja ~5% wersetów → miara zgodności |
| 8. Eksport | skrypt | `data/mapping/` → widoki | USFM z `\w słowo\|strong="…"\w*` generowany z **oryginalnego** tekstu (każde słowo i znak bez zmian), indeks JSON per numer, statyczna wyszukiwarka |

### Rola LLM i jak sprawdzamy jego wyjście

**Dlaczego w ogóle LLM:** statystyka myli się przy słowach rzadkich (hapax),
przy przekładzie opisowym (jedno słowo PL ↔ fraza w oryginale i odwrotnie),
przy zaimkach/sufiksach i przy szyku przestawnym. To są decyzje „rozumienia
zdania”, w których model językowy znający grekę/hebrajski i polski jest
dobry, a reguły i statystyka słabe.

**Dlaczego nie tylko LLM:** model potrafi zmyślić numer, przypisać numer z
sąsiedniego wersetu albo niespójnie decydować w tych samych sytuacjach. Dlatego:

1. **Zamknięte wejście.** Prompt dla jednego wersetu: tokeny UBG z numerami,
   flagi `\add`, lista słów oryginału (id, forma, numer Stronga, morfologia,
   glosa), kandydaci z kroku 4. Stała część (wytyczne anotacyjne, przykłady
   z wersetów-wzorców) jest w buforze podręcznym (prompt caching) — płacimy
   za nią raz, nie przy każdym wersecie.
2. **Zamknięte wyjście.** Odpowiedź w ustrukturyzowanym JSON (structured outputs):
   `[{idx, source_ids[], strong[], confidence, reason}]`, gdzie `source_ids`
   to id słów oryginału z wejścia — model wybiera słowa z listy, nie wymyśla
   numerów. Numer Stronga wyliczamy z `source_ids` skryptem.
3. **Twarda walidacja.** Każda odpowiedź przechodzi przez walidator z kroku 6.
   Id spoza listy, numer spoza wersetu, numer na słowie `\add`, nieistniejący
   token → odrzucenie i kolejka ludzka. Zgodność LLM z oboma kanałami
   statystycznymi → `accepted`; niezgodność → `flagged`.
4. **Pomiar, nie zaufanie.** Zanim LLM dostanie cały tekst, mierzymy jego
   precyzję na złotym zbiorze ~300 wersetów (ręczna, podwójna anotacja). Próg
   akceptacji automatycznej np. ≥ 97% precyzji dla `confidence=high`; poniżej
   progu propozycje LLM idą wyłącznie jako podpowiedź do przeglądu.
5. **Odtwarzalność.** Zapisujemy model, wersję promptu, hash wejścia i surową
   odpowiedź (`work/llm/`); przypisanie w `data/` ma `method=llm` i odwołanie
   do tej odpowiedzi.

**Model i koszt (do potwierdzenia pomiarem):** domyślnie `claude-opus-5-5`
przez Message Batches API (przetwarzanie asynchroniczne, tańsze niż wywołania
interaktywne); na złotym zbiorze porównujemy z `claude-sonnet-5-5` i
`claude-haiku-5-5` i wybieramy najtańszy model, który utrzymuje próg
precyzji. Rząd wielkości dla całej Biblii przy ~12 tys. niepewnych wersetów:
kilkadziesiąt–kilkaset USD (ceny z cennika z 11.2026, do przeliczenia przed
uruchomieniem). Klucz API nie trafia do repo. Uruchomienie płatnego przebiegu
wymaga zgody Jana.

### Format wynikowy

`data/mapping/<KSIĘGA>.tsv` — jeden wiersz na słowo UBG (licencja CC BY 4.0
dla przypisań; kolumna `surface` to niezmieniony cytat UBG):

| kolumna | przykład | opis |
|---|---|---|
| `ref` | `John.3.16` | OSIS |
| `idx` | `16` | nr tokenu w wersecie (tokenizer v1) |
| `surface` | `wierzy` | forma z UBG (kontrola T) |
| `add` | `0` | 1 = słowo dodane (`\add`) |
| `strong` | `G4100` | numery klasyczne, `+` przy wielu, `-` brak |
| `strong_ext` | `G4100` | numer rozszerzony STEP (gdy inny) |
| `src` | `TAGNT:Jhn.3.16#18` | id słów oryginału |
| `method` | `align` | `rule` / `align` / `llm` / `human` |
| `conf` | `0.97` | pewność |
| `status` | `accepted` | `accepted` / `flagged` / `rejected` |
| `note` | | uwaga redakcyjna |

Do tego `data/MANIFEST.json` (SHA-256 tekstu UBG, wersje źródeł i
tokenizera) oraz pochodne: `export/ubg-strong.usfm/` (widok z
numerami), `export/index/G4100.json` (wystąpienia + polskie odpowiedniki z
częstościami), `site/` (statyczna wyszukiwarka: numer / hasło / słowo polskie →
wersety z podświetleniem; bez backendu, np. GitHub Pages).

### Szacowany nakład

| Pozycja | Skrypt/LLM | Człowiek |
|---|---|---|
| Narzędzia: kroki 1–4, 6, 8 | ~40–80 h pracy programistycznej (jednorazowo) | – |
| Wytyczne + złoty zbiór (300 wersetów, podwójnie) | – | ~30–40 h |
| Pilot: Ewangelia Jana (15,8 tys. słów) | minuty obliczeń | ~15–30 h przeglądu |
| NT (146 tys. słów) | jw. | ~120–250 h przeglądu |
| ST (469 tys. słów) | jw. | ~400–800 h przeglądu (prefiksy, sufiksy) |
| Wyszukiwarka statyczna | ~20–40 h | – |

Założenia: po krokach 3–5 ~70–85% słów `accepted` automatycznie, przegląd
~600–1000 słów/h. Bez automatyzacji (anotacja od zera) ~150 słów/h, czyli
~1000 h na NT. Liczby kalibruje pilot.

## Zakres i format wersji 1

**Zakres:** Nowy Testament, zaczynając od pilota — **Ewangelia Jana**
(średnia objętość, prosty grecki, dużo powtórzeń — dobre do kalibracji),
potem reszta NT. NT to 24% słów, TAGNT ma jawne oznaczenie wariantów TR,
mniej problemów morfologicznych niż hebrajski. ST w wersji 2.

**Format:** najpierw plik danych (`data/mapping/`, weryfikowalny i potrzebny
do wszystkiego), potem eksport USFM i statyczna wyszukiwarka.

## Plan etapów

| Etap | Wynik | Warunek wejścia |
|---|---|---|
| 0. Rozpoznanie | inwentarz, analiza praw, metoda, próbka, źródła w repo | ✔ zrobione |
| 1. Narzędzia + złoty zbiór | kroki 1–4, 6; wytyczne; 300 wersetów podwójnie | – |
| 2. Pilot J | mapowanie Ewangelii Jana, zmierzona precyzja metod i czas przeglądu; decyzja o modelu LLM | zgoda Jana na koszt przebiegu LLM |
| 3. NT | `data/mapping/` dla NT, v1 | pilot: ≥ 98% zgodności w podwójnej anotacji |
| 4. Publikacja v1 | dane + eksport + wyszukiwarka (publiczne repo / Pages) | etap 3 |
| 5. ST | mapowanie ST, v2 | konwencja prefiksów, mapowanie wersyfikacji |

## Ryzyka

| Ryzyko | Wpływ | Mitygacja |
|---|---|---|
| Zmiana tekstu UBG u wydawcy | przesunięcia tokenów | zamrożony tekst w `sources/` + SHA-256; `fetch_sources.sh --upstream` wykrywa zmiany; kontrola T i skrypt migracji |
| Niska jakość dopasowania przy polskiej fleksji | więcej pracy ręcznej | lematyzacja, zamknięty zbiór numerów, kanał KJV, LLM dla reszty |
| Błędy LLM (halucynacje, niespójność) | błędne przypisania | wybór z listy id, walidator, próg mierzony na złotym zbiorze, przegląd `flagged` |
| Różnice numeracji (STEP/KJV) | niespójne hasła | tabela normalizacji, kolumny `strong` + `strong_ext` |
| Niejednolite decyzje anotatorów | niespójna konkordancja | wytyczne, podwójna anotacja, słownik odpowiedników |
| Zastrzeżenia wydawcy UBG mimo braku zmian w tekście | konieczność zmiany formy publikacji | tekst i mapowanie są rozdzielone — w razie potrzeby można wycofać kopię tekstu i publikować same przypisania + odnośnik do eBible |

## Licencje

| Ścieżka | Licencja | Uwagi |
|---|---|---|
| `scripts/` | MIT — [`LICENSES/MIT.txt`](LICENSES/MIT.txt) | nasz kod |
| `README.md`, `docs/`, `NOTICE.md` | CC BY 4.0 — [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt) | nasza dokumentacja |
| `sample/` (przypisania, uwagi), przyszłe `data/` | CC BY 4.0 | nasza praca; zawarte cytaty UBG (kolumna `surface`, wersety w raportach) pozostają na CC BY-ND 4.0, bez zmian |
| `sources/ubg/` | **CC BY-ND 4.0** © 2018 Fundacja Wrota Nadziei — [`LICENSES/CC-BY-ND-4.0.txt`](LICENSES/CC-BY-ND-4.0.txt), [`SOURCE.md`](sources/ubg/SOURCE.md) | kopia bajtowa z eBible.org, **bez modyfikacji** |
| `sources/kjv-strong/` | domena publiczna | [`SOURCE.md`](sources/kjv-strong/SOURCE.md) |
| `sources/oshb/` | CC BY 4.0 (Open Scriptures) | [`SOURCE.md`](sources/oshb/SOURCE.md), oryginalny `LICENSE.md` |
| `sources/stepbible/` | CC BY 4.0 (STEPBible.org / Tyndale House) | [`SOURCE.md`](sources/stepbible/SOURCE.md) |
| `sources/strongs/` | domena publiczna | [`SOURCE.md`](sources/strongs/SOURCE.md) |

Pełna lista atrybucji: [`NOTICE.md`](NOTICE.md). Materiałów, których licencja
nie pozwala na redystrybucję (moduł SWORD UBG „non-commercial”, audio UBG,
konkordancja „Na Straży”, JSON Open Scriptures CC BY-SA), **nie ma** w repo —
są opisane odnośnikami w [`docs/zrodla.md`](docs/zrodla.md).
