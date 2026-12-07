#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Atomic deploy release312 with publish -> rollback -> forward + SHA-256 readbacks + /api/health + IndexNow."""
import hashlib, json, os, sys, urllib.request

CURRENT = "/var/www/academic_saloon/current"
RIBBON_SUB = b'<script src="/6let-ribbon.js" defer></script>'
INDEXNOW_KEY = "b84c7e1a9d3f4c2e8a1b5f6d7e2c9a40"

VERIFY_FILES = [
    "guide-skolko-stoit-diplomnaya.html",
    "guide-skolko-stoit-kursovaya.html",
    "avtorskiy-zakaz.html",
    "vedenie.html",
    "services.html",
    "guide-normocontrol.html",
    "guide-vkr-struktura.html",
    "guide-rinc-statya.html",
    "guide-zashchita-diploma.html",
    "guide-recenziya-na-vkr.html",
    "guide-kursovaya-za-nedelyu.html",
    "razbor-zamechaniy-nauchruka.html",
    "feed.xml",
    "yml-services.xml",
    "sitemap.xml",
]

def atomic_switch(target):
    tmp = CURRENT + ".new"
    if os.path.lexists(tmp):
        os.unlink(tmp)
    os.symlink(target, tmp)
    os.replace(tmp, CURRENT)
    assert os.path.realpath(CURRENT) == os.path.realpath(target)

def fetch(path):
    url = "https://akademsalon.ru/" + ("" if path == "index.html" else path)
    req = urllib.request.Request(url, headers={"User-Agent": "SalonDeployVerify/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        assert r.status == 200, f"{url} returned {r.status}"
        return r.read()

def main():
    new_dir = sys.argv[1]
    assert os.path.isdir(new_dir), f"Missing release dir: {new_dir}"
    old_dir = os.path.realpath(CURRENT)
    print("Old live:", old_dir)
    print("New live:", new_dir)

    atomic_switch(new_dir)
    print("Step 1/4: Switched symlink -> NEW")
    atomic_switch(old_dir)
    print("Step 2/4: Verified atomic rollback -> OLD")
    atomic_switch(new_dir)
    print("Step 3/4: Switched symlink -> NEW (active)")

    for fn in VERIFY_FILES:
        disk = open(os.path.join(new_dir, fn), "rb").read()
        live = fetch(fn).replace(RIBBON_SUB, b"")
        hd = hashlib.sha256(disk).hexdigest()
        hl = hashlib.sha256(live).hexdigest()
        assert hd == hl, f"SHA mismatch for {fn}: disk={hd} live={hl}"
        print(f"  OK 200 SHA256 {fn} ({len(disk)} B)")

    health = json.loads(fetch("api/health").decode("utf-8"))
    assert health.get("ok") is True, f"Health failed: {health}"
    print("  OK /api/health ->", json.dumps(health))

    # IndexNow ping for updated HTML pages
    html_urls = [f"https://akademsalon.ru/{fn}" for fn in VERIFY_FILES if fn.endswith(".html")]
    html_urls.extend([
        "https://akademsalon.ru/guide-prezentaciya-k-zashchite.html",
        "https://akademsalon.ru/guide-titulnyj-list.html",
    ])
    body = json.dumps({
        "host": "akademsalon.ru",
        "key": INDEXNOW_KEY,
        "keyLocation": f"https://akademsalon.ru/{INDEXNOW_KEY}.txt",
        "urlList": sorted(set(html_urls)),
    }).encode("utf-8")
    for ep in ["https://yandex.com/indexnow", "https://api.indexnow.org/indexnow"]:
        req = urllib.request.Request(ep, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                print(f"  OK IndexNow {ep} -> HTTP {r.status} ({len(set(html_urls))} URLs)")
        except Exception as e:
            print(f"  WARN IndexNow {ep} -> {e}")

    print(f"\nDEPLOY_VERIFIED {new_dir}")

if __name__ == "__main__":
    main()
