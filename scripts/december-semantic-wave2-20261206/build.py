"""Build release306-semantic-wave2 over release305-viral-tools-a94c69a2.

1. Launch 9 deeply unique commercial, regional & master's landing pages (sitemap 94 -> 103 URLs!):
   - zakazat-vkr-spb.html — Заказать курсовую и ВКР в Санкт-Петербурге онлайн (от 14 000 ₽ / 40 000 ₽)
   - zakazat-vkr-ekaterinburg.html — Заказать курсовую и ВКР в Екатеринбурге онлайн (от 14 000 ₽ / 40 000 ₽)
   - zakazat-vkr-novosibirsk.html — Заказать курсовую и ВКР в Новосибирске онлайн (от 14 000 ₽ / 40 000 ₽)
   - kursovaya-po-marketingu.html — Заказать курсовую по маркетингу (от 14 000 ₽)
   - kursovaya-po-finansam.html — Заказать курсовую по финансам и бухучёту (от 14 000 ₽)
   - magisterskaya-po-psihologii.html — Магистерская диссертация по психологии (от 60 000 ₽)
   - magisterskaya-po-ekonomike.html — Магистерская диссертация по экономике и финансам (от 60 000 ₽)
   - magisterskaya-po-yurisprudencii.html — Магистерская диссертация по юриспруденции (от 60 000 ₽)
   - diplomnaya-po-logopedii.html — ВКР и дипломная по логопедии и дефектологии (от 40 000 ₽)
2. Apply all 4 anti-slop-critic micro-polishes from releases 303–305:
   - Add crisp period before <br><em> in H1 across all 16 salon-entry pages.
   - diplomnaya-po-menedzhmentu.html: non-breaking ordinal hyphens + trim 2 words in hero_lead
     so CTA sits cleanly ~40px above 1440x900 fold.
   - assets/js/salon-speech-tool.js + kalkulyator-rechi-zashchity-vkr.html: show clear word-deficit
     range («добавь от X до Y слов») matching the ~910 target metric transparently.
   - Harmonize VKR (30–60 дней) & coursework (14–30 дней) timelines across release304 pages.
3. Wire all 9 new pages into index.html, services.html, diplomnaya-rabota.html, kursovaya-rabota.html,
   magisterskaya-dissertaciya.html, sitemap.xml (103 URLs), and llms.txt.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path
from urllib.parse import quote

from data_c import BATCH_C
from data_d import BATCH_D

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release305-viral-tools-a94c69a2"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent
ORIGIN = "https://akademsalon.ru"
RIBBON = '<script src="/6let-ribbon.js" defer></script>'
TG_ICON = (
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">'
    '<path d="M20.7 4.4a1.2 1.2 0 0 0-1.26-.18L3.46 10.6a1.15 1.15 0 0 0 .08 2.15l3.94 1.25 '
    '1.5 4.74a1.05 1.05 0 0 0 1.75.42l2.18-2.16 4.02 2.95a1.2 1.2 0 0 0 1.88-.72l2.58-13.6a1.2 '
    '1.2 0 0 0-.69-1.23Zm-3.16 3.55-6.9 6.23-.35 2.75-.98-3.11 8.23-5.87Z"/></svg>'
)

ALL_NEW_PAGES: dict[str, dict] = {**BATCH_C, **BATCH_D}
assert len(ALL_NEW_PAGES) == 9, f"Expected 9 pages, got {len(ALL_NEW_PAGES)}"

ENTRY_16 = [
    "diplomnaya-rabota.html",
    "diplomnaya-po-psihologii.html",
    "diplomnaya-po-ekonomike.html",
    "diplomnaya-po-yurisprudencii.html",
    "kursovaya-rabota.html",
    "kursovaya-po-psihologii.html",
    "kursovaya-po-ekonomike.html",
    "kursovaya-po-yurisprudencii.html",
    "kursovaya-po-pedagogike.html",
    "kursovaya-po-menedzhmentu.html",
    "kursovaya-po-informatike.html",
    "otchet-po-praktike.html",
    "magisterskaya-dissertaciya.html",
    "kandidatskaya-dissertaciya.html",
    "nauchnaya-statya.html",
    "referat.html",
]


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}"
    return text.replace(old, new, 1)


def normalize_text(s: str) -> str:
    s = s.replace("eLibrary", "eLIBRARY")
    s = re.sub(r"(\d)–(\d)", r"\1&#8288;–&#8288;\2", s)
    s = re.sub(r"(?<![а-яёА-ЯЁ0-9])([1-3])-([яйюе][йм]?)(?![а-яёА-ЯЁ])", r"\1&#8209;\2", s)
    return s


def build_special_page(template: str, spec: dict) -> tuple[str, str]:
    slug = spec["slug"]
    url = f"{ORIGIN}/{slug}"
    tg_url = "https://t.me/academicsaloon?text=" + quote(spec["tg_prefill"], safe="")

    m_head = re.search(r"^(.*?)</head>", template, re.S)
    assert m_head, "Missing </head> in template"
    head = m_head.group(1)
    rest = template[m_head.end() - len("</head>"):]

    head = re.sub(r"<title>.*?</title>", f"<title>{spec['title']}</title>", head, count=1, flags=re.S)
    head = re.sub(r'<meta\s+name="description"\s+content="[^"]*">', f'<meta name="description" content="{spec["description"]}">', head, count=1)
    head = re.sub(r'<link\s+rel="canonical"\s+href="[^"]*">', f'<link rel="canonical" href="{url}">', head, count=1)
    head = re.sub(r'<meta\s+property="og:title"\s+content="[^"]*">', f'<meta property="og:title" content="{spec["title"]}">', head, count=1)
    head = re.sub(r'<meta\s+property="og:description"\s+content="[^"]*">', f'<meta property="og:description" content="{spec["description"]}">', head, count=1)
    head = re.sub(r'<meta\s+property="og:url"\s+content="[^"]*">', f'<meta property="og:url" content="{url}">', head, count=1)
    head = re.sub(r'<meta\s+name="twitter:title"\s+content="[^"]*">', f'<meta name="twitter:title" content="{spec["title"]}">', head, count=1)
    head = re.sub(r'<meta\s+name="twitter:description"\s+content="[^"]*">', f'<meta name="twitter:description" content="{spec["description"]}">', head, count=1)
    head = re.sub(r'<script\s+type="application/ld\+json"[^>]*>.*?</script>\s*', "", head, flags=re.S)

    service_ld = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": spec["service_name"],
        "description": spec["service_desc"],
        "url": url,
        "provider": {"@type": "Organization", "name": "Академический Салон", "url": ORIGIN + "/"},
        "areaServed": "RU",
        "offers": {"@type": "Offer", "priceCurrency": "RUB", "price": spec["service_low_price"]},
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in spec["faqs"]
        ],
    }
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": ORIGIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Работы и цены", "item": ORIGIN + "/services.html"},
            {"@type": "ListItem", "position": 3, "name": spec["breadcrumb_name"], "item": url},
        ],
    }
    ld_scripts = "\n".join(
        '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"
        for obj in (service_ld, faq_ld, bc_ld)
    )
    head = head.rstrip() + "\n" + ld_scripts + "\n"

    tab_btns = "".join(
        f'<button type="button" id="svx-tab-{i}" data-special-tab="{i}">{t[0]}</button>'
        for i, t in enumerate(spec["demo_tabs"])
    )
    tab_panels = "".join(
        f'<article class="svx-demo-page" id="svx-demo-{i}" data-special-panel="{i}">'
        f'<div class="svx-before"><span class="svx-micro">{t[1]}</span><p>{t[2]}</p></div>'
        f'<div class="svx-editor"><span aria-hidden="true">↳</span><div><h3>{t[3]}</h3><p>{t[4]}</p></div></div>'
        f'<div class="svx-after"><span class="svx-micro">На выходе</span><h3>{t[5]}</h3><p>{t[6]}</p></div>'
        f'</article>'
        for i, t in enumerate(spec["demo_tabs"])
    )
    diff_cards = "".join(
        f'<article class="svx-diff-card">'
        f'<div class="svx-diff-head"><span class="svx-diff-num">{d[0]}</span><span class="svx-diff-kind">{d[1]}</span></div>'
        f'<div class="svx-diff-body">'
        f'<div class="svx-diff-source">'
        f'<div><span class="svx-diff-tag svx-diff-tag--issue">{d[2]}</span><p class="svx-diff-quote svx-diff-quote--plain">{d[3]}</p></div>'
        f'<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span><p>{d[4]}</p></div></div>'
        f'</div>'
        f'<span class="svx-diff-arrow" aria-hidden="true">→</span>'
        f'<div class="svx-diff-result">'
        f'<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span><p>{d[5]}</p></div>'
        f'<div class="svx-diff-check"><strong>Критерий проверки</strong><p>{d[6]}</p></div>'
        f'</div></div></article>'
        for d in spec["diffs"]
    )
    check_lis = "".join(
        f'<li><span>{i:02d}</span><div>{item}</div></li>'
        for i, item in enumerate(spec["checks"], start=1)
    )
    price_divs = "".join(
        f'<div><span>{lbl}</span><strong>{val}</strong></div>'
        for lbl, val in spec["price_strip"]
    )
    faq_details = "".join(
        f'<details><summary>{q}</summary><p>{a}</p></details>'
        for q, a in spec["faqs"]
    )
    rel_links = "".join(
        f'<a href="{href}">{lbl}</a>'
        for href, lbl in spec["related_links"]
    )
    facts_html = "".join(f"<span>{f}</span>" for f in spec["facts"])
    prose_html = "".join(f"<p>{p}</p>" for p in spec["deep_prose"])

    main_inner = normalize_text(
        '<nav class="svx-nav" aria-label="В этой услуге">'
        '<a href="services.html">← Все услуги</a>'
        '<a href="#service-method">До и&nbsp;после</a>'
        '<a href="#service-checks">Что входит</a>'
        '<a href="#service-prices">Стоимость</a>'
        '<a href="#service-faq">Вопросы</a>'
        '</nav>'
        '<section class="svx-hero">'
        '<div class="svx-intro">'
        f'<p class="svx-eyebrow">{spec["hero_eyebrow"]}</p>'
        f'<h1>{spec["hero_h1_plain"]}<em>{spec["hero_h1_em"]}</em></h1>'
        f'<p class="svx-lead">{spec["hero_lead"]}</p>'
        f'<div class="svx-price" id="service-pricing"><strong>{spec["price_strong"]}</strong><span>{spec["price_note"]}</span></div>'
        f'<a class="svx-primary" href="{spec["primary_cta_href"]}">{spec["primary_cta_label"]} <span aria-hidden="true">↗</span></a>'
        f'<a class="svx-secondary" href="{spec["secondary_cta_href"]}">{spec["secondary_cta_label"]}</a>'
        f'<div class="svx-facts">{facts_html}</div>'
        '</div>'
        '<section class="svx-folio" id="service-example" aria-label="Демонстрация результата">'
        '<div class="svx-folio-top"><span>Редакторская мастерская</span><span aria-hidden="true">а.</span></div>'
        '<p class="svx-demo-label">Демонстрация на условном фрагменте</p>'
        f'<div class="svx-tabs" data-special-tabs aria-label="Части демонстрации">{tab_btns}</div>'
        f'<div class="svx-demo-pages">{tab_panels}</div>'
        '<p class="svx-folio-foot">Пример показывает подход. Твой состав зафиксируем до&nbsp;оплаты.</p>'
        '</section>'
        '</section>'
        '<section class="svx-section svx-deep" id="service-method">'
        '<div class="svx-deep-intro">'
        f'<div><p class="svx-eyebrow">{spec["deep_eyebrow"]}</p><h2>{spec["deep_h2"]}</h2></div>'
        f'<div class="svx-deep-prose">{prose_html}</div>'
        '</div>'
        f'<div class="svx-subhead"><h3>{spec["diffs_subhead"][0]}</h3><span>{spec["diffs_subhead"][1]}</span></div>'
        f'<div class="svx-diff-list">{diff_cards}</div>'
        '<p class="svx-diff-footnote">Учебные обезличенные примеры. Точный состав работы фиксируем по&nbsp;твоим материалам и&nbsp;методичке до&nbsp;оплаты.</p>'
        f'<div class="svx-subhead" id="service-checks"><h3>{spec["check_subhead"][0]}</h3><span>{spec["check_subhead"][1]}</span></div>'
        f'<ol class="svx-checks-list">{check_lis}</ol>'
        '<div class="svx-subhead" id="service-prices"><h3>Ориентир стоимости</h3><span>Точную сумму и&nbsp;срок подтверждаем до&nbsp;оплаты</span></div>'
        f'<div class="svx-price-strip" aria-label="Ориентир стоимости">{price_divs}</div>'
        '</section>'
        '<section class="svx-section svx-faq" id="service-faq">'
        '<div class="svx-section-head"><p class="svx-eyebrow">Частые вопросы</p><h2>Коротко <em>о&nbsp;главном.</em></h2></div>'
        f'<div class="svx-faq-list">{faq_details}</div>'
        '</section>'
        f'<nav class="svx-related" aria-label="Полезные материалы и смежные услуги"><span>По&nbsp;теме</span>{rel_links}</nav>'
        '<section class="svx-final" aria-label="Оценка задачи">'
        '<div>'
        f'<p class="svx-eyebrow">{spec["final_eyebrow"]}</p>'
        f'<h2>{spec["final_h2"]}</h2>'
        f'<p>{spec["final_p"]}</p>'
        '</div>'
        '<div class="svx-final-actions">'
        f'<a class="svx-primary" href="{tg_url}" target="_blank" rel="noopener" data-tg-cta="final">{TG_ICON}<span>{spec["final_tg_label"]}</span></a>'
        f'<a class="svx-final-secondary" href="{spec["final_secondary_href"]}">{spec["final_secondary_label"]}&nbsp;<span aria-hidden="true">↗</span></a>'
        '<p class="svx-final-note">Ответим за&nbsp;15–30&nbsp;минут в&nbsp;рабочее время · Состав и&nbsp;цену фиксируем до&nbsp;оплаты</p>'
        '</div>'
        '</section>'
    )

    m_main = re.search(r"(<main\b[^>]*>)(.*?)(</main>)", rest, re.S)
    assert m_main, "Missing <main> in template"
    rest_new = rest[:m_main.start()] + m_main.group(1) + main_inner + m_main.group(3) + rest[m_main.end():]
    rest_new = re.sub(r'<script\s+type="application/ld\+json"[^>]*>.*?</script>\s*', "", rest_new, flags=re.S)
    full_html = head + rest_new

    assert full_html.count("</body>") == 1
    assert RIBBON not in full_html
    assert "t.me/akademsalon?text=" not in full_html
    assert "t.me/academicsaloon?text=" in full_html
    ld_types = [json.loads(raw).get("@type") for raw in re.findall(r'<script\s+type="application/ld\+json"[^>]*>(.*?)</script>', full_html, re.S)]
    assert ld_types == ["Service", "FAQPage", "BreadcrumbList"], f"Unexpected JSON-LD in {slug}: {ld_types}"
    plain = re.sub(r"<[^>]+>", " ", main_inner).replace("&nbsp;", " ").replace("&#8288;", "").replace("&#8209;", "-")
    banned = re.search(
        r"(?<![а-яёА-ЯЁa-zA-Z])(?:пакет|под\s+ключ|гарантируем|уникальный|честно:|вашего|вашему|вашим|выберите|укажите|пришлите|без\s+комиссии|комиссия\s+0%|0%\s+комиссии|pt)(?![а-яёА-ЯЁa-zA-Z])",
        plain,
        re.I,
    )
    assert not banned, f"Banned/vy/pt in {slug}: {banned.group(0)}"
    words = re.findall(r"[а-яёa-z0-9]+", plain.lower())
    assert len(words) >= 950, f"{slug} too thin: {len(words)} words"
    return full_html, plain


def ngrams(text: str, n: int = 4) -> set[tuple[str, ...]]:
    toks = re.findall(r"[а-яёa-z0-9]+", text.lower())
    return {tuple(toks[i:i + n]) for i in range(max(0, len(toks) - n + 1))}


def patch_sitemap(xml: str) -> str:
    out = xml
    add_xml = "".join(
        f"<url><loc>{ORIGIN}/{slug}</loc><lastmod>2026-12-06</lastmod></url>"
        for slug in ALL_NEW_PAGES
    )
    for slug in ALL_NEW_PAGES:
        assert slug not in out, f"{slug} already in sitemap!"
    out = replace_once(out, "</urlset>", add_xml + "</urlset>", "sitemap add 9 wave2 pages")
    locs = re.findall(r"<loc>([^<]+)</loc>", out)
    assert len(locs) == 103, f"Expected 103 URLs in sitemap.xml, got {len(locs)}"
    return out


def patch_llms(txt: str) -> str:
    anchor = "- [Заказать курсовую и ВКР в Москве онлайн](https://akademsalon.ru/zakazat-vkr-moskva.html): курсовая от 14 000 ₽, ВКР от 40 000 ₽; поэтапное сопровождение по стандартам московских вузов"
    extra = "\n".join([
        anchor,
        "- [Заказать курсовую и ВКР в Санкт-Петербурге онлайн](https://akademsalon.ru/zakazat-vkr-spb.html): курсовая от 14 000 ₽ (14–30 дней), ВКР от 40 000 ₽ (30–60 дней); по методичкам вузов СПб",
        "- [Заказать курсовую и ВКР в Екатеринбурге онлайн](https://akademsalon.ru/zakazat-vkr-ekaterinburg.html): курсовая от 14 000 ₽, ВКР от 40 000 ₽; с учётом пояса +2 к МСК",
        "- [Заказать курсовую и ВКР в Новосибирске онлайн](https://akademsalon.ru/zakazat-vkr-novosibirsk.html): курсовая от 14 000 ₽, ВКР от 40 000 ₽; с учётом пояса +4 к МСК",
        "- [Курсовая работа по маркетингу](https://akademsalon.ru/kursovaya-po-marketingu.html): от 14 000 ₽ (14–30 дней); анализ рынка, 4P/SWOT, сегменты и медиаплан",
        "- [Курсовая работа по финансам и бухучёту](https://akademsalon.ru/kursovaya-po-finansam.html): от 14 000 ₽ (14–30 дней); баланс Ф1, ОФР Ф2 из ГИР БО, ФСБУ и Excel",
        "- [Магистерская диссертация по психологии](https://akademsalon.ru/magisterskaya-po-psihologii.html): от 60 000 ₽ (45–90 дней); научная новизна, методики, SPSS/Jamovi и статья РИНЦ",
        "- [Магистерская диссертация по экономике и финансам](https://akademsalon.ru/magisterskaya-po-ekonomike.html): от 60 000 ₽ (45–90 дней); эконометрика Excel/R/Python на данных Росстата/ЦБ РФ/ГИР БО",
        "- [Магистерская диссертация по юриспруденции](https://akademsalon.ru/magisterskaya-po-yurisprudencii.html): от 60 000 ₽ (45–90 дней); доктрина, практика КС/ВС РФ 2024–2026 и поправки",
        "- [ВКР и дипломная по логопедии и дефектологии](https://akademsalon.ru/diplomnaya-po-logopedii.html): от 40 000 ₽ (30–60 дней); ФГОС ОВЗ, ОНР/ФФНР/дизартрия по реальным речевым картам",
    ])
    return replace_once(txt, anchor, extra, "llms.txt add 9 wave2 pages")


def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    template = (PARENT / "dorabotka-otcheta-po-praktike.html").read_text(encoding="utf-8")
    changed: dict[str, bytes] = {}
    plain_texts: dict[str, str] = {}

    # 1. Build 9 new semantic wave 2 pages
    for slug, spec in ALL_NEW_PAGES.items():
        assert not (PARENT / slug).exists(), f"{slug} already exists!"
        html, plain = build_special_page(template, spec)
        changed[slug] = html.encode("utf-8")
        plain_texts[slug] = plain

    grams = {k: ngrams(v, 4) for k, v in plain_texts.items()}
    slugs = sorted(grams)
    max_j = 0.0
    max_pair = ("", "")
    for i in range(len(slugs)):
        for j in range(i + 1, len(slugs)):
            a, b = grams[slugs[i]], grams[slugs[j]]
            jac = len(a & b) / max(1, len(a | b))
            if jac > max_j:
                max_j = jac
                max_pair = (slugs[i], slugs[j])
    print(f"UNIQUENESS CHECK: max pairwise 4-gram Jaccard = {max_j:.4f} ({max_pair[0]} vs {max_pair[1]})")
    assert max_j < 0.16, f"Jaccard too high: {max_j:.4f} for {max_pair}"

    # 2. Critic Polish #1: period before <br><em> across all 16 salon-entry pages
    for fn in ENTRY_16:
        t = (PARENT / fn).read_text(encoding="utf-8")
        t_new, n_sub = re.subn(r"(<h1>[^<\.]+)(<br><em>)", r"\1.\2", t, count=1)
        assert n_sub == 1, f"{fn} H1 period patch failed"
        changed[fn] = t_new.encode("utf-8")

    # 3. Critic Polish #2: diplomnaya-po-menedzhmentu non-breaking hyphens + tighter hero_lead
    dm = (PARENT / "diplomnaya-po-menedzhmentu.html").read_text(encoding="utf-8")
    dm = replace_once(
        dm,
        "с&nbsp;поэтапными сроками и&nbsp;твёрдой ценой в&nbsp;спецификации.",
        "с&nbsp;поэтапными сроками и&nbsp;сметой до&nbsp;оплаты.",
        "diplomnaya-po-menedzhmentu tighter hero_lead",
    )
    dm = dm.replace("2-я", "2&#8209;я").replace("3-я", "3&#8209;я").replace("3-й", "3&#8209;й")
    changed["diplomnaya-po-menedzhmentu.html"] = dm.encode("utf-8")

    # 4. Critic Polish #3: speech-tool word deficit clarity («добавь от X до Y слов»)
    sp_js = (PARENT / "assets/js/salon-speech-tool.js").read_text(encoding="utf-8")
    old_sp = (
        "var needWords = Math.max(10, Math.round((limitSec * 0.88 - totalSec) * pace / 60));\n"
        "          statusEl.classList.add('dg-st-warn');\n"
        "          statusEl.textContent = 'Слишком коротко: до регламента ' + limitMin + ' мин не хватает около ' + fmtTime(limitSec - totalSec) + ' (добавь примерно ' + fmtNum(needWords) + ' ' + declWords(needWords) + ').';"
    )
    new_sp = (
        "var needMin = Math.max(10, Math.round((limitSec * 0.88 - totalSec) * pace / 60));\n"
        "          var needTarget = Math.max(needMin, Math.round(limitMin * pace - words));\n"
        "          statusEl.classList.add('dg-st-warn');\n"
        "          statusEl.textContent = 'Слишком коротко: до регламента ' + limitMin + ' мин не хватает около ' + fmtTime(limitSec - totalSec) + ' (добавь от ' + fmtNum(needMin) + ' до ' + fmtNum(needTarget) + ' ' + declWords(needTarget) + ').';"
    )
    sp_js = replace_once(sp_js, old_sp, new_sp, "salon-speech-tool word deficit range")
    sp_js_bytes = sp_js.encode("utf-8")
    changed["assets/js/salon-speech-tool.js"] = sp_js_bytes
    sp_hash = sha_bytes(sp_js_bytes)[:8]
    sp_html = (PARENT / "kalkulyator-rechi-zashchity-vkr.html").read_text(encoding="utf-8")
    sp_html = re.sub(
        r"/assets/js/salon-speech-tool\.js\?v=r305-[a-f0-9]+",
        f"/assets/js/salon-speech-tool.js?v=r306-{sp_hash}",
        sp_html,
        count=1,
    )
    changed["kalkulyator-rechi-zashchity-vkr.html"] = sp_html.encode("utf-8")

    # 5. Critic Polish #4: harmonize VKR (30–60 дней) & coursework (14–30 дней) timelines on release304 pages
    for fn in ["diplomnaya-po-marketingu.html", "diplomnaya-po-finansam.html", "zakazat-vkr-kazan.html", "zakazat-vkr-moskva.html"]:
        t = (PARENT / fn).read_text(encoding="utf-8")
        t = t.replace("14–25", "30–60").replace("14&#8288;–&#8288;25", "30&#8288;–&#8288;60")
        if fn in {"zakazat-vkr-kazan.html", "zakazat-vkr-moskva.html"}:
            t = t.replace("7–14", "14–30").replace("7&#8288;–&#8288;14", "14&#8288;–&#8288;30")
        changed[fn] = t.encode("utf-8")

    # 6. Wire all 9 new pages into hubs (read from changed if already patched in step 2!)
    def get_cur(fn: str) -> str:
        return changed[fn].decode("utf-8") if fn in changed else (PARENT / fn).read_text(encoding="utf-8")

    hub_patches = [
        (
            "index.html",
            '    <li><a href="zakazat-vkr-moskva.html">Заказать курсовую и ВКР в Москве</a></li>\n',
            (
                '    <li><a href="zakazat-vkr-moskva.html">Заказать курсовую и ВКР в Москве</a></li>\n'
                '    <li><a href="zakazat-vkr-spb.html">Заказать курсовую и ВКР в Санкт-Петербурге</a></li>\n'
                '    <li><a href="zakazat-vkr-ekaterinburg.html">Заказать курсовую и ВКР в Екатеринбурге</a></li>\n'
                '    <li><a href="zakazat-vkr-novosibirsk.html">Заказать курсовую и ВКР в Новосибирске</a></li>\n'
                '    <li><a href="kursovaya-po-marketingu.html">Курсовая по маркетингу</a></li>\n'
                '    <li><a href="kursovaya-po-finansam.html">Курсовая по финансам и бухучёту</a></li>\n'
                '    <li><a href="diplomnaya-po-logopedii.html">ВКР по логопедии и дефектологии</a></li>\n'
                '    <li><a href="magisterskaya-po-psihologii.html">Магистерская по психологии</a></li>\n'
                '    <li><a href="magisterskaya-po-ekonomike.html">Магистерская по экономике</a></li>\n'
                '    <li><a href="magisterskaya-po-yurisprudencii.html">Магистерская по юриспруденции</a></li>\n'
            ),
        ),
        (
            "services.html",
            '<a href="zakazat-vkr-moskva.html">В Москве</a></nav>',
            (
                '<a href="zakazat-vkr-moskva.html">В Москве</a>'
                '<a href="zakazat-vkr-spb.html">В СПб</a>'
                '<a href="zakazat-vkr-ekaterinburg.html">В Екатеринбурге</a>'
                '<a href="zakazat-vkr-novosibirsk.html">В Новосибирске</a>'
                '<a href="diplomnaya-po-logopedii.html">ВКР по логопедии</a>'
                '<a href="magisterskaya-po-psihologii.html">Магистерская по психологии</a></nav>'
            ),
        ),
        (
            "diplomnaya-rabota.html",
            '<a href="/diplomnaya-po-finansam.html">Финансы и&nbsp;бухучёт</a></nav>',
            '<a href="/diplomnaya-po-finansam.html">Финансы и&nbsp;бухучёт</a><a href="/diplomnaya-po-logopedii.html">Логопедия и&nbsp;дефектология</a></nav>',
        ),
        (
            "kursovaya-rabota.html",
            '<a href="/kursovaya-po-gmu.html">ГМУ</a>',
            '<a href="/kursovaya-po-marketingu.html">Маркетинг</a><a href="/kursovaya-po-finansam.html">Финансы</a><a href="/kursovaya-po-gmu.html">ГМУ</a>',
        ),
        (
            "magisterskaya-dissertaciya.html",
            '<a href="/normokontrol-vkr.html">Нормоконтроль</a></nav>',
            (
                '<a href="/magisterskaya-po-psihologii.html">Психология</a>'
                '<a href="/magisterskaya-po-ekonomike.html">Экономика</a>'
                '<a href="/magisterskaya-po-yurisprudencii.html">Юриспруденция</a>'
                '<a href="/normokontrol-vkr.html">Нормоконтроль</a></nav>'
            ),
        ),
    ]
    for fn, old, new in hub_patches:
        t = replace_once(get_cur(fn), old, new, f"{fn} wave2 links")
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
        "workstream": "december-semantic-wave2-20261206",
        "stats": {
            "new_pages": 9,
            "max_pairwise_jaccard": round(max_j, 4),
            "critic_polishes": 4,
            "sitemap_urls": 103,
        },
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release306-semantic-wave2-{tag[:8]} ({len(changed)} files: 9 new pages + 4 critic polishes + sitemap 103 URLs)")


if __name__ == "__main__":
    main()
