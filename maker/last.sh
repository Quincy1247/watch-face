#!/bin/bash
# usage: last.sh <key> <output file outside this repository>   writes the face.json of the newest posted face
set -e
D="$(cd "$(dirname "$0")" && pwd)"; O="$(realpath -m "$2")"; case "$O" in "$(dirname "$D")"/*) echo "output must be outside the repository"; exit 1;; esac
cd "$D/.."; N=0; S=""
for b in main claude/face; do git fetch -q origin "$b" 2>/dev/null || continue
  C="$(git log -1 --format='%ct %H' FETCH_HEAD -- face.rec)"; [ -n "$C" ] && [ "${C%% *}" -gt "$N" ] && { N="${C%% *}"; S="${C##* }"; }; done
[ -n "$S" ] || { echo "NO RECORD YET"; exit 0; }
T="$(mktemp)"; git show "$S:face.rec" > "$T"; python3 "$D/record.py" open "$T" "$O" "$1"; rm -f "$T"; echo "RECORD of $(TZ=America/New_York date -d "@$N" '+%a %m/%d %I:%M %p')"
