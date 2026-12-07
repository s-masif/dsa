#!/usr/bin/env bash
# Fetch the reference indexes used by `python tools/problems.py verify`.
# Lists folder names only (no file contents) from doocs/leetcode, and downloads NeetCode's public site data.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .cache
tmp="$(mktemp -d)"
GIT_LFS_SKIP_SMUDGE=1 git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/doocs/leetcode "$tmp/doocs"
git -C "$tmp/doocs" ls-tree -r -d --name-only HEAD solution | grep -E '^solution/[0-9]{4}-[0-9]{4}/[0-9]{4}\.' > .cache/doocs_dirs.txt
curl -fsSL https://raw.githubusercontent.com/neetcode-gh/leetcode/main/.problemSiteData.json -o .cache/neetcode.json
rm -rf "$tmp"
wc -l .cache/doocs_dirs.txt
