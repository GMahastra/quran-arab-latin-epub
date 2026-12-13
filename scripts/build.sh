#!/usr/bin/env bash
# Full rebuild: download data, draw the cover, build the EPUB, check it.
# Needs: curl, npm, python3 with Pillow (+ libraqm). Optional: epubcheck.
set -euo pipefail
cd "$(dirname "$0")/.."

scripts/fetch_data.sh
python3 scripts/make_cover.py build/cover.jpg
python3 scripts/build_epub.py --data data --cover build/cover.jpg --out dist/Al-Quran-Arab-Latin.epub
python3 scripts/check_epub.py dist/Al-Quran-Arab-Latin.epub --data data
cp build/cover.jpg assets/cover.jpg

if command -v epubcheck >/dev/null; then
  epubcheck dist/Al-Quran-Arab-Latin.epub
else
  echo "epubcheck not found, skipped (pip install epubcheck, needs Java)."
fi
