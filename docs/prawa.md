# Prawa i warunki użycia

> To analiza robocza, nie porada prawna.

## 1. Co wolno już teraz (CC BY-ND 4.0, eBible)

- Kopiować i rozpowszechniać tekst UBG **bez zmian**, w całości lub we
  fragmentach, z informacją: „Uwspółcześniona Biblia Gdańska © 2018 Fundacja
  Wrota Nadziei, CC BY-ND 4.0, źródło: eBible.org”.
- Używać tekstu lokalnie do badań i budowy narzędzi (licencja nie ogranicza
  użytku prywatnego ani nieopublikowanych adaptacji – ND dotyczy
  *udostępniania* materiału zmienionego).
- Publikować własne skrypty i dokumentację (to nasz utwór).

## 2. Co jest niepewne — **blokada wdrożenia**

Konkordancja Stronga dla UBG to w praktyce UBG + warstwa przypisań
słowo→numer. Nie da się z góry przesądzić, czy CC BY-ND to dopuszcza:

| Forma publikacji | Ryzyko w świetle ND | Komentarz |
|---|---|---|
| Tekst UBG z wplecionymi numerami (`\w słowo\|strong="…"`) | **wysokie** | Słowa się nie zmieniają (interpretacja eBible dopuszczałaby to), ale CC 4.0 uznaje za „Adapted Material” także materiał „przearanżowany/przekształcony”; adnotacja może zostać uznana za opracowanie |
| Osobny plik przypisań (ref, nr słowa, Strong) bez tekstu | średnie | Dane same w sobie są naszą pracą, ale bez tekstu UBG są bezużyteczne, a z nim tworzą opracowanie |
| Wyszukiwarka pokazująca wersety UBG dla danego numeru | średnie | Wersety cytowane bez zmian; ale całość to zbiór oparty na przypisaniach |
| Konkordancja drukowana / PDF | średnie–wysokie | jak wyżej + możliwy charakter komercyjny |

Dodatkowo: rozbieżność licencji (eBible CC BY-ND 4.0 vs CrossWire
„Copyrighted; free non-commercial”) — nie wiadomo, która jest aktualna dla
wydawcy.

**Wniosek:** publikacja jakiejkolwiek konkordancji UBG wymaga **pisemnej zgody
Fundacji Wrota Nadziei** (lub jednoznacznego potwierdzenia, że w ich ocenie
adnotacja Stronga nie jest utworem zależnym). Do tego czasu: prace
przygotowawcze lokalnie, w repozytorium tylko kod, dokumentacja i krótkie,
niezmienione cytaty z atrybucją.

## 3. Źródła Stronga

- OSHB (CC BY 4.0), STEPBible (CC BY 4.0): wolno adaptować i publikować z
  atrybucją — wystarczy plik `NOTICE` w docelowym zbiorze danych.
- KJV-Strong: domena publiczna (poza Wielką Brytanią).
- Open Scriptures Strong JSON: CC BY-SA — jeśli w publikacji znajdą się glosy
  z tej wersji, ta część musi być na CC BY-SA. Alternatywa: XML (oznaczony
  Public Domain) lub TBESH/TBESG (CC BY 4.0).
- „Na Straży” (Biblia Gdańska w systemie Stronga): **nie używać** jako źródła
  danych (prawa wydawcy); co najwyżej do ręcznej, punktowej konsultacji.

## 4. Projekt zapytania do Fundacji Wrota Nadziei

> Szanowni Państwo,
> przygotowujemy niekomercyjną, elektroniczną konkordancję numerów Stronga
> dla Uwspółcześnionej Biblii Gdańskiej. Tekst UBG pozostałby bez zmian
> (słowa i interpunkcja); dodalibyśmy wyłącznie przypisanie numerów Stronga
> do słów, na podstawie tekstów hebrajskich/greckich na licencjach otwartych.
> Planowana forma: [plik danych / wyszukiwarka www], z pełną informacją o
> prawach autorskich Fundacji.
> 1. Czy aktualną licencją UBG jest CC BY-ND 4.0 (jak na eBible.org)?
> 2. Czy wyrażają Państwo zgodę na publikację takiej konkordancji
>    (tekst UBG + numery Stronga), a jeśli tak – na jakich warunkach
>    (licencja danych, wzmianka, wersja tekstu, aktualizacje)?
> 3. Czy dysponują Państwo nowszym plikiem źródłowym niż eBible (12.12.2025)?

Wysłanie wymaga decyzji Jana (kontakt zewnętrzny) — nie zostało wykonane.
