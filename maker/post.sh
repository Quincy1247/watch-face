#!/bin/bash
# usage: post.sh <work folder holding face.json> <key>
# Makes the face, checks it and uploads it to the branch claude/face. The sending page takes the newest of main and claude/face.
set -e
D="$(cd "$(dirname "$0")" && pwd)"; R="$(dirname "$D")"; W="$(cd "$1" && pwd)"
bash "$D/make.sh" "$W" "$2" | tee "$W/log.txt"
grep -q "^tap.bin OK" "$W/log.txt" && grep -q "^READY" "$W/log.txt" || { echo "NOT POSTED: the check did not pass"; exit 1; }
cp "$R/tap.bin" "$W/new.bin"; cd "$R"; git checkout -q -- tap.bin
git fetch -q origin main; B=origin/main; git fetch -q origin claude/face:refs/remotes/origin/claude/face 2>/dev/null && B=origin/claude/face
T="$(mktemp -d)"; git worktree add -q --detach "$T/w" "$B"; cp "$W/new.bin" "$T/w/tap.bin"; cd "$T/w"
git add tap.bin; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q --allow-empty -m "New face"
git push -q origin HEAD:refs/heads/claude/face; S="$(git rev-parse HEAD)"; cd "$R"; git worktree remove --force "$T/w"
[ "$(git ls-remote origin refs/heads/claude/face | cut -f1)" = "$S" ] && echo "POSTED $S" || { echo "NOT POSTED"; exit 1; }
