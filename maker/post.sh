#!/bin/bash
# usage: post.sh <work folder holding face.json> <key> [main]
# Makes the face, checks it and uploads it with its encrypted record (face.rec) to the branch claude/face, or to main if asked.
# The sending page takes the newest face of the two.
set -e
D="$(cd "$(dirname "$0")" && pwd)"; R="$(dirname "$D")"; W="$(cd "$1" && pwd)"; TO=claude/face; [ "$3" = main ] && TO=main
bash "$D/make.sh" "$W" "$2" | tee "$W/log.txt"
grep -q "^tap.bin OK" "$W/log.txt" && grep -q "^READY" "$W/log.txt" || { echo "NOT POSTED: the check did not pass"; exit 1; }
cp "$R/tap.bin" "$W/new.bin"; python3 "$D/record.py" seal "$W/face.json" "$W/new.rec" "$2"; cd "$R"; git checkout -q -- tap.bin
git fetch -q origin main; B="$(git rev-parse FETCH_HEAD)"; if [ $TO != main ] && git fetch -q origin "$TO" 2>/dev/null; then B="$(git rev-parse FETCH_HEAD)"; fi
T="$(mktemp -d)"; git worktree add -q --detach "$T/w" "$B"; cp "$W/new.bin" "$T/w/tap.bin"; cp "$W/new.rec" "$T/w/face.rec"; cd "$T/w"
git add tap.bin face.rec; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "New face"
git push -q origin "HEAD:refs/heads/$TO"; S="$(git rev-parse HEAD)"; cd "$R"; git worktree remove --force "$T/w"
[ "$(git ls-remote origin "refs/heads/$TO" | cut -f1)" = "$S" ] && echo "POSTED $S" || { echo "NOT POSTED"; exit 1; }
