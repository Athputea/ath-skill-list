---
name: konten-animasi
description: Video animasi durasi 60 detik, rasio 9:16 atau 16:9 ditanyakan sebelum render, dengan gaya visual nomor 1-29 dari tiga gambar referensi. Pakai saat pengguna minta konten animasi, video animasi fakta, cerita, atau penjelasan bergaya tertentu.
---

# Konten Animasi ATH

Durasi 60 detik. Rasio wajib ditanyakan sebelum render: 9:16
atau 16:9; komposisi, caption, dan thumbnail menyesuaikan
rasio sejak awal, bukan dipotong sesudah jadi. Gaya visual dipilih pengguna dengan nomor
1 sampai 29 dari tiga lembar referensi besar di folder
`referensi-gaya/`:

- `contoh-gaya-animasi-referensi-1.png`
- `contoh-gaya-animasi-referensi-2.png`
- `contoh-gaya-animasi-referensi-3.png`

Tunjukkan lembar referensinya ke pengguna supaya pengguna memilih nomor,
jangan memilih gaya sendiri.

## Alur produksi

1. Tanya jenis naskah dan topik. Kasih 10 pilihan ide. Pengguna pilih
   nomor atau kasih ide sendiri.
2. Tanya bahasa produksi dan rasio 9:16 atau 16:9 sebelum
   render.
3. Pengguna pilih gaya nomor 1-29 dari gambar referensi.
4. Tulis naskah 60 detik, cek fakta tiap klaim, tunjukkan ke pengguna
   beserta sumber ceknya. Tunggu setuju.
5. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
6. Pratinjau frame per adegan dalam gaya terpilih, pengguna nilai
   sebelum render penuh.
7. Render penuh sesuai rasio pilihan pengguna, fps penuh; fps rendah
   hanya bila pengguna bilang uji coba. Periksa durasi, sinkron suara, teks terbaca,
   gaya konsisten antaradegan.
8. Paket upload disiapkan atau serahkan ke skill multiplatform.
9. Catat gaya dan topik terpakai di catatan produksi lokal.

## Referensi gaya dan prompt

- **Explainer motion graphics 2D**: satu judul dan durasi jadi
  rangkaian klip pendek flat vector, tanpa teks, logo, dan
  watermark di gambar. Di skill ini pola itu diterjemahkan ke
  mesin kode lokal: adegan flat per poin naskah, teks hanya dari
  caption yang disetujui, bukan bawaan gambar.
- Prompt berikut hanya referensi gaya untuk generator video atau
  gambar di luar Muse, bukan janji render lokal: drama series
  per adegan 10 detik, motion control mengganti karakter dari
  video referensi, foto jadul gaya 1980-an, mukbang sinematik,
  suasana pagi desa, dan jalan taman sinematik. Bila pengguna mau
  memakainya, Muse menyiapkan prompt-nya dalam kotak kode dan
  pengguna yang menjalankan di layanan pilihannya; hasil generate
  jangan diklaim buatan mesin lokal.
- Prompt affiliate tidak masuk skill ini.

## Aturan bersama skill ATH

1. Bahasa dipilih pengguna saat produksi, jangan diasumsikan.
2. Produksi mulai dari 10 pilihan ide. Pengguna pilih nomor atau kasih
   ide sendiri. Jangan langsung render sebelum pengguna memilih.
3. Komentar atau masukan perubahan dari pengguna artinya bahas dulu.
   Kerjakan sesudah pembahasan beres dan pengguna memberi perintah buat
   yang jelas. Ikuti instruksi spesifik pengguna apa adanya dulu.
4. Catatan produksi (topik, gaya, manuver yang sudah terpakai)
   disimpan lokal di komputer Muse yang menjalankan skill ini,
   bukan di repo.
5. Voiceover wajib Google AI Studio Speech Playground lewat login
   browser, tanpa API key, suara dipilih dari katalog-suara.
   Sebelum voiceover penuh, tanya suara pria atau wanita per use
   case, putarkan contohnya, pengguna setujui dulu baru generate penuh.
   Piper dan edge-tts dilarang menggantikan diam-diam karena
   dinilai terlalu kaku; hanya boleh sebagai cadangan uji yang
   dinyatakan terang dan disetujui pengguna, hasilnya dilabeli uji
   voiceover cadangan. Kalau browser tidak bisa dibuka, berhenti
   dan lapor. Bila API, Gemini saja.
6. Tidak ada rahasia di repo atau zip: kata sandi, token, dan
   client_secret masuk lewat formulir aman Muse ke Secure Vault,
   tidak pernah lewat chat atau berkas biasa.
7. Prompt yang akan disalin pengguna ditulis dalam kotak kode.
8. Upload hanya sesudah pengguna memeriksa hasil dan menyetujui.

## Aturan keras khusus

- Durasi standar 60 detik. Rasio 9:16 atau 16:9 wajib
  ditanyakan sebelum render, jangan diasumsikan.
- Voiceover wajib Google AI Studio; Piper/edge-tts dilarang
  menggantikan diam-diam.
- Fps rendah hanya bila pengguna bilang uji coba.
- Gaya wajib dari nomor referensi pilihan pengguna, konsisten satu video.
- Klaim fakta wajib dicek sebelum naskah disetujui. Angka di video
  dan caption wajib cocok dengan hasil cek.
- Mesin render disiapkan lokal. Repo ini berisi alur, aturan, dan
  gambar referensi gaya versi ATH.
