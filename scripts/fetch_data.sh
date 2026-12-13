#!/usr/bin/env bash
# Download the source data into data/ and verify it against scripts/SHA256SUMS.
# Needs: curl, npm, tar, sha256sum.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data

BASE=https://raw.githubusercontent.com/fawazahmed0/quran-api/1
curl -fsSL -o data/ara-quransimple.json "$BASE/editions/ara-quransimple.json"
curl -fsSL -o data/ara-quran-la1.json  "$BASE/editions/ara-quran-la1.json"
curl -fsSL -o data/info.json           "$BASE/info.json"

# Surah names (Kemenag convention) from the quran-kemenag npm package. Only the
# JSON data file is extracted; no package code is installed or run.
tmp="$(mktemp -d)"
( cd "$tmp" && npm pack quran-kemenag@1.0.12 --silent >/dev/null && tar -xzf quran-kemenag-1.0.12.tgz package/data/surah.json )
cp "$tmp/package/data/surah.json" data/surah-kemenag.json
rm -rf "$tmp"

if sha256sum -c scripts/SHA256SUMS; then
  echo "Data matches the version this EPUB was built from."
else
  echo "WARNING: upstream data changed since this EPUB was built. Review the differences before publishing a rebuild." >&2
  exit 1
fi
