# Xteink X3/X4 (CrossPoint) guide

In short: make sure you have CrossPoint 1.5.0 or newer, install the **NotoQuran** font, then upload the book.

The font is required because CrossPoint's built-in reading fonts have no Arabic letters. Without it, Arabic text shows up as boxes with question marks.

## 1. Check your firmware version

You need **CrossPoint 1.5.0 or newer**. This version added Arabic letter shaping and right-to-left text.

If yours is older, update from the device (over WiFi) or with the web flasher at [crosspointreader.com](https://crosspointreader.com).

## 2. Install the NotoQuran font

NotoQuran combines two free fonts into one font family:

- **Noto Sans** for all Latin text (headings, transliteration, verse numbers).
- **Noto Naskh Arabic** as the fallback, only for Arabic letters, vowel marks and pause marks.

They have to be combined because CrossPoint uses a single font family for the whole book.

### Option A: download the ready-made files (easiest)

Download `NotoQuran-cpfont.zip` from this repository's **Releases** page and extract it. It contains a `NotoQuran` folder with 4 `.cpfont` files. The same files are also in [`dist/fonts/NotoQuran/`](../dist/fonts/NotoQuran). Continue with **Installing the .cpfont files** below.

### Option B: build them in Font Builder (nothing to install)

1. Open [crosspointreader.com/fonts](https://crosspointreader.com/fonts).
2. **Font Family Name:** enter `NotoQuran`.
3. **Main font:** upload these 4 files from the [`fonts/`](../fonts) folder of this repository:
   `NotoSans-Regular.ttf`, `NotoSans-Bold.ttf`, `NotoSans-Italic.ttf`, `NotoSans-BoldItalic.ttf`.
4. **Fallback Font Families:** upload `NotoNaskhArabic-Regular.ttf`.
5. Tick the **Default** and **Arabic** presets.
6. Keep the default font sizes (4 sizes: small, medium, large, extra large).
7. Click **Build .cpfont files**, then download the result (zip).

### Option C: use the script

On a computer with Python 3:

```bash
scripts/build_fonts.sh
```

The script downloads CrossPoint's official font converter and writes the fonts to `dist/fonts/NotoQuran/`.

### Installing the .cpfont files

Pick one method.

**Over WiFi (no need to remove the SD card)**

1. Turn on WiFi on the Xteink.
2. On a phone or laptop on the same network, open the address shown on the Xteink's WiFi screen.
3. Open the **Fonts** tab and upload all four `.cpfont` files.

**With the SD card**

1. Turn off the Xteink, remove the SD card and plug it into your computer.
2. Copy the `NotoQuran` folder into `/.fonts/` on the SD card (create that folder if it does not exist). You should end up with:

   ```
   /.fonts/NotoQuran/NotoQuran_12.cpfont
   /.fonts/NotoQuran/NotoQuran_14.cpfont
   /.fonts/NotoQuran/NotoQuran_16.cpfont
   /.fonts/NotoQuran/NotoQuran_18.cpfont
   ```

   The folder name must match the font name (`NotoQuran`). A `/fonts/` folder (without the dot) also works.
3. Put the SD card back and turn on the Xteink.

## 3. Upload the book

Pick one method.

- **Over WiFi:** open the address shown on the Xteink's WiFi screen, as for the fonts, and upload `Al-Quran-Arab-Latin.epub` on the files page.
- **With the SD card:** copy `Al-Quran-Arab-Latin.epub` to the SD card (any folder, for example `/Books/`).

## 4. Select the font and open the book

1. Go to **Settings > Reader > Font Family** and choose **NotoQuran**.
2. Open the book. The first time can be slow while CrossPoint builds its cache. After that it is fast.
3. If you opened the book before installing the font, close it and open it again.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Arabic shows as boxes with "?" | The selected font has no Arabic letters | Install NotoQuran and select it under Font Family |
| Arabic letters are disconnected | Firmware older than 1.5.0 | Update CrossPoint |
| NotoQuran is not in the font list | Folder name does not match the font name, or files are in the wrong place | Check the folder layout above, then restart |
| Vowel marks sit slightly off their letters | A limitation of Arabic rendering in CrossPoint | No fix yet. Report it with a photo in Issues |
| Arabic text looks small | Font size | Increase the font size in the Reader settings |
