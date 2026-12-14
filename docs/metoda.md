# Metoda weryfikacji przypisań (próbka)

## Próbka

6 wersetów, 82 słowa UBG: Rdz 1:1, Rdz 1:4, Ps 23:1, J 1:1, J 3:16,
Rz 8:28 — dobrane tak, by pokazać typowe trudności: prefiksy hebrajskie,
słowa dodane (`\add`), tytuły psalmów, różnice numeracji KJV/STEP, warianty TR.

Pliki:

- `sample/annotations.tsv` — ręczne przypisania (ref, nr tokenu, forma, Strong, uwaga),
- `sample/annotations_negative.tsv` — 5 celowych błędów (kontrola negatywna),
- `sample/raport_weryfikacji.md`, `sample/raport_negatywny.md` — wygenerowane raporty.

Odtworzenie:

```bash
scripts/fetch_sources.sh                    # kontrola SHA-256 źródeł w sources/
python3 -I scripts/verify_sample.py --tokens Rom.8.28
python3 -I scripts/verify_sample.py sample/annotations.tsv --out sample/raport_weryfikacji.md
python3 -I scripts/verify_sample.py sample/annotations_negative.tsv   # kod wyjścia 1
```

## Kontrole

| Kod | Co sprawdza | Wykrywa |
|---|---|---|
| T | forma pod danym numerem tokenu = forma w aktualnym tekście UBG | zmianę wydania UBG, inną tokenizację, przesunięcia |
| S | numer występuje w wersecie źródłowym: OSHB (ST) lub TAGNT ograniczony do słów obecnych w **TR** (NT) | numer „z sąsiedniego wersetu”, pomyłkę leksemu (logos/rhema, agathos/kalos) |
| K | numer występuje w tym wersecie KJV-Strong | różnice numeracji: gdy S✘ a K✔ — tylko ostrzeżenie (np. TAGNT G6063 vs KJV G1492) |
| A | słowo oznaczone w UBG jako dodane (`\add`, kursywa) nie ma numeru | przypisanie numeru słowu, którego nie ma w oryginale |
| pokrycie | numery ze źródła bez polskiego odpowiednika; słowa UBG bez decyzji | opuszczenia; ale też rzeczy oczekiwane (H853 *et*, rodzajnik G3588, tytuł psalmu) |

Wyniki: próbka 82/82 bez błędów, 1 ostrzeżenie numeracji; kontrola negatywna
— 5/5 celowych błędów wykrytych (6 naruszeń: jedno słowo łamie A i S).

## Ograniczenia metody

1. **Kontrola S/K jest konieczna, nie wystarczająca.** Sprawdza, że numer
   jest *w wersecie*, nie że jest przy *właściwym słowie*. Zamiana dwóch
   numerów w jednym wersecie (np. „niebo”↔„ziemię”) przejdzie. Na to potrzebna
   jest kontrola leksykalna: słownik polskich odpowiedników dla każdego numeru
   (budowany w trakcie) i flagowanie par rzadkich (np. występujących 1 raz).
2. **Prefiksy i sufiksy hebrajskie** (בְּ, וְ, ה, sufiksy zaimkowe) nie mają
   klasycznych numerów Stronga. Trzeba zdecydować: zostawić bez numeru (jak
   w próbce) czy użyć numerów rozszerzonych STEP (H9003 itd.).
3. **Słowa złożone/frazy:** jedno słowo polskie ↔ kilka hebrajskich
   („od” = בֵּין…וּבֵין) i odwrotnie („niczego… nie” ↔ לֹא). Format musi
   dopuszczać relacje 1:N i N:1.
4. **Numeracja:** KJV-Strong i STEP różnią się (G2258/G1510, G5607/G1510,
   G3363 = ἵνα μή łącznie, G6063). Potrzebna stała tabela normalizacji (TBESG/TBESH).
5. **Wersyfikacja i tytuły psalmów:** UBG ma wersyfikację KJV; tytuł Ps 23
   („Psalm Dawida”) jest poza wersetem, w OSHB stanowi część w. 1 → H4210,
   H1732 raportowane jako „bez odpowiednika”. Dla kilkudziesięciu psalmów z tytułami konieczne
   mapowanie wersyfikacji.
6. **Podstawa tekstowa:** BG/UBG tłumaczy TR; filtr „TR” w TAGNT jest
   przybliżeniem (TR ma kilka wydań: Stephanus, Beza, Scrivener).
7. **Tokenizacja** `\w+` dzieli formy z łącznikiem i skróty; przed etapem
   produkcyjnym trzeba zamrozić tokenizację i wersję tekstu (SHA-256 w `sources/SHA256SUMS`).
8. Decyzje redakcyjne (np. „kto” → G3588 przy imiesłowie) muszą być spisane
   w wytycznych, inaczej dwóch anotatorów zrobi to różnie.
