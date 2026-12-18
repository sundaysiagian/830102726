#!/usr/bin/env bash
# Commit and push only the given paths, under a lock shared by all agents on this working tree.
#   bash context/model-1812/bin/commit.sh "WS1: message" path1 path2 ...
# Never use git checkout/reset/stash/rebase/pull in the shared tree.
set -e
msg="$1"; shift
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
exec 9>/tmp/model1812-git.lock
flock 9
git add -- "$@" context/model-1812/STATUS.md context/model-1812/status 2>/dev/null || git add -- "$@"
if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
git -c user.name=sundaysiagian -c user.email=sundaisy742753@gmail.com commit -q -m "$msg" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SRYEVziK6rP1P8CtGDz7z1"
for i in 1 2 3 4; do git push -q origin model-1812 && break || sleep $((i*4)); done
git log --oneline -1
