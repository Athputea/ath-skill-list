---
name: stikman
description: Video stikman vertikal, satu skill empat format (uang, komedi, VS, cerita). Tiga format pertama standar 60 detik, format cerita durasi mengikuti isi. Pakai saat Buu minta video stikman atau cerita stikman. Wajib tanya format dan topik dulu sebelum produksi.
---

# Stikman ATH

Satu skill, empat format. Uang, komedi, dan VS standar 60 detik.
Format cerita durasinya mengikuti isi dan keinginan Buu, tidak
dikunci 60 detik dan tidak disamakan dengan tema lain.

## Format

1. **Uang**: cerita atau pelajaran uang dengan tokoh stikman,
   misalnya menabung lawan boros, aset lawan gaya hidup.
2. **Komedi**: sketsa lucu stikman. Format aslinya pendek 10-15
   detik, di sini diperpanjang jadi 60 detik dengan beberapa babak
   lelucon yang nyambung, bukan satu lelucon diulang.
3. **VS**: perbandingan dua atau tiga hal yang bertanding visual,
   misalnya bakat lawan kerja keras lawan konsistensi. Topik bebas,
   tidak hanya uang.
4. **Cerita**: cerita bebas bertokoh stikman, latar dan gaya bebas.
   Cerita ditentukan Buu langsung, atau Muse memberi 10 pilihan
   ide dan Buu memilih nomornya. Durasi mengikuti isi cerita dan
   keinginan Buu.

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

## Prompt membuat cerita stikman

Pakai prompt ini sebagai pegangan saat Buu minta dibuatkan cerita
stikman, atau sesuaikan isinya dengan perintah Buu:

```text
Buat video cerita stikman vertikal 9:16 dengan mesin kode lokal.
Tanya dulu format dan topiknya, jangan memilih sendiri. Cerita
ditentukan saya langsung, atau kamu beri 10 pilihan ide dan saya
pilih nomornya. Bahasa produksi tanya dulu. Sebelum render,
tunjukkan alur detail per babak: judul kerja, perkiraan detik
tiap babak, kejadian visual, baris voiceover, teks layar,
penutup/CTA, dan rencana thumbnail. Render hanya sesudah saya
bilang buat. Voiceover wajib Google AI Studio lewat login
browser, contoh suara dari katalog disetujui dulu. Jangan pakai
Piper atau edge-tts sebagai pengganti diam-diam; kalau browser
tidak bisa dibuka, berhenti dan lapor. Durasi format cerita
mengikuti isi. Render fps rendah hanya bila saya bilang uji coba.
```

Alur detail wajib sebelum render untuk format cerita: judul
kerja, babak per babak dengan perkiraan detik, kejadian visual,
baris voiceover, teks layar, penutup/CTA, dan rencana thumbnail.
Tunjukkan ke Buu, render hanya sesudah Buu bilang buat.

## Batasan mesin

- Latar flat vector sederhana: pantai, desa, kota, ruangan, luar
  angkasa dan latar sederhana lain bisa digambar; tekstur foto
  dan detail realistis tidak bisa.
- Karakter stikman garis: gerakan dasar seperti berjalan, berlari,
  melambai, jatuh, dan menunjuk bisa; ekspresi wajah detail dan
  gerakan halus seperti manusia asli tidak bisa.
- Efek sederhana bisa: ombak, bintang berkelip, hujan, api kecil.
  Ledakan realistis, air muncrat detail, dan asap tebal lemah.
- Teks dan caption huruf besar jelas terbaca.
- Kekuatan format ini di naskah dan voiceover, bukan realisme
  gambar. Ceritanya bisa luas selama visualnya sederhana.

## Alur produksi

1. Tanya Buu mau format apa dan topik apa. Jangan memilih sendiri
   dan jangan langsung render.
2. Kasih 10 pilihan ide untuk format pilihan Buu. Buu pilih nomor
   atau kasih ide sendiri.
3. Tanya bahasa produksi.
4. Tulis naskah: hook di 3 detik pertama, isi per babak, penutup
   dengan pertanyaan atau CTA satu saja. Uang, komedi, dan VS
   60 detik; cerita mengikuti isi. Untuk cerita, alur detail per
   babak wajib ditunjukkan dulu. Tunggu Buu setuju.
5. Rencana adegan per babak ditunjukkan, Buu setujui.
6. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
7. Pratinjau frame kunci ditunjukkan sebelum render penuh.
8. Render vertikal 9:16 sesuai durasi formatnya. Periksa hasil: durasi, suara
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
5. Voiceover produksi wajib Google AI Studio Speech Playground
   lewat login browser, tanpa API key. Piper dan edge-tts dilarang
   dipakai sebagai pengganti diam-diam karena dinilai terlalu
   kaku. Kalau browser tidak bisa dibuka, berhenti dan lapor ke
   Buu. Cadangan hanya boleh bila Buu menyetujui khusus untuk
   produksi itu, dan hasilnya wajib dilabeli uji voiceover
   cadangan. Bila API, Gemini saja. Sebelum voiceover penuh, tanya
   suara pria atau wanita per use case, putarkan contoh dari
   folder katalog-suara, Buu setujui dulu baru generate penuh.
6. Tidak ada rahasia di repo atau zip: kata sandi, token, dan
   client_secret masuk lewat formulir aman Muse ke Secure Vault,
   tidak pernah lewat chat atau berkas biasa.
7. Prompt yang akan disalin Buu ditulis dalam kotak kode.
8. Upload hanya sesudah Buu memeriksa hasil dan menyetujui.

## Aturan keras khusus

- Durasi uang, komedi, dan VS terkunci 60 detik. Format cerita
  durasi mengikuti isi dan keinginan Buu.
- Render uji boleh fps rendah hanya bila Buu bilang uji coba.
  Tanpa perintah itu, jangan menurunkan fps sendiri.
- Wajib tanya format dan topik dulu. Produksi tanpa bertanya adalah
  kesalahan.
- Mesin render disiapkan lokal di komputer Muse yang menjalankan
  skill ini. Repo ini berisi alur dan aturan versi ATH.
