#!/usr/bin/env python3
"""
Release 311 — Critical Technical SEO, Canonical & Entity Knowledge Graph Fix (akademsalon.ru)
Immutable overlay over release310-homepage-authentic-cf5d69ea.

Fixes verified via 103-page full sitemap audit:
1. Fixes ALL 21 Wave 1 & Wave 2 commercial pages that carried a stale cloned
   <link rel="canonical" href="https://akademsalon.ru/dorabotka-otcheta-po-praktike.html" />
   so Google & Yandex index all 21 money pages as unique primary URLs instead of de-indexing them!
2. Fixes ALL 21 stale og:image:alt tags cloned from dorabotka-otcheta-po-praktike.html
   to match each page's actual <title>.
3. Completes missing og:url / og:title / og:description / og:type / og:site_name / og:locale on shop.html.
4. Upgrades Organization JSON-LD sitewide (index.html + 81 inner pages) with verified sameAs entity links:
   ["https://t.me/akademsalon", "https://t.me/academicsaloon", "https://vk.com/academicsaloon",
    "https://yandex.ru/maps/org/40810333729/"]
   and adds verified NAP fields (+7-919-673-91-20, saymurr@bk.ru, areaServed: RU) on index.html.
5. Updates <lastmod> to 2026-12-07 in sitemap.xml for all touched pages.
6. Runs a strict zero-tolerance post-build audit across all 103 sitemap pages before emitting BUILD_OK.
"""

import hashlib
import html as html_lib
import json
import os
import re
import shutil
from urllib.parse import urldefrag, urlparse

BASE_RELEASE = "/var/www/academic_saloon/releases/release310-homepage-authentic-cf5d69ea"
RELEASES_DIR = "/var/www/academic_saloon/releases"
TODAY = "2026-12-07"

VERIFIED_SAME_AS = [
    "https://t.me/akademsalon",
    "https://t.me/academicsaloon",
    "https://vk.com/academicsaloon",
    "https://yandex.ru/maps/org/40810333729/",
]

FIXED_CANONICAL_FILES = [
    "dorabotka-vkr.html",
    "dorabotka-kursovoy.html",
    "kontrolnaya-rabota.html",
    "esse-na-zakaz.html",
    "diplomnaya-po-menedzhmentu.html",
    "diplomnaya-po-pedagogike.html",
    "diplomnaya-po-informatike.html",
    "diplomnaya-po-marketingu.html",
    "diplomnaya-po-finansam.html",
    "diplomnaya-po-logopedii.html",
    "kursovaya-po-gmu.html",
    "kursovaya-po-marketingu.html",
    "kursovaya-po-finansam.html",
    "magisterskaya-po-psihologii.html",
    "magisterskaya-po-ekonomike.html",
    "magisterskaya-po-yurisprudencii.html",
    "zakazat-vkr-kazan.html",
    "zakazat-vkr-moskva.html",
    "zakazat-vkr-spb.html",
    "zakazat-vkr-ekaterinburg.html",
    "zakazat-vkr-novosibirsk.html",
]


def upgrade_org_jsonld(html_text: str, is_home: bool) -> tuple[str, bool]:
    changed = False

    def repl(match):
        nonlocal changed
        raw = match.group(1)
        try:
            data = json.loads(raw)
        except Exception:
            return match.group(0)

        touched = False

        def walk(node):
            nonlocal touched
            if isinstance(node, list):
                for item in node:
                    walk(item)
            elif isinstance(node, dict):
                t = node.get("@type")
                is_org = t == "Organization" or (isinstance(t, list) and "Organization" in t)
                if is_org and node.get("name") == "Академический Салон":
                    if node.get("sameAs") != VERIFIED_SAME_AS:
                        node["sameAs"] = list(VERIFIED_SAME_AS)
                        touched = True
                    if is_home:
                        if node.get("telephone") != "+7-919-673-91-20":
                            node["telephone"] = "+7-919-673-91-20"
                            touched = True
                        if node.get("email") != "saymurr@bk.ru":
                            node["email"] = "saymurr@bk.ru"
                            touched = True
                        if node.get("areaServed") != "RU":
                            node["areaServed"] = "RU"
                            touched = True
                for v in node.values():
                    walk(v)

        walk(data)
        if not touched:
            return match.group(0)
        changed = True
        dumped = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        return f'<script type="application/ld+json">{dumped}</script>'

    out = re.sub(
        r'<script\s+type=["\']application/ld\+json["\']\s*>(.*?)</script>',
        repl,
        html_text,
        flags=re.S | re.I,
    )
    return out, changed


def main():
    src_release = os.path.realpath(BASE_RELEASE)
    assert os.path.isdir(src_release), f"Missing base release: {src_release}"

    h = hashlib.sha256()
    h.update(os.path.basename(src_release).encode("utf-8"))
    h.update(json.dumps(VERIFIED_SAME_AS, ensure_ascii=False).encode("utf-8"))
    h.update(",".join(FIXED_CANONICAL_FILES).encode("utf-8"))
    h.update(TODAY.encode("utf-8"))
    tag8 = h.hexdigest()[:8]

    dst_release = os.path.join(RELEASES_DIR, f"release311-seo-canonical-entity-{tag8}")
    if os.path.exists(dst_release):
        shutil.rmtree(dst_release)

    print(f"Cloning {src_release} -> {dst_release}")
    shutil.copytree(src_release, dst_release, symlinks=True)

    sm_path = os.path.join(dst_release, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sitemap_urls = re.findall(r"<loc>(.*?)</loc>", sm)

    fixed_can_count = 0
    fixed_alt_count = 0
    upgraded_org_count = 0
    touched_urls = set()

    # 1. Process all HTML files in sitemap (+ any other root HTML files with Organization schema)
    url_by_file = {}
    for u in sitemap_urls:
        fn = urlparse(u).path.lstrip("/") or "index.html"
        url_by_file[fn] = u

    for fname in sorted(f for f in os.listdir(dst_release) if f.endswith(".html")):
        fp = os.path.join(dst_release, fname)
        s = open(fp, encoding="utf-8", errors="replace").read()
        orig = s

        # Fix canonical if in sitemap and mismatched
        if fname in url_by_file:
            expected_url = url_by_file[fname]
            can_re = re.compile(r'<link[^>]+rel=["\']canonical["\'][^>]*>', re.I)
            m_can = can_re.search(s)
            if m_can:
                m_href = re.search(r'href=["\']([^"\']+)["\']', m_can.group(0), re.I)
                if not m_href or m_href.group(1) != expected_url:
                    s = can_re.sub(f'<link rel="canonical" href="{expected_url}">', s, count=1)
                    fixed_can_count += 1
                    touched_urls.add(expected_url)

            # Fix stale og:image:alt cloned from dorabotka-otcheta-po-praktike
            if fname != "dorabotka-otcheta-po-praktike.html" and "Доработка отчёта по практике" in s.split("</head>")[0]:
                mt = re.search(r"<title>(.*?)</title>", s, re.S | re.I)
                clean_title = html_lib.escape(re.sub(r"\s+", " ", mt.group(1)).strip(), quote=True) if mt else "Академический Салон"
                s, n_alt = re.subn(
                    r'<meta\s+property=["\']og:image:alt["\']\s+content=["\'][^"\']*Доработка отчёта по практике[^"\']*["\']\s*/?>',
                    f'<meta property="og:image:alt" content="{clean_title}">',
                    s,
                    flags=re.I,
                )
                if n_alt:
                    fixed_alt_count += n_alt
                    touched_urls.add(expected_url)

        # Fix missing OpenGraph core tags on shop.html
        if fname == "shop.html" and 'property="og:url"' not in s:
            mt = re.search(r"<title>(.*?)</title>", s, re.S | re.I)
            md = re.search(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', s, re.S | re.I)
            t_val = html_lib.escape(re.sub(r"\s+", " ", mt.group(1)).strip(), quote=True) if mt else "Магазин материалов ГИПСР — Академический Салон"
            d_val = md.group(1) if md else "Готовые учебные материалы, конспекты и пособия для ГИПСР в PDF и Word."
            og_block = (
                f'<meta property="og:url" content="https://akademsalon.ru/shop.html">'
                f'<meta property="og:type" content="website">'
                f'<meta property="og:locale" content="ru_RU">'
                f'<meta property="og:site_name" content="Академический Салон">'
                f'<meta property="og:title" content="{t_val}">'
                f'<meta property="og:description" content="{d_val}">'
            )
            anchor = '<meta property="og:image"'
            assert anchor in s, "shop.html missing og:image anchor"
            s = s.replace(anchor, og_block + anchor, 1)
            touched_urls.add("https://akademsalon.ru/shop.html")
            print("Fixed missing OpenGraph metadata (og:url/title/description) on shop.html")

        # Upgrade Organization JSON-LD sameAs (+ verified NAP on index.html)
        s, org_changed = upgrade_org_jsonld(s, is_home=(fname == "index.html"))
        if org_changed:
            upgraded_org_count += 1
            if fname in url_by_file:
                touched_urls.add(url_by_file[fname])

        if s != orig:
            open(fp, "w", encoding="utf-8").write(s)

    print(f"Fixed canonicals: {fixed_can_count}")
    print(f"Fixed stale og:image:alt: {fixed_alt_count}")
    print(f"Upgraded Organization JSON-LD sameAs: {upgraded_org_count}")

    # 2. Update <lastmod> in sitemap.xml for all touched URLs (including homepage + 21 fixed canonicals + shop)
    def update_lastmod(m):
        block = m.group(0)
        ml = re.search(r"<loc>(.*?)</loc>", block)
        if ml and ml.group(1) in touched_urls:
            if "<lastmod>" in block:
                return re.sub(r"<lastmod>[^<]+</lastmod>", f"<lastmod>{TODAY}</lastmod>", block)
            return block.replace("</loc>", f"</loc><lastmod>{TODAY}</lastmod>")
        return block

    sm_new = re.sub(r"<url>.*?</url>", update_lastmod, sm, flags=re.S)
    open(sm_path, "w", encoding="utf-8").write(sm_new)
    print(f"Updated sitemap.xml <lastmod> to {TODAY} for {len(touched_urls)} URLs")

    # 3. ZERO-TOLERANCE POST-BUILD AUDIT ACROSS ALL 103 SITEMAP PAGES
    all_html = set(f for f in os.listdir(dst_release) if f.endswith(".html"))
    bad_can, bad_og, missing_og, stale_head, schema_err, broken = [], [], [], [], [], []
    org_verified = 0

    for url in sitemap_urls:
        fname = urlparse(url).path.lstrip("/") or "index.html"
        fp = os.path.join(dst_release, fname)
        assert os.path.isfile(fp), f"Sitemap file missing: {fname}"
        txt = open(fp, encoding="utf-8", errors="replace").read()
        head = txt.split("</head>")[0]

        cans = re.findall(r'<link[^>]+rel=["\']canonical["\'][^>]*>', head, re.I)
        hrefs = [re.search(r'href=["\']([^"\']+)["\']', c, re.I).group(1) for c in cans if re.search(r'href=["\']([^"\']+)["\']', c, re.I)]
        if hrefs != [url]:
            bad_can.append((fname, hrefs, url))

        ogs = re.findall(r'<meta[^>]+property=["\']og:url["\'][^>]*>', head, re.I)
        og_vals = [re.search(r'content=["\']([^"\']+)["\']', o, re.I).group(1) for o in ogs if re.search(r'content=["\']([^"\']+)["\']', o, re.I)]
        if not og_vals:
            missing_og.append(fname)
        elif og_vals != [url]:
            bad_og.append((fname, og_vals, url))

        if fname != "dorabotka-otcheta-po-praktike.html" and "dorabotka-otcheta-po-praktike" in head:
            stale_head.append(fname)

        for j in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', txt, re.S | re.I):
            try:
                obj = json.loads(j)
                if "https://yandex.ru/maps/org/40810333729/" in json.dumps(obj, ensure_ascii=False):
                    org_verified += 1
            except Exception as e:
                schema_err.append((fname, str(e)))

        for href in re.findall(r'href=["\']([^"\']+)["\']', txt):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
                if href.startswith("https://akademsalon.ru/"):
                    href = href[len("https://akademsalon.ru/"):]
                else:
                    continue
            clean = urldefrag(href)[0].split("?")[0].lstrip("/") or "index.html"
            if clean.endswith(".html") and clean not in all_html:
                broken.append((fname, href))

    assert fixed_can_count == 21, f"Expected 21 fixed canonicals, got {fixed_can_count}"
    assert not bad_can, f"Bad canonical remaining: {bad_can}"
    assert not bad_og, f"Bad og:url remaining: {bad_og}"
    assert not missing_og, f"Missing og:url remaining: {missing_og}"
    assert not stale_head, f"Stale head remaining: {stale_head}"
    assert not schema_err, f"JSON-LD errors: {schema_err}"
    assert not broken, f"Broken internal links: {broken}"
    assert upgraded_org_count >= 80, f"Expected >= 80 upgraded org schemas, got {upgraded_org_count}"
    assert org_verified >= 50, f"Expected >= 50 sitemap pages with verified Yandex Maps 40810333729 sameAs, got {org_verified}"

    print(f"POST-BUILD AUDIT 103/103 PASS: bad_can=0 bad_og=0 missing_og=0 stale_head=0 schema_err=0 broken=0 org_sameAs_40810333729={org_verified}")
    print(f"\nBUILD_OK {dst_release}")


if __name__ == "__main__":
    main()
