# Al-Qur'an Arab Latin (EPUB)

<img src="assets/cover.jpg" alt="Sampul Al-Qur'an Arab Latin" width="240" align="right">

EPUB Al-Qur'an lengkap 30 juz dengan teks Arab dan transliterasi Latin di bawah setiap ayat. Dibuat untuk e-reader kecil seperti Xteink X3/X4 dengan firmware CrossPoint, dan juga bisa dikirim ke Kindle.

*English: a complete Quran EPUB (Arabic text plus as-recited Latin transliteration under every verse), built for small e-ink readers such as the Xteink X3/X4 running CrossPoint, and also usable on Kindle. Guides are in Indonesian.*

## Download

- **Buku:** [`dist/Al-Quran-Arab-Latin.epub`](dist/Al-Quran-Arab-Latin.epub) (sekitar 0,8 MB), atau lewat halaman **Releases**.
- **Font untuk Xteink/CrossPoint:** wajib dipasang agar huruf Arab tampil. File jadinya ada di [`dist/fonts/NotoQuran/`](dist/fonts/NotoQuran). Lihat [panduan CrossPoint](docs/CROSSPOINT.md).

## Cara memasang di Xteink X3/X4 (CrossPoint)

Butuh **CrossPoint 1.5.0 atau lebih baru**. Kalau versimu lebih lama, update dulu lewat fitur update di perangkat atau lewat [crosspointreader.com](https://crosspointreader.com).

**Langkah 1. Download dua file ini ke komputer atau HP**

- [Al-Quran-Arab-Latin.epub](https://github.com/GMahastra/quran-arab-latin-epub/releases/download/v1.0/Al-Quran-Arab-Latin.epub) (bukunya)
- [NotoQuran-cpfont.zip](https://github.com/GMahastra/quran-arab-latin-epub/releases/download/v1.0/NotoQuran-cpfont.zip) (font huruf Arab)

**Langkah 2. Ekstrak `NotoQuran-cpfont.zip`**

Hasilnya folder `NotoQuran` berisi 4 file `.cpfont`.

**Langkah 3. Pasang font dan buku**

Pilih salah satu cara.

*Lewat WiFi (tanpa melepas kartu SD):*

1. Nyalakan WiFi di Xteink.
2. Di HP atau laptop yang tersambung ke jaringan WiFi yang sama, buka alamat yang tampil di layar Xteink.
3. Buka tab **Fonts**, lalu upload keempat file `.cpfont`.
4. Buka halaman file, lalu upload `Al-Quran-Arab-Latin.epub`.

*Lewat kartu SD:*

1. Matikan Xteink, lepas kartu SD, lalu colokkan ke komputer.
2. Di kartu SD, buat folder bernama `.fonts` (diawali titik) kalau belum ada.
3. Salin folder `NotoQuran` ke dalam `.fonts`. Hasilnya `/.fonts/NotoQuran/NotoQuran_12.cpfont` dan seterusnya.
4. Salin `Al-Quran-Arab-Latin.epub` ke kartu SD, misalnya ke folder `Books`.
5. Pasang kembali kartu SD, lalu nyalakan Xteink.

**Langkah 4. Pilih font**

Buka **Settings > Reader > Font Family**, lalu pilih **NotoQuran**.

**Langkah 5. Buka bukunya**

Pembukaan pertama bisa agak lama karena CrossPoint menyiapkan cache. Kalau huruf Arab masih tampil sebagai kotak atau terpisah-pisah, lihat [masalah umum](docs/CROSSPOINT.md#masalah-umum).

## Cara memasang di Kindle

Kindle tidak bisa membuka EPUB yang disalin lewat kabel USB, jadi bukunya dikirim lewat **Send to Kindle**. Font tidak perlu dipasang.

1. Download [Al-Quran-Arab-Latin.epub](https://github.com/GMahastra/quran-arab-latin-epub/releases/download/v1.0/Al-Quran-Arab-Latin.epub).
2. Buka [amazon.com/sendtokindle](https://www.amazon.com/sendtokindle), lalu login dengan akun Amazon yang dipakai di Kindle.
3. Tarik file EPUB ke kotak upload, atau klik untuk memilih file.
4. Pilih Kindle tujuan, lalu kirim.
5. Di Kindle, nyalakan WiFi lalu lakukan **Sync**.
6. Buku muncul di Library. Buka seperti buku biasa.

Cara lain (email, aplikasi Kindle di HP, atau Calibre) ada di [panduan Kindle](docs/KINDLE.md). Buku ini belum diuji langsung di Kindle.

## Perangkat lain

Di Kobo, KOReader, Apple Books, Google Play Books, dan aplikasi EPUB lain, buka file EPUB langsung. Tidak perlu langkah khusus.

## Isi buku

- 114 surah, 6.236 ayat, penomoran standar yang sama dengan Mushaf Standar Indonesia.
- Setiap ayat: teks Arab, lalu nomor ayat dan transliterasi Latin.
- Basmalah tampil sebagai baris tersendiri di atas setiap surah (kecuali At-Taubah). Di Al-Fatihah basmalah tetap ayat 1.
- Penanda awal setiap juz dan 15 ayat sajdah.
- Daftar isi berisi 114 surah dan awal 30 juz.
- Halaman "Tentang edisi ini" di awal buku berisi sumber dan catatan.
- File dipecah menjadi bagian kecil (maksimal sekitar 40 KB) supaya ringan di e-reader berprosesor kecil.

Contoh transliterasi (gaya sesuai bacaan):

```
1:1    Bismillaahir Rahmaanir Raheem
2:255  Allahu laaa ilaaha illaa Huwal Haiyul Qaiyoom ...
112:1  Qul huwal laahu ahad
```

## Catatan penting

- **Ejaan teks Arab.** Teks Arab memakai Tanzil "Simple" dengan ejaan imla'i (ejaan Arab standar), bukan Rasm Utsmani seperti Mushaf Standar Indonesia. Kata dan bacaannya sama, tetapi tulisan beberapa kata terlihat berbeda, misalnya يَا أَيُّهَا dan يَٰٓأَيُّهَا.
- **Latin hanya alat bantu.** Ejaannya gaya bahasa Inggris (aa = a panjang, ee = i panjang, oo = u panjang). Huruf Latin tidak bisa mewakili semua bunyi huruf Arab dan hukum tajwid. Tetap belajar membaca teks Arab dengan guru.
- **Belum ditashih.** File ini belum ditashih oleh Lajnah Pentashihan Mushaf Al-Qur'an (LPMQ). Jika ada ayat yang terasa janggal, cocokkan dengan mushaf cetak dan laporkan lewat Issues.
- **Tampilan di perangkat.** Di Xteink, harakat bisa sedikit bergeser karena keterbatasan perangkat. Di Kindle belum diuji langsung.

## Sumber dan pengecekan

| Bagian | Sumber |
|---|---|
| Teks Arab | Tanzil Quran Text (Simple), [tanzil.net](https://tanzil.net), lewat [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api) |
| Transliterasi Latin | quran411.com, lewat fawazahmed0/quran-api (edisi `ara-quran-la1`) |
| Juz dan ayat sajdah | `info.json` dari fawazahmed0/quran-api |
| Nama surah (ejaan Kemenag) | paket npm [quran-kemenag](https://www.npmjs.com/package/quran-kemenag) 1.0.12 |

Pengecekan yang sudah dilakukan:

- Data sumber dikunci dengan checksum ([`scripts/SHA256SUMS`](scripts/SHA256SUMS)).
- [`scripts/check_epub.py`](scripts/check_epub.py) memastikan 6.236 ayat lengkap dan berurutan, dan setiap ayat Arab sama persis dengan sumber Tanzil.
- Tiga salah ketik di data Latin sumber dirapikan (12:34, 12:97, 25:34). Ayat lain tidak diubah.
- Saat penyusunan, teks Arab juga dicocokkan kata per kata dengan salinan Tanzil kedua (Rasm Utsmani). Semua ayat berisi kata yang sama. Perbedaannya hanya gaya ejaan.
- Lolos [EPUBCheck](https://github.com/w3c/epubcheck) tanpa error atau peringatan.

## Build ulang

Butuh `curl`, `npm`, Python 3 dengan Pillow yang mendukung libraqm (untuk sampul), dan opsional `epubcheck`.

```bash
scripts/build.sh          # unduh data, buat sampul, build EPUB, cek isi
scripts/build_fonts.sh    # opsional: buat font NotoQuran (.cpfont) untuk CrossPoint
```

## Lisensi

Kode di folder `scripts/` berlisensi MIT ([LICENSE](LICENSE)). Teks Al-Qur'an, transliterasi, data, dan font punya lisensi masing-masing. Lihat [NOTICE.md](NOTICE.md).
