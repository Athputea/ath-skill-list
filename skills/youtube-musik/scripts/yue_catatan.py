#!/usr/bin/env python3
"""Buku catatan akun Yue dan catatan hasil cover.

Catatan ini TIDAK menyimpan kata sandi. Kata sandi tiap akun masuk
Secure Vault lewat formulir aman. Yang dicatat: nomor urut, email temp
mail, jatah Create dan Cover, tanggal daftar, dan hasil cover lengkap
dengan genre, vokal, serta deskripsi cover yang dipakai.

Contoh:
  yue_catatan.py akun-baru --domain mail.contoh.web.id
  yue_catatan.py akun-jatah --email 1@mail.contoh.web.id --cover 0
  yue_catatan.py akun-daftar
  yue_catatan.py cover-catat --lagu "Kita Lewati Berdua" \
      --genre akustik --vokal "wanita lembut" \
      --deskripsi "aransemen akustik santai, vokal wanita lembut" \
      --berkas cover-v1.mp3 --akun 1@mail.contoh.web.id
  yue_catatan.py cover-daftar
"""
import argparse
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import baca_json, slug, tulis_json  # noqa: E402

BAWAAN = os.path.join("youtube-musik", "cover-yue", "catatan-yue.json")


def muat(path):
    data = baca_json(path, None)
    if data is None:
        data = {"akun": [], "cover": []}
    return data


def cmd_akun_baru(args):
    data = muat(args.berkas)
    nomor = 1
    email_ada = {a["email"] for a in data["akun"]}
    while f"{nomor}@{args.domain}" in email_ada:
        nomor += 1
    email = f"{nomor}@{args.domain}"
    data["akun"].append({
        "nomor": nomor,
        "email": email,
        "create_sisa": None,
        "cover_sisa": None,
        "tanggal_daftar": None,
        "catatan": "Belum didaftarkan. Kata sandi lewat formulir aman.",
    })
    tulis_json(args.berkas, data)
    print(f"Akun berikutnya: {email}")
    print("Daftarkan di yue.noizai.net. Kata sandi baru khusus akun ini "
          "lewat formulir aman, jangan pilih login tersimpan akun lama. "
          "Verifikasi email ditunggu dari pengguna.")


def cmd_akun_jatah(args):
    data = muat(args.berkas)
    for akun in data["akun"]:
        if akun["email"] == args.email:
            if args.create is not None:
                akun["create_sisa"] = args.create
            if args.cover is not None:
                akun["cover_sisa"] = args.cover
            if args.terdaftar:
                akun["tanggal_daftar"] = datetime.date.today().isoformat()
                akun["catatan"] = "Terdaftar."
            tulis_json(args.berkas, data)
            print(f"Jatah {args.email}: Create {akun['create_sisa']}, "
                  f"Cover {akun['cover_sisa']}.")
            return
    sys.exit(f"Akun {args.email} tidak ada di catatan.")


def cmd_akun_daftar(args):
    data = muat(args.berkas)
    if not data["akun"]:
        print("Belum ada akun Yue tercatat.")
        return
    for akun in data["akun"]:
        print(f"{akun['nomor']}. {akun['email']} | Create sisa "
              f"{akun['create_sisa']} | Cover sisa {akun['cover_sisa']} "
              f"| daftar {akun['tanggal_daftar'] or 'belum'}")


def nama_berkas_cover(lagu, genre, vokal, versi):
    return (f"{slug(lagu)}-cover-{slug(genre)}-{slug(vokal)}"
            f"-v{versi}.mp3")


def cmd_cover_catat(args):
    data = muat(args.berkas)
    data["cover"].append({
        "lagu": args.lagu,
        "genre": args.genre,
        "vokal": args.vokal,
        "deskripsi_cover": args.deskripsi,
        "berkas": args.berkas_hasil,
        "akun": args.akun,
        "tanggal": datetime.date.today().isoformat(),
    })
    tulis_json(args.berkas, data)
    print(f"Cover tercatat: {args.lagu} | {args.genre} | {args.vokal} "
          f"| {args.berkas_hasil}")
    print("Dua versi cover lagu yang sama bukan dobel, tidak ditandai "
          "untuk dihapus.")


def cmd_cover_daftar(args):
    data = muat(args.berkas)
    if not data["cover"]:
        print("Belum ada hasil cover tercatat.")
        return
    for i, c in enumerate(data["cover"], 1):
        print(f"{i}. {c['lagu']} | genre {c['genre']} | vokal "
              f"{c['vokal']} | {c['berkas']} | {c['tanggal']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--berkas", default=BAWAAN,
                        help="berkas catatan JSON")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("akun-baru")
    p.add_argument("--domain", required=True)
    p.set_defaults(fn=cmd_akun_baru)
    p = sub.add_parser("akun-jatah")
    p.add_argument("--email", required=True)
    p.add_argument("--create", type=int, default=None)
    p.add_argument("--cover", type=int, default=None)
    p.add_argument("--terdaftar", action="store_true")
    p.set_defaults(fn=cmd_akun_jatah)
    sub.add_parser("akun-daftar").set_defaults(fn=cmd_akun_daftar)
    p = sub.add_parser("cover-catat")
    p.add_argument("--lagu", required=True)
    p.add_argument("--genre", required=True)
    p.add_argument("--vokal", required=True)
    p.add_argument("--deskripsi", required=True)
    p.add_argument("--berkas-hasil", required=True)
    p.add_argument("--akun", default="")
    p.set_defaults(fn=cmd_cover_catat)
    sub.add_parser("cover-daftar").set_defaults(fn=cmd_cover_daftar)
    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
