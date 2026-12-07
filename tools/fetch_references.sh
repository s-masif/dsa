#!/usr/bin/env bash
# Fetch the independent reference implementations used by tests/test_independent_references.py.
# TheAlgorithms/Python is MIT-licensed; it is pinned to one commit so results are repeatable.
set -euo pipefail
cd "$(dirname "$0")/.."
COMMIT=30507bb
DEST=.cache/thealgorithms
rm -rf "$DEST"
git clone -q --filter=blob:none --no-checkout https://github.com/TheAlgorithms/Python "$DEST"
git -C "$DEST" checkout -q "$COMMIT"
echo "TheAlgorithms/Python at $(git -C "$DEST" rev-parse --short HEAD)"
