#!/usr/bin/env bash
# Rebuild the list, refuse private data, push, wait until the site serves this commit. Usage: tools/publish.sh "<message>"
set -euo pipefail
cd "$(dirname "$0")/.."
msg="${1:?message}"
python tools/build_index.py
git add -A
if git grep --cached -nIiE '[a-z0-9._%+-]+@[a-z0-9-]+\.[a-z]{2,}|gh[opsu]_[A-Za-z0-9]{20}|sk-[A-Za-z0-9]{20}|[A-Z]:[/\\]Users|/Users/[a-z]' -- '*.html' '*.json' '*.md' '*.css' '*.js' '*.txt'; then
  echo "STOP: private data in the lines above" >&2; exit 1
fi
git diff --cached --quiet || git commit -q -m "$msg" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q origin main
sha=$(git rev-parse HEAD)
for _ in $(seq 1 12); do
  s=$(gh api repos/{owner}/{repo}/pages/builds/latest --jq '.commit+" "+.status' 2>/dev/null || true)
  [ "$s" = "$sha built" ] && { echo "live: $(gh api repos/{owner}/{repo}/pages --jq .html_url)"; exit 0; }
  sleep 5
done
echo "pushed, Pages is still building: $s"; exit 2
