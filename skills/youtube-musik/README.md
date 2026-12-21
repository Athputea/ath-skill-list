# YouTube Musik Skill

Paket skill untuk Muse baru: produksi channel musik YouTube dari
instalasi sampai upload terjadwal.

## Cara pasang

1. Upload zip ini ke Muse baru.
2. Bilang: pasang skill ini.
3. Muse membaca SKILL.md, memasang alat dan skill tambahan, membuat
   folder lokal, lalu memandu pengguna langkah demi langkah: email channel
   lewat formulir aman, pilihan identitas channel musik, pembuatan
   channel, penyambungan OAuth Drive dan YouTube.
4. Sesudah tersambung, Muse langsung menawarkan tiga fitur: Single
   Link, Channel/Playlist, Banyak Link.

Zip ini bersih. Tidak ada kata sandi, token, client_secret, atau data
OAuth di dalamnya. Semua rahasia masuk lewat formulir aman Muse.

## Isi paket

- SKILL.md: alur lengkap 12 langkah dan perintah langsung.
- scripts/: YTMP3, pecah lagu, render, OAuth, stok footage Drive,
  catatan Yue, upload YouTube. Python stdlib plus yt-dlp dan ffmpeg.
- references/tutorial-oauth.md: tutorial OAuth bergambar detail.
- templates/pengaturan.contoh.json: contoh berkas pengaturan.

## Perintah yang bisa pengguna pakai sesudah terpasang

- Download stok footage terbaru
- Buat cover lagu
- Download lagu dari link ini
- Render video musiknya
- Upload terjadwal jam 19.00
