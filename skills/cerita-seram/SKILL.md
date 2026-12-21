---
name: cerita-seram
description: Video cerita seram fiksi gaya siluet hitam ala wayang, rasio 9:16 atau 16:9 ditanyakan sebelum render, satu cerita utuh dengan voiceover dan subtitle, dua babak dengan jeda menunggu voiceover. Khusus fiksi horor berlabel fiksi. Pakai saat pengguna minta cerita seram atau horor siluet.
---

# Cerita Seram ATH

Satu cerita fiksi horor utuh, berlabel fiksi. Rasio ditanyakan
sebelum render: 9:16 (1080x1920) atau 16:9 (1920x1080);
komposisi, caption/subtitle, dan thumbnail menyesuaikan rasio
sejak awal, bukan dipotong sesudah jadi. Gambar siluet
hitam ala wayang di atas latar gradasi bertekstur kertas, subtitle
di tengah bawah, narator voiceover, ambience alam sintetis dan
musik latar dari pustaka lokal bila ada. Gambar dibuat dengan kode,
tanpa generator gambar AI dan tanpa kredit.

Durasi mengikuti isi cerita dan keinginan pengguna, usulan awal 4-9
menit untuk cerita utuh. Jangan dipotong jadi 60 detik hanya
karena skill lain begitu; teaser pendek untuk Shorts/Reels hanya
bila pengguna minta.

## Dua babak

Kerja dibagi dua babak dengan jeda di tengah:

- **Babak A, cerita dan naskah.** Belum ada voiceover. Hasilnya
  naskah baca yang disetujui pengguna. Berhenti dan tunggu.
- **Babak B, produksi.** Voiceover sudah ada. Timing subtitle,
  gambar, render, suara, gabung, periksa, kirim.

Jangan melompat ke render sebelum naskah disetujui.

## Babak A: cerita

1. Tanya kategori awalan fiksi horor dulu sebelum 10 pilihan
   rekomendasi, misalnya: tempat angker fiksi, benda terkutuk,
   perjanjian, penunggu, misteri fiksi, atau bebas pengguna tentukan
   sendiri. Skill ini khusus fiksi horor berlabel fiksi; mitos
   dan legenda tidak masuk sini karena sudah jadi kategori
   format cerita di skill stikman.
2. Sesudah kategori dipilih, kasih 10 pilihan ide fiksi sesuai
   kategori itu. Tiap ide berisi judul dan satu kalimat isi.
   pengguna pilih nomor atau kasih cerita fiksi sendiri. Jangan
   mengklaim karangan sebagai kisah nyata, kesaksian, mitos,
   atau legenda.
3. Tanya bahasa voiceover dan subtitle, rasio 9:16 atau 16:9,
   target durasi mengikuti isi, handle channel yang tampil
   (boleh kosong), dan mau teaser pendek atau tidak. Bila cerita
   dari pengguna, tanya seberapa jauh boleh diubah (setia hanya
   dirapikan, dipadatkan boleh memotong dan menggabung, atau
   bebas menambah adegan). Jangan menawarkan cerita pengganti.
4. Tulis naskah tujuh bagian: pembuka yang langsung mengancam,
   latar tempat dan tokoh, tanda pertama yang tidak wajar,
   kejadian yang memburuk, puncak, akibat, penutup yang
   meninggalkan tanya. Hook di kalimat pertama, bukan basa-basi.
5. Tulis dua berkas lokal: naskah produksi (catatan adegan,
   sumber, keputusan pengguna) dan naskah baca bersih untuk voiceover
   (tanpa catatan panggung, angka ditulis seperti dibaca).
   Tunjukkan ke pengguna, tunggu setuju.

## Babak B: produksi

1. Voiceover sesuai aturan bersama: tanya pria atau wanita,
   putarkan contoh dari katalog-suara (use case Storyteller
   biasanya cocok), pengguna setujui dulu. Bila pengguna merekam sendiri
   atau memberi berkas suara, pakai berkas itu apa adanya.
2. Timing subtitle dari berkas voiceover final, bukan dari
   perkiraan naskah. Transkripsi lokal boleh memakai model
   whisper kecil yang diunduh dari sumber resmi; periksa hasil
   timing terhadap suara di beberapa titik sebelum render.
3. Adegan siluet per bagian cerita: tokoh, tempat, dan benda
   kunci digambar sebagai bentuk hitam datar, latar gradasi
   gelap bertekstur, satu sumber cahaya bulan atau lampu.
   Gerakan pelan dan hemat: geser kamera lambat, tokoh melangkah,
   kabut, ranting bergoyang. Seram dari bayangan dan jeda, bukan
   dari gerakan ramai.
4. Pratinjau frame kunci tiap bagian ditunjukkan ke pengguna sebelum
   render penuh. Periksa siluet terbaca, subtitle tidak menutup
   tokoh, teks aman dari tombol platform.
5. Render penuh sesuai rasio pilihan pengguna, fps penuh; fps rendah
   hanya bila pengguna bilang uji coba. Suara: voiceover di depan, ambience
   sintetis (angin, jangkrik, hujan) di bawahnya, musik latar
   hanya dari pustaka lokal yang hak pakainya jelas, efek
   secukupnya di titik puncak. Jangan memakai lagu atau suara
   berhak cipta tanpa izin.
6. Gabung, periksa hasil utuh: durasi, sinkron subtitle, suara
   tidak pecah, tidak ada frame rusak, akhir tidak terpotong.
7. Paket upload disiapkan atau serahkan ke skill multiplatform.
   Catat cerita terpakai di catatan produksi lokal.

## Batasan mesin

- Siluet flat vector sederhana: tokoh, tempat, dan benda kunci
  sebagai bentuk hitam datar di latar gradasi gelap. Tekstur
  foto, wajah detail, dan realisme tidak bisa.
- Gerakan pelan dan hemat: geser kamera lambat, tokoh melangkah,
  kabut, cahaya berkedip, ranting bergoyang. Gerakan halus
  seperti manusia asli dan efek realistis lemah.
- Seram dibangun dari naskah, voiceover, jeda, bayangan, dan
  ambience, bukan dari visual realistis.
- Subtitle kata kunci terbaca dan aman dari tombol platform,
  menyesuaikan rasio pilihan sejak awal.

## Spek bangun mesin render (dibangun lokal)

Mesin tidak ikut repo dan tidak menunjuk folder komputer siapa
pun. Muse yang menjalankan skill ini membangunnya lokal di
workspace-nya sendiri, sekali, lalu dipakai ulang:

- Halaman HTML berisi SVG adegan: latar gradasi + tekstur kertas
  dari noise SVG, siluet tokoh dan properti sebagai path hitam,
  subtitle sebagai teks HTML di tengah bawah.
- Chromium headless memotret halaman per frame dengan parameter
  waktu, atau canvas direkam langsung; pilih yang tersedia.
  Resolusi mengikuti rasio pilihan pengguna: 1080x1920 untuk 9:16
  atau 1920x1080 untuk 16:9, frame ditulis berurutan.
- FFmpeg merakit frame jadi video, mencampur voiceover, ambience
  hasil sintesis (noise tersaring untuk angin/hujan, osilator
  pelan untuk jangkrik), dan musik lokal bila ada.
- Timing subtitle dari transkripsi lokal berkas voiceover,
  disimpan sebagai daftar waktu per baris, dipakai halaman HTML
  untuk menampilkan subtitle yang tepat per frame.
- Struktur folder lokal per cerita: naskah, naskah baca,
  voiceover, adegan, frame, hasil akhir. Semua lokal, bukan repo.
- Uji mesin dengan render pendek 10 detik dulu dan tunjukkan
  hasilnya sebelum render cerita penuh yang memakan waktu lama.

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

- Dua babak wajib: naskah disetujui dulu, baru voiceover dan
  render. Jangan render dari naskah yang belum disetujui.
- Khusus fiksi horor berlabel fiksi. Mitos dan legenda tidak
  masuk skill ini; itu kategori format cerita stikman. Jangan
  mengklaim karangan sebagai kisah nyata atau kesaksian.
- Wajib tanya kategori awalan sebelum 10 pilihan rekomendasi dan
  rasio 9:16 atau 16:9 sebelum render.
- Voiceover wajib Google AI Studio; Piper/edge-tts dilarang
  menggantikan diam-diam, hanya cadangan uji yang dinyatakan
  terang dan disetujui pengguna.
- Fps rendah hanya bila pengguna bilang uji coba.
- Gambar dari kode siluet, tanpa generator gambar AI.
- Mesin render dibangun lokal mengikuti spek di atas. Repo ini
  berisi alur, aturan, dan spek versi ATH.
