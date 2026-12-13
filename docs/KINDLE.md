# Panduan Kindle

Kindle tidak bisa membuka file EPUB yang disalin lewat kabel USB. EPUB harus dikirim lewat layanan **Send to Kindle**. Amazon akan mengubahnya ke format Kindle secara otomatis, lalu buku muncul di Library.

Tidak perlu memasang font. Kindle sudah punya font Arab sendiri.

## Cara 1: lewat browser (paling mudah)

1. Buka [amazon.com/sendtokindle](https://www.amazon.com/sendtokindle) dan login dengan akun Amazon yang dipakai di Kindle.
2. Tarik file `Al-Quran-Arab-Latin.epub` ke kotak upload, atau klik untuk memilih file.
3. Pilih Kindle tujuan, lalu kirim.
4. Di Kindle, pastikan WiFi menyala lalu lakukan **Sync**. Buku muncul di Library.

Batas ukuran file di cara ini 200 MB. Buku ini hanya sekitar 0,8 MB.

## Cara 2: lewat email

Sekali saja di awal:

1. Buka **Manage Your Content and Devices** di Amazon, lalu **Preferences > Personal Document Settings**.
2. Catat alamat **Send to Kindle Email** milik Kindle-mu (berakhiran `@kindle.com`).
3. Di bagian **Approved Personal Document E-mail List**, tambahkan alamat email yang akan kamu pakai untuk mengirim.

Setiap kali mengirim:

1. Buat email baru dari alamat yang sudah disetujui.
2. Lampirkan `Al-Quran-Arab-Latin.epub`. Subjek dan isi email boleh kosong.
3. Kirim ke alamat `@kindle.com` tadi.
4. Kalau Amazon mengirim email verifikasi, klik tombol verifikasinya.

Batas total lampiran per email 50 MB.

## Cara 3: lewat aplikasi Kindle di HP

1. Download file EPUB ke HP.
2. Buka file itu, pilih **Bagikan / Share**, lalu pilih aplikasi **Kindle**.
3. Buku dikirim ke Library akunmu dan muncul di Kindle setelah Sync.

## Cara 4: kabel USB dengan Calibre (opsional)

Pakai cara ini hanya kalau tidak bisa memakai Send to Kindle.

1. Install [Calibre](https://calibre-ebook.com) di komputer.
2. Tambahkan EPUB ke Calibre, lalu **Convert books** ke format **AZW3**.
3. Colokkan Kindle, salin file `.azw3` ke folder `documents` di Kindle.

Hasil konversi Calibre untuk teks Arab bisa berbeda dari hasil Send to Kindle. Kalau tampilannya aneh, kembali ke Cara 1.

## Masalah umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| Email ditolak (kode E008) | Alamat pengirim belum disetujui | Tambahkan ke Approved Personal Document E-mail List, lalu kirim ulang |
| Buku tidak muncul di Kindle | Belum sinkron | Nyalakan WiFi, lalu Sync. Cek juga bagian Docs di Library |
| Teks Arab terlihat aneh | Hasil konversi atau font | Coba ganti font di menu **Aa**. Laporkan dengan foto lewat Issues |

Catatan: buku ini belum diuji langsung di Kindle. Tampilan harakat bergantung pada hasil konversi Amazon.
