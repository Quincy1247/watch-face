#!/bin/bash
# usage: make.sh <work folder holding face.json> <key>   (work folder must be outside this repository)
set -e
D="$(cd "$(dirname "$0")" && pwd)"; W="$(cd "$1" && pwd)"
case "$W/" in "$(dirname "$D")"/*) echo "work folder must be outside the repository"; exit 1;; esac
# the same two fonts everywhere, otherwise the face comes out in another typeface
if ! fc-list | grep -q "Inter-Bold" || ! fc-list | grep -q "Roboto.*Condensed"; then mkdir -p ~/.fonts; cp "$D"/fonts/*.otf "$D"/fonts/*.ttf ~/.fonts/; fc-cache -f >/dev/null; fi
rm -rf "$W/t"; mkdir -p "$W/t"; cp "$W/face.json" "$D"/*.py "$W/t/"; cd "$W/t"
python3 draw.py; python3 pages.py; python3 build.py; python3 check.py; cp watch-face.png "$W/"; cp tap.bin face.raw; python3 pack.py face.raw "$2"
cp tap.bin "$D/../tap.bin"; echo READY
