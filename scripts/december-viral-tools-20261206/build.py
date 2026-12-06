"""Build release305-viral-tools over release304-semantic-wave1-6673ca40.

Launch 2 free, zero-login client-side SEO tools on dedicated indexable URLs
(sitemap 92 -> 94 URLs) designed for organic student bookmarks, natural backlinks,
and strong behavioral signals (ПФ / ИКС):
  1. generator-spiska-literatury-gost.html — Генератор списка литературы по ГОСТ Р 7.0.5-2008
  2. kalkulyator-rechi-zashchity-vkr.html — Калькулятор времени речи и слайдов к защите ВКР

Static CSP-compliant assets:
  - assets/css/salon-viral-tools.css (0 !important, Light & Dark AAA, responsive 390px)
  - assets/js/salon-gost-tool.js
  - assets/js/salon-speech-tool.js

Wired into tools.html, index.html, normokontrol-vkr.html, podgotovka-k-zashchite-vkr.html,
guide-spisok-literatury.html, guide-rech-na-zashchitu.html, sitemap.xml (94 URLs), and llms.txt.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release304-semantic-wave1-6673ca40"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent
ORIGIN = "https://akademsalon.ru"
RIBBON = '<script src="/6let-ribbon.js" defer></script>'

FAQ_EXTRA_CSS = """
.dg-tool-app .dg-faq-list { border-top: 1px solid var(--t-line); }
.dg-tool-app .dg-faq-list details { border-bottom: 1px solid var(--t-line); }
.dg-tool-app .dg-faq-list summary {
  list-style: none; cursor: pointer; display: flex; align-items: center; justify-content: space-between;
  gap: 16px; min-height: 48px; padding: 14px 0; font-size: 16px; font-weight: 500; color: var(--t-ink);
}
.dg-tool-app .dg-faq-list summary::-webkit-details-marker { display: none; }
.dg-tool-app .dg-faq-list summary::after {
  content: "+"; font-size: 20px; line-height: 1; color: var(--t-muted); flex: 0 0 auto;
}
.dg-tool-app .dg-faq-list details[open] summary::after { content: "−"; color: var(--t-accent-bd); }
.dg-tool-app .dg-faq-list details p {
  margin: 0 0 16px; max-width: 68ch; color: var(--t-muted); font-size: 15px; line-height: 1.62;
}
"""


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}"
    return text.replace(old, new, 1)


def build_tool_page(
    template: str,
    slug: str,
    tool: dict,
    css_href: str,
    js_src: str,
    app_category: str,
    breadcrumb_name: str,
) -> str:
    url = f"{ORIGIN}/{slug}"
    m_head = re.search(r"^(.*?)</head>", template, re.S)
    assert m_head, "Missing </head>"
    head = m_head.group(1)
    rest = template[m_head.end() - len("</head>"):]

    head = re.sub(r"<title>.*?</title>", f"<title>{tool['title']}</title>", head, count=1, flags=re.S)
    head = re.sub(
        r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
        f'<meta name="description" content="{tool["description"]}" />',
        head,
        count=1,
    )
    head = re.sub(
        r'<link\s+rel="canonical"\s+href="[^"]*"\s*/?>',
        f'<link rel="canonical" href="{url}" />',
        head,
        count=1,
    )
    # Remove any old OG/Twitter/JSON-LD in template head and emit crisp fresh ones
    head = re.sub(r'<meta\s+(?:property="og:|name="twitter:)[^>]*>\s*', "", head)
    head = re.sub(r'<script\s+type="application/ld\+json"[^>]*>.*?</script>\s*', "", head, flags=re.S)

    og_tags = (
        f'<meta property="og:type" content="website">'
        f'<meta property="og:title" content="{tool["title"]}">'
        f'<meta property="og:description" content="{tool["description"]}">'
        f'<meta property="og:url" content="{url}">'
        f'<meta property="og:image" content="{ORIGIN}/assets/img/og-cover-v4.png">'
        f'<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{tool["title"]}">'
        f'<meta name="twitter:description" content="{tool["description"]}">'
    )

    app_ld = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": tool["title"],
        "description": tool["description"],
        "url": url,
        "applicationCategory": app_category,
        "operatingSystem": "All",
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "RUB"},
        "provider": {"@type": "Organization", "name": "Академический Салон", "url": ORIGIN + "/"},
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in tool["faqs"]
        ],
    }
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": ORIGIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Бесплатные инструменты", "item": ORIGIN + "/tools.html"},
            {"@type": "ListItem", "position": 3, "name": breadcrumb_name, "item": url},
        ],
    }
    ld_scripts = "\n".join(
        '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"
        for obj in (app_ld, faq_ld, bc_ld)
    )
    head = head.rstrip() + "\n" + og_tags + f'\n<link rel="stylesheet" href="{css_href}">\n' + ld_scripts + "\n"

    faq_html = (
        '<section class="dg-section" aria-labelledby="tool-faq-heading">'
        '<span class="dg-eyebrow">Частые вопросы</span>'
        '<h2 class="dg-split-h2" id="tool-faq-heading">Коротко <em>о&nbsp;главном</em></h2>'
        '<div class="dg-faq-list">'
        + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in tool["faqs"])
        + "</div></section>"
    )
    # Place FAQ inside the .dg-tool-app container right before its closing </div>
    main_app = tool["main_html"].rstrip()
    assert main_app.endswith("</div>"), f"main_html in {slug} must end with </div>"
    main_app = main_app[:-len("</div>")] + "\n" + faq_html + "\n</div>"

    main_inner = (
        '<nav class="lr-subnav" aria-label="Полезное">'
        '<a href="knowledge.html">Библиотека</a>'
        '<a href="tools.html">Инструменты</a>'
        '<a href="samples.html">Примеры работ</a>'
        '</nav>'
        '<a class="lt-back" href="tools.html">← Все инструменты</a>'
        '<header class="lt-hero">'
        '<p class="lr-kicker">БЕСПЛАТНО · БЕЗ РЕГИСТРАЦИИ · В БРАУЗЕРЕ</p>'
        f'<h1>{tool["h1"]}</h1>'
        f'<p>{tool["lead"]}</p>'
        '</header>'
        + main_app
    )

    m_main = re.search(r"<main\b[^>]*>.*?</main>", rest, re.S)
    assert m_main, "Missing <main> in template"
    rest_new = rest[:m_main.start()] + '<main id="main" class="lr-main lt-main">' + main_inner + "</main>" + rest[m_main.end():]
    # Remove any template JSON-LD in body and replace salon-tools.js with our dedicated tool script
    rest_new = re.sub(r'<script\s+type="application/ld\+json"[^>]*>.*?</script>\s*', "", rest_new, flags=re.S)
    rest_new = re.sub(r'<script\s+src="assets/js/salon-tools\.js[^"]*"></script>', f'<script defer src="{js_src}"></script>', rest_new, count=1)
    assert js_src in rest_new, f"Failed to attach {js_src} in {slug}"

    full_html = head + rest_new
    assert full_html.count("</body>") == 1 and RIBBON not in full_html
    ld_types = [json.loads(raw).get("@type") for raw in re.findall(r'<script\s+type="application/ld\+json"[^>]*>(.*?)</script>', full_html, re.S)]
    assert ld_types == ["WebApplication", "FAQPage", "BreadcrumbList"], f"Unexpected JSON-LD in {slug}: {ld_types}"
    return full_html


def patch_sitemap(xml: str) -> str:
    out = xml
    refreshed = {
        "",
        "tools.html",
        "normokontrol-vkr.html",
        "podgotovka-k-zashchite-vkr.html",
        "guide-spisok-literatury.html",
        "guide-rech-na-zashchitu.html",
    }

    def upd(m: re.Match) -> str:
        url = m.group(1)
        rel = url.replace(ORIGIN + "/", "")
        if rel in refreshed:
            return f"<url><loc>{url}</loc><lastmod>2026-12-06</lastmod></url>"
        return m.group(0)

    out = re.sub(r"<url><loc>(https://akademsalon\.ru/[^<]*)</loc>(?:<lastmod>[^<]*</lastmod>)?</url>", upd, out)
    add_xml = (
        f"<url><loc>{ORIGIN}/generator-spiska-literatury-gost.html</loc><lastmod>2026-12-06</lastmod></url>"
        f"<url><loc>{ORIGIN}/kalkulyator-rechi-zashchity-vkr.html</loc><lastmod>2026-12-06</lastmod></url>"
    )
    assert "generator-spiska-literatury-gost.html" not in out
    assert "kalkulyator-rechi-zashchity-vkr.html" not in out
    out = replace_once(out, "</urlset>", add_xml + "</urlset>", "sitemap add 2 viral tools")
    locs = re.findall(r"<loc>([^<]+)</loc>", out)
    assert len(locs) == 94, f"Expected 94 URLs in sitemap.xml, got {len(locs)}"
    return out


def patch_llms(txt: str) -> str:
    anchor = "## Контакты"
    block = (
        "## Бесплатные онлайн-инструменты (без регистрации)\n\n"
        "- [Генератор списка литературы по ГОСТ Р 7.0.5-2008](https://akademsalon.ru/generator-spiska-literatury-gost.html): оформление книг, статей, сайтов, законов и диссертаций, сноски [1, с. 42] и алфавитная сортировка\n"
        "- [Калькулятор времени речи и слайдов к защите ВКР](https://akademsalon.ru/kalkulyator-rechi-zashchity-vkr.html): расчёт точного тайминга доклада, числа слайдов, бюджета слов по 5 разделам и живой секундомер репетиции\n\n"
        + anchor
    )
    return replace_once(txt, anchor, block, "llms.txt add viral tools section")


def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    payload = json.loads((OUT_DIR / "tools_payload.json").read_text(encoding="utf-8"))
    template = (PARENT / "proverka-istochnikov-vkr.html").read_text(encoding="utf-8")

    css_text = (payload["tool_css"].rstrip() + "\n" + FAQ_EXTRA_CSS.strip() + "\n")
    assert "!important" not in css_text, "CSS must contain zero !important!"
    css_bytes = css_text.encode("utf-8")
    gost_js_bytes = (payload["gost_tool"]["js_code"].rstrip() + "\n").encode("utf-8")
    speech_js_bytes = (payload["speech_tool"]["js_code"].rstrip() + "\n").encode("utf-8")

    css_href = f"/assets/css/salon-viral-tools.css?v=r305-{sha_bytes(css_bytes)[:8]}"
    gost_js_src = f"/assets/js/salon-gost-tool.js?v=r305-{sha_bytes(gost_js_bytes)[:8]}"
    speech_js_src = f"/assets/js/salon-speech-tool.js?v=r305-{sha_bytes(speech_js_bytes)[:8]}"

    changed: dict[str, bytes] = {
        "assets/css/salon-viral-tools.css": css_bytes,
        "assets/js/salon-gost-tool.js": gost_js_bytes,
        "assets/js/salon-speech-tool.js": speech_js_bytes,
    }

    changed["generator-spiska-literatury-gost.html"] = build_tool_page(
        template,
        "generator-spiska-literatury-gost.html",
        payload["gost_tool"],
        css_href,
        gost_js_src,
        "EducationalApplication",
        "Генератор списка литературы по ГОСТ",
    ).encode("utf-8")

    changed["kalkulyator-rechi-zashchity-vkr.html"] = build_tool_page(
        template,
        "kalkulyator-rechi-zashchity-vkr.html",
        payload["speech_tool"],
        css_href,
        speech_js_src,
        "UtilitiesApplication",
        "Калькулятор речи и слайдов к защите ВКР",
    ).encode("utf-8")

    # Wire into tools.html, index.html, normokontrol-vkr, podgotovka-k-zashchite-vkr, guides
    tl = (PARENT / "tools.html").read_text(encoding="utf-8")
    tl = replace_once(
        tl,
        "Четыре небольших инструмента. Начни со своего материала, без регистрации.",
        "Шесть бесплатных инструментов. Начни со своего материала, без регистрации.",
        "tools.html lead count 4->6",
    )
    tl = replace_once(
        tl,
        '<small>До трёх замечаний · без регистрации</small></div><b aria-hidden="true">↗</b></a></div>',
        (
            '<small>До трёх замечаний · без регистрации</small></div><b aria-hidden="true">↗</b></a>'
            '<a href="generator-spiska-literatury-gost.html"><span class="lt-symbol" aria-hidden="true">ГОСТ</span><div><h2>Список литературы</h2><p>Собери библиографию по ГОСТ Р 7.0.5-2008: книги, статьи, сайты, законы и сортировка.</p><small>Бесплатно · сноски и копирование</small></div><b aria-hidden="true">↗</b></a>'
            '<a href="kalkulyator-rechi-zashchity-vkr.html"><span class="lt-symbol" aria-hidden="true">◷</span><div><h2>Тайминг речи ВКР</h2><p>Посчитай точное время доклада, число слайдов и отрепетируй с секундомером.</p><small>Регламент 5 / 7 / 10 мин · без регистрации</small></div><b aria-hidden="true">↗</b></a>'
            '</div>'
        ),
        "tools.html add 2 viral tool cards",
    )
    changed["tools.html"] = tl.encode("utf-8")

    link_patches = [
        (
            "index.html",
            '    <li><a href="komissiya-0.html#rehearsal">Тренажёр вопросов к защите</a></li>\n  </ul>',
            (
                '    <li><a href="generator-spiska-literatury-gost.html">Генератор списка литературы по ГОСТ</a></li>\n'
                '    <li><a href="kalkulyator-rechi-zashchity-vkr.html">Калькулятор речи и слайдов к защите ВКР</a></li>\n'
                '    <li><a href="komissiya-0.html#rehearsal">Тренажёр вопросов к защите</a></li>\n  </ul>'
            ),
        ),
        (
            "normokontrol-vkr.html",
            '<a href="/guide-spisok-literatury.html">Список литературы по ГОСТ</a>',
            '<a href="/generator-spiska-literatury-gost.html">Генератор списка литературы по ГОСТ</a><a href="/guide-spisok-literatury.html">Список литературы по ГОСТ</a>',
        ),
        (
            "podgotovka-k-zashchite-vkr.html",
            '<a href="/guide-rech-na-zashchitu.html">Гайд: структура речи на&nbsp;защиту диплома</a>',
            '<a href="/kalkulyator-rechi-zashchity-vkr.html">Калькулятор времени речи и&nbsp;слайдов</a><a href="/guide-rech-na-zashchitu.html">Гайд: структура речи на&nbsp;защиту диплома</a>',
        ),
        (
            "guide-spisok-literatury.html",
            '<a class="dg-btn dg-btn--secondary" href="/normokontrol-vkr.html">О нормоконтроле</a></div>',
            '<a class="dg-btn dg-btn--secondary" href="/generator-spiska-literatury-gost.html">Генератор по ГОСТ (бесплатно)</a><a class="dg-btn dg-btn--secondary" href="/normokontrol-vkr.html">О нормоконтроле</a></div>',
        ),
        (
            "guide-rech-na-zashchitu.html",
            '<a class="dg-btn dg-btn--secondary" href="/podgotovka-k-zashchite-vkr.html">Комплект к защите</a></div>',
            '<a class="dg-btn dg-btn--secondary" href="/kalkulyator-rechi-zashchity-vkr.html">Калькулятор речи (бесплатно)</a><a class="dg-btn dg-btn--secondary" href="/podgotovka-k-zashchite-vkr.html">Комплект к защите</a></div>',
        ),
    ]
    for fn, old, new in link_patches:
        t = (PARENT / fn).read_text(encoding="utf-8")
        t = replace_once(t, old, new, f"{fn} viral tool link")
        assert t.count("</body>") == 1 and RIBBON not in t
        changed[fn] = t.encode("utf-8")

    changed["sitemap.xml"] = patch_sitemap((PARENT / "sitemap.xml").read_text(encoding="utf-8")).encode("utf-8")
    changed["llms.txt"] = patch_llms((PARENT / "llms.txt").read_text(encoding="utf-8")).encode("utf-8")

    old_hashes: dict[str, str | None] = {}
    new_hashes: dict[str, str] = {}
    h_tag = hashlib.sha256()
    with tarfile.open(OUT_DIR / "payload.tar.gz", "w:gz") as tar:
        for rel in sorted(changed):
            data = changed[rel]
            p = PARENT / rel
            old_hashes[rel] = sha_bytes(p.read_bytes()) if p.exists() else None
            new_hashes[rel] = sha_bytes(data)
            h_tag.update(rel.encode("utf-8"))
            h_tag.update(new_hashes[rel].encode("ascii"))
            info = tarfile.TarInfo(name=rel)
            info.size = len(data)
            info.mode = 0o644
            tar.addfile(info, io.BytesIO(data))

    tag = h_tag.hexdigest()[:16]
    plan = {
        "previous": PREVIOUS,
        "tag": tag,
        "workstream": "december-viral-tools-20261206",
        "stats": {"new_tools": 2, "assets": 3, "hubs_and_guides_linked": 6, "sitemap_urls": 94},
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release305-viral-tools-{tag[:8]} ({len(changed)} files: 2 free tools + 3 assets + 6 linked pages + sitemap 94 URLs)")


if __name__ == "__main__":
    main()
