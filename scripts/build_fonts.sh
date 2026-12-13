#!/usr/bin/env bash
# Build the "NotoQuran" CrossPoint font (.cpfont) from the fonts in fonts/:
#   Noto Sans for Latin text, Noto Naskh Arabic as fallback for Arabic.
#
# This downloads and runs the official CrossPoint SD-card font converter
# (crosspoint-reader/crosspoint-tools, scripts/font-builder). It produces .cpfont
# format version 4, which CrossPoint 1.5.0 and newer read.
#
# Needs: bash, curl, python3 (with venv). Output: dist/fonts/NotoQuran/*.cpfont
set -euo pipefail
cd "$(dirname "$0")/.."

TOOL_DIR=build/font-tool
OUT_DIR=dist/fonts/NotoQuran
REF=master
BASE="https://raw.githubusercontent.com/crosspoint-reader/crosspoint-tools/$REF/scripts/font-builder"

mkdir -p "$TOOL_DIR" "$OUT_DIR"
for f in fontconvert_sdcard.py cpfont_version.py shaping_blob.py; do
  curl -fsSL -o "$TOOL_DIR/$f" "$BASE/$f"
done
grep -q "CPFONT_VERSION = 4" "$TOOL_DIR/cpfont_version.py" || {
  echo "Converter now writes a different .cpfont version. Check it matches your CrossPoint firmware before continuing." >&2
  exit 1
}

python3 -m venv build/venv
build/venv/bin/pip install -q freetype-py fonttools

( cd "$OUT_DIR" && ../../../build/venv/bin/python ../../../$TOOL_DIR/fontconvert_sdcard.py \
    --name NotoQuran \
    --regular ../../../fonts/NotoSans-Regular.ttf \
    --bold ../../../fonts/NotoSans-Bold.ttf \
    --italic ../../../fonts/NotoSans-Italic.ttf \
    --bolditalic ../../../fonts/NotoSans-BoldItalic.ttf \
    --fallback-regular ../../../fonts/NotoNaskhArabic-Regular.ttf \
    --fallback-bold ../../../fonts/NotoNaskhArabic-Bold.ttf \
    --fallback-italic ../../../fonts/NotoNaskhArabic-Regular.ttf \
    --fallback-bolditalic ../../../fonts/NotoNaskhArabic-Bold.ttf \
    --intervals default,arabic \
    --sizes 12,14,16,18 \
    --output-dir . )

ls -la "$OUT_DIR"
echo "Copy the NotoQuran folder to /.fonts/ on the Xteink SD card (see docs/CROSSPOINT.md)."
