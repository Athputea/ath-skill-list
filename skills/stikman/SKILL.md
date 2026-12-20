---
name: stikman
description: Video stikman vertikal 60 detik, satu skill tiga format (uang, komedi, VS). Pakai saat Buu minta video stikman, cerita uang stikman, sketsa komedi stikman, atau perbandingan VS stikman. Wajib tanya format dan topik dulu sebelum produksi.
---

# Stikman ATH

Satu skill, tiga format. Standar durasi 60 detik untuk semua format,
tidak disamakan dengan tema lain di luar skill ini.

## Format

1. **Uang**: cerita atau pelajaran uang dengan tokoh stikman,
   misalnya menabung lawan boros, aset lawan gaya hidup.
2. **Komedi**: sketsa lucu stikman. Format aslinya pendek 10-15
   detik, di sini diperpanjang jadi 60 detik dengan beberapa babak
   lelucon yang nyambung, bukan satu lelucon diulang.
3. **VS**: perbandingan dua atau tiga hal yang bertanding visual,
   misalnya bakat lawan kerja keras lawan konsistensi. Topik bebas,
   tidak hanya uang.

## Gaya dan contoh adegan

- **Pantai malam**: stikman gambar tangan 2D di tepi pantai malam,
  bulan besar, ombak pelan, pasir gelap, satu pohon atau perahu
  sebagai siluet pendamping. Versi aslinya tanpa voiceover dan
  tanpa musik, teks di layar sebagai pengganti cerita. Di skill
  ini gaya itu dipakai sebagai bahan visual untuk format mana pun:
  mesin kode ATH menggambar latar, bulan, dan ombak, tokoh
  stikman bergerak di atasnya. Bila Buu mau tanpa suara, durasi
  mengikuti adegan; bila masuk format 60 detik, voiceover dan
  aturan format tetap berlaku. Teks placeholder jangan sampai
  ikut ter-render, ganti dengan teks cerita yang disetujui.
- Gaya lain boleh diusulkan Muse sebagai pilihan, Buu yang
  memutuskan. Jangan mengunci satu gaya untuk semua video.

## Alur produksi

1. Tanya Buu mau format apa dan topik apa. Jangan memilih sendiri
   dan jangan langsung render.
2. Kasih 10 pilihan ide untuk format pilihan Buu. Buu pilih nomor
   atau kasih ide sendiri.
3. Tanya bahasa produksi.
4. Tulis naskah 60 detik: hook di 3 detik pertama, isi per babak,
   penutup dengan pertanyaan atau CTA satu saja. Tunjukkan ke Buu,
   tunggu setuju.
5. Rencana adegan per babak ditunjukkan, Buu setujui.
6. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
7. Pratinjau frame kunci ditunjukkan sebelum render penuh.
8. Render vertikal 9:16, 60 detik. Periksa hasil: durasi, suara
   sinkron, teks terbaca, tidak ada frame rusak.
9. Paket upload disiapkan (judul, caption, hashtag) atau serahkan
   ke skill multiplatform bila Buu mau posting ke beberapa platform.
10. Catat topik terpakai di catatan produksi lokal.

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

- Durasi standar terkunci 60 detik semua format. Ubah hanya bila
  Buu perintah.
- Wajib tanya format dan topik dulu. Produksi tanpa bertanya adalah
  kesalahan.
- Mesin render disiapkan lokal di komputer Muse yang menjalankan
  skill ini. Repo ini berisi alur dan aturan versi ATH.
