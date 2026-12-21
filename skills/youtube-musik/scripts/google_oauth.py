#!/usr/bin/env python3
"""OAuth Google Drive dan YouTube ala AceFile, sisi server Muse.

Pengguna membuat client_id/client_secret sekali di Google Cloud dan
memasukkannya lewat formulir aman Muse. Muse menyimpan pasangan itu
sebagai berkas JSON lokal izin 600 (client.json), TIDAK di dalam zip
skill dan tidak pernah ditempel di chat. Skrip ini membuat link
persetujuan, menukar kode tempelan 127.0.0.1 menjadi token, menyimpan
refresh token izin 600, dan memverifikasi koneksi. Nilai rahasia
tidak pernah dicetak.

Scope terkunci rancangan: Drive akses penuh khusus akun stok,
YouTube upload dan readonly.

Contoh:
  google_oauth.py auth-url
  google_oauth.py exchange "http://127.0.0.1/?code=4/xxx&scope=..."
  google_oauth.py verify
  google_oauth.py access-token   (untuk skrip lain, jangan tampilkan)
  google_oauth.py self-test
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from umum import simpan_json_pribadi  # noqa: E402

AUTH_ENDPOINT = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_ENDPOINT = os.environ.get(
    "GOOGLE_OAUTH_TOKEN_ENDPOINT", "https://oauth2.googleapis.com/token")
DRIVE_ABOUT = "https://www.googleapis.com/drive/v3/about?fields=user"
YT_CHANNEL = ("https://www.googleapis.com/youtube/v3/channels"
              "?part=snippet&mine=true")
REDIRECT_URI = "http://127.0.0.1"
SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly",
]
HERE = os.path.dirname(os.path.abspath(__file__))
CLIENT_FILE = os.environ.get(
    "GOOGLE_OAUTH_CLIENT_FILE",
    os.path.join(HERE, "..", "rahasia", "client.json"))
TOKEN_FILE = os.environ.get(
    "GOOGLE_OAUTH_TOKEN_FILE",
    os.path.join(HERE, "..", "rahasia", "token.json"))


def load_json(path, what):
    if not os.path.exists(path):
        sys.exit(f"{what} belum ada: {path}. Isi lewat formulir aman "
                 "dulu, jangan tempel di chat.")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def build_auth_url(client_id):
    params = {
        "client_id": client_id,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": " ".join(SCOPES),
        "access_type": "offline",
        "prompt": "consent",
    }
    return AUTH_ENDPOINT + "?" + urllib.parse.urlencode(params)


def extract_code(pasted):
    pasted = pasted.strip()
    if "code=" in pasted:
        query = urllib.parse.urlparse(pasted).query or pasted.split("?", 1)[-1]
        code = urllib.parse.parse_qs(query).get("code", [None])[0]
        if code:
            return code
    return pasted


def post_form(url, fields):
    body = urllib.parse.urlencode(fields).encode()
    req = urllib.request.Request(
        url, data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def get_json(url, access_token):
    req = urllib.request.Request(
        url, headers={"Authorization": f"Bearer {access_token}"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def refresh_access_token(client, refresh_token):
    hasil = post_form(TOKEN_ENDPOINT, {
        "client_id": client["client_id"],
        "client_secret": client["client_secret"],
        "refresh_token": refresh_token,
        "grant_type": "refresh_token",
    })
    return hasil["access_token"]


def access_token():
    client = load_json(CLIENT_FILE, "Berkas client")
    saved = load_json(TOKEN_FILE, "Berkas token")
    return refresh_access_token(client, saved["refresh_token"])


def cmd_auth_url(_args):
    client = load_json(CLIENT_FILE, "Berkas client")
    print(build_auth_url(client["client_id"]))


def cmd_exchange(args):
    client = load_json(CLIENT_FILE, "Berkas client")
    token = post_form(TOKEN_ENDPOINT, {
        "client_id": client["client_id"],
        "client_secret": client["client_secret"],
        "code": extract_code(args.pasted),
        "grant_type": "authorization_code",
        "redirect_uri": REDIRECT_URI,
    })
    if "refresh_token" not in token:
        sys.exit("Google tidak memberi refresh token; ulangi persetujuan "
                 "lalu tempel kode baru.")
    simpan_json_pribadi(TOKEN_FILE, {
        "refresh_token": token["refresh_token"],
        "scope": token.get("scope", ""),
        "token_type": token.get("token_type", "Bearer"),
    })
    print("Token tersimpan aman (nilai tidak ditampilkan). "
          f"Scope: {token.get('scope', '-')}")


def cmd_verify(_args):
    token = access_token()
    about = get_json(DRIVE_ABOUT, token)
    email = about.get("user", {}).get("emailAddress", "-")
    print(f"Drive tersambung sebagai: {email}")
    channel = get_json(YT_CHANNEL, token)
    items = channel.get("items") or []
    if items:
        nama = items[0].get("snippet", {}).get("title", "-")
        print(f"Channel YouTube tersambung: {nama}")
    else:
        print("YouTube tersambung, tetapi akun ini belum punya channel.")


def cmd_access_token(_args):
    # Hanya untuk dipanggil skrip lain lewat pipa, jangan ditampilkan
    # ke chat dan jangan disimpan di berkas biasa.
    print(access_token())


def cmd_self_test(_args):
    url = build_auth_url("contoh.apps.googleusercontent.com")
    assert "access_type=offline" in url and "prompt=consent" in url
    assert urllib.parse.quote(REDIRECT_URI, safe="") in url
    for scope in SCOPES:
        assert urllib.parse.quote(scope, safe="") in url
    assert extract_code("http://127.0.0.1/?code=4%2Fabc&scope=x") == "4/abc"
    assert extract_code("4/mentah") == "4/mentah"
    print("self-test lulus: link persetujuan, scope Drive dan YouTube, "
          "baca kode tempelan.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("auth-url").set_defaults(fn=cmd_auth_url)
    p = sub.add_parser("exchange")
    p.add_argument("pasted", help="alamat 127.0.0.1 lengkap atau kodenya")
    p.set_defaults(fn=cmd_exchange)
    sub.add_parser("verify").set_defaults(fn=cmd_verify)
    sub.add_parser("access-token").set_defaults(fn=cmd_access_token)
    sub.add_parser("self-test").set_defaults(fn=cmd_self_test)
    args = parser.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
