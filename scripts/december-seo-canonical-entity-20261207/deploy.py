#!/usr/bin/env python3
"""
Atomic release311 deploy script with publish -> rollback -> forward verification,
SHA-256 live readbacks, and live IndexNow ping for all 21 fixed-canonical URLs.
"""

import hashlib
import json
import os
import sys
import urllib.request

LIVE_LINK = "/var/www/academic_saloon/current"
TMP_LINK = "/var/www/academic_saloon/.current-next"
SITE_URL = "https://akademsalon.ru"
INDEXNOW_KEY = "d485ac6cc21986723e6f627b37da7c5b"

CHECK_PATHS = [
    "index.html",
    "shop.html",
    "sitemap.xml",
    "dorabotka-vkr.html",
    "dorabotka-kursovoy.html",
    "kontrolnaya-rabota.html",
    "esse-na-zakaz.html",
    "diplomnaya-po-menedzhmentu.html",
    "diplomnaya-po-logopedii.html",
    "zakazat-vkr-moskva.html",
    "zakazat-vkr-spb.html",
    "magisterskaya-po-psihologii.html",
]

INDEXNOW_URLS = [
    "https://akademsalon.ru/",
    "https://akademsalon.ru/shop.html",
    "https://akademsalon.ru/dorabotka-vkr.html",
    "https://akademsalon.ru/dorabotka-kursovoy.html",
    "https://akademsalon.ru/kontrolnaya-rabota.html",
    "https://akademsalon.ru/esse-na-zakaz.html",
    "https://akademsalon.ru/diplomnaya-po-menedzhmentu.html",
    "https://akademsalon.ru/diplomnaya-po-pedagogike.html",
    "https://akademsalon.ru/diplomnaya-po-informatike.html",
    "https://akademsalon.ru/diplomnaya-po-marketingu.html",
    "https://akademsalon.ru/diplomnaya-po-finansam.html",
    "https://akademsalon.ru/diplomnaya-po-logopedii.html",
    "https://akademsalon.ru/kursovaya-po-gmu.html",
    "https://akademsalon.ru/kursovaya-po-marketingu.html",
    "https://akademsalon.ru/kursovaya-po-finansam.html",
    "https://akademsalon.ru/magisterskaya-po-psihologii.html",
    "https://akademsalon.ru/magisterskaya-po-ekonomike.html",
    "https://akademsalon.ru/magisterskaya-po-yurisprudencii.html",
    "https://akademsalon.ru/zakazat-vkr-kazan.html",
    "https://akademsalon.ru/zakazat-vkr-moskva.html",
    "https://akademsalon.ru/zakazat-vkr-spb.html",
    "https://akademsalon.ru/zakazat-vkr-ekaterinburg.html",
    "https://akademsalon.ru/zakazat-vkr-novosibirsk.html",
]


def atomic_switch(target: str):
    if os.path.lexists(TMP_LINK):
        os.unlink(TMP_LINK)
    os.symlink(target, TMP_LINK)
    os.replace(TMP_LINK, LIVE_LINK)


def fetch(path: str) -> bytes:
    url = f"{SITE_URL}/{path}"
    req = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=15) as r:
        assert r.status == 200, f"HTTP {r.status} for {url}"
        return r.read()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    assert len(sys.argv) == 2, "Usage: deploy.py <release_dir>"
    new_rel = os.path.realpath(sys.argv[1])
    old_rel = os.path.realpath(LIVE_LINK)
    assert os.path.isdir(new_rel), f"Not a dir: {new_rel}"
    assert new_rel != old_rel, "Already active!"

    print(f"Old live: {old_rel}")
    print(f"New live: {new_rel}")

    atomic_switch(new_rel)
    assert os.path.realpath(LIVE_LINK) == new_rel
    print("Step 1/4: Switched symlink -> NEW")

    atomic_switch(old_rel)
    assert os.path.realpath(LIVE_LINK) == old_rel
    print("Step 2/4: Verified atomic rollback -> OLD")

    atomic_switch(new_rel)
    assert os.path.realpath(LIVE_LINK) == new_rel
    print("Step 3/4: Switched symlink -> NEW (active)")

    ribbon = b'<script src="/6let-ribbon.js" defer></script>'
    for rel in CHECK_PATHS:
        disk = open(os.path.join(new_rel, rel), "rb").read()
        live = fetch(rel)
        norm = live.replace(ribbon, b"") if rel.endswith(".html") else live
        assert sha256_bytes(disk) == sha256_bytes(norm), f"SHA-256 mismatch on {rel}!"
        print(f"  OK 200 SHA256 {rel} ({len(live)} B)")

    health = fetch("api/health").decode("utf-8", errors="replace")
    print(f"  OK /api/health -> {health[:120]}")

    payload = json.dumps({
        "host": "akademsalon.ru",
        "key": INDEXNOW_KEY,
        "keyLocation": f"{SITE_URL}/{INDEXNOW_KEY}.txt",
        "urlList": INDEXNOW_URLS,
    }).encode("utf-8")
    for ep in ("https://yandex.com/indexnow", "https://api.indexnow.org/indexnow"):
        req = urllib.request.Request(ep, data=payload, headers={"Content-Type": "application/json; charset=utf-8"})
        with urllib.request.urlopen(req, timeout=15) as r:
            print(f"  OK IndexNow {ep} -> HTTP {r.status} ({len(INDEXNOW_URLS)} URLs)")

    print(f"\nDEPLOY_VERIFIED {new_rel}")


if __name__ == "__main__":
    main()
