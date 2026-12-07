#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build release314-verified-contacts from release313-gost-title-generator-9f2dabc4.
- Publish owner-confirmed canonical contacts visibly on:
  1) index.html (and home-v4.html) footer: +7 (919) 673-91-20 & saymurr@bk.ru (clickable, theme-safe)
  2) priyomnaya.html: native .sp-route-card phone + email cards & ContactPage/Organization JSON-LD
  3) requisites.html: section 2.1/2.2 phone + saymurr@bk.ru (keeping support@akademsalon.ru as secondary)
- Ensure Organization JSON-LD across all pages carries telephone: +7-919-673-91-20, email: saymurr@bk.ru,
  areaServed: RU, and verified sameAs including https://yandex.ru/maps/org/40810333729/
- Update sitemap.xml <lastmod>2026-12-08</lastmod> & run strict 104/104 zero-error audit
"""
import hashlib
import json
import os
import re
import shutil
import xml.etree.ElementTree as ET

SRC_RELEASE = os.path.realpath("/var/www/academic_saloon/current")
RELEASES_DIR = "/var/www/academic_saloon/releases"
TODAY = "2026-12-08"

PHONE_DISPLAY = "+7&nbsp;(919)&nbsp;673-91-20"
PHONE_HREF = "tel:+79196739120"
PHONE_SCHEMA = "+7-919-673-91-20"
EMAIL = "saymurr@bk.ru"
CANON_SAME_AS = [
    "https://t.me/akademsalon",
    "https://t.me/academicsaloon",
    "https://vk.com/academicsaloon",
    "https://yandex.ru/maps/org/40810333729/"
]

def replace_exact(txt, old, new, label):
    if old not in txt:
        raise RuntimeError(f"Anchor not found for {label}: {old[:120]!r}")
    return txt.replace(old, new, 1)

def upgrade_org_ld(txt):
    """Ensure every Organization node in JSON-LD carries telephone, email, areaServed & canonical sameAs."""
    changed = False
    def patch_node(obj):
        nonlocal changed
        if isinstance(obj, list):
            for it in obj:
                patch_node(it)
        elif isinstance(obj, dict):
            t = obj.get("@type")
            is_org = (t == "Organization") or (isinstance(t, list) and "Organization" in t)
            if is_org and ("Академический" in str(obj.get("name", "")) or "akademsalon.ru" in str(obj.get("url", ""))):
                if obj.get("telephone") != PHONE_SCHEMA:
                    obj["telephone"] = PHONE_SCHEMA
                    changed = True
                if obj.get("email") != EMAIL:
                    obj["email"] = EMAIL
                    changed = True
                if obj.get("areaServed") != "RU":
                    obj["areaServed"] = "RU"
                    changed = True
                cur_same = obj.get("sameAs") or []
                if isinstance(cur_same, str):
                    cur_same = [cur_same]
                merged = list(dict.fromkeys(list(cur_same) + CANON_SAME_AS))
                if merged != cur_same:
                    obj["sameAs"] = merged
                    changed = True
            for v in obj.values():
                if isinstance(v, (dict, list)):
                    patch_node(v)

    pat = re.compile(r'(<script type="application/ld\+json">)([\s\S]*?)(</script>)')
    def repl(m):
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        before = changed
        patch_node(d)
        if changed != before:
            return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
        return m.group(0)

    new_txt = pat.sub(repl, txt)
    return new_txt, changed

def main():
    tmp_dir = "/tmp/release314-build"
    if os.path.exists(tmp_dir):
        shutil.rmtree(tmp_dir)
    print(f"Cloning {SRC_RELEASE} -> {tmp_dir}")
    shutil.copytree(SRC_RELEASE, tmp_dir, symlinks=True)

    touched = set()

    # 1. index.html (& home-v4.html if it shares the footer-copy block)
    footer_re = re.compile(r'(<div class="footer-copy">\s*©\s*2026\s*Академический Салон\.<br>\s*akademsalon\.ru<br>)')
    contact_line = (
        f'\n          <a href="{PHONE_HREF}" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">{PHONE_DISPLAY}</a>'
        f' · <a href="mailto:{EMAIL}" style="color:inherit;text-decoration:underline;text-underline-offset:3px;">{EMAIL}</a><br>'
    )
    for fn in ["index.html", "home-v4.html"]:
        fp = os.path.join(tmp_dir, fn)
        if os.path.exists(fp):
            t = open(fp, encoding="utf-8").read()
            if footer_re.search(t):
                t = footer_re.sub(rf'\g<1>{contact_line}', t, count=1)
                open(fp, "w", encoding="utf-8").write(t)
                touched.add(fn)
            elif fn == "index.html":
                raise RuntimeError("index.html footer-copy pattern not found!")

    # 2. priyomnaya.html — add native .sp-route-card phone + email + ContactPage JSON-LD
    pr_fp = os.path.join(tmp_dir, "priyomnaya.html")
    pr = open(pr_fp, encoding="utf-8").read()
    pr_anchor = '<a class="sp-route-card" href="https://t.me/academic_saloon_bot" target="_blank" rel="noopener"><span class="sp-route-icon" aria-hidden="true">↗</span><div><h3>Удобнее в Telegram</h3><p>Напиши боту и передай файлы прямо в чате.</p><strong>Открыть чат ↗</strong></div></a></aside>'
    pr_cards = (
        '<a class="sp-route-card" href="https://t.me/academic_saloon_bot" target="_blank" rel="noopener">'
        '<span class="sp-route-icon" aria-hidden="true">↗</span>'
        '<div><h3>Удобнее в Telegram</h3><p>Напиши боту и передай файлы прямо в чате.</p><strong>Открыть чат ↗</strong></div></a>'
        f'<a class="sp-route-card" href="{PHONE_HREF}">'
        '<span class="sp-route-icon" aria-hidden="true">☎</span>'
        '<div><h3>Телефон</h3><p>Ежедневно, 09:00–21:00 (МСК). Работаем онлайн по&nbsp;всей России.</p>'
        f'<strong>{PHONE_DISPLAY}</strong></div></a>'
        f'<a class="sp-route-card" href="mailto:{EMAIL}">'
        '<span class="sp-route-icon" aria-hidden="true">@</span>'
        '<div><h3>Электронная почта</h3><p>Для прямых обращений, файлов и&nbsp;официальных вопросов.</p>'
        f'<strong>{EMAIL}</strong></div></a></aside>'
    )
    pr = replace_exact(pr, pr_anchor, pr_cards, "priyomnaya.html contact cards")
    contact_ld = {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "name": "Контакты и приёмная — Академический Салон",
        "url": "https://akademsalon.ru/priyomnaya.html",
        "mainEntity": {
            "@type": "Organization",
            "name": "Академический Салон",
            "url": "https://akademsalon.ru/",
            "telephone": PHONE_SCHEMA,
            "email": EMAIL,
            "areaServed": "RU",
            "sameAs": CANON_SAME_AS
        }
    }
    pr = replace_exact(
        pr,
        "</head>",
        '<script type="application/ld+json">' + json.dumps(contact_ld, ensure_ascii=False, separators=(",", ":")) + "</script>\n</head>",
        "priyomnaya.html ContactPage JSON-LD"
    )
    open(pr_fp, "w", encoding="utf-8").write(pr)
    touched.add("priyomnaya.html")

    # 3. requisites.html — add phone & primary email saymurr@bk.ru cleanly in section 2.1 & 2.2
    rq_fp = os.path.join(tmp_dir, "requisites.html")
    rq = open(rq_fp, encoding="utf-8").read()
    rq = replace_exact(
        rq,
        '    <li>Электронная почта (обращения, претензии): <a href="mailto:support@akademsalon.ru">support@akademsalon.ru</a>;</li>',
        f'    <li>Телефон (ежедневно, 09:00–21:00 МСК): <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a>;</li>\n'
        f'    <li>Электронная почта (обращения, претензии): <a href="mailto:{EMAIL}">{EMAIL}</a> (резервный адрес: <a href="mailto:support@akademsalon.ru">support@akademsalon.ru</a>);</li>',
        "requisites.html 2.1 contacts"
    )
    rq = replace_exact(
        rq,
        'на support@akademsalon.ru,',
        f'на {EMAIL} (или support@akademsalon.ru),',
        "requisites.html 2.2 email"
    )
    open(rq_fp, "w", encoding="utf-8").write(rq)
    touched.add("requisites.html")

    # 4. Upgrade Organization JSON-LD sitewide across all HTML files
    org_upgraded = 0
    for fn in sorted(os.listdir(tmp_dir)):
        if not fn.endswith(".html"):
            continue
        fp = os.path.join(tmp_dir, fn)
        t = open(fp, encoding="utf-8", errors="ignore").read()
        nt, ch = upgrade_org_ld(t)
        if ch:
            open(fp, "w", encoding="utf-8").write(nt)
            org_upgraded += 1
            touched.add(fn)
    print(f"Upgraded Organization JSON-LD (phone + email + sameAs) across {org_upgraded} HTML files")

    # 5. Update sitemap.xml <lastmod> to TODAY for key touched pages
    sm_fp = os.path.join(tmp_dir, "sitemap.xml")
    sm = open(sm_fp, encoding="utf-8").read()
    for fn in ["index.html", "priyomnaya.html", "requisites.html"]:
        u = "https://akademsalon.ru/" if fn == "index.html" else f"https://akademsalon.ru/{fn}"
        sm = re.sub(rf"(<url>\s*<loc>{re.escape(u)}</loc>\s*<lastmod>)[^<]+(</lastmod>)", rf"\g<1>{TODAY}\g<2>", sm, count=1)
    ET.fromstring(sm)
    open(sm_fp, "w", encoding="utf-8").write(sm)

    # 6. STRICT 104/104 ZERO-TOLERANCE AUDIT
    locs = re.findall(r"<loc>(https://akademsalon\.ru(?:/[^<]*)?)</loc>", sm)
    assert len(locs) == 104, f"Expected 104 URLs, got {len(locs)}"
    pages = ["index.html" if not u.replace("https://akademsalon.ru", "").strip("/") else u.replace("https://akademsalon.ru", "").strip("/") for u in locs]

    bad_can = bad_og = missing_og = stale_head = schema_err = old_phone = 0
    for fn in pages:
        h_txt = open(os.path.join(tmp_dir, fn), encoding="utf-8").read()
        exp = "https://akademsalon.ru/" if fn == "index.html" else f"https://akademsalon.ru/{fn}"
        mc = re.search(r'<link\s+rel="canonical"\s+href="([^"]+)"', h_txt)
        if not mc or mc.group(1) != exp:
            bad_can += 1
        mo = re.search(r'<meta\s+property="og:url"\s+content="([^"]+)"', h_txt)
        if not mo:
            missing_og += 1
        elif mo.group(1) != exp:
            bad_og += 1
        if fn != "dorabotka-otcheta-po-praktike.html" and "dorabotka-otcheta-po-praktike" in h_txt[:5000]:
            stale_head += 1
        if "237-12-33" in h_txt or "2371233" in h_txt:
            old_phone += 1
        for m in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', h_txt):
            try:
                json.loads(m.group(1))
            except Exception as e:
                schema_err += 1
                print("SCHEMA_ERR:", fn, e)

    # Assert visible contacts on all 3 primary verification pages
    for fn in ["index.html", "priyomnaya.html", "requisites.html"]:
        t = open(os.path.join(tmp_dir, fn), encoding="utf-8").read()
        assert "tel:+79196739120" in t and "mailto:saymurr@bk.ru" in t, f"Missing visible contacts on {fn}"

    assert bad_can == 0 and bad_og == 0 and missing_og == 0 and stale_head == 0 and schema_err == 0 and old_phone == 0
    h = hashlib.sha256()
    for fn in ["index.html", "priyomnaya.html", "requisites.html", "sitemap.xml"]:
        h.update(fn.encode())
        h.update(open(os.path.join(tmp_dir, fn), "rb").read())
    short = h.hexdigest()[:8]
    final_dir = os.path.join(RELEASES_DIR, f"release314-verified-contacts-{short}")
    if os.path.exists(final_dir):
        shutil.rmtree(final_dir)
    shutil.move(tmp_dir, final_dir)
    print(f"POST-BUILD AUDIT 104/104 PASS: bad_can=0 bad_og=0 missing_og=0 stale_head=0 schema_err=0 old_phone=0 org_upgraded={org_upgraded}")
    print(f"BUILD_OK {final_dir}")

if __name__ == "__main__":
    main()
