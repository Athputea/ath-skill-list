#!/usr/bin/env python3
"""Pecah album MP3 panjang menjadi lagu per lagu.

Urutan sumber batas lagu: chapters di data.json, lalu timestamp.txt,
terakhir deteksi jeda senyap ffmpeg silencedetect. Lagu dobel hanya
ditandai di daftar-lagu.json plus note, tidak dihapus otomatis.

Contoh:
  pecah_lagu.py youtube-musik/paket-lagu/top-hits-2026
  pecah_lagu.py folder --jeda-senyap --min-durasi 60
"""
import argparse
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import (baca_json, durasi_detik, fmt_waktu, nama_aman,  # noqa: E402
                  tulis_json, wajib_alat)


def batas_chapter(folder):
    data = baca_json(os.path.join(folder, "data.json"), {}) or {}
    chapters = data.get("chapters") or []
    batas = []
    for ch in chapters:
        batas.append({"mulai": float(ch.get("start_time", 0)),
                      "judul": (ch.get("title") or "").strip()})
    return batas


def batas_timestamp(folder):
    path = os.path.join(folder, "timestamp.txt")
    if not os.path.exists(path):
        return []
    batas = []
    pola = re.compile(r"^(\d+):(\d{2})(?::(\d{2}))?\s+(.+)$")
    with open(path, encoding="utf-8") as fh:
        for baris in fh:
            m = pola.match(baris.strip())
            if not m:
                continue
            a, b, c, judul = m.groups()
            if c:
                mulai = int(a) * 3600 + int(b) * 60 + int(c)
            else:
                mulai = int(a) * 60 + int(b)
            batas.append({"mulai": float(mulai), "judul": judul.strip()})
    return batas


def batas_senyap(mp3, ambang_db=-35, jeda_min=1.2, lagu_min=60):
    """Deteksi jeda senyap. Keluaran silencedetect ada di stderr."""
    cmd = ["ffmpeg", "-hide_banner", "-i", mp3, "-af",
           f"silencedetect=noise={ambang_db}dB:d={jeda_min}",
           "-f", "null", "-"]
    hasil = subprocess.run(cmd, capture_output=True, text=True)
    mulai_senyap = [float(x) for x in
                    re.findall(r"silence_start: ([\d.]+)", hasil.stderr)]
    akhir_senyap = [float(x) for x in
                    re.findall(r"silence_end: ([\d.]+)", hasil.stderr)]
    titik = []
    for akhir in akhir_senyap:
        if not titik or akhir - titik[-1] >= lagu_min:
            titik.append(akhir)
    batas = [{"mulai": 0.0, "judul": ""}]
    for t in titik:
        if t > lagu_min:
            batas.append({"mulai": t, "judul": ""})
    _ = mulai_senyap
    return batas


def kunci_judul(judul):
    return re.sub(r"[^a-z0-9]+", " ", judul.lower()).strip()


def pecah(folder, paksa_senyap=False, lagu_min=60):
    mp3 = os.path.join(folder, "lagu.mp3")
    if not os.path.exists(mp3):
        sys.exit(f"Tidak ada lagu.mp3 di {folder}")
    total = durasi_detik(mp3)
    if not total:
        sys.exit("Durasi lagu.mp3 tidak terbaca ffprobe.")
    sumber = "chapter"
    batas = [] if paksa_senyap else batas_chapter(folder)
    if len(batas) < 2 and not paksa_senyap:
        batas = batas_timestamp(folder)
        sumber = "timestamp"
    if len(batas) < 2:
        batas = batas_senyap(mp3, lagu_min=lagu_min)
        sumber = "jeda senyap"
    batas = sorted(batas, key=lambda b: b["mulai"])
    if not batas or batas[0]["mulai"] > 1:
        batas.insert(0, {"mulai": 0.0, "judul": ""})
    keluar = os.path.join(folder, "pecahan")
    os.makedirs(keluar, exist_ok=True)
    daftar = []
    terlihat = {}
    for i, b in enumerate(batas):
        mulai = b["mulai"]
        selesai = batas[i + 1]["mulai"] if i + 1 < len(batas) else total
        if selesai - mulai < 5:
            continue
        judul = b["judul"] or f"Lagu {i + 1}"
        nama = f"{i + 1:02d}-{nama_aman(judul)}.mp3"
        tujuan = os.path.join(keluar, nama)
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
               "-ss", str(mulai), "-to", str(selesai), "-i", mp3,
               "-c", "copy", tujuan]
        hasil = subprocess.run(cmd, capture_output=True, text=True)
        if hasil.returncode != 0 or not os.path.exists(tujuan):
            cmd[cmd.index("copy")] = "libmp3lame"
            hasil = subprocess.run(cmd, capture_output=True, text=True)
        kunci = kunci_judul(judul)
        dobel_dari = terlihat.get(kunci) if kunci else None
        if kunci and kunci not in terlihat:
            terlihat[kunci] = i + 1
        butir = {
            "nomor": i + 1,
            "judul": judul,
            "berkas": os.path.join("pecahan", nama),
            "mulai_detik": round(mulai, 2),
            "durasi_detik": round(selesai - mulai, 2),
            "dobel": bool(dobel_dari),
        }
        if dobel_dari:
            butir["note"] = (f"Dobel dengan lagu nomor {dobel_dari}. "
                             "Tindakan menunggu pengguna: dihapus, disimpan, "
                             "atau dipakai salah satu. Tidak dihapus "
                             "otomatis.")
        daftar.append(butir)
        tanda = " [DOBEL]" if dobel_dari else ""
        print(f"{i + 1:02d}. {judul} | {fmt_waktu(selesai - mulai)}{tanda}")
    hasil_json = {"sumber_batas": sumber, "total_detik": round(total, 2),
                  "lagu": daftar}
    tulis_json(os.path.join(folder, "daftar-lagu.json"), hasil_json)
    dobel = [d for d in daftar if d["dobel"]]
    print(f"Selesai: {len(daftar)} lagu dari {sumber}, "
          f"{len(dobel)} ditandai dobel.")
    if dobel:
        print("Note: lagu dobel hanya ditandai. Pengguna yang memutuskan "
              "dihapus, disimpan, atau dipakai salah satu.")
    return hasil_json


def main():
    wajib_alat("ffmpeg")
    wajib_alat("ffprobe")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", help="folder Paket Lagu")
    parser.add_argument("--jeda-senyap", action="store_true",
                        help="paksa deteksi jeda senyap")
    parser.add_argument("--min-durasi", type=float, default=60,
                        help="durasi lagu minimum untuk jeda senyap")
    args = parser.parse_args()
    pecah(args.folder, args.jeda_senyap, args.min_durasi)


if __name__ == "__main__":
    main()
