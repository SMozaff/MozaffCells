#!/usr/bin/env bash
# Regenerate launcher and compatible-file variants from owner-supplied reference artwork.
# Requires Python 3 and Pillow. Builds and packaging consume the committed output and need neither.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
python3 "$ROOT/packaging/nightly-icons.py"
echo "icons written to $ROOT/assets/app-icon"
