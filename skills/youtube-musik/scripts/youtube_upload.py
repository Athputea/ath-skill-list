#!/usr/bin/env python3
"""Upload video ke YouTube lewat OAuth, bisa terjadwal.

Upload hanya sesudah pengguna memeriksa hasil render dan menyetujui.
Jadwal memakai publishAt, video naik sebagai private dulu.

Contoh:
  youtube_upload.py video.mp4 --judul "Judul" --deskripsi-file desc.txt \
      --thumbnail thumb.jpg --jadwal 2026-12-20T19:00:00+07:00
  youtube_upload.py video.mp4 --judul "Judul" --cek-saja
"""
import argparse
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import google_oauth  # noqa: E402

UPLOAD_URL = ("https://www.googleapis.com/upload/youtube/v3/videos"
              "?uploadType=resumable&part=snippet,status")
THUMB_URL = ("https://www.googleapis.com/upload/youtube/v3/thumbnails/set"
             "?videoId=")


def metadata(args):
    deskripsi = args.deskripsi
    if args.deskripsi_file:
        with open(args.deskripsi_file, encoding="utf-8") as fh:
            deskripsi = fh.read()
    status = {"privacyStatus": "private" if args.jadwal else args.privasi,
              "selfDeclaredMadeForKids": False}
    if args.jadwal:
        status["publishAt"] = args.jadwal
    return {
        "snippet": {
            "title": args.judul[:100],
            "description": deskripsi,
            "categoryId": args.kategori,
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
        },
        "status": status,
    }


def upload(args):
    if not os.path.exists(args.video):
        sys.exit(f"Video tidak ditemukan: {args.video}")
    meta = metadata(args)
    if args.cek_saja:
        print("Cek saja, tidak ada yang diupload. Metadata:")
        print(json.dumps(meta, indent=2, ensure_ascii=False))
        print(f"Video: {args.video} ({os.path.getsize(args.video)} byte)")
        return
    token = google_oauth.access_token()
    ukuran = os.path.getsize(args.video)
    req = urllib.request.Request(
        UPLOAD_URL, data=json.dumps(meta).encode(), method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=UTF-8",
            "X-Upload-Content-Length": str(ukuran),
            "X-Upload-Content-Type": "video/mp4",
        })
    with urllib.request.urlopen(req, timeout=60) as resp:
        sesi = resp.headers.get("Location")
    if not sesi:
        sys.exit("YouTube tidak memberi alamat sesi upload.")
    with open(args.video, "rb") as fh:
        isi = fh.read()
    req = urllib.request.Request(
        sesi, data=isi, method="PUT",
        headers={"Content-Type": "video/mp4",
                 "Content-Length": str(ukuran)})
    with urllib.request.urlopen(req, timeout=1800) as resp:
        hasil = json.loads(resp.read().decode())
    video_id = hasil.get("id")
    print(f"Upload selesai: https://youtu.be/{video_id}")
    if args.jadwal:
        print(f"Terjadwal tayang: {args.jadwal}")
    if args.thumbnail and video_id:
        with open(args.thumbnail, "rb") as fh:
            gambar = fh.read()
        req = urllib.request.Request(
            THUMB_URL + video_id, data=gambar, method="POST",
            headers={"Authorization": f"Bearer {token}",
                     "Content-Type": "image/jpeg"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            resp.read()
        print("Thumbnail terpasang.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video")
    parser.add_argument("--judul", required=True)
    parser.add_argument("--deskripsi", default="")
    parser.add_argument("--deskripsi-file", default=None)
    parser.add_argument("--thumbnail", default=None)
    parser.add_argument("--jadwal", default=None,
                        help="waktu tayang ISO 8601, mis. "
                             "2026-12-20T19:00:00+07:00")
    parser.add_argument("--privasi", default="private",
                        choices=["private", "unlisted", "public"])
    parser.add_argument("--kategori", default="10",
                        help="10 berarti Musik")
    parser.add_argument("--tags", default="")
    parser.add_argument("--cek-saja", action="store_true")
    args = parser.parse_args()
    upload(args)


if __name__ == "__main__":
    main()
