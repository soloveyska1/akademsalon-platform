"""Build release299-seo-depth-cwv over release298-order-seo-power-efe398f0.

Break 10 Yandex-excluded commercial pages out of "Малоценная страница" & lift GSC TOP-10 CTR:
  1. assets/css/december-growth.css: append open-paper hairline CSS for
     <section class="dg-section dg-section--depth"> (0 !important, Light & Dark AAA >= 7:1,
     01/02/03 tabular numerals, responsive 2-row Grid ledger on <= 560px with 0px overflow-x).
  2. 7 Yandex-excluded body.salon-entry pages (kursovaya-po-yurisprudencii, kursovaya-po-ekonomike,
     kursovaya-po-menedzhmentu, magisterskaya-dissertaciya, kandidatskaya-dissertaciya,
     otchet-po-praktike, nauchnaya-statya): inject unique ~400-word subject-depth editorial ledger
     (3 domain pitfalls + 4-row structure/metrics table + quiet contextual cross-links boosting
     kandidatskaya-dissertaciya, magisterskaya-dissertaciya, komissiya-0, guide-rinc-statya, referat).
  3. komissiya-0.html (8th excluded page): add exact 1-to-1 FAQPage JSON-LD matching all 5 visible
     <details> inside <section class="gz-faq" id="faq">.
  4. diplomnaya-po-psihologii.html (72 GSC impressions, pos 14-20, 0 clicks): add "от 40 000 ₽"
     price anchor to <title>, og:title, twitter:title and sharpen 152-char meta description.
  5. Automated build-time gates: >= 950 words on all 7 pages, pairwise Jaccard drop check,
     0 !important, valid JSON-LD, 0 banned words / 0 hallucinated anchors, img/head hygiene.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release298-order-seo-power-efe398f0"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent
RIBBON = '<script src="/6let-ribbon.js" defer></script>'


# =============================================================================
# 1. OPEN-PAPER HAIRLINE CSS FOR .dg-section--depth (0 !important)
# =============================================================================

DEPTH_CSS_APPEND = """

/* ==========================================================================
   Release 299 — Editorial Depth Section (body.salon-entry .dg-section--depth)
   Open-paper hairline architecture · Light & Dark AAA · Pure cascade
   ========================================================================== */

body.salon-entry .dg-section.dg-section--depth {
  --dgd-ink: #171226;
  --dgd-ink-soft: #3c354c;
  --dgd-muted: #554e66;
  --dgd-accent: #4b30c8;
  --dgd-line: rgba(23, 18, 38, 0.14);
  --dgd-line-strong: rgba(23, 18, 38, 0.24);
  --dgd-hover: rgba(75, 48, 200, 0.04);
  --dgd-focus: #4b30c8;

  position: relative;
  box-sizing: border-box;
  width: 100%;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--dgd-line);
  border-radius: 0;
  box-shadow: none;
  margin-block: 0;
  padding-block: clamp(44px, 5.5vw, 72px);
  padding-inline: 0;
  color: var(--dgd-ink);
  font-family: var(--sans, "Onest", "Golos Text", system-ui, -apple-system, sans-serif);
}

html[data-theme="dark"] body.salon-entry .dg-section.dg-section--depth {
  --dgd-ink: #f3f0fa;
  --dgd-ink-soft: #d5cfe6;
  --dgd-muted: #aea6c6;
  --dgd-accent: #c9b6ff;
  --dgd-line: rgba(182, 164, 255, 0.18);
  --dgd-line-strong: rgba(182, 164, 255, 0.30);
  --dgd-hover: rgba(201, 182, 255, 0.06);
  --dgd-focus: #c9b6ff;
}

body.salon-entry .dg-section.dg-section--depth *,
body.salon-entry .dg-section.dg-section--depth *::before,
body.salon-entry .dg-section.dg-section--depth *::after {
  box-sizing: border-box;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-head {
  max-width: 46rem;
  margin: 0 0 clamp(30px, 4vw, 44px);
}

body.salon-entry .dg-section.dg-section--depth .dg-eyebrow {
  display: block;
  margin: 0 0 12px;
  padding: 0;
  background: transparent;
  border: 0;
  border-radius: 0;
  box-shadow: none;
  font-size: 11px;
  font-weight: 600;
  line-height: 1.35;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--dgd-muted);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-head h2 {
  margin: 0 0 14px;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, -apple-system, sans-serif);
  font-size: clamp(25px, 2.6vw, 37px);
  font-weight: 600;
  line-height: 1.12;
  letter-spacing: -0.032em;
  color: var(--dgd-ink);
  text-wrap: balance;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-head h2 em {
  font-family: var(--display, "Literata Display", "Literata", Georgia, serif);
  font-style: italic;
  font-weight: 500;
  letter-spacing: -0.015em;
  color: var(--dgd-accent);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-lead {
  margin: 0;
  max-width: 58ch;
  font-size: clamp(15px, 1.1vw, 16.5px);
  line-height: 1.62;
  color: var(--dgd-ink-soft);
  text-wrap: pretty;
  overflow-wrap: break-word;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-grid {
  display: grid;
  grid-template-columns: minmax(0, 0.94fr) minmax(0, 1.06fr);
  column-gap: clamp(32px, 5vw, 72px);
  row-gap: 40px;
  align-items: start;
}

@media (min-width: 901px) {
  body.salon-entry .dg-section.dg-section--depth .dg-depth-grid {
    grid-template-rows: auto 1fr;
    row-gap: 0;
    align-items: stretch;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-pitfalls,
  body.salon-entry .dg-section.dg-section--depth .dg-depth-spec {
    display: grid;
    grid-row: span 2;
    grid-template-rows: subgrid;
    align-content: start;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-pitfalls > h3,
  body.salon-entry .dg-section.dg-section--depth .dg-depth-spec > h3 {
    align-self: end;
  }
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-pitfalls,
body.salon-entry .dg-section.dg-section--depth .dg-depth-spec {
  min-width: 0;
  background: transparent;
  border: 0;
  border-radius: 0;
  box-shadow: none;
  padding: 0;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-pitfalls h3,
body.salon-entry .dg-section.dg-section--depth .dg-depth-spec h3 {
  margin: 0 0 16px;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, -apple-system, sans-serif);
  font-size: clamp(17px, 1.35vw, 20px);
  font-weight: 600;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--dgd-ink);
  text-wrap: balance;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-list {
  list-style: none;
  margin: 0;
  padding: 0;
  counter-reset: dg-depth-item;
  border-top: 1px solid var(--dgd-line-strong);
  background: transparent;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-list > li {
  counter-increment: dg-depth-item;
  display: grid;
  grid-template-columns: 2.15rem minmax(0, 1fr);
  column-gap: 14px;
  row-gap: 5px;
  align-items: baseline;
  margin: 0;
  padding: 16px 0;
  background: transparent;
  border: 0;
  border-bottom: 1px solid var(--dgd-line);
  border-radius: 0;
  box-shadow: none;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-list > li::before {
  content: counter(dg-depth-item, decimal-leading-zero);
  grid-column: 1;
  grid-row: 1;
  font-size: 12px;
  font-weight: 500;
  line-height: 1.5;
  letter-spacing: 0.04em;
  font-variant-numeric: tabular-nums lining-nums;
  color: var(--dgd-accent);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-list > li > strong {
  grid-column: 2;
  grid-row: 1;
  display: block;
  font-size: 15.5px;
  font-weight: 600;
  line-height: 1.38;
  letter-spacing: -0.012em;
  color: var(--dgd-ink);
  text-wrap: balance;
  overflow-wrap: break-word;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-list > li > p {
  grid-column: 2;
  margin: 0;
  max-width: 58ch;
  font-size: 14.5px;
  line-height: 1.58;
  color: var(--dgd-ink-soft);
  text-wrap: pretty;
  overflow-wrap: break-word;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table-wrap {
  width: 100%;
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  background: transparent;
  border: 0;
  border-radius: 0;
  box-shadow: none;
  padding: 0;
  margin: 0;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table {
  width: 100%;
  border-collapse: collapse;
  border-spacing: 0;
  margin: 0;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--dgd-line-strong);
  font-size: 14.5px;
  line-height: 1.5;
  color: var(--dgd-ink);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table thead th {
  padding: 11px 14px 11px 0;
  background: transparent;
  border: 0;
  border-bottom: 1px solid var(--dgd-line-strong);
  font-size: 11px;
  font-weight: 600;
  line-height: 1.35;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  text-align: left;
  vertical-align: bottom;
  color: var(--dgd-muted);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody tr {
  background: transparent;
  transition: background-color 150ms ease;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td {
  padding: 14px 14px 14px 0;
  background: transparent;
  border: 0;
  border-bottom: 1px solid var(--dgd-line);
  vertical-align: top;
  text-align: left;
  color: var(--dgd-ink-soft);
  overflow-wrap: break-word;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td:first-child {
  font-weight: 500;
  color: var(--dgd-ink);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table th.dg-num,
body.salon-entry .dg-section.dg-section--depth .dg-depth-table td.dg-num {
  padding-left: 14px;
  padding-right: 0;
  text-align: right;
  font-variant-numeric: tabular-nums lining-nums;
  white-space: nowrap;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td.dg-num {
  font-weight: 600;
  color: var(--dgd-ink);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-table thead th:last-child,
body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td:last-child {
  padding-right: 0;
}

@media (hover: hover) and (pointer: fine) {
  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody tr:hover {
    background-color: var(--dgd-hover);
  }
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  column-gap: clamp(16px, 2.5vw, 28px);
  row-gap: 4px;
  margin-top: clamp(32px, 4vw, 48px);
  padding-top: 16px;
  border-top: 1px solid var(--dgd-line);
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-links > span {
  font-size: 11px;
  font-weight: 600;
  line-height: 1.4;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--dgd-muted);
  margin-right: 4px;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-links a {
  display: inline-block;
  min-height: 44px;
  padding: 11px 2px;
  background: transparent;
  border: 0;
  border-radius: 4px;
  box-shadow: none;
  font-size: 14.5px;
  font-weight: 500;
  line-height: 1.5;
  color: var(--dgd-ink);
  text-decoration: underline;
  text-decoration-color: var(--dgd-line-strong);
  text-underline-offset: 4px;
  text-decoration-thickness: 1px;
  transition: color 150ms ease, text-decoration-color 150ms ease;
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-links a::after {
  content: "\\00A0\\2197";
  font-size: 0.9em;
  color: var(--dgd-accent);
}

@media (hover: hover) and (pointer: fine) {
  body.salon-entry .dg-section.dg-section--depth .dg-depth-links a:hover {
    color: var(--dgd-accent);
    text-decoration-color: var(--dgd-accent);
  }
}

body.salon-entry .dg-section.dg-section--depth .dg-depth-links a:focus-visible {
  outline: 2px solid var(--dgd-focus);
  outline-offset: 3px;
  color: var(--dgd-accent);
  text-decoration-color: var(--dgd-accent);
}

@media (max-width: 900px) {
  body.salon-entry .dg-section.dg-section--depth .dg-depth-grid {
    grid-template-columns: minmax(0, 1fr);
    row-gap: 36px;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-list > li > p {
    max-width: 64ch;
  }
}

@media (max-width: 560px) {
  body.salon-entry .dg-section.dg-section--depth {
    padding-block: 38px 42px;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-head {
    margin-bottom: 26px;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-head h2 {
    font-size: clamp(23px, 6.4vw, 28px);
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-list > li {
    grid-template-columns: 1.85rem minmax(0, 1fr);
    column-gap: 10px;
    padding-block: 14px;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table-wrap {
    overflow-x: visible;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table {
    position: relative;
    display: block;
    border-top: 0;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table thead {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
    border: 0;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody {
    display: block;
    width: 100%;
    border-top: 1px solid var(--dgd-line-strong);
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody tr {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    column-gap: 12px;
    row-gap: 4px;
    align-items: baseline;
    padding-block: 13px;
    border-bottom: 1px solid var(--dgd-line);
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td {
    display: block;
    min-width: 0;
    padding: 0;
    border: 0;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td:first-child {
    grid-column: 1;
    grid-row: 1;
    font-size: 14.5px;
    font-weight: 600;
    line-height: 1.38;
    color: var(--dgd-ink);
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td.dg-num,
  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td:last-child {
    grid-column: 2;
    grid-row: 1;
    padding-left: 0;
    font-size: 14px;
    font-weight: 600;
    line-height: 1.38;
    text-align: right;
    white-space: nowrap;
    color: var(--dgd-ink);
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody td:not(:first-child):not(.dg-num):not(:last-child) {
    grid-column: 1 / -1;
    font-size: 13.5px;
    line-height: 1.5;
    color: var(--dgd-ink-soft);
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-links {
    margin-top: 28px;
    padding-top: 14px;
    column-gap: 18px;
    row-gap: 2px;
  }

  body.salon-entry .dg-section.dg-section--depth .dg-depth-links > span {
    flex: 1 0 100%;
    margin-right: 0;
    margin-bottom: 2px;
  }
}

@media (prefers-reduced-motion: reduce) {
  body.salon-entry .dg-section.dg-section--depth .dg-depth-table tbody tr,
  body.salon-entry .dg-section.dg-section--depth .dg-depth-links a {
    transition: none;
  }
}
"""


# =============================================================================
# 2. 7 YANDEX-EXCLUDED COMMERCIAL PAGES — UNIQUE SUBJECT-DEPTH MODULES
# =============================================================================

ENTRY_DEPTH_7: dict[str, dict] = {
    "kursovaya-po-yurisprudencii.html": {
        "eyebrow": "Право · Нормы и&nbsp;судебная практика",
        "h2_plain": "По&nbsp;каким критериям кафедра права ",
        "h2_em": "оценивает курсовую",
        "lead": (
            "На&nbsp;юридическом факультете курсовую читают как правовое заключение, "
            "а&nbsp;не&nbsp;пересказ учебника. Преподаватель сразу сверяет редакцию "
            "каждой статьи в&nbsp;КонсультантПлюс или Гаранте, смотрит на&nbsp;позиции "
            "Верховного Суда&nbsp;РФ и&nbsp;проверяет, отделяешь&nbsp;ли ты действующую "
            "норму от&nbsp;доктринального спора. Пришли тему и&nbsp;методичку&nbsp;— "
            "перед стартом зафиксируем отрасль, круг источников и&nbsp;нужный срез "
            "правоприменения. Мы не&nbsp;обещаем оценку комиссии, а&nbsp;собираем "
            "аргументацию, которую легко защищать на&nbsp;вопросах."
        ),
        "pitfalls_title": "Юридические просчёты, из-за которых работу возвращают",
        "pitfalls": [
            (
                "Устаревшие редакции кодексов и&nbsp;отменённые нормы",
                "Частая ошибка&nbsp;— переписывать комментарии из&nbsp;пособий пятилетней "
                "давности и&nbsp;ссылаться на&nbsp;утратившие силу пункты ГК&nbsp;РФ, "
                "УК&nbsp;РФ, АПК&nbsp;РФ или КоАП&nbsp;РФ. Комиссия замечает мёртвую норму "
                "за&nbsp;минуту. Мы сверяем каждую цитируемую статью по&nbsp;актуальной "
                "базе КонсультантПлюс и&nbsp;Гарант на&nbsp;дату сдачи, отслеживаем "
                "федеральные поправки и&nbsp;убираем недействующие положения до&nbsp;передачи текста.",
            ),
            (
                "Пересказ статей без живой судебной практики",
                "Сухое цитирование ГПК&nbsp;РФ или ТК&nbsp;РФ без разбора реальных споров "
                "выглядит как конспект закона. Кафедре важно видеть, как норма работает "
                "в&nbsp;коллизии: с&nbsp;опорой на&nbsp;постановления Пленума ВС&nbsp;РФ, "
                "обзоры практики ВС&nbsp;РФ и&nbsp;свежие арбитражные дела округов. "
                "Мы подбираем проверяемые судебные акты с&nbsp;номерами дел, датами "
                "и&nbsp;мотивировкой, не&nbsp;придумывая несуществующие прецеденты.",
            ),
            (
                "Нарушенная иерархия НПА в&nbsp;списке источников",
                "Когда федеральные законы, приказы министерств, монографии и&nbsp;решения "
                "судов свалены в&nbsp;один алфавитный перечень, работу не&nbsp;пропускает "
                "нормоконтроль. Мы выстраиваем библиографию строго по&nbsp;юридической силе: "
                "Конституция&nbsp;РФ, ФКЗ, кодексы и&nbsp;федеральные законы, подзаконные "
                "акты, материалы судебной практики, а&nbsp;затем научная доктрина "
                "и&nbsp;журнальные статьи с&nbsp;полными выходными данными.",
            ),
            (
                "Смешение отраслевых режимов и&nbsp;подмена правоотношения",
                "В&nbsp;смежных темах на&nbsp;стыке гражданского, корпоративного, налогового "
                "или административного права студенты часто переносят правила одного кодекса "
                "на&nbsp;иной состав спора. Мы фиксируем отраслевую квалификацию правоотношения "
                "в&nbsp;первой главе и&nbsp;проверяем, какие нормы носят императивный, "
                "а&nbsp;какие&nbsp;— диспозитивный характер по&nbsp;позициям судов.",
            ),
        ],
        "table_title": "Состав правового исследования и&nbsp;рабочие ориентиры",
        "table_cols": ("Элемент курсовой", "На&nbsp;что смотрит преподаватель права", "Ориентир"),
        "table_rows": [
            (
                "Введение и&nbsp;квалификация темы",
                "Правовая актуальность спора, точные границы объекта и&nbsp;предмета "
                "в&nbsp;выбранной отрасли, обзор степени изученности, нормативная "
                "и&nbsp;эмпирическая база работы.",
                "3–4&nbsp;стр.",
            ),
            (
                "Теоретико-правовая глава",
                "Понятийный аппарат, история становления правового института, сопоставление "
                "позиций ведущих учёных-юристов и&nbsp;действующей конструкции норм "
                "профильного кодекса.",
                "12–15&nbsp;стр.",
            ),
            (
                "Практико-аналитическая глава",
                "Разбор конкретных дел арбитражных судов округов и&nbsp;судов общей "
                "юрисдикции с&nbsp;учётом разъяснений ВС&nbsp;РФ, выявление пробелов "
                "регулирования и&nbsp;обоснованные предложения по&nbsp;изменению закона.",
                "12–16&nbsp;стр.",
            ),
            (
                "Библиография и&nbsp;приложения",
                "Иерархия по&nbsp;юридической силе, точные даты редакций из&nbsp;КонсультантПлюс "
                "или Гаранта, проверяемые реквизиты судебных решений и&nbsp;сквозные "
                "подстрочные сноски по&nbsp;методичке.",
                "25–40&nbsp;ист.",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/komissiya-0.html", "Репетиция защиты · Комиссия №&nbsp;0"),
            ("/proverka-istochnikov-vkr.html", "Проверка списка источников и&nbsp;НПА"),
            ("/referat.html", "Реферат и&nbsp;эссе от&nbsp;2&nbsp;500&nbsp;₽"),
            ("/kandidatskaya-dissertaciya.html", "Кандидатская диссертация"),
        ],
    },
    "kursovaya-po-ekonomike.html": {
        "eyebrow": "Экономика · Баланс, коэффициенты, факторы",
        "h2_plain": "Как проверяют расчётную часть ",
        "h2_em": "экономической курсовой",
        "lead": (
            "На&nbsp;экономических кафедрах курсовую открывают сразу на&nbsp;аналитической "
            "главе и&nbsp;таблицах. Если выручка из&nbsp;формы&nbsp;Ф2 не&nbsp;бьётся "
            "с&nbsp;оборачиваемостью активов или коэффициентами ликвидности, текст "
            "отправляют на&nbsp;пересчёт без чтения введения. Ты передаёшь методичку "
            "и&nbsp;обезличенные показатели предприятия либо выбираешь с&nbsp;нами "
            "публичную компанию из&nbsp;ГИР&nbsp;БО с&nbsp;живой отчётностью за&nbsp;3&nbsp;периода&nbsp;— "
            "никаких вымышленных цифр."
        ),
        "pitfalls_title": "Три расчётных изъяна, которые сразу видит рецензент",
        "pitfalls": [
            (
                "Разрыв между Ф1/Ф2 и&nbsp;итоговыми таблицами",
                "Нередко в&nbsp;черновике стоят свежие строки баланса, а&nbsp;коэффициенты "
                "скопированы из&nbsp;старого примера&nbsp;— чистая прибыль, капитал "
                "и&nbsp;рентабельность не&nbsp;сходятся между собой. Мы собираем все вычисления "
                "в&nbsp;связанных расчётных листах прямо по&nbsp;Ф1 и&nbsp;Ф2 из&nbsp;ГИР&nbsp;БО "
                "(БФО&nbsp;ФНС) за&nbsp;3&nbsp;года, при необходимости добавляя макроряды "
                "Росстата и&nbsp;ЦБ&nbsp;РФ, и&nbsp;проверяем каждую формулу.",
            ),
            (
                "Сухой пересказ таблицы вместо факторного вывода",
                "Фразы вроде «выручка выросла на&nbsp;12%, затраты увеличились на&nbsp;15%» "
                "лишь дублируют столбцы и&nbsp;не&nbsp;объясняют экономику процесса. "
                "Преподаватель ждёт, почему просела маржа или замедлились расчёты. "
                "Мы увязываем рентабельность, ликвидность, оборачиваемость запасов "
                "и&nbsp;дебиторской задолженности через факторный анализ и&nbsp;модель Дюпона, "
                "показывая точную причину сдвигов в&nbsp;финансовом результате.",
            ),
            (
                "Предложения без пересчёта эффекта в&nbsp;рублях",
                "Общие призывы «снизить издержки и&nbsp;нарастить продажи» без арифметики "
                "не&nbsp;принимают ни&nbsp;на&nbsp;одной кафедре финансов или бухучёта. "
                "Мы привязываем каждое мероприятие к&nbsp;найденным узким местам, считаем "
                "прогнозное изменение себестоимости, выручки и&nbsp;оборачиваемости "
                "относительно базового года и&nbsp;сводим результат в&nbsp;таблицу «до&nbsp;и&nbsp;после» "
                "без надуманных скачков. Все расчётные формулы остаются прозрачными, "
                "чтобы ты мог повторить любой шаг на&nbsp;вопросах защиты.",
            ),
        ],
        "table_title": "Архитектура расчётной курсовой и&nbsp;контрольные метрики",
        "table_cols": ("Блок текста", "Что сверяет комиссия кафедры", "Ориентир"),
        "table_rows": [
            (
                "Методический раздел",
                "Сопоставление формул отечественных и&nbsp;отраслевых школ анализа, обзор "
                "нормативов и&nbsp;обоснование выбранной системы финансовых коэффициентов "
                "под специфику отрасли предприятия.",
                "10–12&nbsp;стр.",
            ),
            (
                "Финансовая диагностика объекта",
                "Горизонтальный и&nbsp;вертикальный разбор Ф1 и&nbsp;Ф2 за&nbsp;3&nbsp;периода "
                "(ГИР&nbsp;БО / БФО&nbsp;ФНС), ликвидность, финансовая устойчивость, "
                "оборачиваемость, рентабельность и&nbsp;факторная модель Дюпона.",
                "12–15&nbsp;стр.",
            ),
            (
                "Прогнозный расчёт мероприятий",
                "Обоснование управленческих и&nbsp;финансовых мер под выявленные отклонения, "
                "расчёт экономии или прироста прибыли, итоговое сравнение ключевых показателей.",
                "6–8&nbsp;стр.",
            ),
            (
                "Приложения и&nbsp;исходная отчётность",
                "Копии бухгалтерского баланса и&nbsp;отчёта о&nbsp;финансовых результатах, "
                "сопоставимость тыс.&nbsp;руб., сквозная нумерация формул и&nbsp;ссылок "
                "на&nbsp;источники Росстата и&nbsp;ЦБ&nbsp;РФ.",
                "2–4&nbsp;прил.",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/komissiya-0.html", "Тренажёр вопросов к&nbsp;защите · Комиссия №&nbsp;0"),
            ("/magisterskaya-dissertaciya.html", "Магистерская диссертация"),
            ("/audit-temy-vkr.html", "Аудит темы и&nbsp;цели работы"),
            ("/razbor-zamechaniy-nauchruka.html", "Разбор замечаний научрука"),
        ],
    },
    "kursovaya-po-menedzhmentu.html": {
        "eyebrow": "Менеджмент · Диагностика, TOWS, KPI",
        "h2_plain": "Что отличает сильную курсовую ",
        "h2_em": "по&nbsp;управлению организацией",
        "lead": (
            "Кафедра менеджмента быстро отсеивает реферативные тексты, где две главы "
            "пересказывают учебник по&nbsp;лидерству, а&nbsp;в&nbsp;третьей предлагают "
            "«усилить мотивацию персонала». Сильная работа опирается на&nbsp;диагностику "
            "реальной компании или публичного предприятия с&nbsp;открытой отчётностью: "
            "разбирает оргструктуру, переводит взвешенные факторы среды в&nbsp;решения "
            "и&nbsp;подтверждает бюджет мероприятий сроком окупаемости. При отсутствии "
            "внутренних данных подбираем прозрачный корпоративный объект под твою тему."
        ),
        "pitfalls_title": "Управленческие ошибки, за&nbsp;которые снижают балл",
        "pitfalls": [
            (
                "Формальный SWOT без весов и&nbsp;матрицы TOWS",
                "Четыре общих пункта в&nbsp;квадрате «сильные стороны и&nbsp;угрозы» ничего "
                "не&nbsp;доказывают. Преподаватель смотрит, оценены&nbsp;ли факторы PESTEL "
                "и&nbsp;SWOT по&nbsp;значимости и&nbsp;вероятности и&nbsp;переходят&nbsp;ли "
                "они в&nbsp;матрицу TOWS. Мы строим балльно-весовые таблицы и&nbsp;перекрёстные "
                "стратегии, чтобы каждое управленческое решение логично вытекало из&nbsp;реальной "
                "позиции компании на&nbsp;рынке, а&nbsp;не&nbsp;из&nbsp;абстрактных лозунгов.",
            ),
            (
                "Рекомендации в&nbsp;отрыве от&nbsp;оргструктуры и&nbsp;KPI",
                "Предложить внедрение новой CRM или системы грейдов без указания ответственных "
                "отделов, зон подчинения и&nbsp;метрик контроля&nbsp;— верный повод для жёстких "
                "вопросов на&nbsp;защите. Мы анализируем действующую оргструктуру и&nbsp;узкие "
                "звенья бизнес-процессов, закрепляем исполнителей по&nbsp;каждому шагу "
                "и&nbsp;задаём измеримые KPI, по&nbsp;которым руководство сможет отследить "
                "сдвиг после внедрения.",
            ),
            (
                "Нет сметы внедрения, окупаемости и&nbsp;расчёта эффекта",
                "Даже проекты по&nbsp;HR-управлению, корпоративной культуре или маркетингу "
                "требуют финансового обоснования. Без сметы запуска, текущих расходов "
                "на&nbsp;поддержку, расчёта экономии затрат, срока окупаемости или оценки NPV "
                "план остаётся декларацией. Мы сопоставляем инвестиции с&nbsp;консервативным "
                "прогнозом эффекта в&nbsp;масштабе выбранного бизнеса&nbsp;— без выдуманных "
                "кратных скачков выручки. Ты получаешь прозрачную таблицу допущений, которую "
                "удобно защищать перед комиссией.",
            ),
        ],
        "table_title": "Логика управленческого проекта по&nbsp;этапам",
        "table_cols": ("Раздел проекта", "Ключевые критерии кафедры менеджмента", "Ориентир"),
        "table_rows": [
            (
                "Теория и&nbsp;инструментарий управления",
                "Обзор современных управленческих моделей с&nbsp;учётом отраслевой специфики, "
                "обоснование выбора метрик диагностики и&nbsp;системы KPI, разбор границ "
                "применимости каждого метода.",
                "9–12&nbsp;стр.",
            ),
            (
                "Диагностика компании и&nbsp;среды",
                "Разбор действующей оргструктуры, бизнес-процессов и&nbsp;операционных "
                "показателей реального или публичного предприятия; взвешенные PESTEL "
                "и&nbsp;SWOT с&nbsp;выходом в&nbsp;матрицу TOWS и&nbsp;выделением критических "
                "управленческих разрывов.",
                "12–16&nbsp;стр.",
            ),
            (
                "Программа изменений и&nbsp;экономика",
                "План-график реализации, матрица ответственности подразделений, смета "
                "внедрения, расчёт экономии затрат, срока окупаемости и&nbsp;NPV мероприятий "
                "и&nbsp;оценка операционных рисков срыва сроков.",
                "7–10&nbsp;стр.",
            ),
            (
                "Визуализация и&nbsp;библиография",
                "Читаемые схемы подчинения, весовые матрицы, графики целевых KPI, ссылки "
                "на&nbsp;отраслевые исследования и&nbsp;годовые отчёты компаний по&nbsp;методичке вуза.",
                "25–35&nbsp;ист.",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/komissiya-0.html", "Репетиция защиты и&nbsp;Протокол №&nbsp;0"),
            ("/plan.html", "План работы по&nbsp;методичке"),
            ("/referat.html", "Малые формы: реферат и&nbsp;эссе"),
            ("/normokontrol-vkr.html", "Нормоконтроль таблиц и&nbsp;схем"),
        ],
    },
    "magisterskaya-dissertaciya.html": {
        "eyebrow": "Магистратура · Новизна, гипотезы, апробация",
        "h2_plain": "Чем магистерская диссертация ",
        "h2_em": "принципиально сложнее бакалаврской ВКР",
        "lead": (
            "На&nbsp;защите в&nbsp;магистратуре ГЭК проверяет не&nbsp;умение компилировать "
            "учебники, а&nbsp;личный исследовательский вклад: доказанные положения, "
            "выносимые на&nbsp;защиту, проверяемую эмпирику или модель и&nbsp;подтверждённую "
            "апробацию результатов. Работа строится поэтапно&nbsp;— от&nbsp;концепции "
            "до&nbsp;вычитки глав&nbsp;— с&nbsp;ориентиром бюджета от&nbsp;60&nbsp;000&nbsp;₽. "
            "Ты согласуешь каждый раздел с&nbsp;научным руководителем по&nbsp;очереди, "
            "не&nbsp;оплачивая весь объём вслепую заранее."
        ),
        "pitfalls_title": "На&nbsp;чём чаще всего спотыкаются на&nbsp;предзащите",
        "pitfalls": [
            (
                "Декларативная научная новизна без положений на&nbsp;защиту",
                "Формулировки вроде «изучены теоретические аспекты и&nbsp;даны рекомендации» "
                "не&nbsp;содержат прироста научного знания и&nbsp;вызывают резкую критику "
                "рецензента. Комиссия сверяет каждый пункт новизны и&nbsp;положений на&nbsp;защиту "
                "с&nbsp;итогами второй и&nbsp;третьей глав. Мы связываем цель, задачи, новизну "
                "и&nbsp;финальные выводы в&nbsp;единую доказательную цепочку, которую удобно "
                "выносить на&nbsp;слайды доклада. Не&nbsp;обещаем оценку ГЭК, но&nbsp;доводим "
                "аргументацию до&nbsp;строгого академического стандарта.",
            ),
            (
                "Разрыв между гипотезой и&nbsp;эмпирическим исследованием",
                "Во&nbsp;введении заявлена научная гипотеза, а&nbsp;в&nbsp;аналитической части "
                "приведены лишь описательные графики, которые её ни&nbsp;подтверждают, "
                "ни&nbsp;опровергают. Мы помогаем спроектировать методику проверки, подобрать "
                "релевантную модель или обработать твои реальные замеры и&nbsp;выборку&nbsp;— "
                "без фабрикации опросов и&nbsp;подгонки статистики. Любые ограничения "
                "исследования фиксируем открыто, как принято в&nbsp;академической среде.",
            ),
            (
                "Отсутствие апробации к&nbsp;сроку допуска",
                "Большинство магистерских программ требует хотя&nbsp;бы одну публикацию РИНЦ "
                "или ВАК либо тезисы конференции до&nbsp;утверждения текста к&nbsp;защите. "
                "Если отложить статью на&nbsp;май, журнал не&nbsp;успеет выдать справку "
                "о&nbsp;принятии. Мы синхронизируем подготовку статьи с&nbsp;основными главами "
                "диссертации, сохраняя единую терминологию, цифровые ряды и&nbsp;список первоисточников.",
            ),
        ],
        "table_title": "Поэтапный маршрут подготовки магистерской диссертации",
        "table_cols": ("Этап сдачи", "Что принимает научный руководитель и&nbsp;ГЭК", "Ориентир"),
        "table_rows": [
            (
                "Концепция, гипотезы и&nbsp;новизна",
                "Утверждённое оглавление, формулировка проблемы, проверяемых гипотез, "
                "черновика положений на&nbsp;защиту и&nbsp;ядра отечественных и&nbsp;зарубежных "
                "источников по&nbsp;требованиям кафедры.",
                "1–2&nbsp;нед.",
            ),
            (
                "Теоретико-методологическая глава",
                "Критическое сравнение научных школ с&nbsp;опорой на&nbsp;рецензируемые журналы, "
                "фиксация исследовательского пробела и&nbsp;аргументированный выбор методов "
                "моделирования или эмпирики.",
                "25–30&nbsp;стр.",
            ),
            (
                "Эмпирическая часть и&nbsp;апробация модели",
                "Обработка реальных массивов данных или расчёт авторской модели, проверка "
                "выдвинутых гипотез, оценка границ применимости и&nbsp;прикладного эффекта.",
                "45–65&nbsp;стр.",
            ),
            (
                "Публикация, редактура и&nbsp;допуск",
                "Подготовка статьи РИНЦ или ВАК по&nbsp;ключевой главе, вычитка замечаний "
                "рецензента, нормоконтроль и&nbsp;доклад к&nbsp;защите; проект целиком&nbsp;— "
                "от&nbsp;60&nbsp;000&nbsp;₽ по&nbsp;этапам.",
                "от&nbsp;60&nbsp;000&nbsp;₽",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/kandidatskaya-dissertaciya.html", "Кандидатская диссертация"),
            ("/guide-rinc-statya.html", "Гайд по&nbsp;статье РИНЦ"),
            ("/komissiya-0.html", "Предзащита с&nbsp;оппонентом · Комиссия №&nbsp;0"),
            ("/razbor-zamechaniy-nauchruka.html", "Разбор правок руководителя"),
        ],
    },
    "kandidatskaya-dissertaciya.html": {
        "eyebrow": "Аспирантура · Паспорт ВАК и&nbsp;автореферат",
        "h2_plain": "Как выстроить диссертационное исследование ",
        "h2_em": "под требования диссовета",
        "lead": (
            "Диссертационный совет оценивает кандидатскую рукопись жёстче любой вузовской "
            "кафедры: до&nbsp;назначения официальных оппонентов проверяют точное попадание "
            "в&nbsp;паспорт научной специальности ВАК, воспроизводимость методик "
            "и&nbsp;достаточность публикаций в&nbsp;рецензируемых журналах. Мы сопровождаем "
            "аспирантов и&nbsp;соискателей поэтапно: методологическая редактура, "
            "систематизация литературы, выверка глав и&nbsp;автореферата&nbsp;— "
            "с&nbsp;опорой только на&nbsp;твои реальные исследовательские данные без фабрикации экспериментов."
        ),
        "pitfalls_title": "Почему диссовет отклоняет рукопись",
        "pitfalls": [
            (
                "Выход текста за&nbsp;границы паспорта специальности ВАК",
                "Если предмет исследования сместился в&nbsp;смежную отрасль и&nbsp;не&nbsp;перекрывает "
                "конкретные пункты области исследований по&nbsp;шифру ВАК, совет возвращает "
                "диссертацию уже на&nbsp;предварительном заключении. Перед редактурой глав "
                "мы сверяем формулировку темы, цель, задачи и&nbsp;каждое защищаемое положение "
                "с&nbsp;актуальной редакцией паспорта твоей научной специальности, устраняя "
                "тематический дрейф на&nbsp;старте.",
            ),
            (
                "Разночтения между главами, заключением и&nbsp;авторефератом",
                "Официальные оппоненты и&nbsp;ведущая организация сличают автореферат с&nbsp;основным "
                "текстом построчно. Несовпадение терминов, статистических обозначений, формулировок "
                "научной новизны или нумерации результатов рождает отрицательный отзыв. "
                "Мы выстраиваем сквозную методологическую связность всех разделов, приводим "
                "к&nbsp;единому виду таблицы, выводы по&nbsp;главам и&nbsp;текст автореферата. "
                "За&nbsp;счёт этого защита строится на&nbsp;фактах, а&nbsp;не&nbsp;на&nbsp;оправданиях.",
            ),
            (
                "Недостаток публикаций ВАК и&nbsp;неподтверждённая эмпирика",
                "Выходить на&nbsp;апробацию без нужного числа статей в&nbsp;изданиях перечня ВАК "
                "(или Scopus и&nbsp;RSCI по&nbsp;правилам совета) либо закрывать пробелы "
                "вымышленными экспериментальными цифрами недопустимо&nbsp;— совет снимает такие "
                "рукописи с&nbsp;рассмотрения. Мы никогда не&nbsp;фабрикуем измерения и&nbsp;архивные "
                "протоколы: помогаем структурировать твои подлинные результаты, усилить "
                "аргументацию и&nbsp;довести статьи до&nbsp;требований редакций.",
            ),
        ],
        "table_title": "Ключевые направления работы над рукописью соискателя",
        "table_cols": ("Направление работы", "Что оценивают члены диссовета и&nbsp;оппоненты", "Ориентир"),
        "table_rows": [
            (
                "Паспорт ВАК и&nbsp;методологический каркас",
                "Точное соответствие шифру и&nbsp;пунктам области исследований ВАК, корректность "
                "объекта, предмета, научной задачи и&nbsp;защищаемых тезисов.",
                "2–3&nbsp;нед.",
            ),
            (
                "Историография и&nbsp;обзор литературы",
                "Систематизация фундаментальных отечественных монографий и&nbsp;англоязычных "
                "работ из&nbsp;Scopus и&nbsp;Web&nbsp;of&nbsp;Science, обоснование нерешённых "
                "научных противоречий.",
                "40–55&nbsp;стр.",
            ),
            (
                "Поэтапная редактура основных глав",
                "Методологическая связность текста, аккуратное оформление твоих фактических "
                "данных, расчётов или правовой базы, устранение логических разрывов без фальсификации фактов.",
                "90–130&nbsp;стр.",
            ),
            (
                "Статьи ВАК / Scopus и&nbsp;автореферат",
                "Подготовка рукописей под перечень ВАК или профильные журналы Scopus, сборка "
                "и&nbsp;выверка автореферата, структурирование ответов на&nbsp;замечания "
                "оппонентов и&nbsp;ведущей организации.",
                "3–5&nbsp;статей",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/magisterskaya-dissertaciya.html", "Магистерская диссертация"),
            ("/guide-rinc-statya.html", "Гайд по&nbsp;публикации в&nbsp;РИНЦ"),
            ("/komissiya-0.html", "Репетиция защиты · Комиссия №&nbsp;0"),
            ("/proverka-istochnikov-vkr.html", "Сверка библиографии по&nbsp;ГОСТ"),
        ],
    },
    "otchet-po-praktike.html": {
        "eyebrow": "Практика · Дневник, график, приложения",
        "h2_plain": "Как состыковать весь комплект документов ",
        "h2_em": "по&nbsp;практике без возврата",
        "lead": (
            "Руководитель от&nbsp;кафедры редко возвращает отчёт по&nbsp;практике из-за "
            "стиля фраз&nbsp;— чаще бракуют несогласованные даты между календарным планом "
            "и&nbsp;дневником либо разделы, которые не&nbsp;раскрывают пункты индивидуального "
            "задания. Для учебной, производственной и&nbsp;преддипломной практики все бланки "
            "и&nbsp;приложения должны складываться в&nbsp;единую хронологию. Ты можешь "
            "выбрать формат под задачу: разбор комплекта&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽, "
            "доработка черновика&nbsp;— от&nbsp;8&nbsp;000&nbsp;₽, сопровождение подготовки&nbsp;— "
            "от&nbsp;14&nbsp;000&nbsp;₽."
        ),
        "pitfalls_title": "Из-за каких нестыковок отчёт не&nbsp;допускают к&nbsp;зачёту",
        "pitfalls": [
            (
                "Разнобой дат в&nbsp;дневнике, графике и&nbsp;характеристике",
                "Если записи в&nbsp;дневнике попадают на&nbsp;выходные дни, этапы календарного "
                "плана не&nbsp;совпадают с&nbsp;индивидуальным заданием, а&nbsp;в&nbsp;характеристике "
                "фигурирует старое название отдела, кафедра вернёт бумаги без проверки текста. "
                "Мы построчно сверяем календарный график, ежедневные записи, проект характеристики "
                "и&nbsp;заголовки разделов в&nbsp;единой временной сетке.",
            ),
            (
                "Вымышленные предприятия и&nbsp;рисованные печати",
                "Придумывать несуществующие ООО или подделывать оттиски печатей опасно: "
                "вуз вправе проверить договор и&nbsp;реквизиты организации. Мы не&nbsp;изготавливаем "
                "печати и&nbsp;не&nbsp;сочиняем фиктивные цифры. Если практика прошла формально, "
                "строим аналитическую часть на&nbsp;реальной открытой базе&nbsp;— официальной "
                "отчётности, уставах и&nbsp;публичных регламентах&nbsp;— а&nbsp;подписи ты "
                "оформляешь по&nbsp;месту прохождения.",
            ),
            (
                "Отрыв преддипломной практики от&nbsp;будущей ВКР",
                "Когда преддипломный отчёт сдают «для галочки» на&nbsp;случайном материале, "
                "через пару месяцев приходится заново собирать данные для диплома. "
                "Мы сразу выстраиваем аналитический раздел и&nbsp;набор приложений так, чтобы "
                "таблицы, схемы и&nbsp;выводы напрямую ложились в&nbsp;практическую главу "
                "твоей выпускной работы. Это экономит недели перед весенней предзащитой.",
            ),
        ],
        "table_title": "Отличия видов практики и&nbsp;состав комплекта",
        "table_cols": ("Вид практики", "Что входит в&nbsp;текст и&nbsp;приложения", "Объём"),
        "table_rows": [
            (
                "Учебная (ознакомительная)",
                "Общий профиль базы практики, правовой статус, структура подразделений, "
                "обзор локальных регламентов и&nbsp;выполнение вводного задания.",
                "20–25&nbsp;стр.",
            ),
            (
                "Производственная",
                "Разбор профильных рабочих процессов, решение конкретных задач индивидуального "
                "задания, расчётные таблицы и&nbsp;документальные приложения по&nbsp;отделу.",
                "25–35&nbsp;стр.",
            ),
            (
                "Преддипломная",
                "Сбор проверяемой отчётности, судебной или технологической базы напрямую "
                "под вторую главу ВКР, фиксация проблем объекта и&nbsp;направлений развития.",
                "30–40&nbsp;стр.",
            ),
            (
                "Сопроводительные бланки",
                "Стыковка календарного плана, дневника по&nbsp;дням, проекта отзыва-характеристики "
                "и&nbsp;описи приложений под шаблоны твоего вуза (заверение и&nbsp;печать "
                "остаются за&nbsp;профильной организацией).",
                "4–6&nbsp;бланков",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/dorabotka-otcheta-po-praktike.html", "Доработка отчёта по&nbsp;практике"),
            ("/magisterskaya-dissertaciya.html", "Магистерская диссертация"),
            ("/normokontrol-vkr.html", "Нормоконтроль отчёта и&nbsp;приложений"),
            ("/plan.html", "Структура и&nbsp;план работы"),
        ],
    },
    "nauchnaya-statya.html": {
        "eyebrow": "Публикации · IMRAD, eLIBRARY, метаданные",
        "h2_plain": "Как подготовить рукопись статьи ",
        "h2_em": "к&nbsp;подаче в&nbsp;научный журнал",
        "lead": (
            "Журнальная публикация подчиняется строгим правилам: редакции нужны логика "
            "IMRAD, свежие источники, точные метаданные RU/EN и&nbsp;подтверждённый статус "
            "издания в&nbsp;eLIBRARY. Мы пишем статью с&nbsp;нуля или перерабатываем главу "
            "твоей ВКР и&nbsp;магистерской&nbsp;— ориентиры от&nbsp;9&nbsp;000&nbsp;₽ (РИНЦ), "
            "от&nbsp;18&nbsp;000&nbsp;₽ (ВАК), от&nbsp;35&nbsp;000&nbsp;₽ (Scopus/WoS). "
            "Итоговое решение о&nbsp;приёме всегда принимает редколлегия."
        ),
        "pitfalls_title": "Почему статьи возвращают до&nbsp;рецензии",
        "pitfalls": [
            (
                "Нарушение логики IMRAD и&nbsp;механическая вырезка из&nbsp;ВКР",
                "Скопировать пять страниц из&nbsp;диплома и&nbsp;приписать заголовок&nbsp;— "
                "самый частый повод для отказа без рецензирования: в&nbsp;таком фрагменте нет "
                "самостоятельной цели, описания методики и&nbsp;обсуждения результатов. "
                "Мы перестраиваем материал в&nbsp;формат IMRAD (Introduction, Methods, Results, "
                "Discussion), выделяя один проверяемый тезис и&nbsp;конкретный исследовательский итог.",
            ),
            (
                "Подача в&nbsp;исключённые или «мусорные» сборники",
                "Многие платные сборники давно исключены из&nbsp;РИНЦ&nbsp;— кафедра не&nbsp;зачтёт "
                "публикацию при допуске к&nbsp;защите или поступлении в&nbsp;аспирантуру. "
                "Перед оформлением мы проверяем издание в&nbsp;eLIBRARY и&nbsp;перечне ВАК, "
                "отсеивая «мусорные» и&nbsp;неактивные площадки, чтобы ты подавал рукопись "
                "в&nbsp;живой индексируемый журнал.",
            ),
            (
                "Ошибки в&nbsp;УДК, метаданных RU/EN и&nbsp;References с&nbsp;DOI",
                "Машинный перевод аннотации, случайные ключевые слова, неточный код УДК "
                "и&nbsp;некорректная транслитерация списка References сбивают индексацию "
                "и&nbsp;тормозят проверку рукописи. Мы подбираем релевантный УДК, пишем "
                "информативные аннотацию и&nbsp;keywords на&nbsp;русском и&nbsp;английском, "
                "оформляем библиографию по&nbsp;стилю издания и&nbsp;проставляем действующие "
                "DOI цитируемых работ.",
            ),
        ],
        "table_title": "Уровни научных публикаций и&nbsp;ориентиры подготовки",
        "table_cols": ("Уровень издания", "Требования редакции и&nbsp;состав рукописи", "Ориентир"),
        "table_rows": [
            (
                "Статья РИНЦ (eLIBRARY)",
                "Проверка журнала в&nbsp;eLIBRARY, структура IMRAD, УДК, аннотация "
                "и&nbsp;keywords RU/EN, переработка главы ВКР или сборка с&nbsp;нуля (5–8&nbsp;стр.).",
                "от&nbsp;9&nbsp;000&nbsp;₽",
            ),
            (
                "Статья в&nbsp;журнал ВАК",
                "Новизна под шифр специальности, актуальный обзор журналов, описанные методы, "
                "список литературы и&nbsp;References с&nbsp;DOI (10–16&nbsp;стр.).",
                "от&nbsp;18&nbsp;000&nbsp;₽",
            ),
            (
                "Журнал Scopus / WoS",
                "Академический английский, строгий IMRAD с&nbsp;блоком ограничений исследования, "
                "оформление ссылок по&nbsp;APA, IEEE или Harvard под требования редакции.",
                "от&nbsp;35&nbsp;000&nbsp;₽",
            ),
            (
                "Доработка по&nbsp;рецензии",
                "Построчный разбор замечаний анонимных рецензентов, корректировка аргументации "
                "и&nbsp;составление таблицы ответов для повторной отправки в&nbsp;журнал.",
                "по&nbsp;объёму",
            ),
        ],
        "links_label": "По&nbsp;теме",
        "links": [
            ("/guide-rinc-statya.html", "Подробный гайд: статья РИНЦ"),
            ("/kandidatskaya-dissertaciya.html", "Кандидатская диссертация"),
            ("/magisterskaya-dissertaciya.html", "Магистерская диссертация"),
            ("/audit-temy-vkr.html", "Проверка темы и&nbsp;новизны"),
        ],
    },
}


# =============================================================================
# 3. KOMISSIYA-0.HTML EXACT 5-ITEM FAQPAGE JSON-LD
# =============================================================================

KOMISSIYA0_FAQ = [
    (
        "Тренажёр действительно бесплатный?",
        "Да. Шесть общих вопросов, отметки для подготовки и скачивание личного плана доступны без регистрации и оплаты. Ответы оцениваешь ты сам.",
    ),
    (
        "Можно прийти только с темой?",
        "Для репетиции нужна версия, которую уже можно обсуждать. Если пока есть только тема или план, начни с письменного разбора. Стоимость для курсовой от 2 500 ₽; условия зачёта разбора в дальнейшую работу согласуем заранее.",
    ),
    (
        "Можно принести текст после ИИ?",
        "Да. На репетиции проверяем, можешь ли ты объяснить решения и подтвердить выводы. Источники и данные должны быть проверяемыми. Вымышленные результаты исследования не принимаем.",
    ),
    (
        "Кто увидит материалы и будет ли запись?",
        "Материалы доступны специалистам, участвующим в твоём заказе. Запись сессии возможна только по отдельному согласованию. Порядок работы с данными описан в политике конфиденциальности.",
    ),
    (
        "Это гарантирует оценку или допуск?",
        "Нет. Это учебная репетиция, а не комиссия вуза. Мы фиксируем состав проверки и результат разбора. Решение об оценке и допуске принимает учебное заведение.",
    ),
]


# =============================================================================
# 4. DIPLOMNAYA-PO-PSIHOLOGII.HTML GSC CTR UPGRADE
# =============================================================================

D_PSY_NEW_TITLE = "ВКР и дипломная по психологии от 40 000 ₽ — главы и расчёты"
D_PSY_NEW_DESC = (
    "Помощь с ВКР и дипломной по психологии от 40 000 ₽: выборка, психодиагностика, "
    "расчёты в SPSS и Jamovi по твоим данным, главы и защита. Смета до оплаты."
)
assert len(D_PSY_NEW_TITLE) <= 62, len(D_PSY_NEW_TITLE)
assert 135 <= len(D_PSY_NEW_DESC) <= 158, len(D_PSY_NEW_DESC)


# =============================================================================
# HELPERS
# =============================================================================

def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_once(text: str, old: str, new: str, label: str) -> str:
    c = text.count(old)
    if c != 1:
        raise AssertionError(f"Expected count==1 for {label}, got {c}")
    return text.replace(old, new, 1)


def render_depth_section(slug: str, spec: dict) -> str:
    pitfall_lis = "".join(
        f"<li><strong>{title}</strong><p>{body}</p></li>"
        for title, body in spec["pitfalls"]
    )
    c1, c2, c3 = spec["table_cols"]
    rows_html = "".join(
        f'<tr><td>{r1}</td><td>{r2}</td><td class="dg-num">{r3}</td></tr>'
        for r1, r2, r3 in spec["table_rows"]
    )
    links_html = []
    for href, label in spec["links"]:
        assert href.startswith("/") and href.endswith(".html"), href
        assert href.lstrip("/") != slug, f"Self-link in {slug}"
        assert (PARENT / href.lstrip("/")).is_file(), f"Missing link target {href}"
        links_html.append(f'<a href="{href}">{label}</a>')
    return (
        '<section class="dg-section dg-section--depth" aria-labelledby="dg-depth-title">'
        '<div class="dg-depth-head">'
        f'<p class="dg-eyebrow">{spec["eyebrow"]}</p>'
        f'<h2 id="dg-depth-title">{spec["h2_plain"]}<em>{spec["h2_em"]}</em></h2>'
        f'<p class="dg-depth-lead">{spec["lead"]}</p>'
        '</div>'
        '<div class="dg-depth-grid">'
        '<div class="dg-depth-pitfalls">'
        f'<h3>{spec["pitfalls_title"]}</h3>'
        f'<ol class="dg-depth-list">{pitfall_lis}</ol>'
        '</div>'
        '<div class="dg-depth-spec">'
        f'<h3>{spec["table_title"]}</h3>'
        '<div class="dg-depth-table-wrap">'
        '<table class="dg-depth-table">'
        f'<thead><tr><th>{c1}</th><th>{c2}</th><th class="dg-num">{c3}</th></tr></thead>'
        f'<tbody>{rows_html}</tbody>'
        '</table>'
        '</div>'
        '</div>'
        '</div>'
        '<nav class="dg-depth-links" aria-label="По теме">'
        f'<span>{spec["links_label"]}</span>'
        + "".join(links_html)
        + '</nav>'
        '</section>'
    )


def make_faq_script(items: list[tuple[str, str]]) -> str:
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
    return '<script type="application/ld+json">' + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "</script>"


def extract_main_words(html: str) -> list[str]:
    m = re.search(r"<main\b[^>]*>(.*?)</main>", html, re.S | re.I)
    body = m.group(1) if m else html
    body = re.sub(r"<script\b.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style\b.*?</style>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<[^>]+>", " ", body)
    body = body.replace("&nbsp;", " ")
    return re.findall(r"[а-яёa-z0-9]+", body.lower())


def shingles4(words: list[str]) -> set[str]:
    return {" ".join(words[i:i + 4]) for i in range(max(0, len(words) - 3))}


def validate_jsonld(html: str, name: str) -> None:
    blocks = re.findall(r'<script\s+type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)
    for i, raw in enumerate(blocks):
        try:
            json.loads(raw)
        except Exception as exc:
            raise AssertionError(f"Invalid JSON-LD #{i} in {name}: {exc}") from exc


# =============================================================================
# MAIN BUILD
# =============================================================================

def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    changed: dict[str, bytes] = {}
    stats: dict[str, int] = {
        "depth_pages_upgraded": 0,
        "komissiya0_faq_added": 0,
        "gsc_meta_upgraded": 0,
        "dg_css_cache_busted": 0,
    }

    # --- Step 1: Append .dg-section--depth CSS to december-growth.css (0 !important) ---
    assert "!important" not in DEPTH_CSS_APPEND, "Disallowed !important in DEPTH_CSS_APPEND"
    dg_old = (PARENT / "assets/css/december-growth.css").read_text(encoding="utf-8")
    assert ".dg-section--depth" not in dg_old, ".dg-section--depth already exists"
    dg_new = dg_old.rstrip() + "\n" + DEPTH_CSS_APPEND.lstrip("\n")
    dg_bytes = dg_new.encode("utf-8")
    changed["assets/css/december-growth.css"] = dg_bytes
    dg_ver = "r299-" + sha_bytes(dg_bytes)[:8]
    asset_versions = {"assets/css/december-growth.css": dg_ver}

    dg_css_rx = re.compile(r'/assets/css/december-growth\.css\?[^"\'\s>]+')
    dg_css_repl = f"/assets/css/december-growth.css?v={dg_ver}"

    banned_rx = re.compile(
        r"(?<![а-яёА-ЯЁ])(?:пакет|под\s+ключ|гарантируем|уникальный|честно:|без\s+комиссии|комиссия\s+0%|0%\s+комиссии)(?![а-яёА-ЯЁ])",
        re.I,
    )

    # --- Step 2: Patch HTML pages ---
    word_counts: dict[str, int] = {}
    for html_path in sorted(PARENT.glob("*.html")):
        name = html_path.name
        orig = html_path.read_text(encoding="utf-8")
        txt = orig

        # 2a. 7 Yandex-excluded salon-entry pages
        if name in ENTRY_DEPTH_7:
            assert "dg-section--depth" not in txt, f"Already has dg-section--depth: {name}"
            section_html = render_depth_section(name, ENTRY_DEPTH_7[name])
            bad = banned_rx.search(section_html)
            assert not bad, f"Banned phrase in {name}: {bad.group(0)}"
            txt = replace_once(
                txt,
                '<section class="sen-faq"',
                section_html + '<section class="sen-faq"',
                f"{name} insert dg-section--depth before sen-faq",
            )
            stats["depth_pages_upgraded"] += 1
            word_counts[name] = len(extract_main_words(txt))
            assert word_counts[name] >= 950, f"Word count too low on {name}: {word_counts[name]}"

        # 2b. komissiya-0.html FAQPage JSON-LD
        if name == "komissiya-0.html":
            assert '"FAQPage"' not in txt, "komissiya-0.html already has FAQPage"
            for q, _a in KOMISSIYA0_FAQ:
                assert q in txt, f"FAQ question not visible in komissiya-0.html: {q}"
            txt = replace_once(
                txt,
                "</head>",
                make_faq_script(KOMISSIYA0_FAQ) + "\n</head>",
                "komissiya-0.html FAQPage JSON-LD",
            )
            stats["komissiya0_faq_added"] += 1

        # 2c. diplomnaya-po-psihologii.html GSC CTR upgrade
        if name == "diplomnaya-po-psihologii.html":
            old_t = "ВКР и дипломная по психологии — помощь с главами и расчётами"
            old_d = "Помощь с ВКР по психологии: выборка, психодиагностика, расчёты в SPSS и Jamovi, редактура и оформление по методичке. От 40 000 ₽ или по главам."
            assert txt.count(old_t) == 3, f"Expected 3 title occurrences, got {txt.count(old_t)}"
            assert txt.count(old_d) == 3, f"Expected 3 desc occurrences, got {txt.count(old_d)}"
            txt = txt.replace(old_t, D_PSY_NEW_TITLE).replace(old_d, D_PSY_NEW_DESC)
            stats["gsc_meta_upgraded"] += 1

        # 2d. Cache-bust december-growth.css across all pages referencing it
        busted = dg_css_rx.sub(dg_css_repl, txt)
        if busted != txt:
            stats["dg_css_cache_busted"] += 1
        txt = busted

        if txt != orig:
            assert txt.count("</body>") == 1, f"Bad </body> in {name}"
            assert RIBBON not in txt, f"Ribbon found in {name}"
            validate_jsonld(txt, name)
            # Check <head> sync script hygiene (only salon-ease-preferences.js allowed sync in <head>)
            head = txt[:txt.find("</head>")]
            for m in re.finditer(r'<script\b[^>]*src="([^"]+)"[^>]*>', head):
                tag = m.group(0)
                if "defer" not in tag and "async" not in tag:
                    assert "salon-ease-preferences.js" in m.group(1), f"Unexpected head sync script in {name}: {tag}"
            changed[name] = txt.encode("utf-8")

    # --- Step 3: Verify Jaccard uniqueness drop across all 7 upgraded pages & peers ---
    peers = [
        "diplomnaya-po-yurisprudencii.html",
        "diplomnaya-po-ekonomike.html",
        "diplomnaya-po-psihologii.html",
        "kursovaya-rabota.html",
        "kursovaya-po-psihologii.html",
        "kursovaya-po-pedagogike.html",
        "kursovaya-po-informatike.html",
    ] + list(ENTRY_DEPTH_7.keys())
    sh_map = {}
    for fn in peers:
        html = changed[fn].decode("utf-8") if fn in changed else (PARENT / fn).read_text(encoding="utf-8")
        sh_map[fn] = shingles4(extract_main_words(html))

    jaccard_report = {}
    for fn in ENTRY_DEPTH_7:
        best_sim, best_peer = 0.0, ""
        for other in peers:
            if other == fn:
                continue
            inter = len(sh_map[fn] & sh_map[other])
            union = len(sh_map[fn] | sh_map[other]) or 1
            sim = inter / union
            if sim > best_sim:
                best_sim, best_peer = sim, other
        jaccard_report[fn] = {"words": word_counts[fn], "max_jaccard": round(best_sim, 3), "peer": best_peer}
    print("UNIQUENESS_CHECK:", json.dumps(jaccard_report, ensure_ascii=False, indent=2))
    for fn, row in jaccard_report.items():
        assert row["max_jaccard"] < 0.28, f"Jaccard still too high for {fn}: {row['max_jaccard']:.3f} vs {row['peer']}"

    assert stats["depth_pages_upgraded"] == 7
    assert stats["komissiya0_faq_added"] == 1
    assert stats["gsc_meta_upgraded"] == 1

    # --- Step 4: Write deterministic payload.tar.gz & plan.json ---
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
        "workstream": "december-seo-depth-20261206",
        "stats": stats,
        "asset_versions": asset_versions,
        "jaccard": jaccard_report,
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release299-seo-depth-{tag[:8]} ({len(changed)} files changed)")
    print("STATS:", json.dumps(stats, ensure_ascii=False))
    print("UNIQUENESS:", json.dumps(jaccard_report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
