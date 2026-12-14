# Inwentarz źródeł

Stan na 2026-12-13. Kolumna „Weryfikacja” mówi, co sprawdzono realnie
(pobranie pliku, odczyt licencji), a co pochodzi tylko z opisu i jest
**niezweryfikowane**. Materiały, których licencja pozwala na redystrybucję, są
od 14.12.2026 skopiowane bez zmian do `sources/` (UBG, KJV-Strong, OSHB, TAGNT,
słowniki Stronga XML — patrz `NOTICE.md`); pozostałe są tylko wskazane odnośnikiem.

## A. Tekst UBG

| # | Źródło | Właściciel / wydawca | Licencja / warunki | Format | Pokrycie | Weryfikacja |
|---|---|---|---|---|---|---|
| A1 | [eBible.org – polubg](https://ebible.org/details.php?id=polubg) ([USFM](https://ebible.org/Scriptures/polubg_usfm.zip), USFX, OSIS/SWORD, VPL+SQL, HTML, ePub) | © 2018 Fundacja Wrota Nadziei | **CC BY-ND 4.0**. eBible: wolno rozpowszechniać całość lub fragmenty z podaniem praw autorskich i źródła; nie wolno tworzyć utworów zależnych zmieniających słowa lub interpunkcję | USFM 3, 66 plików + `copr.htm` | 66 ksiąg (39 ST + 27 NT), 31 102 wersety, wersyfikacja KJV; ok. 615 tys. słów (ST 469 tys., NT 146 tys.); 12,4 tys. słów oznaczonych `\add` (kursywa) | ✔ pobrano 13.12.2026, odczytano `copr.htm` (wersja z plików z 12.12.2025), policzono wersety i słowa |
| A2 | [CrossWire SWORD – PolUGdanska](https://www.crosswire.org/sword/modules/ModInfo.jsp?modName=PolUGdanska) | Gate of Hope Foundation / Fundacja Wrota Nadziei (© 2017) | `DistributionLicense=Copyrighted; Free non-commercial distribution` | SWORD zText (OSIS), v2.1.2 | cała Biblia; **bez numerów Stronga** (brak filtra `OSISStrongs`) | ✔ odczytano `polugdanska.conf` z `mods.d.tar.gz` |
| A3 | [wrotanadziei.org](https://www.wrotanadziei.org/) (wydawca) | Fundacja Wrota Nadziei, Toruń | Na stronie nie znaleziono warunków licencji; odsyła do e-Sword, theWord, MySword, MyBible, rBiblia, OpenSong, biblia.apologetyka.com | – | – | ✔ strona dostępna; warunków brak |
| A4 | [bibliaubg.pl](http://bibliaubg.pl/) (audio MP3) | Fundacja Wrota Nadziei | „do prywatnego użytku, nie może być rozpowszechniana i powielana bez zgody wydawcy” | MP3 | – | ✔ odczytano stronę główną; nieistotne dla konkordancji |
| A5 | Bible Gateway, YouVersion/Bible.com, Biblearc, biblia-online.pl | różni pośrednicy | warunki serwisów; brak licencji na pobieranie | HTML | – | ✘ niezweryfikowane, tylko do odczytu |

Uwaga: domena `ubg.pl` **nie** należy do projektu UBG (United Beverages Group).

**Rozbieżność licencji:** eBible podaje CC BY-ND 4.0 (© 2018), CrossWire
„Copyrighted; free non-commercial distribution” (© 2017). Do pracy przyjmujemy
CC BY-ND 4.0 z eBible jako warunki najnowsze i najbardziej precyzyjne, ale
decyzja o publikacji: `docs/prawa.md` (14.12.2026 — publikujemy, tekst bez zmian).

## B. Numeracja Stronga, teksty źródłowe, leksykony

| # | Źródło | Licencja | Format | Pokrycie | Rola w projekcie | Weryfikacja |
|---|---|---|---|---|---|---|
| B1 | [OSHB / morphhb](https://github.com/openscriptures/morphhb) – Westminster Leningrad Codex z lematami Stronga i morfologią | **CC BY 4.0** (WLC – domena publiczna) | OSIS XML, 1 plik/księgę | cały ST | tekst źródłowy ST; numery lematów (`lemma="b/7225"`), prefiksy osobno | ✔ `LICENSE.md` odczytany; pobrano Gen, Ps |
| B2 | [STEPBible-Data TAHOT / TAGNT](https://github.com/STEPBible/STEPBible-Data) | **CC BY 4.0** (Tyndale House) | TSV, 4 pliki ST + 2 NT (~10–25 MB) | cały ST i NT; TAGNT zaznacza, w których wydaniach jest słowo (**TR**, Byz, NA28…) i podaje numery alternatywne (np. G2258 dla G1510) | tekst źródłowy NT w wariancie **Textus Receptus** (podstawa Biblii Gdańskiej); rozszerzone numery Stronga | ✔ README odczytany; pobrano oba pliki TAGNT |
| B3 | [KJV 1769 z numerami Stronga – eBible eng-kjv2006](https://ebible.org/details.php?id=eng-kjv2006) | domena publiczna (poza UK – patent koronny) | USFM z `\w słowo\|strong="G3056"\w*` | 66 ksiąg | kontrola pomocnicza: ta sama wersyfikacja i ta sama baza tekstowa (TR + tekst masorecki) co UBG; „most” dla automatycznego dopasowania | ✔ pobrano, odczytano `copr.htm` |
| B4 | [Open Scriptures – Strong's Dictionaries](https://github.com/openscriptures/strongs) | treść Stronga – domena publiczna; wersja JSON „Copyright Open Scriptures, CC-BY-SA”; XML – `<rights>Public Domain</rights>` | XML, JSON(JS) | H1–H8674, G1–G5624 | hasła/glosy angielskie do przeglądu | ✔ nagłówki plików odczytane |
| B5 | STEPBible TBESH / TBESG (leksykony rozszerzonego Stronga) | CC BY 4.0 | TSV | ST, NT | mapowanie numerów rozszerzonych (np. G6063) na klasyczne | ✔ wymienione w README STEPBible; plików nie pobierano |

## C. Istniejące polskie konkordancje / mapowania Stronga

| # | Źródło | Status | Weryfikacja |
|---|---|---|---|
| C1 | Wydawnictwo „Na Straży”: *Biblia Nowego Testamentu w systemie Stronga* (1996) + *Konkordancja wyrazów greckich NT*; *Stary Testament Biblii Gdańskiej w systemie Stronga* (2004, ISBN 9788387904081, ok. 2500 s.) + *Konkordancja wyrazów hebrajskich i aramejskich ST* | **Druk**, prawa wydawcy; dotyczy **Biblii Gdańskiej 1632 (wyd. BiZTB 1959), nie UBG**; w księgarni jack.pl „chwilowo niedostępny” | ✔ karta produktu [jack.pl](https://jack.pl/ksiegarnia/BI/0096_Biblia-gdanska-w-systemie-stronga-stary-testament) odczytana; wersji cyfrowej i licencji nie znaleziono |
| C2 | Moduły UBG w e-Sword / theWord / MySword / MyBible | Nie wiadomo, czy mają numery Stronga; prawdopodobnie nie (moduł SWORD ich nie ma) | ✘ niezweryfikowane |
| C3 | Biblia Gdańska 1881 – moduł SWORD `PolGdanska` | Domena publiczna; **bez numerów Stronga** | ✔ `polgdanska.conf` odczytany |

**Wniosek:** nie znaleziono żadnego gotowego, publicznie dostępnego mapowania
słów UBG → numery Stronga. Najbliższy odpowiednik (C1) dotyczy innego tekstu
(BG 1632), istnieje tylko w druku i jest chroniony prawem autorskim — nie może
być źródłem danych bez zgody „Na Straży”.
