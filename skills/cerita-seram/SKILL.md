---
name: cerita-seram
description: Video cerita seram vertikal 9:16 gaya siluet hitam ala wayang, satu cerita utuh dengan voiceover dan subtitle, dua babak dengan jeda menunggu voiceover. Pakai saat Buu minta cerita seram, cerita horor siluet, atau memberi cerita jadi untuk diracik jadi video.
---

# Cerita Seram ATH

Video vertikal 1080x1920, 30 fps, satu cerita utuh. Gambar siluet
hitam ala wayang di atas latar gradasi bertekstur kertas, subtitle
di tengah bawah, narator voiceover, ambience alam sintetis dan
musik latar dari pustaka lokal bila ada. Gambar dibuat dengan kode,
tanpa generator gambar AI dan tanpa kredit.

Durasi mengikuti isi cerita dan keinginan Buu, usulan awal 4-9
menit untuk cerita utuh. Jangan dipotong jadi 60 detik hanya
karena skill lain begitu; teaser pendek untuk Shorts/Reels hanya
bila Buu minta.

## Dua babak

Kerja dibagi dua babak dengan jeda di tengah:

- **Babak A, cerita dan naskah.** Belum ada voiceover. Hasilnya
  naskah baca yang disetujui Buu. Berhenti dan tunggu.
- **Babak B, produksi.** Voiceover sudah ada. Timing subtitle,
  gambar, render, suara, gabung, periksa, kirim.

Jangan melompat ke render sebelum naskah disetujui.

## Babak A: cerita

1. Tanya dulu dalam satu kali tanya: cerita dari Buu atau Muse
   carikan ide, bahasa voiceover dan subtitle, voiceover direkam
   sendiri atau TTS, target durasi, handle channel yang tampil
   (boleh kosong), dan mau teaser pendek atau tidak.
2. Bila Muse yang carikan: kasih 10 pilihan ide cerita. Tiap ide
   berisi judul, satu kalimat isi, jenisnya (peristiwa
   terdokumentasi, kesaksian, atau legenda setempat), tempat dan
   tahun bila diketahui, dan sumbernya. Buu pilih nomor atau
   kasih ide sendiri. Kisah yang diklaim nyata wajib bersumber;
   legenda disebut legenda, jangan diklaim fakta.
3. Bila cerita dari Buu: tanya seberapa jauh boleh diubah (setia
   hanya dirapikan, dipadatkan boleh memotong dan menggabung,
   atau bebas menambah adegan), dan apakah karangan sendiri atau
   dari sumber lain. Jangan menawarkan cerita pengganti.
4. Tulis naskah tujuh bagian: pembuka yang langsung mengancam,
   latar tempat dan tokoh, tanda pertama yang tidak wajar,
   kejadian yang memburuk, puncak, akibat, penutup yang
   meninggalkan tanya. Hook di kalimat pertama, bukan basa-basi.
5. Tulis dua berkas lokal: naskah produksi (catatan adegan,
   sumber, keputusan Buu) dan naskah baca bersih untuk voiceover
   (tanpa catatan panggung, angka ditulis seperti dibaca).
   Tunjukkan ke Buu, tunggu setuju.

## Babak B: produksi

1. Voiceover sesuai aturan bersama: tanya pria atau wanita,
   putarkan contoh dari katalog-suara (use case Storyteller
   biasanya cocok), Buu setujui dulu. Bila Buu merekam sendiri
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
4. Pratinjau frame kunci tiap bagian ditunjukkan ke Buu sebelum
   render penuh. Periksa siluet terbaca, subtitle tidak menutup
   tokoh, teks aman dari tombol platform.
5. Render penuh 30 fps. Suara: voiceover di depan, ambience
   sintetis (angin, jangkrik, hujan) di bawahnya, musik latar
   hanya dari pustaka lokal yang hak pakainya jelas, efek
   secukupnya di titik puncak. Jangan memakai lagu atau suara
   berhak cipta tanpa izin.
6. Gabung, periksa hasil utuh: durasi, sinkron subtitle, suara
   tidak pecah, tidak ada frame rusak, akhir tidak terpotong.
7. Paket upload disiapkan atau serahkan ke skill multiplatform.
   Catat cerita terpakai di catatan produksi lokal.

## Spek bangun mesin render (dibangun lokal)

Mesin tidak ikut repo dan tidak menunjuk folder komputer siapa
pun. Muse yang menjalankan skill ini membangunnya lokal di
workspace-nya sendiri, sekali, lalu dipakai ulang:

- Halaman HTML berisi SVG adegan: latar gradasi + tekstur kertas
  dari noise SVG, siluet tokoh dan properti sebagai path hitam,
  subtitle sebagai teks HTML di tengah bawah.
- Chromium headless memotret halaman per frame dengan parameter
  waktu, atau canvas direkam langsung; pilih yang tersedia.
  Resolusi 1080x1920, 30 fps, frame ditulis berurutan.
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

- Dua babak wajib: naskah disetujui dulu, baru voiceover dan
  render. Jangan render dari naskah yang belum disetujui.
- Kisah nyata wajib bersumber, legenda disebut legenda. Jangan
  mengarang kesaksian atau mengklaim karangan sebagai kejadian
  asli.
- Gambar dari kode siluet, tanpa generator gambar AI.
- Mesin render dibangun lokal mengikuti spek di atas. Repo ini
  berisi alur, aturan, dan spek versi ATH.
