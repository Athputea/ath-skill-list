#!/usr/bin/env python3
"""Unduh stok footage Drive ke folder lokal, hanya yang baru.

Drive hanya gudang stok footage. Render selalu memakai salinan lokal.
Penyegaran hanya atas perintah pengguna: download stok footage terbaru.
Berkas yang sudah ada lokal dengan ukuran sama tidak diunduh ulang.

Contoh:
  drive_footage.py --folder-drive "Video Footage" \
      --ke youtube-musik/footage
  drive_footage.py --folder-drive "Video Footage" --cek-saja
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import google_oauth  # noqa: E402
from umum import nama_aman  # noqa: E402

API = "https://www.googleapis.com/drive/v3"
EKSTENSI_VIDEO = (".mp4", ".mov", ".mkv", ".webm", ".avi")


def api_get(path, token, params=None):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    return google_oauth.get_json(url, token)


def cari_folder(token, nama):
    q = ("name = '" + nama.replace("'", "\\'") + "' and "
         "mimeType = 'application/vnd.google-apps.folder' and "
         "trashed = false")
    hasil = api_get("/files", token,
                    {"q": q, "fields": "files(id,name)"})
    berkas = hasil.get("files") or []
    if not berkas:
        sys.exit(f"Folder Drive '{nama}' tidak ditemukan. Buat folder "
                 "itu di akun stok, isi footage, lalu ulangi.")
    return berkas[0]["id"]


def daftar_isi(token, folder_id):
    isi = []
    page = None
    while True:
        params = {
            "q": f"'{folder_id}' in parents and trashed = false",
            "fields": "nextPageToken,files(id,name,size,mimeType,"
                      "modifiedTime)",
            "pageSize": "100",
        }
        if page:
            params["pageToken"] = page
        hasil = api_get("/files", token, params)
        isi.extend(hasil.get("files") or [])
        page = hasil.get("nextPageToken")
        if not page:
            return isi


def unduh_berkas(token, file_id, tujuan):
    url = f"{API}/files/{file_id}?alt=media"
    req = urllib.request.Request(
        url, headers={"Authorization": f"Bearer {token}"})
    sementara = tujuan + ".sebagian"
    with urllib.request.urlopen(req, timeout=300) as resp, \
            open(sementara, "wb") as fh:
        while True:
            potong = resp.read(1024 * 1024)
            if not potong:
                break
            fh.write(potong)
    os.replace(sementara, tujuan)


def segarkan(folder_drive, ke, cek_saja=False):
    token = google_oauth.access_token()
    folder_id = cari_folder(token, folder_drive)
    isi = daftar_isi(token, folder_id)
    video = [b for b in isi
             if b["name"].lower().endswith(EKSTENSI_VIDEO)]
    os.makedirs(ke, exist_ok=True)
    baru = []
    for b in video:
        nama = nama_aman(os.path.splitext(b["name"])[0]) + \
            os.path.splitext(b["name"])[1].lower()
        tujuan = os.path.join(ke, nama)
        ukuran_drive = int(b.get("size") or 0)
        if os.path.exists(tujuan) and \
                os.path.getsize(tujuan) == ukuran_drive and ukuran_drive:
            continue
        baru.append((b, tujuan))
    print(f"Stok Drive: {len(video)} video. "
          f"Baru atau berubah: {len(baru)}.")
    for b, tujuan in baru:
        print(f"  {b['name']} ({int(b.get('size') or 0)} byte)")
        if not cek_saja:
            unduh_berkas(token, b["id"], tujuan)
    lokal = [b for b in os.listdir(ke)
             if b.lower().endswith(EKSTENSI_VIDEO)]
    if cek_saja:
        print("Cek saja, tidak ada yang diunduh.")
    else:
        print(f"Selesai. Stok footage lokal sekarang {len(lokal)} video "
              f"di {ke}.")
    return baru


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder-drive", default="Video Footage")
    parser.add_argument("--ke", default="youtube-musik/footage")
    parser.add_argument("--cek-saja", action="store_true")
    args = parser.parse_args()
    segarkan(args.folder_drive, args.ke, args.cek_saja)


if __name__ == "__main__":
    main()
