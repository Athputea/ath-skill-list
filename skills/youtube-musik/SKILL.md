---
name: youtube-musik-skill
description: Instalasi dan produksi channel musik YouTube dari nol. Muse memasang alat, membuat folder lokal, membantu pengguna memilih identitas channel musik, membuatkan channel, menyambungkan OAuth Drive dan YouTube, mengunduh Paket Lagu ala YTMP3 (Single Link, Channel/Playlist, Banyak Link), memecah album per lagu, menawarkan lagu apa adanya atau cover AI Yue, merender video dari footage lokal bebas tema tanpa spektrum, lalu upload terjadwal sesudah pengguna memeriksa hasil. Pakai saat pengguna bilang pasang skill ini, minta download lagu, buat cover, download stok footage terbaru, render video musik, atau upload ke channel musik.
---

# YouTube Musik Skill

Skill ini membuat Muse baru bisa menjalankan produksi channel musik
Pengguna tanpa pengguna menjelaskan ulang. Ikuti 12 langkah instalasi berurutan,
jangan melompat. Sesudah instalasi selesai, fitur dan perintah langsung
di bagian bawah bisa dipakai kapan pun.

## Aturan keras

1. Zip ini bersih. Tidak ada kata sandi, token, client_secret, atau
   data OAuth di dalamnya. Semua rahasia masuk lewat formulir aman
   Muse ke Secure Vault, tidak pernah ditempel di chat, tidak pernah
   ditulis ke berkas biasa, tidak pernah ditampilkan kembali.
2. Bahasa ke pengguna: Bahasa Indonesia, singkat, jelas. Gambar atau daftar
   pilihan lebih baik daripada tulisan panjang.
3. Komentar atau masukan perubahan dari pengguna artinya bahas dulu.
   Kerjakan sesudah pembahasan beres dan pengguna memberi perintah buat
   yang jelas.
4. Tanpa spektrum audio di video. Judul lagu di atas, footage bergerak,
   itu saja.
5. Thumbnail hasil dibuat ulang sendiri. Thumbnail referensi hanya
   bahan lihat, tidak dipakai apa adanya. Lencana jumlah lagu di
   thumbnail harus cocok dengan isi video sebenarnya.
6. Lagu dobel hanya ditandai plus note pemberitahuan. Tidak dihapus
   otomatis, pengguna yang memutuskan. Hasil cover dikecualikan: dua versi
   cover lagu yang sama bukan dobel.
7. Drive hanya gudang stok footage. Semua kerja harian lokal: Paket
   Lagu, pecahan lagu, cover, thumbnail, hasil render. Footage yang
   sudah diunduh disimpan lokal dan dipakai ulang. Penyegaran stok
   hanya atas perintah pengguna: download stok footage terbaru.
8. Upload hanya sesudah pengguna memeriksa hasil render dan menyetujui.
9. Jujur soal batas: lisensi komersial hasil cover Yue belum tampil
   jelas di situsnya, cover lagu orang lain tetap membawa risiko hak
   lagu aslinya, lagu referensi apa adanya membawa risiko klaim
   Content ID. Ingatkan pengguna sebelum upload, jangan menjanjikan aman.
10. Channel musik memakai email berbeda dari channel utama pengguna.
    Jangan mencampur akun, pemulihan, atau AdSense channel eksperimen
    dengan channel utama.

## Langkah 1: pengguna upload zip, bilang pasang

Pengguna mengirim zip ini dan bilang pasang skill ini. Baca berkas ini
sampai selesai, lalu jalankan langkah 2 sampai 8 berurutan. Laporkan
tiap langkah selesai dalam satu atau dua kalimat.

## Langkah 2: Pasang alat dan skill tambahan

Alat, periksa lalu pasang yang belum ada:

- Python 3
- yt-dlp, dipakai tanpa cookies, jangan pernah memakai cookies pengguna
- ffmpeg dan ffprobe

Daftar skill terbaru ada di repo pengguna, baca dulu sebelum memasang:
https://raw.githubusercontent.com/Athputea/ath-skill-list/main/daftar-skill.json
Repo: https://github.com/Athputea/ath-skill-list
Daftar di repo itu yang berlaku. Bila pengguna bilang cek update skill,
ambil lagi daftar itu, bandingkan nomor versinya dengan yang terakhir
dipasang, lalu tanya pengguna sebelum memasang skill baru. Update daftar
dilakukan pengguna atau AthRiset dengan mengedit daftar-skill.json di repo
dan menaikkan versi, tanpa upload ulang zip ini. Bila repo tidak bisa
diakses, pakai daftar cadangan di bawah dan laporkan ke pengguna.

Skill tambahan, pasang langsung tanpa audit ulang karena sudah
diaudit sebelumnya. Yang ada di GitHub cukup ambil dari link ini,
tidak dibundel di zip:

- youtube-agent-skill utuh: https://github.com/Jakeschincariol/youtube-agent-skill
- anti-slop: https://github.com/miqdadbadjuber/anti-slop
- yt-dlp: https://github.com/yt-dlp/yt-dlp
- ffmpeg: https://github.com/FFmpeg/FFmpeg (pasang lewat paket
  sistem bila belum ada, jangan build dari sumber)
- Remotion optional: https://github.com/remotion-dev/skills
  Tanya pengguna dulu, pasang hanya bila pengguna setuju, misalnya untuk lirik
  atau judul bergerak.

Bila link berubah atau gagal diakses, laporkan ke pengguna, jangan
mengganti repo sendiri.

Skill koleksi yang tidak ada link GitHub-nya sudah dibundel di zip
ini di folder skills-tambahan/: thumbnail-design, copywriting,
humanizer, content-strategy, creator-monetization. Salin kelimanya
ke folder skill kustom Muse baru saat pemasangan.

Skill hasil belajar sendiri tidak ikut, belum final.

## Langkah 3: Folder lokal, bawaan render, domain temp mail

Buat struktur folder lokal ini:

```text
youtube-musik/
  paket-lagu/    album dan pecahan per lagu
  cover-yue/     hasil cover plus catatan genre dan vokal
  footage/       salinan lokal stok footage Drive
  thumbnail/     thumbnail buatan sendiri
  hasil-render/  video siap upload
```

Tanyakan dan simpan di berkas pengaturan (lihat
templates/pengaturan.contoh.json):

- Bawaan render: resolusi (bawaan 1280x720), preset (bawaan
  veryfast), CRF (bawaan 23). Pengguna boleh mengubah kapan pun.
- Domain temp mail pengguna untuk rotasi akun Yue, misalnya
  mail.contoh-domain.web.id. Catat sekarang supaya tidak ditanyakan lagi
  saat cover.

Folder Drive belum disentuh di langkah ini. Drive baru tersambung di
langkah 8.

## Langkah 4: Email channel masuk Secure Vault

Minta pengguna memasukkan email dan kata sandi channel musik lewat
formulir aman Muse. Email ini untuk membuat channel, bukan untuk
OAuth. Jangan minta ditempel di chat.

## Langkah 5: Login dan cek akun siap

Login di browser memakai login tersimpan dari Secure Vault, dengan
persetujuan pengguna. Periksa akun bisa diakses. Laporkan: akun siap,
channel dibuat sesudah identitas dipilih. Verifikasi tambahan dari
Google, misalnya kode atau captcha, tetap pengguna yang bereskan.

## Langkah 6: Identitas channel musik

Tema channel: musik. Muse menyiapkan pilihan, pengguna memilih:

- Nama channel dan handle, periksa ketersediaan handle sebisa
  mungkin dari akun yang sudah login.
- Foto profil, beberapa gaya.
- Sampul atau banner.
- Bio dan deskripsi channel, beberapa versi.
- Kategori, bahasa, negara, setelan upload bawaan termasuk pola
  deskripsi berisi daftar lagu dan Timestamp.

Belum ada yang dipasang atau dibuat sebelum pengguna memilih. Pengguna boleh
minta pilihan diubah.

## Langkah 7: Buat channel YouTube

Buat channel dengan identitas pilihan pengguna, di email channel musik
yang berbeda dari channel utama. OAuth dan API tidak bisa membuat
channel, jadi langkah ini lewat browser dengan login tersimpan.
Sesudah jadi, laporkan nama dan handle channel-nya.

## Langkah 8: Sambungkan OAuth Drive dan YouTube

Tanya dulu: pengguna sudah punya client_id dan client_secret, atau belum.

- Sudah punya: pengguna masukkan lewat formulir aman. Simpan sebagai
  berkas JSON lokal izin 600 di folder rahasia di luar zip, jangan
  ditampilkan.
- Belum punya: tampilkan tutorial bergambar detail di
  references/tutorial-oauth.md, pandu satu tahap per pesan sampai
  client_id dan client_secret siap, lalu kembali ke jalur input.

Sesudah data siap:

1. Buat link persetujuan: `python3 scripts/google_oauth.py auth-url`
2. Pengguna buka link, login, setujui sendiri.
3. Browser diarahkan ke alamat 127.0.0.1 berisi kode. Pengguna tempel
   alamat lengkap itu balik.
4. Tukar kode: `python3 scripts/google_oauth.py exchange "<tempelan>"`
5. Verifikasi: `python3 scripts/google_oauth.py verify`

Scope terkunci: Drive akses penuh khusus akun stok, YouTube upload
dan readonly. Aturan skill tetap mengunci Muse ke folder Video
Footage di Drive, Drive hanya gudang stok footage.

Sesudah tersambung, tetapkan folder Video Footage di Drive stok,
lalu unduh stoknya ke lokal:

```bash
python3 scripts/drive_footage.py --folder-drive "Video Footage" --ke youtube-musik/footage
```

Catatan jujur: selama aplikasi OAuth berstatus Testing di Google
Cloud, refresh token kedaluwarsa sekitar 7 hari. Bila sambungan
putus, ulangi langkah persetujuan dengan link baru.

## Langkah 9: Tiga fitur langsung

Sesudah Drive dan YouTube tersambung, langsung tawarkan tiga fitur.
Tidak ada uji satu lagu dulu.

1. Single Link: pengguna kirim satu link video. Tampilkan judul, durasi,
   views, tanggal upload, lalu unduh Paket Lagu sesudah pengguna setuju.
2. Channel/Playlist: pengguna kirim link channel atau playlist. Tampilkan
   daftar video lengkap dengan judul, durasi, views, tanggal upload.
   pengguna pilih satu, beberapa, atau semua yang memenuhi syarat. Baru
   unduh yang dipilih.
3. Banyak Link: pengguna kirim banyak link sekaligus. Tampilkan data tiap
   video, lalu unduh satu per satu dengan jeda wajar.

Skripnya:

```bash
python3 scripts/ytmp3.py daftar "<link channel atau playlist>" --maks 30
python3 scripts/ytmp3.py unduh "<link video>" --ke youtube-musik/paket-lagu
python3 scripts/ytmp3.py unduh-banyak daftar-link.txt --ke youtube-musik/paket-lagu
```

## Langkah 10: Paket Lagu lengkap, album dipecah per lagu

Paket Lagu per video berisi lagu.mp3, thumbnail.jpg referensi,
judul.txt, deskripsi.txt lengkap, timestamp.txt, dan data.json
(judul, channel, tanggal upload, durasi, views, tags, chapters).

Sesudah turun, pecah album per lagu:

```bash
python3 scripts/pecah_lagu.py youtube-musik/paket-lagu/<folder-album>
```

Batas lagu dari chapters, cadangan timestamp.txt, cadangan terakhir
deteksi jeda senyap. Pecahan tersimpan di subfolder pecahan dengan
nomor dan judul lagu. Daftar lagu siap terpecah ada di
daftar-lagu.json.

Lagu dobel ditandai di daftar itu plus note pemberitahuan untuk
tindakan pengguna: dihapus, disimpan, atau dipakai salah satu. Tidak
dihapus otomatis. Laporkan note itu ke pengguna.

## Langkah 11: Persiapan, apa adanya atau cover Yue

Sesudah Paket Lagu lengkap, tanya pengguna: lagunya dipakai apa adanya,
atau dibuatkan cover Yue.

Jalur apa adanya: Yue tidak disentuh sama sekali. Langsung ke
pilihan persiapan di bawah.

Jalur cover Yue:

1. Tampilkan daftar lagu yang sudah siap terpecah, judul dan durasi.
   pengguna pilih satu atau beberapa. Jangan mengunggah MP3 album utuh.
2. Tanyakan genre dan suaranya bila belum disebut, misalnya akustik
   vokal wanita lembut, pop vokal pria, dangdut koplo. Setting cover
   banyak pilihan, catat pilihan pengguna.
3. Cek buku catatan akun Yue:
   `python3 scripts/yue_catatan.py akun-daftar`
   Pakai akun yang jatah Cover-nya masih ada. Bila semua habis,
   daftarkan akun berikutnya memakai alamat temp mail nomor urut
   selanjutnya:
   `python3 scripts/yue_catatan.py akun-baru --domain <domain temp mail>`
   Kata sandi baru khusus akun itu lewat formulir aman. Jangan
   memilih login tersimpan akun lama, itu yang membuat pendaftaran
   tertahan kemarin. Bila situs meminta verifikasi email, berhenti
   dan minta tautan verifikasinya dari pengguna, jangan mencari sendiri.
4. Upload lagu pilihan ke AI cover studio di yue.noizai.net, lirik
   dikenali otomatis, isi deskripsi cover sesuai genre dan vokal
   pilihan pengguna, satu kali generate. Tanpa pembayaran.
5. Unduh dua versi hasilnya ke youtube-musik/cover-yue dengan nama
   membawa genre dan vokal, misalnya
   kita-lewati-berdua-cover-akustik-vokal-wanita-v1.mp3 dan v2.
   Dua versi itu bukan dobel.
6. Catat hasil dan jatah habis:
   `python3 scripts/yue_catatan.py cover-catat --lagu "..." --genre ... --vokal "..." --deskripsi "..." --berkas-hasil ... --akun ...`
   `python3 scripts/yue_catatan.py akun-jatah --email ... --cover 0`
7. Ingatkan batas lisensi cover sebelum lanjut render atau upload.

Pilihan persiapan sesudah sumber lagu jelas:

- Berapa lagu yang dipakai supaya tidak sama persis album aslinya,
  urutan tetap atau diacak, lagu dobel ditangani sesuai note.
- Thumbnail dibuat ulang sendiri, lencana jumlah lagu sesuai isi.
- Footage dari stok lokal youtube-musik/footage, tema apa pun yang
  pengguna stok: motor, mobil, jalan kaki, hujan, kota malam, alam.
- Judul, deskripsi berisi daftar lagu dan Timestamp.
- Jadwal upload: langsung, terjadwal, atau simpan dulu.

## Langkah 12: Render lokal dan upload terjadwal

Render dari footage lokal, potongan acak disambung fade, judul lagu
di atas, tanpa spektrum:

```bash
python3 scripts/render_batch.py --album youtube-musik/paket-lagu/<folder-album> --maks-lagu 10 --footage youtube-musik/footage --judul "Judul Video" --keluar youtube-musik/hasil-render/video.mp4
python3 scripts/render_batch.py --lagu <satu mp3> --footage youtube-musik/footage --judul "Judul Lagu" --keluar youtube-musik/hasil-render/video.mp4
```

Hasil masuk youtube-musik/hasil-render beserta berkas Timestamp
album. Pengguna periksa dulu. Sesudah pengguna setuju, upload terjadwal:

```bash
python3 scripts/youtube_upload.py youtube-musik/hasil-render/video.mp4 --judul "Judul" --deskripsi-file deskripsi.txt --thumbnail youtube-musik/thumbnail/thumb.jpg --jadwal 2026-12-20T19:00:00+07:00
```

## Perintah langsung kapan pun

Sesudah instalasi, perintah ini bisa jalan tanpa mengulang alur:

- Download stok footage terbaru: cek folder Video Footage di Drive,
  unduh hanya yang baru atau berubah ke youtube-musik/footage, lapor
  berapa yang baru masuk dan total stok lokal.
  `python3 scripts/drive_footage.py --folder-drive "Video Footage" --ke youtube-musik/footage`
- Buat cover lagu: tampilkan daftar lagu siap terpecah dari Paket
  Lagu lokal, atau terima link dan berkas dari pengguna. Tanyakan genre
  dan vokal bila belum disebut. Proses dan pencatatan sama seperti
  langkah 11 jalur cover. Sesudah selesai tanya mau lanjut render
  atau disimpan dulu.
- Daftar cover: `python3 scripts/yue_catatan.py cover-daftar`
  menampilkan lagu, genre, vokal, dan berkas tiap hasil cover.
- Pecah album: `python3 scripts/pecah_lagu.py <folder Paket Lagu>`
- Render dan upload: sama seperti langkah 12, upload tetap menunggu
  pemeriksaan dan persetujuan pengguna.

## Berkas di paket ini

- SKILL.md: berkas ini.
- README.md: cara pasang singkat untuk pengguna.
- scripts/ytmp3.py: daftar video dan unduh Paket Lagu.
- scripts/pecah_lagu.py: pecah album per lagu, tandai dobel.
- scripts/render_batch.py: render footage lokal tanpa spektrum.
- scripts/google_oauth.py: OAuth Drive dan YouTube sisi server.
- scripts/drive_footage.py: unduh stok footage Drive yang baru saja.
- scripts/yue_catatan.py: buku catatan akun Yue dan hasil cover.
- scripts/youtube_upload.py: upload dan jadwal tayang.
- scripts/umum.py: fungsi bersama.
- references/tutorial-oauth.md: tutorial OAuth bergambar detail.
- templates/pengaturan.contoh.json: contoh berkas pengaturan.
