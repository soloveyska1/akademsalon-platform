"""Build release295 over release294: add 1-to-1 FAQPage JSON-LD to 7 hub/trust pages and enrich 3 interactive free-tool pages."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import tarfile
from pathlib import Path
from xml.etree import ElementTree as ET

PREVIOUS = "release294-entry-polish-a7ba070d"
BASE = "https://akademsalon.ru/"
DATE = "2026-12-06"

TOOL_SECTION_CSS = """\
/* === Seamless editorial band for free tool pages (.lt-main / .lr-main) === */
.lr-main > .dg-section.dg-section--tool {
  width: 100%;
  max-width: none;
  margin: 40px 0 0;
  padding: clamp(32px, 4.5vw, 48px) 0 12px;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line, #dad8ce);
  border-radius: 0;
  box-shadow: none;
}
[data-theme="dark"] .lr-main > .dg-section.dg-section--tool {
  background: transparent;
  border-color: var(--line, #42453c);
  box-shadow: none;
}
.lr-main > .dg-section.dg-section--tool .dg-entry-head {
  display: grid;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
  gap: 16px clamp(24px, 5vw, 64px);
  align-items: start;
  margin-bottom: 24px;
}
.lr-main > .dg-section.dg-section--tool .dg-entry-head h2 {
  max-width: none;
  margin: 0;
}
.lr-main > .dg-section.dg-section--tool .dg-entry-head p {
  margin: 0 !important;
  max-width: 58ch;
  font-size: 15px;
  line-height: 1.66;
}
.lr-main > .dg-section.dg-section--tool .dg-card {
  background: var(--lr-card, var(--sheet, #ffffff));
  border-color: var(--lr-line, var(--line, #e6e1f3));
}
[data-theme="dark"] .lr-main > .dg-section.dg-section--tool .dg-card {
  background: var(--lr-card, #1d1a27);
  border-color: var(--lr-line, #352e4a);
}
.lr-main > .dg-section.dg-section--tool .dg-entry-related {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 10px;
  margin: 26px 0 0;
  padding-top: 20px;
  border-top: 1px solid var(--line, #dad8ce);
}
.lr-main > .dg-section.dg-section--tool .dg-entry-related > span {
  font: 600 11px/1.2 var(--sans, "Onest", "Golos Text", sans-serif);
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted, #66645d);
  padding-right: 6px;
}
.lr-main > .dg-section.dg-section--tool .dg-entry-related .dg-links {
  margin: 0;
}
@media (max-width: 860px) {
  .lr-main > .dg-section.dg-section--tool .dg-entry-head {
    grid-template-columns: 1fr;
    gap: 14px;
  }
}
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_one(src: str, old: str, new: str, label: str) -> str:
    cnt = src.count(old)
    if cnt != 1:
        raise ValueError(f"Expected 1 occurrence of {label}, found {cnt}")
    return src.replace(old, new, 1)


def clean_text(s: str) -> str:
    s = re.sub(r'<span[^>]*aria-hidden="true"[^>]*>[\s\S]*?</span>', "", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def make_faq_ld(items: list[tuple[str, str]]) -> str:
    if not items:
        raise ValueError("Empty FAQ items")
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


def extract_faq_from_container(page: str, class_marker: str, end_tag: str = "</section>") -> list[tuple[str, str]]:
    pos = page.find(class_marker)
    if pos == -1:
        raise ValueError(f"Could not find {class_marker}")
    end = page.find(end_tag, pos)
    if end == -1:
        raise ValueError(f"Could not find {end_tag} after {class_marker}")
    blk = page[pos:end]
    items = []
    for q, a in re.findall(r"<details[^>]*>\s*<summary[^>]*>([\s\S]*?)</summary>([\s\S]*?)</details>", blk):
        qc, ac = clean_text(q), clean_text(a)
        if qc and ac:
            items.append((qc, ac))
    return items


def build_tool_band(
    eyebrow: str,
    heading: str,
    intro: str,
    cards: list[tuple[str, str]],
    faqs: list[tuple[str, str]],
    links: list[tuple[str, str]],
) -> tuple[str, str]:
    cards_html = "".join(
        f'<div class="dg-card"><strong>{html.escape(t)}</strong><p>{html.escape(d)}</p></div>'
        for t, d in cards
    )
    faq_html = (
        '<div class="dg-faq">'
        + "".join(
            f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>"
            for q, a in faqs
        )
        + "</div>"
    )
    links_html = "".join(f'<li><a href="{u}">{html.escape(l)}</a></li>' for u, l in links)
    section = (
        f'<section class="dg-section dg-section--tool" aria-label="{html.escape(heading)}">'
        '<div class="dg-entry-head">'
        f'<div><p class="dg-eyebrow">{html.escape(eyebrow)}</p><h2>{html.escape(heading)}</h2></div>'
        f"<p>{html.escape(intro)}</p>"
        "</div>"
        f'<div class="dg-grid">{cards_html}</div>'
        "<h3>Частые вопросы</h3>"
        f"{faq_html}"
        '<nav class="dg-entry-related" aria-label="Смежные услуги и гайды"><span>По теме</span>'
        f'<ul class="dg-links">{links_html}</ul></nav>'
        "</section>"
    )
    return section, make_faq_ld(faqs)


def enrich_proverka_istochnikov(page: str, growth_href: str) -> str:
    sec, ld = build_tool_band(
        "ГОСТ Р 7.0.100-2018 · Сверка DOI и полей",
        "Что именно ловит проверка списка литературы перед сдачей ВКР",
        "На защите и нормоконтроле выдуманный источник после ИИ или битая библиография всплывают за секунды. Инструмент выше проверяет базовую полноту каждой записи (автор, год, издательство/журнал, URL и дата обращения) и сверяет DOI с реестром Crossref — без передачи полного текста работы.",
        [
            (
                "Выдуманные ссылки после ИИ",
                "Нейросети часто склеивают реального автора с несуществующей статьёй и фальшивым DOI. Сверка в Crossref сразу показывает, существует ли запись в научной базе.",
            ),
            (
                "Устаревшая база и пробелы полей",
                "Кафедры обычно требуют 60–70% источников не старше 5 лет (2021–2026 гг.), корректные годы издания, страницы и дату обращения для веб-ресурсов.",
            ),
            (
                "Когда нужна ручная выверка",
                "Если нужно подобрать реальные свежие статьи из eLIBRARY и КиберЛенинки взамен битых, проставить квадратные скобки в тексте и оформить по методичке вуза — поможем вручную.",
            ),
        ],
        [
            (
                "Достаточно ли автоматической проверки DOI, чтобы список литературы прошёл нормоконтроль?",
                "Инструмент быстро находит пропущенные поля и проверяет реальность DOI, но не сверяет соответствие ссылок конкретным страницам текста и частным правилам методички твоей кафедры. Полный нормоконтроль списка и ссылок делаем вручную от 5 000 ₽.",
            ),
            (
                "Что делать, если инструмент нашёл несуществующие или устаревшие источники?",
                "Замени их на реальные публикации 2021–2026 годов из eLIBRARY, CyberLeninka или действующие НПА — либо пришли текст на живую редактуру после ИИ (от 2 500 ₽ за фрагмент), мы перепроверим каждую ссылку и привяжем её к нужным абзацам.",
            ),
            (
                "Сохраняются ли мои источники на сервере при проверке?",
                "Нет. Базовая проверка полей работает локально в браузере; при нажатии отдельной кнопки сверки в Crossref отправляются только найденные DOI (до 8 за запуск) без полного текста работы.",
            ),
            (
                "По какому ГОСТу оформлять список литературы в 2026 году?",
                "В большинстве российских вузов действуют ГОСТ Р 7.0.100-2018 (для списка в конце работы) и ГОСТ Р 7.0.5-2008 (для внутритекстовых и подстрочных ссылок), с поправками конкретной методички кафедры.",
            ),
        ],
        [
            ("/redaktura-posle-ii.html", "Редактура после ИИ и проверка ссылок от 2 500 ₽"),
            ("/normokontrol-vkr.html", "Нормоконтроль и ГОСТ от 5 000 ₽"),
            ("/guide-spisok-literatury.html", "Гайд: образцы списка литературы по ГОСТ"),
            ("/guide-antiplagiat-ai.html", "Как Антиплагиат ВУЗ находит ИИ"),
        ],
    )
    page = replace_one(
        page,
        '<p class="lr-status" data-learning-status role="status"></p>',
        sec + '\n<p class="lr-status" data-learning-status role="status"></p>',
        "proverka-istochnikov insert",
    )
    if "december-growth.css" not in page:
        page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{growth_href}">{ld}</head>', "proverka css+ld")
    else:
        page = replace_one(page, "</head>", ld + "</head>", "proverka ld")
    return page


def enrich_audit_temy(page: str, growth_href: str) -> str:
    sec, ld = build_tool_band(
        "Выбор и сужение темы · До утверждения на кафедре",
        "Как сформулировать тему ВКР или курсовой, чтобы её утвердили с первого раза",
        "Слишком широкая формулировка («Психология стресса» или «Финансы предприятия») оборачивается бесконечными переделками 2-й главы. Инструмент выше помогает собрать рабочий паспорт темы по четырём опорам ещё до встречи с научным руководителем.",
        [
            (
                "Конкретные объект и границы",
                "Сильная тема сразу называет, кого или что ты исследуешь (возраст, выборка, отрасль или конкретная компания) и какой именно аспект берёшь в фокус.",
            ),
            (
                "Доступная эмпирика для 2-й главы",
                "Проверь до утверждения, откуда возьмутся данные: психодиагностические опросники, открытая отчётность РСБУ за 3 года или судебная практика ВС РФ.",
            ),
            (
                "Связка с целью и задачами",
                "Из удачной формулировки темы логично вытекают 3–4 задачи: теория (глава 1) → диагностика или расчёт (глава 2) → программа или рекомендации (глава 3).",
            ),
        ],
        [
            (
                "Что делать, если научный руководитель уже дал слишком широкую тему?",
                "Не спорь с названием — предложи сузить предмет и базу исследования во введении (например, конкретную возрастную группу или период 2023–2025 гг.) и согласуй с руководителем короткий план из 2–3 глав.",
            ),
            (
                "Можно ли проверить и докрутить тему вместе со специалистом до заказа всей ВКР?",
                "Да. Если нужно согласовать тему, гипотезу, выборку или разобрать первые замечания кафедры, можно начать с письменного разбора от 2 500 ₽ или сразу обсудить план в Telegram — без обязательства заказывать всю работу.",
            ),
            (
                "Сколько слов должно быть в хорошей формулировке темы ВКР?",
                "Оптимально 7–14 слов: достаточно, чтобы назвать явление, объект и контекст исследования, но без тяжёлых причастных оборотов на три строки.",
            ),
            (
                "Остаётся ли введённая тема приватной?",
                "Да, паспорт темы собирается локально в твоей вкладке браузера и никуда не отправляется.",
            ),
        ],
        [
            ("/diplomnaya-rabota.html", "Помощь с ВКР целиком или по главам"),
            ("/diplomnaya-po-psihologii.html", "ВКР по психологии (SPSS / Jamovi)"),
            ("/razbor-zamechaniy-nauchruka.html", "Разбор замечаний научрука от 2 500 ₽"),
            ("/guide-obekt-predmet-cel-zadachi.html", "Гайд: объект, предмет, цель и задачи"),
            ("/guide-vkr-struktura.html", "Гайд: структура введения и глав ВКР"),
        ],
    )
    page = replace_one(
        page,
        '<p class="lr-status" data-learning-status role="status"></p>',
        sec + '\n<p class="lr-status" data-learning-status role="status"></p>',
        "audit-temy insert",
    )
    if "december-growth.css" not in page:
        page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{growth_href}">{ld}</head>', "audit css+ld")
    else:
        page = replace_one(page, "</head>", ld + "</head>", "audit ld")
    return page


def enrich_tools_hub(page: str, growth_href: str) -> str:
    sec, ld = build_tool_band(
        "Бесплатные инструменты Академического Салона",
        "Когда хватит самопроверки, а когда проще подключить редактора",
        "Инструменты на этой странице работают локально в браузере без регистрации: они помогают навести первичный порядок в теме, списке литературы и замечаниях преподавателя за 10–15 минут.",
        [
            (
                "Старт работы",
                "Проверь границы формулировки в «Аудите темы» и собери структуру введения по нашему чек-листу до первой встречи с научруком.",
            ),
            (
                "Проверка черновика и ссылок",
                "Прогони библиографию через «Проверку источников» и сверку DOI, чтобы заранее выловить пропущенные поля и галлюцинации ИИ.",
            ),
            (
                "Если горит срок или вернули главу",
                "Подключаемся точечно без переплаты за всю работу: письменный разбор замечаний от 2 500 ₽, редактура после ИИ от 2 500 ₽, нормоконтроль по ГОСТ от 5 000 ₽.",
            ),
        ],
        [
            (
                "Бесплатные инструменты требуют регистрации или оплаты?",
                "Нет. Все инструменты на странице открыты бесплатно и без регистрации.",
            ),
            (
                "Отправляются ли мои тексты на сторонние серверы?",
                "Нет, разборы работают локально в браузере; только при отдельной ручной сверке DOI идентификаторы отправляются в публичный реестр Crossref без текста работы.",
            ),
            (
                "Можно ли после самопроверки сразу отдать работу на доработку или нормоконтроль?",
                "Да: пришли файл и методичку в Telegram или оформи заявку на сайте — в рабочее время за 15–30 минут назовём точную цену и срок до оплаты.",
            ),
        ],
        [
            ("/redaktura-posle-ii.html", "Редактура после ИИ от 2 500 ₽"),
            ("/razbor-zamechaniy-nauchruka.html", "Разбор замечаний научрука от 2 500 ₽"),
            ("/normokontrol-vkr.html", "Нормоконтроль по ГОСТ от 5 000 ₽"),
            ("/services.html", "Все работы и цены"),
        ],
    )
    page = replace_one(
        page,
        "</main>",
        sec + "\n</main>",
        "tools.html insert",
    )
    if "december-growth.css" not in page:
        page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{growth_href}">{ld}</head>', "tools css+ld")
    else:
        page = replace_one(page, "</head>", ld + "</head>", "tools ld")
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

    # 1. Append tool-band CSS to december-growth.css
    growth_rel = "assets/css/december-growth.css"
    growth_old = (src / growth_rel).read_bytes()
    old_hashes[growth_rel] = sha(growth_old)
    growth_new = (growth_old.decode("utf-8").rstrip() + "\n\n" + TOOL_SECTION_CSS).encode("utf-8")
    (dst / growth_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / growth_rel).write_bytes(growth_new)
    new_hashes[growth_rel] = sha(growth_new)
    growth_ver = new_hashes[growth_rel][:12]
    growth_href = f"/{growth_rel}?v={growth_ver}"

    # 2. 7 hub/trust pages receiving 1-to-1 FAQPage JSON-LD from their native FAQ container
    faq_containers = {
        "services.html": ('class="sv-faq"', "</div></section>"),
        "guarantees.html": ('class="sp-faq"', "</section>"),
        "oplata.html": ('class="sp-faq"', "</section>"),
        "priyomnaya.html": ('class="sp-faq"', "</section>"),
        "benefits.html": ('class="bn-faq-list"', "</section>"),
        "plus.html": ('class="bn-faq-list"', "</section>"),
        "deposit.html": ('class="bn-faq-list"', "</section>"),
    }

    faq_counts: dict[str, int] = {}
    sitemap_pages: set[str] = set()

    for p in sorted(src.glob("*.html")):
        fn = p.name
        raw = p.read_bytes()
        text = raw.decode("utf-8")
        orig = text

        if fn in faq_containers:
            if '"FAQPage"' in text:
                raise ValueError(f"{fn} already has FAQPage")
            marker, end_tag = faq_containers[fn]
            items = extract_faq_from_container(text, marker, end_tag)
            ld = make_faq_ld(items)
            text = replace_one(text, "</head>", ld + "</head>", f"{fn} faq ld")
            faq_counts[fn] = len(items)
            sitemap_pages.add(fn)
        elif fn == "proverka-istochnikov-vkr.html":
            text = enrich_proverka_istochnikov(text, growth_href)
            faq_counts[fn] = 4
            sitemap_pages.add(fn)
        elif fn == "audit-temy-vkr.html":
            text = enrich_audit_temy(text, growth_href)
            faq_counts[fn] = 4
            sitemap_pages.add(fn)
        elif fn == "tools.html":
            text = enrich_tools_hub(text, growth_href)
            faq_counts[fn] = 3
            sitemap_pages.add(fn)

        # Update december-growth.css cache version across all pages referencing it
        text = re.sub(r'(/assets/css/december-growth\.css\?v=)[a-f0-9]+', rf'\g<1>{growth_ver}', text)

        if text != orig:
            if text.count("</body>") != 1:
                raise ValueError(f"Expected single </body> in {fn}")
            for ld_blk in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', text):
                json.loads(ld_blk)
            out_bytes = text.encode("utf-8")
            (dst / fn).write_bytes(out_bytes)
            old_hashes[fn] = sha(raw)
            new_hashes[fn] = sha(out_bytes)

    # Update sitemap.xml lastmod for those in sitemap
    sm_raw = (src / "sitemap.xml").read_bytes()
    sm_str = sm_raw.decode("utf-8")
    in_sm = {fn for fn in sitemap_pages if (BASE + fn) in sm_str}
    old_hashes["sitemap.xml"] = sha(sm_raw)
    sm_new = update_sitemap(sm_str, in_sm).encode("utf-8")
    (dst / "sitemap.xml").write_bytes(sm_new)
    new_hashes["sitemap.xml"] = sha(sm_new)

    tag = sha(json.dumps(new_hashes, sort_keys=True).encode("utf-8"))[:16]
    return {
        "previous": PREVIOUS,
        "tag": tag,
        "old": old_hashes,
        "new": new_hashes,
        "changed": sorted(new_hashes),
        "faq_counts": faq_counts,
        "sitemap_updated": sorted(in_sm),
        "versions": {"growth_css": growth_ver},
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
        "faq_counts": plan["faq_counts"],
        "sitemap_updated": plan["sitemap_updated"],
    }))
