#!/usr/bin/env python3
"""
Atomic release307 deploy script with publish -> rollback -> forward verification
and SHA-256 readback checks against live https://akademsalon.ru.
"""

import hashlib
import os
import subprocess
import sys
import urllib.request

LIVE_LINK = "/var/www/academic_saloon/current"
TMP_LINK = "/var/www/academic_saloon/.current-next"
SITE_URL = "https://akademsalon.ru"

CHECK_PATHS = [
    "assets/css/salon-sections-v2.css",
    "assets/js/salon-sections-v2.js",
    "assets/js/salon-catalogue.js",
    "index.html",
    "services.html",
    "tools.html",
    "knowledge.html",
    "reviews.html",
    "diplomnaya-rabota.html",
    "kursovaya-rabota.html",
    "guarantees.html",
    "samples.html",
    "magisterskaya-po-psihologii.html",
    "kursovaya-po-finansam.html",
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

    # 1. Publish forward
    atomic_switch(new_rel)
    assert os.path.realpath(LIVE_LINK) == new_rel
    print("Step 1/4: Switched symlink -> NEW")

    # 2. Verify rollback works cleanly
    atomic_switch(old_rel)
    assert os.path.realpath(LIVE_LINK) == old_rel
    print("Step 2/4: Verified atomic rollback -> OLD")

    # 3. Switch forward again
    atomic_switch(new_rel)
    assert os.path.realpath(LIVE_LINK) == new_rel
    print("Step 3/4: Switched symlink -> NEW (active)")

    # 4. Live HTTP + SHA-256 readback + /api/health
    ribbon = b'<script src="/6let-ribbon.js" defer></script>'
    for rel in CHECK_PATHS:
        disk = open(os.path.join(new_rel, rel), "rb").read()
        live = fetch(rel)
        live_norm = live.replace(ribbon, b"") if rel.endswith(".html") else live
        assert sha256_bytes(disk) == sha256_bytes(live_norm), f"SHA-256 mismatch on {rel}!"
        print(f"  OK 200 SHA256 {rel} ({len(live)} B)")

    health = fetch("api/health").decode("utf-8", errors="replace")
    print(f"  OK /api/health -> {health[:120]}")
    print(f"\nDEPLOY_VERIFIED {new_rel}")


if __name__ == "__main__":
    main()
