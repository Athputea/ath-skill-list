# Tutorial OAuth Drive dan YouTube

Tutorial ini untuk pengguna yang belum punya client_id dan client_secret.
Muse memandu satu tahap per pesan, jangan melompat. Gambar alurnya ada
di tutorial-oauth.svg, diagram buatan sendiri, bukan tangkapan layar
Google.

![Diagram alur OAuth](tutorial-oauth.svg)

## Tahap 1: Buat proyek Google Cloud

1. Buka console.cloud.google.com, login dengan email akun stok Drive.
2. Klik pemilih proyek di atas, lalu New Project.
3. Nama proyek bebas, misalnya youtube-musik. Klik Create.
4. Pastikan proyek itu yang terpilih sebelum lanjut.

## Tahap 2: Aktifkan hanya API yang diperlukan

1. Menu APIs and Services, lalu Library.
2. Cari Google Drive API, klik Enable.
3. Cari YouTube Data API v3, klik Enable.
4. API lain tidak usah diaktifkan.

## Tahap 3: OAuth consent screen

1. Menu APIs and Services, lalu OAuth consent screen.
2. User Type pilih External, klik Create.
3. App name isi youtube-musik, user support email pilih email stok.
4. Developer contact email isi email stok juga. Simpan dan lanjut.
5. Scopes boleh dilewati, scope diminta Muse saat link persetujuan.
6. Test users: tambahkan email akun stok dan email channel musik.
   Tanpa ini persetujuan akan ditolak karena aplikasi masih Testing.
7. Simpan sampai selesai.

## Tahap 4: Buat OAuth client

1. Menu APIs and Services, lalu Credentials.
2. Create Credentials, pilih OAuth client ID.
3. Application type pilih Web application.
4. Nama bebas, misalnya youtube-musik-muse.
5. Authorized redirect URIs: tambah persis `http://127.0.0.1`
   tanpa garis miring di akhir, tanpa port.
6. Klik Create. Google menampilkan client_id dan client_secret.

## Tahap 5: Masukkan data lewat formulir aman

Jangan tempel client_secret di chat. Muse menampilkan formulir aman,
Pengguna isi client_id dan client_secret di situ. Muse menyimpannya
sebagai berkas JSON lokal izin 600 di folder rahasia, di luar zip
skill, dan tidak pernah menampilkannya kembali.

## Tahap 6: Link persetujuan dan tempel kode

1. Muse membuat link persetujuan:
   `python3 scripts/google_oauth.py auth-url`
2. Pengguna buka link itu, login dengan akun yang mau disambungkan,
   setujui izin Drive dan YouTube.
3. Browser diarahkan ke alamat yang diawali `http://127.0.0.1/?code=`
   Halaman itu memang tidak bisa dibuka, itu normal.
4. Salin alamat lengkap dari address bar, tempel balik ke Muse.
5. Muse menukar kode menjadi token:
   `python3 scripts/google_oauth.py exchange "<alamat tempelan>"`
6. Muse verifikasi:
   `python3 scripts/google_oauth.py verify`
   Hasilnya menyebut email Drive dan nama channel YouTube yang
   tersambung.

## Catatan penting

- Scope yang diminta: Drive akses penuh khusus akun stok, YouTube
  upload dan readonly. Aturan skill mengunci Muse ke folder Video
  Footage, Drive hanya gudang stok footage.
- Selama aplikasi OAuth berstatus Testing, refresh token kedaluwarsa
  sekitar 7 hari. Bila sambungan putus, Muse kirim link persetujuan
  baru, pengguna setujui lagi, tempel kode lagi. Client tidak perlu
  dibuat ulang.
- Kode di alamat 127.0.0.1 hanya bisa dipakai sekali dan cepat
  kedaluwarsa. Bila gagal, minta link baru.
- Jangan membagikan client_secret, token, atau alamat kode ke siapa
  pun, termasuk di grup.
