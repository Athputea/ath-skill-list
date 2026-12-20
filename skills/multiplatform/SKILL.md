---
name: multiplatform
description: Satu video untuk YouTube, TikTok, dan Facebook dengan nama channel sama. Konten dibuat untuk tiga platform, upload otomatis YouTube dan Facebook Page lewat OAuth, TikTok paket siap salin diposting Buu sendiri. Pakai sesudah video utama jadi dan Buu mau posting ke beberapa platform.
---

# Multiplatform ATH

Satu video, nama channel sama di YouTube, TikTok, dan Facebook, isi
konten sama. Yang beda paket upload-nya per platform.

## Alur

1. Video utama dibuat dulu sampai jadi, dari skill produksi mana pun.
2. Sesudah video jadi, Muse tanya Buu mau posting ke platform mana
   saja. Jangan langsung membuat tiga paket.
3. Paket hanya dibuat untuk platform pilihan Buu.
4. Cek file terhadap batas platform pilihan: durasi, rasio video
   utama apa adanya (9:16 atau 16:9 pilihan Buu saat produksi,
   jangan dipotong atau diubah di tahap ini),
   audio, tidak ada watermark platform lain, teks aman dari tombol
   platform pilihan.
5. Satu halaman rencana ditunjukkan, satu persetujuan Buu untuk
   semua platform pilihan sekaligus.
6. Posting sesuai jalur tiap platform di bawah.
7. Link tayang dicatat lokal, dicek dobel supaya video yang sama
   tidak terposting dua kali di akun yang sama.

## Jalur posting

- **YouTube**: upload otomatis lewat OAuth YouTube. Kredensial masuk
  lewat formulir aman Secure Vault, tidak lewat chat.
- **Facebook**: upload otomatis lewat OAuth Facebook ke Page.
  Profil pribadi tidak didukung API, harus Page dengan nama channel
  yang sama. Aplikasi Meta dibuat sendiri oleh Muse atau Buu dalam
  mode pengembangan cukup untuk Page sendiri, tanpa App Review.
  Reels API dibatasi 3 sampai 90 detik; video di atas 90 detik
  diupload sebagai video Page biasa. Durasi konten bebas sesuai
  keinginan Buu, jangan memotong video demi batas API.
- **TikTok**: dicoret dari kebutuhan upload, bukan kebutuhan
  konten. Muse tetap menyiapkan paket konten siap salin (file,
  caption, hashtag, cover), Buu yang posting sendiri dari HP.
  Jangan menjanjikan upload otomatis TikTok.

Tanpa layanan posting berbayar. Semua jalur di atas gratis.

## Aturan caption, hashtag, hook

Hook tiga lapis di 1-3 detik pertama: frame pertama, teks layar,
kalimat pertama. Caption mengulang hook itu di baris pertama.
Satu caption satu tujuan, satu CTA saja. Caption tidak sama persis
antarplatform, tetapi fakta dan angka wajib sama dengan isi video
dan transkrip final.

### YouTube Shorts

- Judul di bawah 100 karakter, kata kunci pencarian di depan.
- Deskripsi singkat, hashtag 3-5, CTA subscribe.
- Cover dari frame pembuka.

### TikTok (paket siap salin)

- Teks hook di detik pertama, jauh dari tombol kanan dan bawah.
- Caption mulai dari frasa pencarian, bukan sapaan. Seratus sampai
  150 karakter pertama memuat kata kunci dan hook.
- Hashtag 3-5 di akhir: campuran besar, niche, spesifik.
- CTA satu: pancing komentar dengan pertanyaan gampang dijawab.
- Sound tren hanya saran di paket, Buu yang memilih di aplikasi.

### Facebook

- Caption gaya ngobrol, hook utuh di baris pertama sebelum sekitar
  120 karakter, total 100-300 karakter untuk Reels.
- Hashtag 1-3 saja, yang spesifik.
- CTA satu: pertanyaan langsung di akhir.
- Tanpa link luar di caption Reel. Judul jelas untuk penonton yang
  belum kenal channel.

## Pemeriksa otomatis

Sebelum paket ditunjukkan ke Buu, Muse cek sendiri: batas karakter,
jumlah hashtag, caption antarplatform tidak identik, angka cocok
transkrip final, tidak ada watermark platform lain, satu CTA per
caption, teks aman dari tombol. Yang gagal diperbaiki dulu, bukan
dilempar ke Buu.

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
5. Voiceover wajib Google AI Studio Speech Playground lewat login
   browser, tanpa API key, suara dipilih dari katalog-suara.
   Sebelum voiceover penuh, tanya suara pria atau wanita per use
   case, putarkan contohnya, Buu setujui dulu baru generate penuh.
   Piper dan edge-tts dilarang menggantikan diam-diam karena
   dinilai terlalu kaku; hanya boleh sebagai cadangan uji yang
   dinyatakan terang dan disetujui Buu, hasilnya dilabeli uji
   voiceover cadangan. Kalau browser tidak bisa dibuka, berhenti
   dan lapor. Bila API, Gemini saja.
6. Tidak ada rahasia di repo atau zip: kata sandi, token, dan
   client_secret masuk lewat formulir aman Muse ke Secure Vault,
   tidak pernah lewat chat atau berkas biasa.
7. Prompt yang akan disalin Buu ditulis dalam kotak kode.
8. Upload hanya sesudah Buu memeriksa hasil dan menyetujui.
