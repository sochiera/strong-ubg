#!/usr/bin/env bash
# Pobiera źródła potrzebne do weryfikacji próbki do katalogu cache/ (poza gitem).
# Żaden z tych plików nie jest commitowany — patrz docs/zrodla.md.
set -euo pipefail
CACHE="${1:-$(dirname "$0")/../cache}"
mkdir -p "$CACHE"/{ubg,kjv}
cd "$CACHE"
get() { [ -s "$2" ] || curl -fsSL --retry 3 -o "$2" "$1"; }
# UBG (CC BY-ND 4.0, © 2018 Fundacja Wrota Nadziei) — eBible.org
get https://ebible.org/Scriptures/polubg_usfm.zip polubg_usfm.zip
unzip -oq polubg_usfm.zip -d ubg
# KJV 1769 z numerami Stronga (domena publiczna poza UK) — eBible.org
get https://ebible.org/Scriptures/eng-kjv2006_usfm.zip eng-kjv2006_usfm.zip
unzip -oq eng-kjv2006_usfm.zip -d kjv
# OSHB / morphhb (WLC + lematy Stronga, CC BY 4.0)
for b in Gen Ps; do
  get "https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/$b.xml" "oshb_$b.xml"
done
# STEPBible TAGNT (CC BY 4.0) — tekst grecki z kolumną wydań (m.in. TR)
SB="https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Translators%20Amalgamated%20OT%2BNT"
get "$SB/TAGNT%20Mat-Jhn%20-%20Translators%20Amalgamated%20Greek%20NT%20-%20STEPBible.org%20CC-BY.txt" tagnt_mat_jhn.txt
get "$SB/TAGNT%20Act-Rev%20-%20Translators%20Amalgamated%20Greek%20NT%20-%20STEPBible.org%20CC-BY.txt" tagnt_act_rev.txt
# Słowniki Stronga, wersja JSON Open Scriptures (CC BY-SA; treść Stronga PD)
get https://raw.githubusercontent.com/openscriptures/strongs/master/hebrew/strongs-hebrew-dictionary.js strongs_hebrew.js
get https://raw.githubusercontent.com/openscriptures/strongs/master/greek/strongs-greek-dictionary.js strongs_greek.js
sha256sum polubg_usfm.zip eng-kjv2006_usfm.zip oshb_*.xml tagnt_*.txt strongs_*.js > SHA256SUMS.local
echo "OK: źródła w $(pwd)"
