#!/usr/bin/env python3
"""Render video musik dari footage lokal dan lagu pilihan.

Footage bebas tema dari folder lokal, dipotong acak, disambung fade,
judul lagu di atas, tanpa spektrum. Bawaan 1280x720, preset veryfast,
CRF 23. Ubah lewat argumen atau berkas pengaturan.

Contoh:
  render_batch.py --lagu pecahan/01-lagu.mp3 --footage youtube-musik/footage \
      --judul "Judul Lagu" --keluar youtube-musik/hasil-render/video.mp4
  render_batch.py --album folder-paket --footage youtube-musik/footage \
      --keluar youtube-musik/hasil-render/album.mp4 --maks-lagu 10
"""
import argparse
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import baca_json, durasi_detik, fmt_waktu, wajib_alat  # noqa: E402

EKSTENSI_VIDEO = (".mp4", ".mov", ".mkv", ".webm", ".avi")
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]


def cari_font(pilihan=None):
    if pilihan and os.path.exists(pilihan):
        return pilihan
    for f in FONT_CANDIDATES:
        if os.path.exists(f):
            return f
    return None


def daftar_footage(folder):
    hasil = []
    for akar, _dirs, berkas in os.walk(folder):
        for b in berkas:
            if b.lower().endswith(EKSTENSI_VIDEO):
                hasil.append(os.path.join(akar, b))
    return sorted(hasil)


def potongan_acak(footages, total_detik, potong_detik, acak):
    """Susun daftar (berkas, mulai, durasi) menutup total_detik."""
    potongan = []
    sisa = total_detik
    urutan = footages[:]
    acak.shuffle(urutan)
    idx = 0
    while sisa > 0.1:
        berkas = urutan[idx % len(urutan)]
        idx += 1
        dur = durasi_detik(berkas) or potong_detik
        ambil = min(potong_detik, sisa, dur)
        mulai = 0.0
        if dur > ambil + 1:
            mulai = acak.uniform(0, dur - ambil)
        potongan.append((berkas, mulai, ambil))
        sisa -= ambil
    return potongan


def lolos_teks(teks):
    return (teks.replace("\\", "\\\\").replace(":", "\\:")
            .replace("'", "\\'").replace("%", "\\%"))


def render(audio, footages, keluar, judul, lebar=1280, tinggi=720,
           preset="veryfast", crf=23, potong=8.0, fade=0.6, seed=None,
           font=None):
    total = durasi_detik(audio)
    if not total:
        sys.exit(f"Durasi audio tidak terbaca: {audio}")
    if not footages:
        sys.exit("Tidak ada footage video di folder footage lokal.")
    acak = random.Random(seed)
    # Tiap fade memendekkan gabungan sebesar fade, jadi footage
    # disiapkan lebih panjang supaya ekor lagu tidak terpotong.
    perkiraan_potong = max(1, int(total // max(1.0, potong - fade)) + 1)
    potongan = potongan_acak(footages, total + fade * perkiraan_potong,
                             potong, acak)
    masukan = []
    saringan = []
    for i, (berkas, mulai, ambil) in enumerate(potongan):
        masukan += ["-ss", f"{mulai:.2f}", "-t", f"{ambil:.2f}",
                    "-i", berkas]
        saringan.append(
            f"[{i}:v]scale={lebar}:{tinggi}:force_original_aspect_ratio="
            f"increase,crop={lebar}:{tinggi},fps=30,setsar=1,"
            f"format=yuv420p[v{i}]")
    if len(potongan) == 1:
        gabung = "[v0]null[vgabung]"
    else:
        # xfade berantai: offset tiap sambungan adalah titik mulai fade.
        rantai = []
        berjalan = potongan[0][2]
        sekarang = "v0"
        for i in range(1, len(potongan)):
            offset = max(0.0, berjalan - fade)
            tujuan = f"x{i}" if i < len(potongan) - 1 else "vgabung"
            rantai.append(
                f"[{sekarang}][v{i}]xfade=transition=fade:"
                f"duration={fade}:offset={offset:.2f}[{tujuan}]")
            berjalan = offset + potongan[i][2]
            sekarang = tujuan
        gabung = ";".join(rantai)
    saringan.append(gabung)
    fontfile = cari_font(font)
    if judul and fontfile:
        saringan.append(
            f"[vgabung]drawtext=fontfile='{fontfile}':"
            f"text='{lolos_teks(judul)}':fontsize={max(28, tinggi // 18)}:"
            f"fontcolor=white:borderw=3:bordercolor=black@0.6:"
            f"x=(w-text_w)/2:y={max(24, tinggi // 20)}[vakhir]")
        label_video = "[vakhir]"
    else:
        if judul and not fontfile:
            print("Peringatan: font tidak ditemukan, judul tidak digambar. "
                  "Isi --font dengan berkas .ttf.")
        label_video = "[vgabung]"
    masukan += ["-i", audio]
    idx_audio = len(potongan)
    os.makedirs(os.path.dirname(os.path.abspath(keluar)), exist_ok=True)
    cmd = (["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
           + masukan
           + ["-filter_complex", ";".join(saringan),
              "-map", label_video, "-map", f"{idx_audio}:a",
              "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
              "-c:a", "aac", "-b:a", "192k", "-shortest",
              "-movflags", "+faststart", keluar])
    print(f"Render {fmt_waktu(total)} dari {len(potongan)} potongan "
          f"footage ke {keluar}")
    hasil = subprocess.run(cmd, capture_output=True, text=True)
    if hasil.returncode != 0:
        sys.exit("Render gagal: "
                 + (hasil.stderr.strip().splitlines() or ["-"])[-1])
    print(f"Selesai: {keluar}")
    return keluar


def gabung_audio(daftar_mp3, keluar_wav):
    """Gabung beberapa MP3 jadi satu WAV untuk render album."""
    masukan = []
    for mp3 in daftar_mp3:
        masukan += ["-i", mp3]
    label = "".join(f"[{i}:a]" for i in range(len(daftar_mp3)))
    saringan = f"{label}concat=n={len(daftar_mp3)}:v=0:a=1[aout]"
    cmd = (["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
           + masukan + ["-filter_complex", saringan, "-map", "[aout]",
                        keluar_wav])
    hasil = subprocess.run(cmd, capture_output=True, text=True)
    if hasil.returncode != 0:
        sys.exit("Gabung audio gagal: "
                 + (hasil.stderr.strip().splitlines() or ["-"])[-1])


def main():
    wajib_alat("ffmpeg")
    wajib_alat("ffprobe")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lagu", help="satu berkas MP3")
    parser.add_argument("--album", help="folder Paket Lagu, pakai pecahan")
    parser.add_argument("--maks-lagu", type=int, default=0,
                        help="batasi jumlah lagu album, 0 berarti semua")
    parser.add_argument("--footage", default="youtube-musik/footage")
    parser.add_argument("--judul", default="")
    parser.add_argument("--keluar", required=True)
    parser.add_argument("--lebar", type=int, default=1280)
    parser.add_argument("--tinggi", type=int, default=720)
    parser.add_argument("--preset", default="veryfast")
    parser.add_argument("--crf", type=int, default=23)
    parser.add_argument("--potong", type=float, default=8.0,
                        help="detik per potongan footage")
    parser.add_argument("--fade", type=float, default=0.6)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--font", default=None)
    args = parser.parse_args()
    footages = daftar_footage(args.footage)
    if args.album:
        data = baca_json(os.path.join(args.album, "daftar-lagu.json"))
        if not data:
            sys.exit("daftar-lagu.json belum ada. Jalankan pecah_lagu.py "
                     "dulu.")
        lagu = [d for d in data["lagu"] if not d.get("dobel")]
        if args.maks_lagu:
            lagu = lagu[:args.maks_lagu]
        berkas = [os.path.join(args.album, d["berkas"]) for d in lagu]
        judul = args.judul or os.path.basename(
            os.path.abspath(args.album)).replace("-", " ").title()
        if len(berkas) == 1:
            audio = berkas[0]
        else:
            audio = args.keluar + ".album.wav"
            gabung_audio(berkas, audio)
        try:
            render(audio, footages, args.keluar, judul, args.lebar,
                   args.tinggi, args.preset, args.crf, args.potong,
                   args.fade, args.seed, args.font)
        finally:
            if audio.endswith(".album.wav") and os.path.exists(audio):
                os.remove(audio)
        # Timestamp album dari durasi pecahan.
        titik = 0.0
        baris = []
        for d in lagu:
            baris.append(f"{fmt_waktu(titik)} {d['judul']}")
            titik += d["durasi_detik"]
        ts_path = os.path.splitext(args.keluar)[0] + "-timestamp.txt"
        with open(ts_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(baris) + "\n")
        print(f"Timestamp album: {ts_path}")
    elif args.lagu:
        render(args.lagu, footages, args.keluar, args.judul, args.lebar,
               args.tinggi, args.preset, args.crf, args.potong,
               args.fade, args.seed, args.font)
    else:
        parser.error("Isi --lagu atau --album.")


if __name__ == "__main__":
    main()
