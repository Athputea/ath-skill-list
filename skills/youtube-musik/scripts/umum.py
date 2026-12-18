#!/usr/bin/env python3
"""Fungsi bersama YouTube Musik Skill: nama berkas aman, durasi, JSON."""
import json
import os
import re
import subprocess
import sys


def nama_aman(teks, maks=80):
    teks = re.sub(r"[\\/:*?\"<>|]+", " ", str(teks or "tanpa-judul"))
    teks = re.sub(r"\s+", " ", teks).strip(" .")
    return (teks[:maks].strip() or "tanpa-judul")


def slug(teks):
    teks = nama_aman(teks).lower()
    return re.sub(r"[^a-z0-9]+", "-", teks).strip("-") or "tanpa-judul"


def durasi_detik(path):
    hasil = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path],
        capture_output=True, text=True)
    if hasil.returncode != 0:
        return None
    try:
        return float(json.loads(hasil.stdout)["format"]["duration"])
    except (KeyError, ValueError, json.JSONDecodeError):
        return None


def fmt_waktu(detik):
    detik = max(0, int(round(detik)))
    jam, sisa = divmod(detik, 3600)
    menit, dtk = divmod(sisa, 60)
    if jam:
        return f"{jam:02d}:{menit:02d}:{dtk:02d}"
    return f"{menit:02d}:{dtk:02d}"


def baca_json(path, bawaan=None):
    if not os.path.exists(path):
        return bawaan
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def tulis_json(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def simpan_json_pribadi(path, data):
    """Simpan berkas berisi rahasia dengan izin 600, nilai tidak dicetak."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)
    os.chmod(path, 0o600)


def wajib_alat(nama):
    from shutil import which
    if not which(nama):
        sys.exit(f"Alat {nama} belum terpasang. Pasang dulu, lalu ulangi.")
