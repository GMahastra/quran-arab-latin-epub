# Panduan Xteink X3/X4 (CrossPoint)

Ringkasnya ada tiga langkah: pastikan firmware CrossPoint minimal 1.5.0, pasang font **NotoQuran**, lalu upload bukunya.

Font perlu dipasang karena font baca bawaan CrossPoint tidak punya huruf Arab. Tanpa font itu, teks Arab tampil sebagai kotak berisi tanda tanya.

## 1. Cek versi firmware

Butuh **CrossPoint 1.5.0 atau lebih baru**. Versi ini yang menambahkan penyambungan huruf Arab dan arah tulisan kanan ke kiri.

Kalau versimu lebih lama, update lewat fitur update di perangkat (WiFi) atau lewat web flasher di [crosspointreader.com](https://crosspointreader.com).

## 2. Pasang font NotoQuran

NotoQuran adalah gabungan dua font gratis dalam satu keluarga font:

- **Noto Sans** untuk semua teks Latin (judul, transliterasi, nomor ayat).
- **Noto Naskh Arabic** sebagai cadangan, hanya untuk huruf Arab, harakat, dan tanda waqaf.

Keduanya perlu digabung karena CrossPoint memakai satu keluarga font untuk seluruh buku.

### Cara A: download file jadi (paling mudah)

Download `NotoQuran-cpfont.zip` dari halaman **Releases** repositori ini, lalu ekstrak. Isinya folder `NotoQuran` dengan 4 file `.cpfont`. File yang sama juga ada di folder [`dist/fonts/NotoQuran/`](../dist/fonts/NotoQuran). Lanjut ke bagian **Memasang file .cpfont** di bawah.

### Cara B: buat sendiri di Font Builder (tanpa install apa pun)

1. Buka [crosspointreader.com/fonts](https://crosspointreader.com/fonts).
2. **Font Family Name:** isi `NotoQuran`.
3. **Font utama:** upload 4 file dari folder [`fonts/`](../fonts) di repositori ini:
   `NotoSans-Regular.ttf`, `NotoSans-Bold.ttf`, `NotoSans-Italic.ttf`, `NotoSans-BoldItalic.ttf`.
4. **Fallback Font Families:** upload `NotoNaskhArabic-Regular.ttf`.
5. Centang preset **Default** dan **Arabic**.
6. Ukuran font biarkan bawaan (4 ukuran: kecil, sedang, besar, sangat besar).
7. Klik **Build .cpfont files**, lalu download hasilnya (zip).

### Cara C: pakai script

Di komputer dengan Python 3:

```bash
scripts/build_fonts.sh
```

Script ini mengunduh konverter font resmi CrossPoint dan menghasilkan folder `dist/fonts/NotoQuran/`.

### Memasang file .cpfont

Pilih salah satu:

**Lewat WiFi (tanpa melepas kartu SD)**

1. Nyalakan WiFi di Xteink.
2. Di HP atau laptop yang terhubung ke jaringan yang sama, buka alamat yang tampil di layar WiFi Xteink.
3. Buka tab **Fonts**, lalu upload keempat file `.cpfont`.

**Lewat kartu SD**

1. Matikan Xteink, lepas kartu SD, colokkan ke komputer.
2. Salin folder `NotoQuran` ke folder `/.fonts/` di kartu SD (buat foldernya kalau belum ada). Hasilnya seperti ini:

   ```
   /.fonts/NotoQuran/NotoQuran_12.cpfont
   /.fonts/NotoQuran/NotoQuran_14.cpfont
   /.fonts/NotoQuran/NotoQuran_16.cpfont
   /.fonts/NotoQuran/NotoQuran_18.cpfont
   ```

   Nama folder harus sama dengan nama font (`NotoQuran`). Folder `/fonts/` (tanpa titik) juga bisa dipakai.
3. Pasang kembali kartu SD, lalu nyalakan Xteink.

## 3. Upload buku

Pilih salah satu:

- **Lewat WiFi:** buka alamat yang tampil di layar WiFi Xteink seperti langkah font, lalu upload `Al-Quran-Arab-Latin.epub` di halaman file.
- **Lewat kartu SD:** salin `Al-Quran-Arab-Latin.epub` ke kartu SD (boleh di folder mana saja, misalnya `/Books/`).

## 4. Pilih font dan buka buku

1. Buka **Settings > Reader > Font Family**, pilih **NotoQuran**.
2. Buka bukunya. Pembukaan pertama bisa agak lama karena CrossPoint menyiapkan cache. Setelah itu cepat.
3. Kalau buku sudah pernah dibuka sebelum font dipasang, tutup lalu buka ulang.

## Masalah umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| Huruf Arab tampil sebagai kotak berisi "?" | Font yang dipilih tidak punya huruf Arab | Pasang NotoQuran dan pilih di Font Family |
| Huruf Arab terpisah-pisah, tidak tersambung | Firmware di bawah 1.5.0 | Update CrossPoint |
| NotoQuran tidak muncul di daftar font | Nama folder tidak sama dengan nama font, atau file salah tempat | Cek susunan folder di atas, lalu restart |
| Harakat sedikit bergeser dari hurufnya | Keterbatasan tampilan Arab di CrossPoint | Belum ada solusi. Laporkan dengan foto lewat Issues |
| Teks Arab terasa kecil | Ukuran font | Naikkan ukuran font di pengaturan Reader |
