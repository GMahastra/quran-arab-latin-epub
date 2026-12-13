# Al-Qur'an Arab Latin (EPUB)

<img src="assets/cover.jpg" alt="Sampul Al-Qur'an Arab Latin" width="240" align="right">

A complete 30-juz Quran EPUB with the Arabic text and a Latin transliteration under every verse. Built for small e-readers such as the Xteink X3/X4 running CrossPoint, and can also be sent to Kindle.

The guides are in English. The text inside the book (headings, surah names, the "about this edition" page) is in Indonesian.

## Download

- **Book:** [`dist/Al-Quran-Arab-Latin.epub`](dist/Al-Quran-Arab-Latin.epub) (about 0.8 MB), or from the **Releases** page.
- **Font for Xteink/CrossPoint:** required, or the Arabic letters will not show. Ready-made files are in [`dist/fonts/NotoQuran/`](dist/fonts/NotoQuran). See the [CrossPoint guide](docs/CROSSPOINT.md).

## Install on Xteink X3/X4 (CrossPoint)

You need **CrossPoint 1.5.0 or newer**. If yours is older, update from the device or at [crosspointreader.com](https://crosspointreader.com).

**Step 1. Download these two files to your computer or phone**

- [Al-Quran-Arab-Latin.epub](https://github.com/GMahastra/quran-arab-latin-epub/releases/download/v1.0/Al-Quran-Arab-Latin.epub) (the book)
- [NotoQuran-cpfont.zip](https://github.com/GMahastra/quran-arab-latin-epub/releases/download/v1.0/NotoQuran-cpfont.zip) (the Arabic font)

**Step 2. Extract `NotoQuran-cpfont.zip`**

You get a `NotoQuran` folder with 4 `.cpfont` files.

**Step 3. Install the font and the book**

Pick one method.

*Over WiFi (no need to remove the SD card):*

1. Turn on WiFi on the Xteink.
2. On a phone or laptop on the same WiFi network, open the address shown on the Xteink's screen.
3. Open the **Fonts** tab and upload all four `.cpfont` files.
4. Open the files page and upload `Al-Quran-Arab-Latin.epub`.

*With the SD card:*

1. Turn off the Xteink, remove the SD card and plug it into your computer.
2. On the SD card, create a folder named `.fonts` (starting with a dot) if it does not exist.
3. Copy the `NotoQuran` folder into `.fonts`. You get `/.fonts/NotoQuran/NotoQuran_12.cpfont` and so on.
4. Copy `Al-Quran-Arab-Latin.epub` to the SD card, for example into a `Books` folder.
5. Put the SD card back and turn on the Xteink.

**Step 4. Select the font**

Go to **Settings > Reader > Font Family** and choose **NotoQuran**.

**Step 5. Open the book**

The first time can be slow while CrossPoint builds its cache. If the Arabic still shows as boxes or disconnected letters, see [troubleshooting](docs/CROSSPOINT.md#troubleshooting).

## Install on Kindle

Kindle cannot open an EPUB copied over USB, so send the book with **Send to Kindle**. No font is needed.

1. Download [Al-Quran-Arab-Latin.epub](https://github.com/GMahastra/quran-arab-latin-epub/releases/download/v1.0/Al-Quran-Arab-Latin.epub).
2. Open [amazon.com/sendtokindle](https://www.amazon.com/sendtokindle) and sign in with the Amazon account used on your Kindle.
3. Drag the EPUB onto the upload box, or click to choose the file.
4. Choose your Kindle and send.
5. On the Kindle, turn on WiFi and **Sync**.
6. The book appears in your Library. Open it like any other book.

Other methods (email, the Kindle phone app, or Calibre) are in the [Kindle guide](docs/KINDLE.md). This book has not been tested on a Kindle yet.

## Other devices

On Kobo, KOReader, Apple Books, Google Play Books and other EPUB apps, just open the EPUB file.

## What is in the book

- 114 surahs, 6,236 verses, with the same standard numbering as the Indonesian Standard Mushaf.
- Each verse: the Arabic text, then the verse number and Latin transliteration.
- The basmalah is on its own line above each surah (except At-Tawbah). In Al-Fatihah it remains verse 1.
- Markers for the start of each juz and the 15 sajdah verses.
- A table of contents with all 114 surahs and the start of all 30 juz.
- An "about this edition" page (in Indonesian) with sources and notes.
- Split into small files (about 40 KB at most) to stay light on low-powered e-readers.

Transliteration sample (as-recited style):

```
1:1    Bismillaahir Rahmaanir Raheem
2:255  Allahu laaa ilaaha illaa Huwal Haiyul Qaiyoom ...
112:1  Qul huwal laahu ahad
```

## Important notes

- **Arabic spelling.** The Arabic text is Tanzil "Simple" in imla'i (standard Arabic) spelling, not the Uthmani script used in the Indonesian Standard Mushaf. The words and recitation are the same, but some words look different, for example يَا أَيُّهَا and يَٰٓأَيُّهَا.
- **The Latin is only an aid.** It uses English-style spelling (aa = long a, ee = long i, oo = long u). Latin letters cannot represent every Arabic sound or the rules of tajweed. Keep learning to read the Arabic with a teacher.
- **Not officially verified.** This file has not been verified (tashih) by Indonesia's Quran review board, Lajnah Pentashihan Mushaf Al-Qur'an (LPMQ). If a verse looks wrong, compare it with a printed mushaf and report it in Issues.
- **Display on devices.** On Xteink, vowel marks can sit slightly off because of device limitations. It has not been tested on Kindle.

## Sources and checks

| Part | Source |
|---|---|
| Arabic text | Tanzil Quran Text (Simple), [tanzil.net](https://tanzil.net), via [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api) |
| Latin transliteration | quran411.com, via fawazahmed0/quran-api (edition `ara-quran-la1`) |
| Juz and sajdah verses | `info.json` from fawazahmed0/quran-api |
| Surah names (Indonesian Kemenag spelling) | npm package [quran-kemenag](https://www.npmjs.com/package/quran-kemenag) 1.0.12 |

Checks done:

- Source data is pinned by checksum ([`scripts/SHA256SUMS`](scripts/SHA256SUMS)).
- [`scripts/check_epub.py`](scripts/check_epub.py) confirms all 6,236 verses are present and in order, and every Arabic verse is identical to the Tanzil source.
- Three typos in the source Latin data were fixed (12:34, 12:97, 25:34). No other verse was changed.
- While preparing the book, the Arabic text was also compared word by word with a second Tanzil copy (Uthmani script). Every verse has the same words. The only differences are spelling style.
- Passes [EPUBCheck](https://github.com/w3c/epubcheck) with no errors or warnings.

## Rebuilding

Requires `curl`, `npm`, Python 3 with Pillow built with libraqm (for the cover), and optionally `epubcheck`.

```bash
scripts/build.sh          # download data, make the cover, build the EPUB, check it
scripts/build_fonts.sh    # optional: build the NotoQuran (.cpfont) font for CrossPoint
```

## License

The code in `scripts/` is MIT licensed ([LICENSE](LICENSE)). The Quran text, transliteration, data and fonts have their own licenses. See [NOTICE.md](NOTICE.md).
