---
name: katalog-suara
description: Katalog contoh suara Google AI Studio dan aturan voiceover bersama semua skill ATH. Pakai saat produksi butuh voiceover, memilih suara pria atau wanita, atau memutarkan contoh suara untuk persetujuan Buu.
---

# Katalog Suara ATH

Kebutuhan instalasi bersama skill ATH yang memakai voiceover.
Sepuluh contoh WAV bahasa Indonesia ada di folder ini, daftarnya di
INDEKS.md: lima use case (Tutor, Commercial Voiceover, Podcast,
Storyteller, Professional), masing-masing pria dan wanita.

## Aturan voiceover

1. Jalur utama Google AI Studio Speech Playground lewat login
   browser, tanpa API key.
2. Piper dan edge-tts hanya cadangan, dinilai Buu terlalu kaku.
   Bila API, Gemini saja.
3. Sebelum voiceover penuh: tanya Buu suara pria atau wanita untuk
   use case-nya, putarkan contoh dari katalog ini, Buu setujui dulu.
4. Tempo normal. Durasi dikejar dengan naskah lebih panjang, bukan
   memperlambat suara.
5. Catat suara terpilih di catatan produksi lokal.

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
