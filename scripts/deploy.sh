#!/usr/bin/env bash
# Deploy main and prove the changed pages are live for a reader.
# Usage: scripts/deploy.sh "commit message"
set -euo pipefail
cd "$(dirname "$0")/.."

MSG="${1:?usage: scripts/deploy.sh \"commit message\"}"
REMOTE=git@github.com:explorewhitedesert/explorewhitedesert.github.io.git
SSH_CMD='ssh -i ~/.ssh/ewd_deploy -o StrictHostKeyChecking=no -o IdentitiesOnly=yes -o BatchMode=yes'

git add -A
if ! git diff --cached --quiet; then
  git -c user.name=Instinct -c user.email=agent@explorewhitedesert.com commit -qm "$MSG"
fi

PREV=$(GIT_SSH_COMMAND="$SSH_CMD" git ls-remote "$REMOTE" main | cut -f1)
GIT_SSH_COMMAND="$SSH_CMD" git fetch -q "$REMOTE" main:refs/remotes/deploy/main
git rebase -q refs/remotes/deploy/main

if [ -n "$PREV" ] && git cat-file -e "$PREV^{commit}" 2>/dev/null; then
  CHANGED=$(git diff --name-only "$PREV" HEAD | grep -E '(^|/)index\.html$|\.html$' || true)
else
  CHANGED=$(git show --name-only --format= HEAD | grep -E '(^|/)index\.html$|\.html$' || true)
fi

GIT_SSH_COMMAND="$SSH_CMD" git push -q "$REMOTE" HEAD:main
echo "pushed $(git rev-parse --short HEAD)"

if [ -z "$CHANGED" ]; then
  echo "no html changed, nothing to verify"
else
  # shellcheck disable=SC2086
  python3 scripts/verify_live.py $CHANGED
fi

# the booking path is not a page: one sandbox hold proves the worker still answers
python3 scripts/check_booking.py
