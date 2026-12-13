# Notices and licenses

This repository combines several third-party components. The MIT license in
`LICENSE` covers only the code in `scripts/`.

## Arabic Quran text

- **Source:** Tanzil Quran Text (Simple), Copyright (C) 2007-present Tanzil Project, https://tanzil.net
- **Obtained via:** fawazahmed0/quran-api, edition `ara-quransimple`
- **License:** Creative Commons Attribution 3.0. Tanzil's terms allow copying and
  distributing verbatim copies only, with the source (Tanzil Project) clearly
  indicated and a link to tanzil.net so readers can track updates.
- **Changes:** none to the text. The basmalah, which this copy prefixes to verse 1
  of surahs 2-114 (except 9), is displayed as a separate line above verse 1, as in
  Tanzil's own layout. `scripts/check_epub.py` verifies every verse is identical.

## Latin transliteration

- **Source:** quran411.com, obtained via fawazahmed0/quran-api, edition `ara-quran-la1`
- **License:** the fawazahmed0/quran-api repository is released under the Unlicense.
  The original copyright terms of the quran411.com transliteration are not stated
  there.
- **Changes:** three data-entry typos fixed (12:34, 12:97, 25:34).

## Metadata

- Juz boundaries and sajdah verses: `info.json` from fawazahmed0/quran-api (Unlicense).
- Surah names (Indonesian Kemenag spelling): `package/data/surah.json` from the
  `quran-kemenag` npm package (saved as `data/surah-kemenag.json`), version 1.0.12 (ISC), which sources quran.kemenag.go.id.

## Fonts (`fonts/`)

- Noto Sans and Noto Naskh Arabic, Copyright The Noto Project Authors.
- License: SIL Open Font License 1.1, see `fonts/OFL.txt`.
- The fonts in `fonts/` are redistributed unmodified.
- `dist/fonts/NotoQuran/*.cpfont` are bitmap conversions of these fonts for
  CrossPoint, distributed under the same SIL Open Font License 1.1.
