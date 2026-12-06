"""Build release304-semantic-wave1 over release303-head-intent-352ae001.

Launch 10 deeply unique, zero-duplication commercial & regional landing pages
on salon-special-v2.css (sitemap 82 -> 92 URLs):
  1. kontrolnaya-rabota.html — Контрольная и самостоятельная работа на заказ (от 2 500 ₽)
  2. esse-na-zakaz.html — Эссе на заказ по предмету (от 2 500 ₽)
  3. diplomnaya-po-menedzhmentu.html — Заказать ВКР и дипломную по менеджменту (от 40 000 ₽)
  4. diplomnaya-po-pedagogike.html — Заказать ВКР и дипломную по педагогике и логопедии (от 40 000 ₽)
  5. diplomnaya-po-informatike.html — Заказать ВКР и дипломную по информатике и ИТ (от 40 000 ₽)
  6. diplomnaya-po-marketingu.html — Заказать ВКР и дипломную по маркетингу (от 40 000 ₽)
  7. diplomnaya-po-finansam.html — Заказать ВКР по финансам, кредиту и бухучёту (от 40 000 ₽)
  8. kursovaya-po-gmu.html — Заказать курсовую и ВКР по ГМУ (от 14 000 ₽ / 40 000 ₽)
  9. zakazat-vkr-kazan.html — Заказать курсовую и ВКР в Казани (от 14 000 ₽ / 40 000 ₽)
 10. zakazat-vkr-moskva.html — Заказать курсовую и ВКР в Москве онлайн (от 14 000 ₽ / 40 000 ₽)

Also wire all 10 pages into index.html (hv-catalog), services.html, diplomnaya-rabota.html,
kursovaya-rabota.html, sitemap.xml (92 URLs), and llms.txt, and enforce strict pairwise
4-gram Jaccard uniqueness (< 0.18) + exact 3-schema JSON-LD + zero banned/vy/pt tokens.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path
from urllib.parse import quote

from data_a import BATCH_A
from data_b import BATCH_B

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release303-head-intent-352ae001"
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

ALL_NEW_PAGES: dict[str, dict] = {**BATCH_A, **BATCH_B}
assert len(ALL_NEW_PAGES) == 10, f"Expected 10 pages, got {len(ALL_NEW_PAGES)}"

REFRESHED_HUBS = {
    "",
    "services.html",
    "diplomnaya-rabota.html",
    "kursovaya-rabota.html",
}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}"
    return text.replace(old, new, 1)


def normalize_text(s: str) -> str:
    # Keep consistent Russian typography & prevent awkward numeric range wraps
    s = s.replace("eLibrary", "eLIBRARY")
    s = re.sub(r"(\d)–(\d)", r"\1&#8288;–&#8288;\2", s)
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
    plain = re.sub(r"<[^>]+>", " ", main_inner).replace("&nbsp;", " ").replace("&#8288;", "")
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

    def upd(m: re.Match) -> str:
        url = m.group(1)
        rel = url.replace(ORIGIN + "/", "")
        if rel in REFRESHED_HUBS:
            return f"<url><loc>{url}</loc><lastmod>2026-12-06</lastmod></url>"
        return m.group(0)

    out = re.sub(r"<url><loc>(https://akademsalon\.ru/[^<]*)</loc>(?:<lastmod>[^<]*</lastmod>)?</url>", upd, out)
    add_xml = "".join(
        f"<url><loc>{ORIGIN}/{slug}</loc><lastmod>2026-12-06</lastmod></url>"
        for slug in ALL_NEW_PAGES
    )
    for slug in ALL_NEW_PAGES:
        assert slug not in out, f"{slug} already in sitemap!"
    out = replace_once(out, "</urlset>", add_xml + "</urlset>", "sitemap add 10 new semantic pages")
    locs = re.findall(r"<loc>([^<]+)</loc>", out)
    assert len(locs) == 92, f"Expected 92 URLs in sitemap.xml, got {len(locs)}"
    return out


def patch_llms(txt: str) -> str:
    anchor = (
        "- [Доработка курсовой работы по замечаниям](https://akademsalon.ru/dorabotka-kursovoy.html): "
        "от 9 000 ₽ (3–7 дней); правки к сессии по замечаниям преподавателя, связка 1-й и 2-й глав, "
        "ручная переработка черновика после ИИ и оформление по методичке"
    )
    extra = "\n".join([
        anchor,
        "- [Контрольная и самостоятельная работа на заказ](https://akademsalon.ru/kontrolnaya-rabota.html): от 2 500 ₽ (2–7 дней); пошаговые решения задач, кейсы, формулы и пояснения",
        "- [Эссе на заказ](https://akademsalon.ru/esse-na-zakaz.html): от 2 500 ₽ (2–5 дней); академическое эссе с тезисом, контраргументом и проверяемыми первоисточниками",
        "- [ВКР и дипломная по менеджменту](https://akademsalon.ru/diplomnaya-po-menedzhmentu.html): от 40 000 ₽; организационный анализ, SWOT/PESTEL, KPI, процессы и эффект мер",
        "- [ВКР и дипломная по педагогике и логопедии](https://akademsalon.ru/diplomnaya-po-pedagogike.html): от 40 000 ₽; ФГОС, 3 этапа эксперимента по реальным протоколам и матстатистика",
        "- [ВКР и дипломная по информатике и ИТ](https://akademsalon.ru/diplomnaya-po-informatike.html): от 40 000 ₽; пояснительная записка ГОСТ 7.32/ЕСПД, ER/UML, описание кода и расчёт эффекта",
        "- [ВКР и дипломная по маркетингу](https://akademsalon.ru/diplomnaya-po-marketingu.html): от 40 000 ₽; CJM, 4P/7P, юнит-экономика (CAC, LTV, ROMI) и медиаплан",
        "- [ВКР по финансам, кредиту и бухучёту](https://akademsalon.ru/diplomnaya-po-finansam.html): от 40 000 ₽; баланс Ф1 и ОФР Ф2 по ФСБУ/РСБУ, ликвидность и модели Альтмана/Сайфуллина–Кадыкова",
        "- [Курсовая и ВКР по ГМУ](https://akademsalon.ru/kursovaya-po-gmu.html): курсовая от 14 000 ₽, ВКР от 40 000 ₽; 131-ФЗ, 44-ФЗ, бюджет региона, ЕИС и Росстат",
        "- [Заказать курсовую и ВКР в Казани](https://akademsalon.ru/zakazat-vkr-kazan.html): курсовая от 14 000 ₽, ВКР от 40 000 ₽; домашний регион мастерской, онлайн по методичкам вузов Казани",
        "- [Заказать курсовую и ВКР в Москве онлайн](https://akademsalon.ru/zakazat-vkr-moskva.html): курсовая от 14 000 ₽, ВКР от 40 000 ₽; поэтапное сопровождение по стандартам московских вузов",
    ])
    return replace_once(txt, anchor, extra, "llms.txt add 10 semantic wave1 pages")


def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    template = (PARENT / "dorabotka-otcheta-po-praktike.html").read_text(encoding="utf-8")
    changed: dict[str, bytes] = {}
    plain_texts: dict[str, str] = {}

    for slug, spec in ALL_NEW_PAGES.items():
        assert not (PARENT / slug).exists(), f"{slug} already exists!"
        html, plain = build_special_page(template, spec)
        changed[slug] = html.encode("utf-8")
        plain_texts[slug] = plain

    # Enforce strict pairwise 4-gram Jaccard uniqueness across all 10 new pages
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
    assert max_j < 0.18, f"Jaccard too high: {max_j:.4f} for {max_pair}"

    # Wire into core hubs
    hub_patches = [
        (
            "index.html",
            '    <li><a href="komissiya-0.html#rehearsal">Тренажёр вопросов к защите</a></li>\n  </ul>',
            (
                '    <li><a href="kontrolnaya-rabota.html">Контрольная работа на заказ</a></li>\n'
                '    <li><a href="esse-na-zakaz.html">Эссе на заказ</a></li>\n'
                '    <li><a href="diplomnaya-po-menedzhmentu.html">ВКР по менеджменту</a></li>\n'
                '    <li><a href="diplomnaya-po-pedagogike.html">ВКР по педагогике</a></li>\n'
                '    <li><a href="diplomnaya-po-informatike.html">ВКР по информатике и ИТ</a></li>\n'
                '    <li><a href="diplomnaya-po-marketingu.html">ВКР по маркетингу</a></li>\n'
                '    <li><a href="diplomnaya-po-finansam.html">ВКР по финансам и бухучёту</a></li>\n'
                '    <li><a href="kursovaya-po-gmu.html">Курсовая и ВКР по ГМУ</a></li>\n'
                '    <li><a href="zakazat-vkr-kazan.html">Заказать курсовую и ВКР в Казани</a></li>\n'
                '    <li><a href="zakazat-vkr-moskva.html">Заказать курсовую и ВКР в Москве</a></li>\n'
                '    <li><a href="komissiya-0.html#rehearsal">Тренажёр вопросов к защите</a></li>\n  </ul>'
            ),
        ),
        (
            "services.html",
            '<a href="komissiya-0.html">Репетиция защиты</a></nav>',
            (
                '<a href="komissiya-0.html">Репетиция защиты</a>'
                '<a href="kontrolnaya-rabota.html">Контрольная работа</a>'
                '<a href="esse-na-zakaz.html">Эссе на заказ</a>'
                '<a href="kursovaya-po-gmu.html">Курсовая и ВКР по ГМУ</a>'
                '<a href="zakazat-vkr-kazan.html">В Казани</a>'
                '<a href="zakazat-vkr-moskva.html">В Москве</a></nav>'
            ),
        ),
        (
            "diplomnaya-rabota.html",
            '<a href="/diplomnaya-po-yurisprudencii.html">Право</a></nav>',
            (
                '<a href="/diplomnaya-po-yurisprudencii.html">Право</a>'
                '<a href="/diplomnaya-po-menedzhmentu.html">Менеджмент</a>'
                '<a href="/diplomnaya-po-pedagogike.html">Педагогика</a>'
                '<a href="/diplomnaya-po-informatike.html">Информатика и&nbsp;ИТ</a>'
                '<a href="/diplomnaya-po-marketingu.html">Маркетинг</a>'
                '<a href="/diplomnaya-po-finansam.html">Финансы и&nbsp;бухучёт</a></nav>'
            ),
        ),
        (
            "kursovaya-rabota.html",
            '<a href="/dorabotka-kursovoy.html">Доработка курсовой</a></nav>',
            (
                '<a href="/kursovaya-po-gmu.html">ГМУ</a>'
                '<a href="/dorabotka-kursovoy.html">Доработка курсовой</a>'
                '<a href="/zakazat-vkr-kazan.html">В&nbsp;Казани</a>'
                '<a href="/zakazat-vkr-moskva.html">В&nbsp;Москве</a></nav>'
            ),
        ),
    ]
    for fn, old, new in hub_patches:
        t = (PARENT / fn).read_text(encoding="utf-8")
        t = replace_once(t, old, new, f"{fn} semantic wave1 links")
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
        "workstream": "december-semantic-wave1-20261206",
        "stats": {
            "new_pages": 10,
            "max_pairwise_jaccard": round(max_j, 4),
            "hubs_updated": len(hub_patches),
            "sitemap_urls": 92,
        },
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release304-semantic-wave1-{tag[:8]} ({len(changed)} files: 10 new pages + 4 hubs + sitemap 92 URLs)")


if __name__ == "__main__":
    main()
