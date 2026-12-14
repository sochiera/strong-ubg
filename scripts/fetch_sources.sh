#!/usr/bin/env bash
# Sprawdza integralność źródeł w sources/ i (opcjonalnie) porównuje je z upstreamem.
#   scripts/fetch_sources.sh            – tylko sha256sum -c sources/SHA256SUMS
#   scripts/fetch_sources.sh --upstream – pobiera aktualne wersje do cache/ i pokazuje różnice
# Pliki w sources/ są kopiami bajt-w-bajt; nie edytuj ich ręcznie.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
(cd "$ROOT/sources" && sha256sum --quiet -c SHA256SUMS) && echo "OK: sources/ zgodne z SHA256SUMS"
[ "${1:-}" = "--upstream" ] || exit 0

CACHE="$ROOT/cache"; mkdir -p "$CACHE"; cd "$CACHE"
get() { curl -fsSL --retry 3 -o "$2" "$1"; }
get https://ebible.org/Scriptures/polubg_usfm.zip polubg_usfm.zip
get https://ebible.org/Scriptures/eng-kjv2006_usfm.zip eng-kjv2006_usfm.zip
get https://github.com/openscriptures/morphhb/archive/refs/heads/master.tar.gz morphhb.tar.gz
SB="https://raw.githubusercontent.com/STEPBible/STEPBible-Data/master/Translators%20Amalgamated%20OT%2BNT"
get "$SB/TAGNT%20Mat-Jhn%20-%20Translators%20Amalgamated%20Greek%20NT%20-%20STEPBible.org%20CC-BY.txt" tagnt1.txt
get "$SB/TAGNT%20Act-Rev%20-%20Translators%20Amalgamated%20Greek%20NT%20-%20STEPBible.org%20CC-BY.txt" tagnt2.txt
get https://raw.githubusercontent.com/openscriptures/strongs/master/hebrew/StrongHebrewG.xml StrongHebrewG.xml
get https://raw.githubusercontent.com/openscriptures/strongs/master/greek/StrongsGreekDictionaryXML_1.4/strongsgreek.xml strongsgreek.xml
rm -rf up && mkdir -p up/ubg up/kjv-strong up/oshb up/stepbible up/strongs
unzip -q polubg_usfm.zip -d up/ubg
unzip -q eng-kjv2006_usfm.zip -d up/kjv-strong
tar xzf morphhb.tar.gz -C up/oshb --strip-components=1 morphhb-master/wlc morphhb-master/LICENSE.md
cp tagnt1.txt "up/stepbible/TAGNT Mat-Jhn - Translators Amalgamated Greek NT - STEPBible.org CC-BY.txt"
cp tagnt2.txt "up/stepbible/TAGNT Act-Rev - Translators Amalgamated Greek NT - STEPBible.org CC-BY.txt"
cp StrongHebrewG.xml strongsgreek.xml up/strongs/
(cd up && sha256sum --quiet -c "$ROOT/sources/SHA256SUMS") \
  && echo "Upstream bez zmian." \
  || echo "Upstream różni się od sources/ (wyżej lista). Aktualizacja = świadoma decyzja + nowe SHA256SUMS + przegląd anotacji (kontrola T)."
