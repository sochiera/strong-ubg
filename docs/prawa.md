# Prawa i warunki użycia

> To analiza robocza, nie porada prawna.

## 1. Decyzja (14.12.2026)

Jan Sochiera, po analizie, zdecydował: **konkordancję i materiały źródłowe
publikujemy**, bo tekst UBG nie jest w żaden sposób zmieniany. Repozytorium
jest publiczne i zawiera pełny, niezmodyfikowany tekst UBG.

Uzasadnienie zgodne z warunkami podanymi przez eBible.org dla UBG: wolno
rozpowszechniać tłumaczenie lub jego fragmenty w dowolnym formacie, z
informacją o prawach autorskich i źródle, pod warunkiem że nie powstaje utwór
zależny, „który zmienia słowa lub interpunkcję Pisma” (`sources/ubg/copr.htm`).

## 2. Zasady, które utrzymują ten stan

1. **Tekst UBG tylko w oryginale.** `sources/ubg/` to bajtowa kopia archiwum
   eBible (SHA-256 w `sources/SHA256SUMS`, kontrola: `scripts/fetch_sources.sh`).
   Bez normalizacji, poprawek literówek, zmiany interpunkcji czy ortografii.
2. **Mapowanie jako osobna warstwa.** Przypisania Stronga odwołują się do
   tekstu przez `ref + numer słowa + forma`; tekst nie jest przepisywany.
   Ewentualne widoki z wplecionymi numerami (USFM `\w…|strong=…`, strona www)
   generujemy z oryginału, zachowując każde słowo i znak interpunkcyjny.
   Kontrola T w `verify_sample.py` pilnuje zgodności form z oryginałem.
3. **Atrybucja wszędzie, gdzie pojawia się tekst UBG:**
   „Uwspółcześniona Biblia Gdańska © 2018 Fundacja Wrota Nadziei,
   CC BY-ND 4.0, źródło: eBible.org, tekst bez zmian.”
4. **Licencja ND dotyczy tylko tekstu UBG.** Nasze dane mapowania, kod i
   dokumentacja mają własne licencje (README → „Licencje”).

## 3. Źródła Stronga

| Materiał | Licencja | W repo? |
|---|---|---|
| OSHB / morphhb (`sources/oshb/`) | CC BY 4.0 | tak, bez zmian |
| STEPBible TAGNT (`sources/stepbible/`) | CC BY 4.0 | tak, bez zmian |
| STEPBible TAHOT, TBESH/TBESG | CC BY 4.0 | nie (rozmiar / jeszcze niepotrzebne) — odnośnik w `docs/zrodla.md` |
| KJV-Strong (`sources/kjv-strong/`) | domena publiczna (patent koronny w UK) | tak, bez zmian |
| Słowniki Stronga XML (`sources/strongs/`) | domena publiczna | tak, bez zmian |
| Słowniki Stronga JSON Open Scriptures | CC BY-SA (bez wersji) | **nie** — zastąpione XML (PD) |
| Moduł SWORD `PolUGdanska` | „Copyrighted; free non-commercial distribution” | **nie** — mamy ten sam tekst z eBible na jaśniejszej licencji |
| „Na Straży”: *Biblia Gdańska w systemie Stronga* (druk) | prawa wydawcy | **nie** — nie używać jako źródła danych |
| Audio UBG (bibliaubg.pl) | tylko użytek prywatny | **nie** |

## 4. Nota historyczna

W etapie 0 (13.12.2026) publikacja była oznaczona jako blokada, bo
pojęcie „Adapted Material” w CC BY-ND 4.0 można czytać szeroko, a CrossWire
podaje inną licencję niż eBible. Decyzja z p. 1 rozstrzyga to dla projektu.
Kontakt z Fundacją Wrota Nadziei (np. informacja o projekcie, prośba o
nowszy plik źródłowy) pozostaje dobrą praktyką, ale nie jest warunkiem
publikacji.
