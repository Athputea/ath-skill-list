---
name: parking-tutorial
description: Video tutorial manuver parkir standar 25 detik, rasio 9:16 atau 16:9 ditanyakan sebelum render, rentang 15-35 detik. Pakai saat pengguna minta tutorial parkir, manuver mobil, atau tips parkir paralel, mundur, dan sempit.
---

# Parking Tutorial ATH

Tutorial manuver parkir singkat dan jelas. Standar durasi 25 detik,
rentang 15 sampai 35 detik mengikuti rumitnya manuver.

## Alur produksi

1. Kasih 10 pilihan ide manuver atau situasi parkir. Pengguna pilih
   nomor atau kasih ide sendiri.
2. Tanya bahasa produksi dan rasio 9:16 atau 16:9 sebelum
   render; komposisi, caption, dan thumbnail menyesuaikan
   rasio sejak awal, bukan dipotong sesudah jadi.
3. Tulis naskah: hook masalah di detik pertama, langkah manuver
   berurutan satu poin per langkah, penutup satu CTA. Tunjukkan ke
   pengguna, tunggu setuju.
4. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
   Tempo normal; durasi diatur dari panjang naskah, bukan
   memperlambat suara.
5. Visual menunjukkan posisi mobil, arah putar setir, dan titik
   acuan tiap langkah. Pratinjau frame kunci sebelum render penuh.
6. Render sesuai rasio pilihan pengguna, fps penuh; fps rendah hanya
   bila pengguna bilang uji coba. Periksa: langkah tidak tertukar, teks
   langkah terbaca, durasi dalam rentang 15-35 detik.
7. Paket upload disiapkan atau serahkan ke skill multiplatform.
8. Catat manuver terpakai di catatan produksi lokal.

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

- Standar 25 detik, rentang 15-35. Jangan dipanjangkan jadi 60
  detik menyamai tema lain.
- Satu video satu manuver. Jangan menumpuk beberapa tutorial.
- Rasio 9:16 atau 16:9 wajib ditanyakan sebelum render.
- Voiceover wajib Google AI Studio; Piper/edge-tts dilarang
  menggantikan diam-diam.
- Langkah harus benar secara berkendara. Cek urutan manuver sebelum
  render, jangan mengarang titik acuan.
