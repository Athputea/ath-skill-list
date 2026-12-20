---
name: konten-animasi
description: Video animasi vertikal 9:16 durasi 60 detik dengan gaya visual nomor 1-29 dari tiga gambar referensi. Pakai saat Buu minta konten animasi, video animasi fakta, cerita, atau penjelasan bergaya tertentu.
---

# Konten Animasi ATH

Standar 9:16, durasi 60 detik. Gaya visual dipilih Buu dengan nomor
1 sampai 29 dari tiga lembar referensi besar di folder
`referensi-gaya/`:

- `contoh-gaya-animasi-referensi-1.png`
- `contoh-gaya-animasi-referensi-2.png`
- `contoh-gaya-animasi-referensi-3.png`

Tunjukkan lembar referensinya ke Buu supaya Buu memilih nomor,
jangan memilih gaya sendiri.

## Alur produksi

1. Tanya jenis naskah dan topik. Kasih 10 pilihan ide. Buu pilih
   nomor atau kasih ide sendiri.
2. Tanya bahasa produksi dan rasio bila Buu mau selain 9:16.
3. Buu pilih gaya nomor 1-29 dari gambar referensi.
4. Tulis naskah 60 detik, cek fakta tiap klaim, tunjukkan ke Buu
   beserta sumber ceknya. Tunggu setuju.
5. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
6. Pratinjau frame per adegan dalam gaya terpilih, Buu nilai
   sebelum render penuh.
7. Render penuh 9:16. Periksa durasi, sinkron suara, teks terbaca,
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
  suasana pagi desa, dan jalan taman sinematik. Bila Buu mau
  memakainya, Muse menyiapkan prompt-nya dalam kotak kode dan
  Buu yang menjalankan di layanan pilihannya; hasil generate
  jangan diklaim buatan mesin lokal.
- Prompt affiliate tidak masuk skill ini.

## Aturan bersama skill ATH

1. Bahasa dipilih Buu saat produksi, jangan diasumsikan.
2. Produksi mulai dari 10 pilihan ide. Buu pilih nomor atau kasih
   ide sendiri. Jangan langsung render sebelum Buu memilih.
3. Komentar atau masukan perubahan dari Buu artinya bahas dulu.
   Kerjakan sesudah pembahasan beres dan Buu memberi perintah buat
   yang jelas. Ikuti instruksi spesifik Buu apa adanya dulu.
4. Catatan produksi (topik, gaya, manuver yang sudah terpakai)
   disimpan lokal di komputer Muse yang menjalankan skill ini,
   bukan di repo.
5. Voiceover: utama Google AI Studio Speech Playground lewat login
   browser, tanpa API key. Piper dan edge-tts hanya cadangan karena
   dinilai terlalu kaku. Bila API, Gemini saja. Sebelum voiceover
   penuh, tanya suara pria atau wanita per use case, putarkan contoh
   dari folder katalog-suara, Buu setujui dulu baru generate penuh.
6. Tidak ada rahasia di repo atau zip: kata sandi, token, dan
   client_secret masuk lewat formulir aman Muse ke Secure Vault,
   tidak pernah lewat chat atau berkas biasa.
7. Prompt yang akan disalin Buu ditulis dalam kotak kode.
8. Upload hanya sesudah Buu memeriksa hasil dan menyetujui.

## Aturan keras khusus

- Standar 9:16 dan 60 detik. Ubah hanya bila Buu perintah.
- Gaya wajib dari nomor referensi pilihan Buu, konsisten satu video.
- Klaim fakta wajib dicek sebelum naskah disetujui. Angka di video
  dan caption wajib cocok dengan hasil cek.
- Mesin render disiapkan lokal. Repo ini berisi alur, aturan, dan
  gambar referensi gaya versi ATH.
