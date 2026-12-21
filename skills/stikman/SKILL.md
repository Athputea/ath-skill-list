---
name: stikman
description: Video stikman satu skill empat format (uang, komedi, VS, cerita). Tiga format pertama standar 60 detik, format cerita durasi mengikuti isi. Pakai saat pengguna minta video stikman atau cerita stikman. Wajib tanya format, kategori cerita bila format cerita, dan rasio 9:16 atau 16:9 dulu sebelum produksi.
---

# Stikman ATH

Satu skill, empat format. Uang, komedi, dan VS standar 60 detik.
Format cerita durasinya mengikuti isi dan keinginan pengguna, tidak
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
4. **Cerita**: cerita bertokoh stikman, latar dan gaya bebas.
   Karena ceritanya luas, tanya kategori awalan dulu sebelum
   memberi 10 pilihan rekomendasi cerita:
   - mitos dan legenda
   - cerita rakyat
   - sejarah
   - misteri
   - horor ringan
   - kehidupan desa dan nelayan
   - fantasi petualangan
   - fakta unik jadi cerita
   - bebas, pengguna tentukan sendiri arahnya
   Sesudah kategori dipilih, Muse memberi 10 pilihan ide sesuai
   kategori itu dan pengguna memilih nomornya, atau pengguna menentukan
   cerita sendiri langsung. Durasi mengikuti isi cerita dan
   keinginan pengguna. Untuk mitos, cerita rakyat, dan sejarah wajib
   cek sumbernya; legenda disebut legenda, fakta sejarah tidak
   dikarang.

## Gaya

- Gaya visual dan latar boleh diusulkan Muse sebagai pilihan,
  pengguna yang memutuskan. Jangan mengunci satu gaya untuk semua
  video.

## Prompt membuat cerita stikman

Pakai prompt ini sebagai pegangan saat pengguna minta dibuatkan cerita
stikman, atau sesuaikan isinya dengan perintah pengguna:

```text
Buat video cerita stikman dengan mesin kode lokal. Tanya dulu
formatnya: uang, komedi, VS, atau cerita. Jangan memilih
sendiri. Bila format cerita, tanya kategori awalan dulu: mitos
dan legenda, cerita rakyat, sejarah, misteri, horor ringan,
kehidupan desa dan nelayan, fantasi petualangan, fakta unik
jadi cerita, atau bebas saya tentukan sendiri. Sesudah kategori
dipilih, beri 10 pilihan rekomendasi cerita sesuai kategori itu,
saya pilih nomornya, atau saya tentukan cerita sendiri. Tanya
bahasa produksi dan rasio 9:16 atau 16:9 sebelum render;
komposisi, caption, dan thumbnail menyesuaikan rasio sejak
awal, bukan dipotong sesudah jadi. Mitos, cerita rakyat, dan
sejarah wajib cek sumber, legenda disebut legenda. Sebelum
render, tunjukkan alur detail per babak: judul kerja, perkiraan
detik tiap babak, kejadian visual, baris voiceover, teks layar,
penutup/CTA, dan rencana thumbnail. Render hanya sesudah saya
bilang buat. Voiceover wajib Google AI Studio lewat login
browser, contoh suara dari katalog disetujui dulu. Jangan pakai
Piper atau edge-tts sebagai pengganti diam-diam; cadangan uji
hanya bila dinyatakan terang dan saya setujui. Durasi format
cerita mengikuti isi. Render fps rendah hanya bila saya bilang
uji coba.
```

Alur detail wajib sebelum render untuk format cerita: judul
kerja, babak per babak dengan perkiraan detik, kejadian visual,
baris voiceover, teks layar, penutup/CTA, dan rencana thumbnail.
Tunjukkan ke pengguna, render hanya sesudah pengguna bilang buat.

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

1. Tanya pengguna mau format apa dan topik apa. Jangan memilih sendiri
   dan jangan langsung render. Bila format cerita, tanya kategori
   awalan dulu: mitos dan legenda, cerita rakyat, sejarah,
   misteri, horor ringan, kehidupan desa dan nelayan, fantasi
   petualangan, fakta unik jadi cerita, atau bebas pengguna tentukan
   sendiri.
2. Kasih 10 pilihan ide untuk format dan kategori pilihan pengguna.
   pengguna pilih nomor atau kasih ide/cerita sendiri.
3. Tanya bahasa produksi dan rasio 9:16 atau 16:9 sebelum
   render. Komposisi, caption, dan thumbnail menyesuaikan rasio
   sejak awal, bukan dipotong sesudah jadi.
4. Tulis naskah: hook di 3 detik pertama, isi per babak, penutup
   dengan pertanyaan atau CTA satu saja. Uang, komedi, dan VS
   60 detik; cerita mengikuti isi. Untuk cerita, alur detail per
   babak wajib ditunjukkan dulu. Tunggu pengguna setuju.
5. Rencana adegan per babak ditunjukkan, pengguna setujui.
6. Voiceover sesuai aturan bersama, contoh suara disetujui dulu.
7. Pratinjau frame kunci ditunjukkan sebelum render penuh.
8. Render sesuai rasio pilihan pengguna (9:16 atau 16:9) dan durasi
   formatnya. Periksa hasil: durasi, suara
   sinkron, teks terbaca, tidak ada frame rusak.
9. Paket upload disiapkan (judul, caption, hashtag) atau serahkan
   ke skill multiplatform bila pengguna mau posting ke beberapa platform.
10. Catat topik terpakai di catatan produksi lokal.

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
5. Voiceover produksi wajib Google AI Studio Speech Playground
   lewat login browser, tanpa API key. Piper dan edge-tts dilarang
   dipakai sebagai pengganti diam-diam karena dinilai terlalu
   kaku. Kalau browser tidak bisa dibuka, berhenti dan lapor ke
   pengguna. Cadangan hanya boleh bila pengguna menyetujui khusus untuk
   produksi itu, dan hasilnya wajib dilabeli uji voiceover
   cadangan. Bila API, Gemini saja. Sebelum voiceover penuh, tanya
   suara pria atau wanita per use case, putarkan contoh dari
   folder katalog-suara, pengguna setujui dulu baru generate penuh.
6. Tidak ada rahasia di repo atau zip: kata sandi, token, dan
   client_secret masuk lewat formulir aman Muse ke Secure Vault,
   tidak pernah lewat chat atau berkas biasa.
7. Prompt yang akan disalin pengguna ditulis dalam kotak kode.
8. Upload hanya sesudah pengguna memeriksa hasil dan menyetujui.

## Aturan keras khusus

- Durasi uang, komedi, dan VS terkunci 60 detik. Format cerita
  durasi mengikuti isi dan keinginan pengguna.
- Render uji boleh fps rendah hanya bila pengguna bilang uji coba.
  Tanpa perintah itu, jangan menurunkan fps sendiri.
- Wajib tanya format dan topik dulu; format cerita wajib tanya
  kategori awalan sebelum 10 pilihan rekomendasi. Produksi tanpa
  bertanya adalah kesalahan.
- Wajib tanya rasio 9:16 atau 16:9 sebelum render.
- Mesin render disiapkan lokal di komputer Muse yang menjalankan
  skill ini. Repo ini berisi alur dan aturan versi ATH.
