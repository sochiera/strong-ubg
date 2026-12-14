#!/usr/bin/env python3
"""Weryfikacja ręcznych przypisań numerów Stronga do słów UBG (próbka).

Użycie:
  (źródła są w repo, w sources/; scripts/fetch_sources.sh tylko sprawdza/odświeża)
  python3 -I scripts/verify_sample.py --tokens Gen.1.1 John.3.16
  python3 -I scripts/verify_sample.py sample/annotations.tsv [--out raport.md]

Plik anotacji (TSV, nagłówek): ref, idx, surface, strong, note
  ref     – OSIS (Gen.1.1, Ps.23.1, John.1.1, Rom.8.28)
  idx     – numer tokenu w wersecie UBG (od 1, wg --tokens)
  surface – forma słowa w UBG (kontrola, że tekst się nie zmienił)
  strong  – H/G + numer, kilka rozdzielonych '+', '-' = celowo bez numeru

Kontrole dla każdej anotacji:
  T  token istnieje i forma zgadza się z aktualnym tekstem UBG
  S  numer występuje w wersecie źródłowym (OSHB dla ST, TAGNT/TR dla NT)
  K  numer występuje w tym wersecie KJV-Strong (odniesienie pomocnicze)
     Błąd SK = numeru nie ma ani w źródle, ani w KJV; S✘+K✔ = ostrzeżenie
     (zwykle różnica numeracji, np. TAGNT G6063 vs KJV G1492).
  A  słowo oznaczone w UBG jako dodane (\\add) nie powinno mieć numeru
Dodatkowo: pokrycie – numery ze źródła bez żadnego polskiego odpowiednika
oraz słowa UBG bez anotacji.
"""
import argparse
import csv
import glob
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SRC = os.path.join(ROOT, "sources")

TAGNT1 = "stepbible/TAGNT Mat-Jhn - Translators Amalgamated Greek NT - STEPBible.org CC-BY.txt"
TAGNT2 = "stepbible/TAGNT Act-Rev - Translators Amalgamated Greek NT - STEPBible.org CC-BY.txt"
# OSIS -> (kod USFM, plik OSHB lub TAGNT)
BOOKS = {
    "Gen": ("GEN", "oshb/wlc/Gen.xml"), "Ps": ("PSA", "oshb/wlc/Ps.xml"),
    "Matt": ("MAT", TAGNT1), "Mark": ("MRK", TAGNT1),
    "Luke": ("LUK", TAGNT1), "John": ("JHN", TAGNT1),
    "Acts": ("ACT", TAGNT2), "Rom": ("ROM", TAGNT2),
}
TAGNT_BOOK = {"Matt": "Mat", "Mark": "Mrk", "Luke": "Luk", "John": "Jhn", "Acts": "Act", "Rom": "Rom"}

WORD_RE = re.compile(r"\w+", re.UNICODE)


def norm(s):
    """H07225 / H7225a / G0746 -> H7225 / G746 (klasyczny numer Stronga)."""
    m = re.match(r"([HG])0*(\d+)", s.strip().upper())
    return f"{m.group(1)}{m.group(2)}" if m else s.strip()


def split_ref(ref):
    book, c, v = ref.split(".")
    return book, int(c), int(v)


def usfm_verse(dirpath, usfm_code, c, v):
    path = glob.glob(os.path.join(dirpath, f"*-{usfm_code}*.usfm"))
    if not path:
        raise SystemExit(f"brak pliku USFM dla {usfm_code} w {dirpath} – sprawdź katalog sources/")
    text = open(path[0], encoding="utf-8").read()
    chap = re.split(r"\\c\s+(\d+)\s", text)
    body = dict(zip(map(int, chap[1::2]), chap[2::2])).get(c, "")
    m = re.search(rf"\\v\s+{v}\s(.*?)(?=\\v\s+\d+\s|\Z)", body, re.S)
    if not m:
        raise SystemExit(f"brak wersetu {usfm_code} {c}:{v}")
    return m.group(1)


def ubg_tokens(ref):
    """Tokeny UBG: (idx, słowo, czy_dodane_przez_tłumacza)."""
    book, c, v = split_ref(ref)
    raw = usfm_verse(os.path.join(SRC, "ubg"), BOOKS[book][0], c, v)
    raw = re.sub(r"\\f .*?\\f\*", "", raw, flags=re.S)  # przypisy
    toks, added, pos = [], False, 0
    for part in re.split(r"(\\add\*?)", raw):
        if part == "\\add":
            added = True
            continue
        if part == "\\add*":
            added = False
            continue
        part = re.sub(r"\\[a-z0-9]+\*?", " ", part)
        for w in WORD_RE.findall(part):
            pos += 1
            toks.append((pos, w, added))
    return toks


def kjv_strongs(ref):
    book, c, v = split_ref(ref)
    raw = usfm_verse(os.path.join(SRC, "kjv-strong"), BOOKS[book][0], c, v)
    return {norm(s) for s in re.findall(r'strong="([HG]\d+)', raw)}


def oshb_strongs(ref):
    book, c, v = split_ref(ref)
    text = open(os.path.join(SRC, BOOKS[book][1]), encoding="utf-8").read()
    m = re.search(rf'<verse osisID="{book}\.{c}\.{v}">(.*?)</verse>', text, re.S)
    out = []
    for lemma in re.findall(r'<w lemma="([^"]+)"', m.group(1)):
        for piece in lemma.split("/"):
            num = re.match(r"(\d+)", piece)
            if num:  # prefiksy b/c/d/l/m/k nie mają klasycznego numeru Stronga
                out.append("H" + num.group(1))
    return out


def tagnt_strongs(ref):
    """Numery Stronga słów TAGNT obecnych w Textus Receptus (kolumna wydań zawiera 'TR')."""
    book, c, v = split_ref(ref)
    key = f"{TAGNT_BOOK[book]}.{c}.{v}#"
    out = []
    with open(os.path.join(SRC, BOOKS[book][1]), encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith(key):
                continue
            col = line.rstrip("\n").split("\t")
            if "TR" not in col[5].split("+"):
                continue
            out.append(norm(col[3].split("=")[0]))
            if len(col) > 12 and re.match(r"G\d+", col[12] or ""):
                out.append(norm(col[12]))  # numer alternatywny (np. G2258 zamiast G1510)
    return out


def source_strongs(ref):
    book = split_ref(ref)[0]
    return oshb_strongs(ref) if BOOKS[book][1].startswith("oshb") else tagnt_strongs(ref)


def lexicon():
    """Hasła z XML Open Scriptures (domena publiczna): {H7225: {lemma, kjv_def}}."""
    lex = {}
    heb = open(os.path.join(SRC, "strongs", "StrongHebrewG.xml"), encoding="utf-8").read()
    for m in re.finditer(r'<div type="entry" n="(\d+)">\s*<w [^>]*lemma="([^"]*)"(.*?)</div>', heb, re.S):
        item = re.search(r"<item>\d*\)?\s*(.*?)</item>", m.group(3), re.S)
        lex["H" + m.group(1)] = {"lemma": m.group(2), "kjv_def": re.sub(r"\s+", " ", item.group(1)) if item else ""}
    grc = open(os.path.join(SRC, "strongs", "strongsgreek.xml"), encoding="utf-8").read()
    for m in re.finditer(r'<entry strongs="(\d+)">(.*?)</entry>', grc, re.S):
        g = re.search(r'unicode="([^"]*)"', m.group(2))
        k = re.search(r"<kjv_def>:?-*(.*?)</kjv_def>", m.group(2), re.S)
        lex[norm("G" + m.group(1))] = {"lemma": g.group(1) if g else "",
                                       "kjv_def": re.sub(r"\s+", " ", k.group(1)) if k else ""}
    return lex


def gloss(lex, s):
    e = lex.get(s)
    if not e:
        return "?"
    return f"{e.get('lemma', '')} – {(e.get('kjv_def') or e.get('strongs_def') or '').strip()[:60]}"


def verify(path, out):
    lex = lexicon()
    rows = list(csv.DictReader(open(path, encoding="utf-8"), delimiter="\t"))
    by_ref = defaultdict(list)
    for r in rows:
        by_ref[r["ref"]].append(r)
    total = defaultdict(int)
    w = out.write
    w(f"# Raport weryfikacji: `{os.path.relpath(path, ROOT)}`\n\n")
    w("Tekst UBG © 2018 Fundacja Wrota Nadziei, CC BY-ND 4.0 (eBible.org) – cytaty bez zmian.\n")
    w("Legenda: T forma zgodna z UBG · S numer w tekście źródłowym · K numer w KJV-Strong · A słowo dodane (\\add) bez numeru.\n\n")
    for ref, anns in by_ref.items():
        toks = {i: (wd, add) for i, wd, add in ubg_tokens(ref)}
        src = source_strongs(ref)
        src_set, kjv = set(src), kjv_strongs(ref)
        used = set()
        w(f"## {ref}\n\n| # | słowo UBG | Strong | T | S | K | A | hasło | uwaga |\n|---|---|---|---|---|---|---|---|---|\n")
        for a in anns:
            idx = int(a["idx"])
            wd, add = toks.get(idx, ("∅", False))
            nums = [] if a["strong"].strip() in ("", "-") else [norm(x) for x in a["strong"].split("+")]
            used.update(nums)
            t_ok = wd == a["surface"]
            s_ok = all(n in src_set for n in nums) if nums else None
            k_ok = all(n in kjv for n in nums) if nums else None
            a_ok = not (add and nums)
            flag = lambda x: "–" if x is None else ("✔" if x else "✘")
            # S jest rozstrzygające; K tylko łagodzi różnice numeracji (STEP rozszerzona vs KJV)
            for name, val in (("T", t_ok), ("A", a_ok), ("SK", not (s_ok is False and k_ok is False))):
                if val is False:
                    total["błąd_" + name] += 1
            if s_ok is False and k_ok:
                total["ostrzeżenie_tylko_KJV"] += 1
            total["anotacje"] += 1
            w(f"| {idx} | {a['surface']}{' (UBG: ' + wd + ')' if not t_ok else ''}{' *[add]*' if add else ''} | "
              f"{a['strong'] or '-'} | {flag(t_ok)} | {flag(s_ok)} | {flag(k_ok)} | {flag(a_ok)} | "
              f"{'; '.join(gloss(lex, n) for n in nums)} | {a.get('note', '')} |\n")
        unannotated = [f"{i}:{wd}" for i, (wd, add) in toks.items() if i not in {int(a['idx']) for a in anns}]
        missing = sorted(src_set - used, key=lambda s: (s[0], int(s[1:])))
        total["źródło_bez_odpowiednika"] += len(missing)
        total["słowa_bez_anotacji"] += len(unannotated)
        w(f"\nNumery w źródle bez polskiego odpowiednika: {', '.join(f'{m} ({gloss(lex, m)})' for m in missing) or 'brak'}\n\n")
        w(f"Słowa UBG bez anotacji: {', '.join(unannotated) or 'brak'}\n\n")
    w("## Podsumowanie\n\n")
    for k in sorted(total):
        w(f"- {k}: {total[k]}\n")
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("annotations", nargs="?")
    ap.add_argument("--tokens", nargs="+", metavar="REF")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.tokens:
        for ref in a.tokens:
            print(ref, " ".join(f"{i}:{w}{'*' if add else ''}" for i, w, add in ubg_tokens(ref)))
            print("  źródło:", " ".join(source_strongs(ref)))
            print("  KJV:   ", " ".join(sorted(kjv_strongs(ref))))
        return 0
    if not a.annotations:
        ap.error("podaj plik anotacji albo --tokens")
    out = open(a.out, "w", encoding="utf-8") if a.out else sys.stdout
    total = verify(a.annotations, out)
    errors = sum(v for k, v in total.items() if k.startswith("błąd_"))
    print(f"anotacji: {total['anotacje']}, błędów: {errors}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
