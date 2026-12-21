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
| `stikman` | Video stikman empat format: uang, komedi, VS (60 detik), cerita (kategori awalan, durasi mengikuti isi) |
| `parking-tutorial` | Tutorial manuver parkir, standar 25 detik (15-35), rasio ditanyakan |
| `konten-animasi` | Animasi 60 detik, gaya 1-29, rasio 9:16 atau 16:9 ditanyakan |
| `cerita-seram` | Cerita seram khusus fiksi horor siluet wayang, dua babak, rasio ditanyakan |
| `ath-map` | Video peta geografi bebas durasi dan Made in Country, rasio ditanyakan |
| `multiplatform` | Satu video untuk YouTube, TikTok, Facebook; paket YouTube wajib youtube-agent |
| `katalog-suara` | Sepuluh contoh suara dan aturan voiceover bersama |

Aturan bersama skill produksi non-musik (stikman, cerita-seram,
konten-animasi, parking-tutorial, ath-map): bahasa dipilih saat
produksi, mulai dari 10 pilihan ide, rasio 9:16 atau 16:9 wajib
ditanyakan sebelum render dan komposisi/caption/thumbnail
menyesuaikan sejak awal, catatan produksi lokal bukan repo.
Voiceover wajib Google AI Studio lewat login browser tanpa API
key, contoh suara dari katalog disetujui dulu; Piper/edge-tts
dilarang menggantikan diam-diam, hanya cadangan uji yang
dinyatakan terang dan disetujui pengguna. Fps rendah hanya bila pengguna
bilang uji coba. youtube-musik mendatar bawaannya, katalog-suara
tanpa gambar, multiplatform mengikuti rasio video utama.
Multiplatform: tiap platform paket upload dibuat sendiri dari nol,
caption antar platform dilarang identik, urutan upload tidak
menentukan isi paket, dan paket YouTube wajib dibuat memakai skill
youtube-agent (pasang dulu dari daftar bila belum ada).

## Cara pasang dari repo

Kirim link repo ini ke Muse baru dan sebut nama skill yang mau
dipasang. Muse membaca `daftar-skill.json`, membuka folder
skill-nya, lalu mengikuti SKILL.md dan PROMPT-PASANG.txt di dalamnya.
Tidak perlu upload zip.

PERINTAH PASANG TEGAS: Perintah "Install skill ini", "pasang skill ini", atau pasang paket ATH Skill List berarti pasang SEKALIGUS semua entri berstatus wajib di `daftar-skill.json`, termasuk skill/alat luar yang hanya tercantum sebagai link: youtube-agent-skill, anti-slop, yt-dlp, dan ffmpeg. Bukan hanya skill di dalam zip/repo. Jangan berhenti di laporan "belum kupasang" untuk entri wajib. Sesudah memasang, buktikan tiap skill/alat luar dengan versi atau perintah ceknya (misalnya `yt-dlp --version` dan `ffmpeg -version`). Entri optional seperti Remotion tetap tanya pengguna dulu. Bila pemasangan satu alat gagal, laporkan kegagalan spesifiknya dan lanjutkan memasang yang lain, jangan diam.

FORMAT LAPORAN AKHIR WAJIB: Sesudah proses pasang selesai atau berhenti karena gagal, Muse wajib menutup dengan laporan akhir persis format ini, tidak boleh diganti ringkasan bebas:
LAPORAN INSTALASI ATH SKILL LIST
- Skill paket: [nama + versi tiap skill yang terpasang, satu per baris]
- Wajib luar: youtube-agent-skill [terpasang/gagal + bukti versi atau cek], anti-slop [...], yt-dlp [versi], ffmpeg [versi]
- Optional: Remotion [terpasang/tidak dipasang karena belum ditanya pengguna/ditolak pengguna]
- Gagal: [nama + sebab spesifik, atau "tidak ada"]
- Kesimpulan: SIAP / BELUM SIAP + satu kalimat alasan
Aturan: jangan tulis SIAP bila ada entri wajib yang gagal atau belum terbukti versinya. Jangan mengklaim terpasang tanpa bukti cek. Laporan ini wajib ada walaupun instalasi gagal di tengah.

## Cara pasang dari zip

Upload zip instalasi ke Muse baru, buka folder skill yang mau
dipasang, lalu salin isi PROMPT-PASANG.txt sebagai perintah pasang.
Isi zip sama dengan isi repo, tanpa folder .git.

PERINTAH PASANG TEGAS: Perintah "Install skill ini", "pasang skill ini", atau pasang paket ATH Skill List berarti pasang SEKALIGUS semua entri berstatus wajib di `daftar-skill.json`, termasuk skill/alat luar yang hanya tercantum sebagai link: youtube-agent-skill, anti-slop, yt-dlp, dan ffmpeg. Bukan hanya skill di dalam zip/repo. Jangan berhenti di laporan "belum kupasang" untuk entri wajib. Sesudah memasang, buktikan tiap skill/alat luar dengan versi atau perintah ceknya (misalnya `yt-dlp --version` dan `ffmpeg -version`). Entri optional seperti Remotion tetap tanya pengguna dulu. Bila pemasangan satu alat gagal, laporkan kegagalan spesifiknya dan lanjutkan memasang yang lain, jangan diam.

FORMAT LAPORAN AKHIR WAJIB: Sesudah proses pasang selesai atau berhenti karena gagal, Muse wajib menutup dengan laporan akhir persis format ini, tidak boleh diganti ringkasan bebas:
LAPORAN INSTALASI ATH SKILL LIST
- Skill paket: [nama + versi tiap skill yang terpasang, satu per baris]
- Wajib luar: youtube-agent-skill [terpasang/gagal + bukti versi atau cek], anti-slop [...], yt-dlp [versi], ffmpeg [versi]
- Optional: Remotion [terpasang/tidak dipasang karena belum ditanya pengguna/ditolak pengguna]
- Gagal: [nama + sebab spesifik, atau "tidak ada"]
- Kesimpulan: SIAP / BELUM SIAP + satu kalimat alasan
Aturan: jangan tulis SIAP bila ada entri wajib yang gagal atau belum terbukti versinya. Jangan mengklaim terpasang tanpa bukti cek. Laporan ini wajib ada walaupun instalasi gagal di tengah.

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
