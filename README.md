# ATH Skill List

Gudang skill ATH untuk Muse. Satu repo untuk semua skill, dan satu
zip instalasi untuk Muse yang tidak bisa membuka repo.

- `daftar-skill.json` adalah indeksnya: nama skill, sumbernya, versi,
  status wajib atau optional, dan catatan pemasangan.
- Skill buatan sendiri ada di folder `skills/<nama-skill>/`, lengkap
  dengan SKILL.md, README, dan PROMPT-PASANG.txt.
- Skill dari GitHub orang lain cukup ditulis link-nya di daftar,
  tidak disalin ke repo ini.

## Daftar skill

| Skill | Isi |
|---|---|
| `youtube-musik` | Produksi channel musik YouTube dari nol, alur 12 langkah |
| `stikman` | Video stikman 60 detik, tiga format: uang, komedi, VS, plus gaya pantai malam |
| `parking-tutorial` | Tutorial manuver parkir, standar 25 detik (15-35) |
| `konten-animasi` | Animasi 9:16, 60 detik, gaya 1-29 dari gambar referensi |
| `cerita-seram` | Cerita seram siluet wayang 9:16, dua babak jeda voiceover |
| `ath-map` | Video peta geografi bebas durasi dan Made in Country |
| `multiplatform` | Satu video untuk YouTube, TikTok, Facebook |
| `katalog-suara` | Sepuluh contoh suara dan aturan voiceover bersama |

Aturan bersama skill non-musik: bahasa dipilih saat produksi, mulai
dari 10 pilihan ide, catatan produksi lokal bukan repo, voiceover
utama Google AI Studio lewat login browser tanpa API key dengan
contoh suara disetujui dulu.

## Cara pasang dari repo

Kirim link repo ini ke Muse baru dan sebut nama skill yang mau
dipasang. Muse membaca `daftar-skill.json`, membuka folder
skill-nya, lalu mengikuti SKILL.md dan PROMPT-PASANG.txt di dalamnya.
Tidak perlu upload zip.

## Cara pasang dari zip

Upload zip instalasi ke Muse baru, buka folder skill yang mau
dipasang, lalu salin isi PROMPT-PASANG.txt sebagai perintah pasang.
Isi zip sama dengan isi repo, tanpa folder .git.

## Cara update

Ubah file skill di foldernya, naikkan versi di `daftar-skill.json`,
lalu commit. Muse yang sudah terpasang cukup disuruh cek update
skill dari repo ini.

Belum masuk paket: Xentra (alur Gemini mode Tugas belum tuntas
dibahas dan uji unggahnya belum berhasil) dan prompt affiliate.
Prompt yang butuh generator video berbayar hanya dicatat sebagai
referensi gaya di skill terkait, bukan render lokal.

Repo ini publik supaya Muse baru bisa membaca tanpa login. Isinya
hanya skill dan daftar link, tidak ada kata sandi, token, atau data
rahasia. Berkas asli pihak lain dan mesin berlisensi khusus tidak
dimasukkan ke repo ini; yang ada di sini versi ATH hasil modifikasi,
dan mesin render disiapkan lokal di komputer Muse yang menjalankan
skill-nya.
