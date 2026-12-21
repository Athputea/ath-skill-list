---
name: ath-map
description: Video peta ATH, rasio 9:16 atau 16:9 ditanyakan sebelum render, dua format geografi bebas durasi dan Made in Country daftar perusahaan. Pakai saat pengguna minta video peta negara, fakta geografi, atau daftar perusahaan dari satu negara.
---

# ATH Map

Skill peta versi ATH. Video jadi tidak membawa nama siapa pun selain
channel pengguna. Dua format, mesin render bisa sama, isi dan alur beda:

1. **Geografi**: fakta negara atau wilayah di atas peta. Durasi
   bebas mengikuti isi, Muse usulkan per topik, pengguna putuskan.
   Jangan disamakan 60 detik dengan tema lain.
2. **Made in Country**: daftar perusahaan dari satu negara di atas
   peta. Jumlah perusahaan per video belum dikunci, tanya pengguna saat
   produksi.

Mesin render peta disiapkan lokal di komputer Muse yang menjalankan
skill ini. Repo ini berisi alur dan aturan ATH, bukan mesin pihak
lain.

## Aturan naskah

- Satu fakta utama, ditambah fakta pendamping yang selaras.
  Tawarkan fakta pendamping sebagai pilihan, pengguna boleh menggabungkan
  lebih dari satu.
- Rangkai fakta berantai sebab-akibat, misalnya jarak ke luas
  wilayah ke jumlah penduduk ke kepadatan penduduk sebagai titik
  seru.
- Penutup sisi baik dan sisi buruk ditulis langsung sebagai
  kalimat, tanpa kata "Positifnya" dan tanpa kata "Negatifnya",
  lalu pertanyaan pemancing komentar.
- Tempo suara normal. Durasi dikejar dengan naskah lebih panjang,
  bukan memperlambat narasi atau jeda panjang.
- Caption kata kunci per adegan boleh, selama bahasa nyambung.
  Subtitle kata per kata tidak wajib.
- Angka dan klaim wajib dicek fakta dan cocok antara naskah,
  caption, dan thumbnail.

## Alur produksi

1. Kasih 10 pilihan ide negara atau topik. Pengguna pilih nomor atau
   kasih ide sendiri, lalu pilih fakta pendamping yang mau digabung.
2. Tanya bahasa produksi dan rasio 9:16 atau 16:9 sebelum
   render; komposisi peta, caption, dan thumbnail menyesuaikan
   rasio sejak awal, bukan dipotong sesudah jadi. Usulkan durasi
   mengikuti isi, pengguna putuskan.
3. Tulis naskah fakta berantai, tunjukkan ke pengguna, tunggu setuju.
4. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
5. Sesudah voiceover jadi, buat pratinjau frame pembuka untuk
   dinilai pengguna sebelum render penuh.
6. Thumbnail kreatif dan variatif per topik, tidak satu pola untuk
   semua video. Satu pola yang disetujui: daratan negara sorotan
   diisi pola benderanya mengikuti bentuk wilayah, judul besar
   tetap terlihat. Pola lain bergantian supaya tidak monoton.
7. Render sesuai rasio pilihan pengguna, penuh 30 fps asli, tanpa
   frame blending, walau lebih lama. Fps rendah hanya bila pengguna
   bilang uji coba. Periksa zoom halus, label terbaca, panah dan jarak sesuai
   angka naskah.
8. Paket upload disiapkan atau serahkan ke skill multiplatform.
9. Catat negara dan fakta terpakai di catatan produksi lokal.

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

- Render final standar 30 fps penuh; fps rendah hanya uji coba
  atas perintah pengguna.
- Rasio 9:16 atau 16:9 wajib ditanyakan sebelum render.
- Voiceover wajib Google AI Studio; Piper/edge-tts dilarang
  menggantikan diam-diam.
- Tanpa kata "Positifnya" dan "Negatifnya" di narasi.
- Pratinjau frame awal sesudah voiceover wajib sebelum render penuh.
- Thumbnail variatif, jangan pola sama terus.
