#!/usr/bin/env python3
"""YTMP3: daftar video channel/playlist dan unduh Paket Lagu.

Pakai yt-dlp tanpa cookies. Paket Lagu berisi lagu.mp3, thumbnail.jpg
(referensi), judul.txt, deskripsi.txt, timestamp.txt, data.json.

Contoh:
  ytmp3.py daftar "https://www.youtube.com/@channel/videos" --maks 30
  ytmp3.py unduh "https://youtu.be/xxxx" --ke youtube-musik/paket-lagu
  ytmp3.py unduh-banyak daftar-link.txt --ke youtube-musik/paket-lagu
"""
import argparse
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import fmt_waktu, nama_aman, slug, tulis_json, wajib_alat  # noqa: E402

YTDLP = os.environ.get("YTDLP_BIN", "yt-dlp")
DASAR = [YTDLP, "--no-cookies", "--no-warnings", "--ignore-errors"]


def jalankan(cmd):
    hasil = subprocess.run(cmd, capture_output=True, text=True)
    return hasil


def ambil_info(url):
    hasil = jalankan(DASAR + ["--dump-single-json", "--no-playlist", url])
    if hasil.returncode != 0 or not hasil.stdout.strip():
        sys.exit("yt-dlp gagal membaca link. Pesan: "
                 + (hasil.stderr.strip().splitlines() or ["-"])[-1])
    return json.loads(hasil.stdout)


def cmd_daftar(args):
    cmd = DASAR + ["--flat-playlist", "--dump-json",
                   "--playlist-end", str(args.maks), args.url]
    hasil = jalankan(cmd)
    baris = [b for b in hasil.stdout.splitlines() if b.strip()]
    if not baris:
        sys.exit("Tidak ada video terbaca. Cek link channel/playlist-nya.")
    daftar = []
    for b in baris:
        try:
            v = json.loads(b)
        except json.JSONDecodeError:
            continue
        daftar.append({
            "id": v.get("id"),
            "judul": v.get("title"),
            "durasi_detik": v.get("duration"),
            "views": v.get("view_count"),
            "tanggal_upload": v.get("upload_date"),
            "url": v.get("url") or (
                "https://www.youtube.com/watch?v=" + str(v.get("id"))),
        })
    for i, v in enumerate(daftar, 1):
        dur = fmt_waktu(v["durasi_detik"]) if v["durasi_detik"] else "-"
        print(f"{i}. {v['judul']} | {dur} | views {v['views'] or '-'} "
              f"| upload {v['tanggal_upload'] or '-'} | {v['url']}")
    if args.simpan:
        tulis_json(args.simpan, daftar)
        print(f"Daftar tersimpan: {args.simpan}")


def timestamp_dari_info(info):
    baris = []
    for ch in info.get("chapters") or []:
        baris.append(f"{fmt_waktu(ch.get('start_time', 0))} "
                     f"{ch.get('title', '').strip()}")
    return baris


def unduh_satu(url, ke):
    info = ambil_info(url)
    judul = info.get("title") or "tanpa-judul"
    folder = os.path.join(ke, slug(judul))
    os.makedirs(folder, exist_ok=True)
    cmd = DASAR + [
        "--no-playlist", "-x", "--audio-format", "mp3",
        "--audio-quality", "0", "--write-thumbnail",
        "--convert-thumbnails", "jpg",
        "-o", os.path.join(folder, "lagu.%(ext)s"),
        "-o", "thumbnail:" + os.path.join(folder, "thumbnail.%(ext)s"),
        url,
    ]
    hasil = jalankan(cmd)
    mp3 = os.path.join(folder, "lagu.mp3")
    if hasil.returncode != 0 or not os.path.exists(mp3):
        pesan = (hasil.stderr.strip().splitlines() or ["-"])[-1]
        print(f"GAGAL {judul}: {pesan}")
        return None
    with open(os.path.join(folder, "judul.txt"), "w", encoding="utf-8") as fh:
        fh.write(judul + "\n")
    with open(os.path.join(folder, "deskripsi.txt"), "w",
              encoding="utf-8") as fh:
        fh.write((info.get("description") or "") + "\n")
    ts = timestamp_dari_info(info)
    with open(os.path.join(folder, "timestamp.txt"), "w",
              encoding="utf-8") as fh:
        fh.write("\n".join(ts) + ("\n" if ts else ""))
    data = {
        "judul": judul,
        "channel": info.get("channel") or info.get("uploader"),
        "tanggal_upload": info.get("upload_date"),
        "durasi_detik": info.get("duration"),
        "views": info.get("view_count"),
        "tags": info.get("tags") or [],
        "url_sumber": info.get("webpage_url") or url,
        "chapters": info.get("chapters") or [],
        "berkas": "lagu.mp3",
    }
    tulis_json(os.path.join(folder, "data.json"), data)
    print(f"Paket Lagu siap: {folder}")
    print(f"  {judul} | {fmt_waktu(info.get('duration') or 0)} | "
          f"{len(ts)} chapter")
    return folder


def cmd_unduh(args):
    unduh_satu(args.url, args.ke)


def cmd_unduh_banyak(args):
    with open(args.berkas, encoding="utf-8") as fh:
        links = [b.strip() for b in fh if b.strip()
                 and not b.strip().startswith("#")]
    print(f"{len(links)} link akan diunduh satu per satu.")
    for link in links:
        unduh_satu(link, args.ke)


def main():
    wajib_alat(YTDLP)
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("daftar", help="daftar video channel/playlist")
    p.add_argument("url")
    p.add_argument("--maks", type=int, default=30)
    p.add_argument("--simpan", help="simpan daftar sebagai JSON")
    p.set_defaults(fn=cmd_daftar)
    p = sub.add_parser("unduh", help="unduh satu Paket Lagu")
    p.add_argument("url")
    p.add_argument("--ke", default="youtube-musik/paket-lagu")
    p.set_defaults(fn=cmd_unduh)
    p = sub.add_parser("unduh-banyak", help="unduh dari berkas daftar link")
    p.add_argument("berkas")
    p.add_argument("--ke", default="youtube-musik/paket-lagu")
    p.set_defaults(fn=cmd_unduh_banyak)
    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
