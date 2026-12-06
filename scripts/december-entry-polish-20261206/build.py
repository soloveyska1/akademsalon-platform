"""Build release294 over release293: unify all 16 salon-entry pages (single FAQ, open editorial band, single closing CTA), enrich referat.html, connect services.html, fix about.html dark mode."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import tarfile
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

PREVIOUS = "release293-special-redesign-e44eef21"
BASE = "https://akademsalon.ru/"
DATE = "2026-12-06"
TG_BASE = "https://t.me/academicsaloon"

ENTRY_POLISH_CSS = """\
/* === Seamless salon-entry integration (open hairline band before .sen-faq + single closing CTA) === */
.sen-main > .dg-section.dg-section--entry {
  width: 100%;
  max-width: none;
  margin: 0;
  padding: clamp(32px, 4.5vw, 52px) 0;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line, #dad8ce);
  border-radius: 0;
  box-shadow: none;
}
[data-theme="dark"] .sen-main > .dg-section.dg-section--entry {
  background: transparent;
  border-color: var(--line, #42453c);
  box-shadow: none;
}
.sen-main > .dg-section.dg-section--entry .dg-entry-head {
  display: grid;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
  gap: 16px clamp(24px, 5vw, 72px);
  align-items: start;
  margin-bottom: 24px;
}
.sen-main > .dg-section.dg-section--entry .dg-entry-head h2 {
  max-width: none;
  margin: 0;
}
.sen-main > .dg-section.dg-section--entry .dg-entry-head p {
  margin: 0 !important;
  max-width: 58ch;
  font-size: 15px;
  line-height: 1.66;
}
.sen-main > .dg-section.dg-section--entry .dg-eyebrow {
  margin-bottom: 12px;
}
.sen-main > .dg-section.dg-section--entry .dg-card {
  background: var(--sen-sheet, #fffefa);
  border-color: var(--line, #dad8ce);
}
[data-theme="dark"] .sen-main > .dg-section.dg-section--entry .dg-card {
  background: var(--sen-sheet, #211d2b);
  border-color: var(--line, #443b54);
}
.sen-main > .dg-section.dg-section--entry .dg-table-wrap {
  margin-bottom: 0;
}

/* Quiet related strip + single closing CTA after .sen-faq */
.sen-main > .dg-entry-related {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 10px;
  margin: 30px 0 0;
  padding-top: 22px;
  border-top: 1px solid var(--line, #dad8ce);
}
.sen-main > .dg-entry-related > span {
  font: 600 11px/1.2 var(--sans, "Onest", "Golos Text", sans-serif);
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted, #66645d);
  padding-right: 6px;
}
.sen-main > .dg-entry-related .dg-links {
  margin: 0;
}
.sen-main > .dg-cta-box {
  margin: 26px 0 0;
}

/* Hide redundant dark CTA banner in footer when entry page already ends with .dg-cta-box */
body.salon-entry:has(.dg-cta-box) .salon-bottom .bottom-heading {
  display: none;
}

@media (max-width: 860px) {
  .sen-main > .dg-section.dg-section--entry .dg-entry-head {
    grid-template-columns: 1fr;
    gap: 14px;
  }
}
@media (max-width: 640px) {
  .sen-main > .dg-entry-related > span {
    flex-basis: 100%;
    padding: 0;
  }
}
"""

ABOUT_DARK_CSS = """\
/* Native dark theme for about.html (.salon-about) — eliminates glaring bright pastel cards */
html[data-theme="dark"] body.salon-about .sab-main {
  --sab-sheet: #23222b;
  --sab-soft: #2b2342;
  --sab-mint: #1f2e24;
  --sab-soft-border: #493b70;
  --sab-mint-border: #3a5642;
}
html[data-theme="dark"] body.salon-about .sab-file {
  box-shadow: 7px 7px 0 #3d315c, 0 18px 42px rgba(0, 0, 0, 0.35);
}
html[data-theme="dark"] body.salon-about .sab-tabs {
  background: #2b2342;
  border: 1px solid #493b70;
}
html[data-theme="dark"] body.salon-about .sab-tabs button {
  color: #c8bfd8;
}
html[data-theme="dark"] body.salon-about .sab-tabs button[aria-selected="true"] {
  background: #1a1626;
  color: #f5f2fc;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.35);
}
html[data-theme="dark"] body.salon-about .sab-project {
  background: #2b2342;
  border: 1px solid #493b70;
  color: #f5f2fc;
}
html[data-theme="dark"] body.salon-about .sab-project-klad {
  background: #1f2e24;
  border: 1px solid #3a5642;
  color: #f1f8f2;
}
html[data-theme="dark"] body.salon-about .sab-project h3 {
  color: #f5f2fc;
}
html[data-theme="dark"] body.salon-about .sab-project-klad h3 {
  color: #f1f8f2;
}
html[data-theme="dark"] body.salon-about .sab-project p {
  color: #d6ccef;
}
html[data-theme="dark"] body.salon-about .sab-project-klad p {
  color: #cce0ce;
}
html[data-theme="dark"] body.salon-about .sab-project a {
  color: #f5f2fc;
  border-top-color: rgba(245, 242, 252, 0.18);
}
html[data-theme="dark"] body.salon-about .sab-project-klad a {
  color: #f1f8f2;
  border-top-color: rgba(241, 248, 242, 0.18);
}
html[data-theme="dark"] body.salon-about .sab-project-top {
  color: #c8bfd8;
}
html[data-theme="dark"] body.salon-about .sab-project-klad .sab-project-top {
  color: #b7d2bc;
}
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tg_href(msg: str) -> str:
    return f"{TG_BASE}?text={quote(msg, safe='')}"


def replace_one(src: str, old: str, new: str, label: str) -> str:
    cnt = src.count(old)
    if cnt != 1:
        raise ValueError(f"Expected 1 occurrence of {label}, found {cnt}")
    return src.replace(old, new, 1)


def strip_tags(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def norm_q(q: str) -> str:
    return re.sub(r"[^а-яёa-z0-9]+", " ", q.lower()).strip()


def is_duplicate_q(q_new: str, existing_norm: list[str]) -> bool:
    n = norm_q(q_new)
    if n in existing_norm:
        return True
    # Catch obvious overlap like "Что входит в оформление и правки?" vs "Что входит в стоимость и как работают правки..."
    if "что входит" in n and "правк" in n and any("что входит" in e and "правк" in e for e in existing_norm):
        return True
    if "входит ли оформление" in n and "правк" in n and any("что входит" in e and "правк" in e for e in existing_norm):
        return True
    return False


def build_faq_jsonld(sen_faq_html: str) -> str:
    items = []
    for m in re.finditer(r"<details[^>]*>\s*<summary>([\s\S]*?)</summary>\s*<p>([\s\S]*?)</p>\s*</details>", sen_faq_html):
        q = strip_tags(m.group(1))
        a = strip_tags(m.group(2))
        if q and a:
            items.append((q, a))
    if not items:
        raise ValueError("No FAQ items parsed from .sen-faq")
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in items
        ],
    }
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    json.loads(encoded)
    return f'<script type="application/ld+json">{encoded}</script>'


def replace_or_add_faq_jsonld(page: str, new_ld: str, fn: str) -> str:
    pattern = re.compile(r'<script type="application/ld\+json">[^<]*"FAQPage"[\s\S]*?</script>')
    if pattern.search(page):
        page, cnt = pattern.subn(lambda _: new_ld, page)
        if cnt != 1:
            raise ValueError(f"Expected 1 FAQPage LD in {fn}, replaced {cnt}")
        return page
    return replace_one(page, "</head>", new_ld + "</head>", f"{fn} head faq ld")


def refactor_entry_page(page: str, fn: str) -> str:
    # 1. Extract and remove legacy gd-related (preserve unique links if any)
    extra_links: list[tuple[str, str]] = []
    gdr_m = re.search(r'\s*<section class="gd-related"[\s\S]*?</section>', page)
    if gdr_m:
        for href, label in re.findall(r'<a href="([^"]+)">([^<]+)</a>', gdr_m.group(0)):
            if "configurator.html" not in href:
                extra_links.append((href, label))
        page = page[: gdr_m.start()] + page[gdr_m.end() :]
        page = re.sub(r'<link rel="stylesheet" href="/assets/css/growth-20260920/discovery\.css[^"]*">', "", page)

    # 2. Extract and remove .dg-section from end of <main>
    dg_m = re.search(r'\s*<section class="dg-section"[\s\S]*?</section>', page)
    if not dg_m:
        raise ValueError(f"Missing .dg-section in {fn}")
    dg_html = dg_m.group(0).strip()
    page = page[: dg_m.start()] + page[dg_m.end() :]

    # 3. Split dg_html into:
    #    - expert_body (eyebrow + h2 + intro + grid + table + list)
    #    - dg_faq_details (list of <details>...</details>)
    #    - cta_box (<aside class="dg-cta-box">...</aside>)
    #    - links_ul (<ul class="dg-links">...</ul>)
    faq_m = re.search(r'<h3>Частые вопросы[^<]*</h3>\s*<div class="dg-faq">([\s\S]*?)</div>', dg_html)
    if not faq_m:
        raise ValueError(f"Missing dg-faq in {fn}")
    dg_details = re.findall(r"<details>[\s\S]*?</details>", faq_m.group(1))
    dg_clean = dg_html[: faq_m.start()] + dg_html[faq_m.end() :]

    cta_m = re.search(r'<aside class="dg-cta-box">[\s\S]*?</aside>', dg_clean)
    if not cta_m:
        raise ValueError(f"Missing dg-cta-box in {fn}")
    cta_html = cta_m.group(0)
    dg_clean = dg_clean[: cta_m.start()] + dg_clean[cta_m.end() :]

    links_m = re.search(r'<ul class="dg-links">([\s\S]*?)</ul>', dg_clean)
    if not links_m:
        raise ValueError(f"Missing dg-links in {fn}")
    links_inner = links_m.group(1)
    for href, label in extra_links:
        if f'href="{href}"' not in links_inner:
            links_inner += f'<li><a href="{href}">{label}</a></li>'
    links_nav = f'<nav class="dg-entry-related" aria-label="Смежные услуги и гайды"><span>По теме</span><ul class="dg-links">{links_inner}</ul></nav>'
    dg_clean = dg_clean[: links_m.start()] + dg_clean[links_m.end() :]

    # Upgrade outer section class to dg-section dg-section--entry and wrap eyebrow+h2+first <p> in .dg-entry-head
    dg_clean = dg_clean.replace('<section class="dg-section"', '<section class="dg-section dg-section--entry"', 1)
    head_m = re.search(
        r'(<section class="dg-section dg-section--entry"[^>]*>)(<p class="dg-eyebrow">[\s\S]*?</p>\s*<h2>[\s\S]*?</h2>)(\s*<p>[\s\S]*?</p>)',
        dg_clean,
    )
    if head_m:
        dg_clean = (
            dg_clean[: head_m.start()]
            + head_m.group(1)
            + '<div class="dg-entry-head"><div>'
            + head_m.group(2)
            + "</div>"
            + head_m.group(3).strip()
            + "</div>"
            + dg_clean[head_m.end() :]
        )

    # 4. Merge deduplicated dg_details into native <section class="sen-faq">
    sen_faq_m = re.search(r'<section class="sen-faq"[\s\S]*?</section>', page)
    if not sen_faq_m:
        raise ValueError(f"Missing .sen-faq in {fn}")
    sen_faq = sen_faq_m.group(0)
    existing_norm = [norm_q(strip_tags(q)) for q in re.findall(r"<summary>([\s\S]*?)</summary>", sen_faq)]

    merged_details = []
    for d in dg_details:
        qm = re.search(r"<summary>([\s\S]*?)</summary>", d)
        if not qm:
            continue
        q_txt = strip_tags(qm.group(1))
        if not is_duplicate_q(q_txt, existing_norm):
            merged_details.append(d)
            existing_norm.append(norm_q(q_txt))

    if merged_details:
        sen_faq = replace_one(
            sen_faq,
            "</div></section>",
            "".join(merged_details) + "</div></section>",
            f"{fn} sen-faq append",
        )

    # 5. Reassemble: [expert band BEFORE .sen-faq] + [merged .sen-faq] + [related strip] + [single .dg-cta-box]
    page = (
        page[: sen_faq_m.start()]
        + dg_clean
        + "\n"
        + sen_faq
        + "\n"
        + links_nav
        + "\n"
        + cta_html
        + page[sen_faq_m.end() :]
    )

    # 6. Rebuild single FAQPage JSON-LD 1-to-1 with merged .sen-faq
    page = replace_or_add_faq_jsonld(page, build_faq_jsonld(sen_faq), fn)
    return page


def enrich_referat(page: str, growth_css_href: str) -> str:
    # 1. Update meta title/description cleanly
    title = "Реферат и эссе на заказ от 2 500 ₽ — источники и ГОСТ за 2–7 дней"
    desc = "Помощь с рефератом, эссе и контрольной работой: актуальные источники 2021–2026 гг., корректные ссылки, оформление по методичке вуза. От 2 500 ₽, срок 2–7 дней."
    page = re.sub(r"(<title>)[^<]*(</title>)", lambda m: m[1] + title + m[2], page, count=1)
    page = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m[1] + desc + m[2], page, count=1)

    # 2. Build open editorial expert band before .sen-faq
    expert_band = (
        '<section class="dg-section dg-section--entry" aria-label="Как готовим реферат и эссе">'
        '<div class="dg-entry-head">'
        '<div><p class="dg-eyebrow">Реферат · Эссе · Контрольная · от 2 500 ₽</p>'
        '<h2>Чем сильный реферат отличается от компиляции из интернета</h2></div>'
        '<p>Даже по небольшому реферату преподаватели проверяют три вещи: живую структуру по теме, свежие научные источники без выдуманных ссылок ИИ и аккуратное оформление по ГОСТ. Подготовим работу с нуля или доведём твой черновик за 2–7 дней.</p>'
        '</div>'
        '<div class="dg-grid">'
        '<div class="dg-card"><strong>Структура и аргументация</strong><p>Чёткое введение с целью, 2–3 логичных раздела, собственные выводы и отсутствие «воды» для объёма.</p></div>'
        '<div class="dg-card"><strong>Реальные источники 2021–2026</strong><p>Подбираем настоящие статьи из eLIBRARY, КиберЛенинки и учебники с корректными внутритекстовыми ссылками.</p></div>'
        '<div class="dg-card"><strong>Оформление по методичке</strong><p>Поля, шрифт, сноски, список литературы по ГОСТ и проверка читаемости перед сдачей включены в цену.</p></div>'
        '</div>'
        '<div class="dg-table-wrap"><table class="dg-table dg-table--pricing"><thead><tr><th>Формат</th><th>Обычный срок</th><th>Ориентир цены</th></tr></thead><tbody>'
        '<tr><td>Реферат или эссе (10–20 стр.)</td><td>2–7 дней</td><td>от 2 500 ₽</td></tr>'
        '<tr><td>Контрольная работа / кейс с пояснениями</td><td>2–7 дней</td><td>от 2 500 ₽</td></tr>'
        '<tr><td>Редактура твоего черновика / после ИИ</td><td>1–3 дня</td><td>от 2 500 ₽</td></tr>'
        '</tbody></table></div>'
        '</section>'
    )

    new_details = (
        '<details><summary>Сколько стоит реферат или эссе и сколько времени занимает?</summary>'
        '<p>Ориентир — от 2 500 ₽, обычный срок выполнения — 2–7 дней. Точную цену и дату сдачи назовём за 15–30 минут после просмотра темы и требований преподавателя, до оплаты.</p></details>'
        '<details><summary>Проверяются ли источники и отсутствие следов ИИ-генерации?</summary>'
        '<p>Да. Текст пишется и выверяется вручную с опорой на проверяемые источники (eLIBRARY, CyberLeninka, актуальные учебники и НПА) без синонимайзеров и скрытых символов.</p></details>'
        '<details><summary>Можно ли сдать срочно, если реферат нужен через 1–2 дня?</summary>'
        '<p>Срочные задачи оцениваем вручную до оплаты: смотрим тему и объём и честно говорим, успеем ли выполнить качественно к твоей дате.</p></details>'
    )

    sen_faq_m = re.search(r'<section class="sen-faq"[\s\S]*?</section>', page)
    if not sen_faq_m:
        raise ValueError("Missing .sen-faq in referat.html")
    sen_faq = replace_one(
        sen_faq_m.group(0),
        "</div></section>",
        new_details + "</div></section>",
        "referat sen-faq append",
    )

    related_nav = (
        '<nav class="dg-entry-related" aria-label="Смежные услуги и гайды"><span>По теме</span>'
        '<ul class="dg-links">'
        '<li><a href="/kursovaya-rabota.html">Курсовая работа от 14 000 ₽</a></li>'
        '<li><a href="/otchet-po-praktike.html">Отчёт по практике</a></li>'
        '<li><a href="/redaktura-posle-ii.html">Редактура после ИИ от 2 500 ₽</a></li>'
        '<li><a href="/guide-spisok-literatury.html">Список литературы по ГОСТ</a></li>'
        '</ul></nav>'
    )
    cta = (
        '<aside class="dg-cta-box">'
        '<h3>Пришли тему реферата или эссе — оценим за 15–30 минут</h3>'
        '<p>Назовём точную цену (от 2 500 ₽) и срок до оплаты, без регистрации и предоплаты за оценку.</p>'
        '<div class="dg-cta-actions">'
        f'<a class="dg-btn dg-btn--primary" href="{tg_href("Здравствуйте! Пишу со страницы «Реферат / эссе». Предмет, тема и срок сдачи: ")}" target="_blank" rel="noopener">Узнать цену в Telegram</a>'
        '<a class="dg-btn dg-btn--secondary" href="/configurator.html?product=referat">Посчитать на сайте</a>'
        '</div></aside>'
    )

    page = (
        page[: sen_faq_m.start()]
        + expert_band
        + "\n"
        + sen_faq
        + "\n"
        + related_nav
        + "\n"
        + cta
        + page[sen_faq_m.end() :]
    )

    if "december-growth.css" not in page:
        page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{growth_css_href}"></head>', "referat css")
    page = replace_or_add_faq_jsonld(page, build_faq_jsonld(sen_faq), "referat.html")
    return page


def update_sitemap(source: str, updated_pages: set[str]) -> str:
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    ET.fromstring(source)
    for fn in sorted(updated_pages):
        loc = BASE if fn == "index.html" else BASE + fn
        pattern_with_lm = r"(<url><loc>" + re.escape(loc) + r"</loc><lastmod>)[^<]*(</lastmod></url>)"
        source, cnt = re.subn(pattern_with_lm, lambda m: m[1] + DATE + m[2], source)
        if cnt == 0:
            pattern_no_lm = r"(<url><loc>" + re.escape(loc) + r"</loc>)(</url>)"
            source, cnt2 = re.subn(pattern_no_lm, lambda m: m[1] + f"<lastmod>{DATE}</lastmod>" + m[2], source)
            if cnt2 != 1:
                raise ValueError(f"Could not update sitemap lastmod for {loc}")
    tree = ET.fromstring(source)
    locs = [n.text for n in tree.findall("s:url/s:loc", ns)]
    if len(locs) != len(set(locs)):
        raise ValueError("Duplicate URLs in sitemap.xml")
    return source


def build(src: Path, dst: Path) -> dict:
    dst.mkdir(parents=True, exist_ok=True)
    old_hashes: dict[str, str] = {}
    new_hashes: dict[str, str] = {}

    # 1. Update december-growth.css (append entry polish CSS)
    growth_rel = "assets/css/december-growth.css"
    growth_old = (src / growth_rel).read_bytes()
    old_hashes[growth_rel] = sha(growth_old)
    growth_new = (growth_old.decode("utf-8").rstrip() + "\n\n" + ENTRY_POLISH_CSS).encode("utf-8")
    (dst / growth_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / growth_rel).write_bytes(growth_new)
    new_hashes[growth_rel] = sha(growth_new)
    growth_ver = new_hashes[growth_rel][:12]
    growth_href = f"/{growth_rel}?v={growth_ver}"

    # 2. New salon-about-dark.css
    about_css_rel = "assets/css/salon-about-dark.css"
    about_css_bytes = ABOUT_DARK_CSS.encode("utf-8")
    (dst / about_css_rel).write_bytes(about_css_bytes)
    new_hashes[about_css_rel] = sha(about_css_bytes)
    about_css_href = f"/{about_css_rel}?v={new_hashes[about_css_rel][:12]}"

    refactored_entries = []

    for p in sorted(src.glob("*.html")):
        fn = p.name
        raw = p.read_bytes()
        text = raw.decode("utf-8")
        orig = text

        if "salon-entry" in text and "<body" in text and fn != "referat.html" and '<section class="dg-section"' in text:
            text = refactor_entry_page(text, fn)
            refactored_entries.append(fn)
        elif fn == "referat.html":
            text = enrich_referat(text, growth_href)
            refactored_entries.append(fn)
        elif fn == "services.html":
            if "redaktura-posle-ii.html" not in text:
                text = replace_one(
                    text,
                    '<a href="kandidatskaya-dissertaciya.html">Кандидатская</a></nav>',
                    '<a href="kandidatskaya-dissertaciya.html">Кандидатская</a>'
                    '<a href="redaktura-posle-ii.html">Редактура после ИИ</a>'
                    '<a href="razbor-zamechaniy-nauchruka.html">Разбор замечаний</a>'
                    '<a href="normokontrol-vkr.html">Нормоконтроль по ГОСТ</a></nav>',
                    "services.html bottom chips",
                )
        elif fn == "about.html":
            if "salon-about-dark.css" not in text:
                text = replace_one(
                    text,
                    "</head>",
                    f'<link rel="stylesheet" href="{about_css_href}"></head>',
                    "about.html dark css",
                )

        # Update cache-busted december-growth.css version across all pages
        text = re.sub(r'(/assets/css/december-growth\.css\?v=)[a-f0-9]+', rf'\g<1>{growth_ver}', text)

        if text != orig:
            if text.count("</body>") != 1:
                raise ValueError(f"Expected single </body> in {fn}")
            for ld in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', text):
                json.loads(ld)
            out_bytes = text.encode("utf-8")
            (dst / fn).write_bytes(out_bytes)
            old_hashes[fn] = sha(raw)
            new_hashes[fn] = sha(out_bytes)

    # Update sitemap.xml lastmod for newly enriched referat.html & services.html
    sm_raw = (src / "sitemap.xml").read_bytes()
    old_hashes["sitemap.xml"] = sha(sm_raw)
    sm_new = update_sitemap(sm_raw.decode("utf-8"), {"referat.html", "services.html", "about.html"}).encode("utf-8")
    (dst / "sitemap.xml").write_bytes(sm_new)
    new_hashes["sitemap.xml"] = sha(sm_new)

    tag = sha(json.dumps(new_hashes, sort_keys=True).encode("utf-8"))[:16]
    return {
        "previous": PREVIOUS,
        "tag": tag,
        "old": old_hashes,
        "new": new_hashes,
        "added": [about_css_rel],
        "changed": sorted(new_hashes),
        "refactored_entries": refactored_entries,
        "versions": {
            "growth_css": growth_ver,
            "about_dark_css": new_hashes[about_css_rel][:12],
        },
    }


def make_tar(out_dir: Path, tar_path: Path, files: list[str]) -> None:
    with tarfile.open(tar_path, "w") as tf:
        for rel in files:
            tf.add(out_dir / rel, arcname=rel)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("plan", type=Path)
    cli.add_argument("--tar", type=Path, default=None)
    args = cli.parse_args()
    plan = build(args.source, args.output)
    args.plan.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.tar:
        make_tar(args.output, args.tar, plan["changed"])
    print(json.dumps({
        "tag": plan["tag"],
        "changed_total": len(plan["changed"]),
        "refactored_entries": len(plan["refactored_entries"]),
        "added": plan["added"],
        "versions": plan["versions"],
    }))
