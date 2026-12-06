"""Build release297-ux-polish over release296-editorial-craft-e3b9996f.

Client-journey UX, dark-mode, typography & special-services unification:
  1. Unify remaining 2/5 body.salon-special pages (dorabotka-otcheta-po-praktike.html & plan.html)
     onto salon-special-v2.css (AAA dark mode, zero blinding pastel patches) + 3 authentic Editorial Diff Cards each,
     6-item numbered hairline checklists, transparent price strip, quiet PO TEME links, calm .svx-final,
     and 5-to-5 FAQPage JSON-LD parity.
  2. Create assets/css/salon-ux-polish-20261206.css (0 !important) linked on services.html, knowledge.html,
     configurator.html, and samples.html:
     - services.html: restore soft top fade-scrim & bottom scroll breathing on sticky right calculator panel
       (.sv-editor-dock) so quick-date chips are never sliced in half; widen mobile 390px budget select
       so "Любой бюджет" never truncates to "Любой бюд..."; fix leftover "по вашему заданию" -> "по твоему заданию".
     - knowledge.html: museum-grade AAA dark-mode glass styling for "Маршрут по задаче" (.lb-route),
       eliminating 3 glaring pure-white cards & active tabs on dark indigo canvas (Light mode 100% untouched).
     - configurator.html: eliminate orphan "дней" wrap & clipped placeholder on 390px mobile, lift .ic-brief-chip >= 44px.
     - samples.html: lift .sm-jump quick-jump chips to >= 44px with 8px spacing on 390px mobile.
  3. Smart #dg-consent left-docking (.dg-consent--left) on services.html desktop (>= 801px) so the consent bar
     never touches the right sticky calculator panel or "Перейти к заявке" button.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release296-editorial-craft-e3b9996f"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent


# =============================================================================
# 1. NEW STYLESHEET: assets/css/salon-ux-polish-20261206.css (0 !important)
# =============================================================================

SALON_UX_POLISH_CSS = """/* ==========================================================================
   Academic Salon — Targeted Client-Journey UX & Dark-Mode Polish (release297)
   Pure cascade · Native ds-v4 tokens · 1440px / 768px / 390px · Light & Dark
   ========================================================================== */

/* --------------------------------------------------------------------------
   1. services.html — Sticky right calculator (.sv-editor-dock) & 390px select
   -------------------------------------------------------------------------- */

body.salon-catalogue.ds-v4 .sv-editor .sv-editor-body {
  padding-bottom: 36px;
  scroll-padding-bottom: 36px;
  overscroll-behavior: contain;
  scrollbar-width: thin;
  scrollbar-color: var(--sv-line-2) transparent;
}

body.salon-catalogue.ds-v4 .sv-editor .sv-editor-body::-webkit-scrollbar {
  width: 6px;
}

body.salon-catalogue.ds-v4 .sv-editor .sv-editor-body::-webkit-scrollbar-track {
  background: transparent;
}

body.salon-catalogue.ds-v4 .sv-editor .sv-editor-body::-webkit-scrollbar-thumb {
  border-radius: 999px;
  background: var(--sv-line-2);
}

body.salon-catalogue.ds-v4 .sv-editor .sv-editor-footer {
  position: sticky;
  bottom: 0;
  z-index: 2;
  border-top: 1px solid var(--sv-line);
  border-bottom-left-radius: inherit;
  border-bottom-right-radius: inherit;
  box-shadow: 0 -10px 24px -16px rgba(27, 21, 49, 0.18);
}

html[data-theme="dark"] body.salon-catalogue.ds-v4 .sv-editor .sv-editor-footer {
  box-shadow: 0 -12px 28px -14px rgba(4, 2, 16, 0.62);
}

body.salon-catalogue.ds-v4 .sv-editor .sv-editor-footer::before {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: 100%;
  height: 30px;
  pointer-events: none;
  background: linear-gradient(
    to bottom,
    rgba(255, 255, 255, 0) 0%,
    var(--sv-surface) 74%,
    var(--sv-surface) 100%
  );
}

html[data-theme="dark"] body.salon-catalogue.ds-v4 .sv-editor .sv-editor-footer::before {
  background: linear-gradient(
    to bottom,
    rgba(27, 22, 40, 0) 0%,
    var(--sv-surface) 74%,
    var(--sv-surface) 100%
  );
}

body.salon-catalogue.ds-v4 .sv-editor-dock .sv-date-tools {
  margin-bottom: 24px;
}

@media (min-width: 1050px) {
  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor {
    top: 88px;
    max-height: calc(100dvh - 104px);
  }

  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor-head {
    padding: 18px 24px 12px;
  }

  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor-body {
    padding: 16px 24px 36px;
  }

  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-result {
    margin-bottom: 14px;
    padding: 12px 14px;
  }

  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-scopes button {
    min-height: 76px;
    padding: 10px 11px;
  }

  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor-footer {
    padding: 14px 24px 16px;
  }

  body.salon-catalogue.ds-v4 .sv-editor-dock #cat-total {
    font-size: 32px;
    line-height: 1.1;
  }
}

/* Mobile 375px-640px: BOTH "Найти работу" (16px, zero iOS zoom) and "Любой бюджет" fit cleanly */
@media (max-width: 640px) and (min-width: 375px) {
  body.salon-catalogue.ds-v4 .sv-index .sv-search-row {
    grid-template-columns: minmax(0, 1fr) 164px;
    gap: 8px;
  }

  body.salon-catalogue.ds-v4 .sv-index .sv-search-row .sv-search {
    gap: 6px;
    padding: 0 10px;
  }

  body.salon-catalogue.ds-v4 .sv-index .sv-search-row .salon-select-trigger {
    padding-inline: 11px 9px;
    font-size: 13.5px;
  }
}

@media (max-width: 374px) {
  body.salon-catalogue.ds-v4 .sv-index .sv-search-row {
    grid-template-columns: 1fr;
    gap: 8px;
  }
}

@media (max-width: 640px) {
  body.salon-catalogue.ds-v4 .sv-dialog .sv-editor .sv-editor-body {
    padding-bottom: 32px;
    scroll-padding-bottom: 32px;
  }

  body.salon-catalogue.ds-v4 .sv-editor .sv-date-tools button {
    min-height: 44px;
    padding: 0 14px;
  }
}


/* --------------------------------------------------------------------------
   2. #dg-consent — zero-FOUC left-docking on services.html & knowledge.html desktop (>= 801px)
   -------------------------------------------------------------------------- */
@media (min-width: 801px) {
  #dg-consent.dg-consent--left,
  body.salon-catalogue #dg-consent,
  body.salon-learning:has(.lb-route) #dg-consent {
    left: 20px;
    right: auto;
  }
}

@media (min-width: 1050px) {
  #dg-consent.dg-consent--left,
  body.salon-catalogue #dg-consent,
  body.salon-learning:has(.lb-route) #dg-consent {
    max-width: calc(100vw - 472px);
  }
}


/* --------------------------------------------------------------------------
   3. knowledge.html — Museum-grade AAA Dark Mode for "Маршрут по задаче" (.lb-route)
      Strictly html[data-theme="dark"] — Light mode 100% untouched
   -------------------------------------------------------------------------- */
html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route {
  border-color: rgba(182, 164, 255, 0.2);
  background: rgba(16, 11, 38, 0.66);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.06),
    0 24px 48px -28px rgba(4, 2, 14, 0.75);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route fieldset > div {
  background: rgba(10, 7, 26, 0.58);
  box-shadow: inset 0 0 0 1px rgba(182, 164, 255, 0.16);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route fieldset button {
  color: #cbc2eb;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route fieldset button:hover:not([aria-pressed="true"]) {
  background: rgba(182, 164, 255, 0.12);
  color: #f6f4ff;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route fieldset button[aria-pressed="true"] {
  background: linear-gradient(180deg, #3c2f74 0%, #30245e 100%);
  color: #f6f4ff;
  box-shadow:
    inset 0 0 0 1.5px rgba(198, 182, 255, 0.72),
    0 8px 18px -10px rgba(4, 2, 14, 0.75);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-list a {
  border: 1px solid rgba(182, 164, 255, 0.22);
  background: rgba(34, 25, 68, 0.86);
  color: #f6f4ff;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05);
  transition: transform 0.2s ease, background-color 0.15s ease, border-color 0.15s ease, box-shadow 0.2s ease;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-list a:hover {
  border-color: rgba(214, 246, 166, 0.46);
  background: rgba(48, 36, 94, 0.92);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.08),
    0 14px 28px -18px rgba(4, 2, 14, 0.85);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-number {
  background: rgba(214, 246, 166, 0.16);
  box-shadow: inset 0 0 0 1px rgba(214, 246, 166, 0.34);
  color: #e2fbb9;
  font-variant-numeric: tabular-nums lining-nums;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-list strong {
  color: #f6f4ff;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-list small {
  color: #d2cae9;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-actions button {
  border-color: rgba(182, 164, 255, 0.32);
  background: rgba(255, 255, 255, 0.04);
  color: #f6f4ff;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-actions button:hover {
  border-color: rgba(198, 182, 255, 0.58);
  background: rgba(182, 164, 255, 0.14);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-fallback input {
  border: 1px solid rgba(182, 164, 255, 0.32);
  background: rgba(16, 11, 38, 0.85);
  color: #f6f4ff;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route :is(a, button, input):focus-visible {
  outline: 3px solid var(--ds-lime, #d6f6a6);
  outline-offset: 2px;
}


/* --------------------------------------------------------------------------
   4. configurator.html — Mobile 390px ergonomics & orphan-wrap prevention
   -------------------------------------------------------------------------- */
@media (max-width: 640px) {
  body.salon-intake.ds-v4 #direct-order .intake-settings > summary {
    padding: 14px 13px;
    gap: 8px;
  }

  body.salon-intake.ds-v4 #direct-order .intake-choice > span {
    font-size: 12px;
    line-height: 1.35;
    white-space: nowrap;
  }

  body.salon-intake.ds-v4 #direct-order .intake-choice-end > b {
    font-size: 15px;
  }

  body.salon-intake.ds-v4 #direct-order .intake-choice-end > span i {
    display: inline-flex;
    align-items: center;
    line-height: 1;
    transform: translateY(-1px);
  }

  body.salon-intake.ds-v4 #direct-order #topic {
    font-size: 16px;
  }

  body.salon-intake.ds-v4 .ic-brief-tools .ic-brief-chip {
    min-height: 44px;
    padding: 0 16px;
  }

  body.salon-intake.ds-v4 #direct-order .intake-shortcuts button,
  body.salon-intake.ds-v4 #direct-order .comfort-dates button {
    min-height: 44px;
  }
}


/* --------------------------------------------------------------------------
   5. samples.html — Mobile 390px quick-jump chips (>= 44px thumb targets)
   -------------------------------------------------------------------------- */
@media (max-width: 640px) {
  body.salon-portfolio.ds-v4 .sm-grid .sm-card .sm-jumps {
    gap: 8px;
  }

  body.salon-portfolio.ds-v4 .sm-jumps .sm-jump {
    min-height: 44px;
    padding: 0 14px;
  }
}

@media (prefers-reduced-motion: reduce) {
  html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-list a {
    transition: none;
  }
  html[data-theme="dark"] body.salon-learning.ds-v4 .lb-route .lr-route-list a:hover {
    transform: none;
  }
}
"""


# =============================================================================
# 2. SPECIAL PAGES CONTENT: dorabotka-otcheta-po-praktike.html & plan.html
# =============================================================================

DORABOTKA_DEEP = (
    '<section class="svx-section svx-deep" id="service-method">'
    '<div class="svx-deep-intro">'
    '<div>'
    '<p class="svx-eyebrow">Учебная, производственная и&nbsp;преддипломная · от&nbsp;8&nbsp;000&nbsp;₽</p>'
    '<h2>Почему отчёт возвращают&nbsp;— <em>и&nbsp;что именно исправляем.</em></h2>'
    '</div>'
    '<div class="svx-deep-prose">'
    '<p>Отчёт по&nbsp;практике редко возвращают из-за одной опечатки. Чаще проблема в&nbsp;несостыковках: календарный дневник расходится с&nbsp;текстом, часть пунктов индивидуального задания осталась без ответа, а&nbsp;в&nbsp;приложениях не&nbsp;хватает документов, на&nbsp;которые ссылается глава.</p>'
    '<p>Редактор читает весь комплект целиком&nbsp;— от&nbsp;программы практики до&nbsp;замечаний руководителя. Перерабатываем разделы строго по&nbsp;твоим фактическим материалам, выравниваем хронологию и&nbsp;оформление по&nbsp;методичке, а&nbsp;недостающие справки или таблицы выносим в&nbsp;отдельный список, не&nbsp;выдумывая фактов.</p>'
    '</div>'
    '</div>'
    '<div class="svx-subhead"><h3>Примеры доработки фрагментов</h3><span>Обезличенные разборы из&nbsp;редакторской работы</span></div>'
    '<div class="svx-diff-list">'
    '<article class="svx-diff-card">'
    '<div class="svx-diff-head"><span class="svx-diff-num">01</span><span class="svx-diff-kind">Отчёт и&nbsp;индивидуальное задание</span></div>'
    '<div class="svx-diff-body">'
    '<div class="svx-diff-source">'
    '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · фрагмент черновика</span>'
    '<p class="svx-diff-quote">«В&nbsp;период прохождения производственной практики были изучены уставные документы организации, освоены основные принципы работы отдела и&nbsp;оказана помощь сотрудникам в&nbsp;текущей деятельности».</p></div>'
    '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span>'
    '<p>Общий пересказ без привязки к&nbsp;пунктам индивидуального задания и&nbsp;реальным действиям студента&nbsp;— комиссия не&nbsp;видит, чем подтверждены освоенные компетенции.</p></div></div>'
    '</div>'
    '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
    '<div class="svx-diff-result">'
    '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span>'
    '<p>Три предметных абзаца по&nbsp;пунктам задания: анализ регламента документооборота ООО&nbsp;«Н…», реестр 18&nbsp;обработанных договоров из&nbsp;переданной выгрузки и&nbsp;вывод о&nbsp;двух узких местах согласования со&nbsp;ссылкой на&nbsp;Приложение&nbsp;В.</p></div>'
    '<div class="svx-diff-check"><strong>Критерий проверки</strong>'
    '<p>Каждый пункт индивидуального задания соотнесён с&nbsp;конкретным параграфом отчёта и&nbsp;подтверждён фактическим материалом базы практики.</p></div>'
    '</div>'
    '</div>'
    '</article>'
    '<article class="svx-diff-card">'
    '<div class="svx-diff-head"><span class="svx-diff-num">02</span><span class="svx-diff-kind">Хронология дневника и&nbsp;аналитика</span></div>'
    '<div class="svx-diff-body">'
    '<div class="svx-diff-source">'
    '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · несостыковка в&nbsp;комплекте</span>'
    '<p class="svx-diff-quote svx-diff-quote--plain">В&nbsp;календарном плане с&nbsp;14 по&nbsp;18&nbsp;апреля указан расчёт рентабельности за&nbsp;2024&nbsp;год, в&nbsp;дневнике на&nbsp;те&nbsp;же даты записано «знакомство с&nbsp;коллективом», а&nbsp;в&nbsp;таблице отчёта стоят цифры за&nbsp;2022–2023&nbsp;гг.</p></div>'
    '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span>'
    '<p>Дневник, календарный план и&nbsp;аналитическая глава противоречат друг другу по&nbsp;датам и&nbsp;периоду данных&nbsp;— при сверке руководитель сразу возвращает комплект на&nbsp;переделку.</p></div></div>'
    '</div>'
    '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
    '<div class="svx-diff-result">'
    '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span>'
    '<p>Уточняем по&nbsp;исходным файлам реальные даты и&nbsp;период, синхронизируем записи дневника с&nbsp;графиком и&nbsp;привязываем выводы 2-й главы к&nbsp;подтверждённым показателям за&nbsp;2023–2024&nbsp;гг.</p></div>'
    '<div class="svx-diff-check"><strong>Критерий проверки</strong>'
    '<p>Даты, названия этапов и&nbsp;цифры совпадают во&nbsp;всех документах комплекта: задании, дневнике, отчёте и&nbsp;характеристике.</p></div>'
    '</div>'
    '</div>'
    '</article>'
    '<article class="svx-diff-card">'
    '<div class="svx-diff-head"><span class="svx-diff-num">03</span><span class="svx-diff-kind">Приложения и&nbsp;характеристика</span></div>'
    '<div class="svx-diff-body">'
    '<div class="svx-diff-source">'
    '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · перед сдачей</span>'
    '<p class="svx-diff-quote svx-diff-quote--plain">В&nbsp;тексте стоят ссылки на&nbsp;Приложения&nbsp;А–Г, фактически в&nbsp;файле приложен только скан устава; в&nbsp;проекте характеристики не&nbsp;указаны коды компетенций, а&nbsp;таблицы не&nbsp;пронумерованы по&nbsp;ГОСТ.</p></div>'
    '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span>'
    '<p>Ссылки ведут в&nbsp;пустоту, характеристика расходится с&nbsp;программой практики, а&nbsp;нормоконтроль кафедры отклоняет файл из-за сбитой нумерации и&nbsp;отступов.</p></div></div>'
    '</div>'
    '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
    '<div class="svx-diff-result">'
    '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span>'
    '<p>Приводим ссылки в&nbsp;соответствие с&nbsp;реальными документами базы, сверяем проект характеристики с&nbsp;матрицей компетенций, настраиваем сквозную нумерацию таблиц и&nbsp;передаём список бумаг, которые нужно добрать на&nbsp;месте практики.</p></div>'
    '<div class="svx-diff-check"><strong>Критерий проверки</strong>'
    '<p>Каждая ссылка в&nbsp;тексте открывает реальное приложение, оформление соответствует методичке, а&nbsp;недостающие документы вынесены в&nbsp;отдельный перечень.</p></div>'
    '</div>'
    '</div>'
    '</article>'
    '</div>'
    '<p class="svx-diff-footnote">Учебные обезличенные примеры. Точный состав правок определяем по&nbsp;твоим материалам, заданию и&nbsp;замечаниям руководителя.</p>'
    '<div class="svx-subhead"><h3>Что сверяем в&nbsp;каждом комплекте практики</h3><span>6&nbsp;обязательных проверок перед сдачей</span></div>'
    '<ol class="svx-checks-list">'
    '<li><span>01</span><div>Соответствие всех глав пунктам индивидуального задания и&nbsp;матрице компетенций из&nbsp;программы практики.</div></li>'
    '<li><span>02</span><div>Единую хронологию: совпадение дат, видов работ и&nbsp;формулировок в&nbsp;календарном плане, дневнике и&nbsp;отчёте.</div></li>'
    '<li><span>03</span><div>Аналитическую часть: замену пересказа устава и&nbsp;должностных инструкций на&nbsp;разбор реальных данных организации.</div></li>'
    '<li><span>04</span><div>Ссылки на&nbsp;приложения: каждое упоминание в&nbsp;тексте ведёт на&nbsp;существующий документ, а&nbsp;пробелы вынесены в&nbsp;список.</div></li>'
    '<li><span>05</span><div>Проект характеристики и&nbsp;отзыва руководителя от&nbsp;базы: согласованность описанных задач с&nbsp;содержанием отчёта.</div></li>'
    '<li><span>06</span><div>Оформление по&nbsp;методичке кафедры: поля, сквозную нумерацию таблиц и&nbsp;рисунков, автооглавление и&nbsp;список источников.</div></li>'
    '</ol>'
    '<div class="svx-subhead"><h3>Ориентир стоимости</h3><span>Точную сумму и&nbsp;срок зафиксируем после просмотра файлов, до&nbsp;оплаты</span></div>'
    '<div class="svx-price-strip" aria-label="Ориентир стоимости по практике">'
    '<div><span>Письменный разбор</span><strong>от&nbsp;2&nbsp;500&nbsp;₽</strong></div>'
    '<div><span>Нормоконтроль по&nbsp;ГОСТ</span><strong>от&nbsp;5&nbsp;000&nbsp;₽</strong></div>'
    '<div><span>Доработка отчёта и&nbsp;дневника</span><strong>от&nbsp;8&nbsp;000&nbsp;₽</strong></div>'
    '<div><span>Комплект практики с&nbsp;нуля</span><strong>от&nbsp;14&nbsp;000&nbsp;₽</strong></div>'
    '</div>'
    '</section>'
)

DORABOTKA_RELATED_FINAL = (
    '<nav class="svx-related" aria-label="Полезные материалы и смежные услуги">'
    '<span>По&nbsp;теме</span>'
    '<a href="/otchet-po-praktike.html">Отчёт по&nbsp;практике с&nbsp;нуля</a>'
    '<a href="/guide-dnevnik-praktiki.html">Гайд: как заполнить дневник практики</a>'
    '<a href="/guide-harakteristika-s-praktiki.html">Гайд: характеристика с&nbsp;места практики</a>'
    '<a href="/normokontrol-vkr.html">Нормоконтроль по&nbsp;ГОСТ</a>'
    '</nav>'
    '<section class="svx-final" aria-label="Оценка доработки практики">'
    '<div>'
    '<p class="svx-eyebrow">Доработка практики · от&nbsp;8&nbsp;000&nbsp;₽</p>'
    '<h2>Пришли отчёт и&nbsp;замечания&nbsp;— <em>назовём объём и&nbsp;срок.</em></h2>'
    '<p>Посмотрим текущую версию, дневник и&nbsp;задание кафедры: подскажем, хватит&nbsp;ли письменного разбора от&nbsp;2&nbsp;500&nbsp;₽ или лучше сразу переработать спорные разделы.</p>'
    '</div>'
    '<div class="svx-final-actions">'
    '<a class="svx-primary" href="https://t.me/academicsaloon?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20%D0%9F%D0%B8%D1%88%D1%83%20%D0%BF%D0%BE%20%D0%B4%D0%BE%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B5%20%D0%BE%D1%82%D1%87%D1%91%D1%82%D0%B0%20%D0%BF%D0%BE%20%D0%BF%D1%80%D0%B0%D0%BA%D1%82%D0%B8%D0%BA%D0%B5.%20%D0%9F%D1%80%D0%B8%D0%BA%D1%80%D0%B5%D0%BF%D0%BB%D1%8E%20%D1%82%D0%B5%D0%BA%D1%81%D1%82%20%D0%B8%20%D0%BF%D1%80%D0%B0%D0%B2%D0%BA%D0%B8%3A%20" target="_blank" rel="noopener" data-tg-cta="final">'
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M20.7 4.4a1.2 1.2 0 0 0-1.26-.18L3.46 10.6a1.15 1.15 0 0 0 .08 2.15l3.94 1.25 1.5 4.74a1.05 1.05 0 0 0 1.75.42l2.18-2.16 4.02 2.95a1.2 1.2 0 0 0 1.88-.72l2.58-13.6a1.2 1.2 0 0 0-.69-1.23Zm-3.16 3.55-6.9 6.23-.35 2.75-.98-3.11 8.23-5.87Z"/></svg>'
    '<span>Отправить файлы в&nbsp;Telegram</span></a>'
    '<a class="svx-final-secondary" href="configurator.html?work=practice&amp;result=editing">Оформить доработку на&nbsp;сайте&nbsp;<span aria-hidden="true">↗</span></a>'
    '<p class="svx-final-note">Ответим за&nbsp;15–30&nbsp;минут в&nbsp;рабочее время · Состав и&nbsp;цену фиксируем до&nbsp;оплаты</p>'
    '</div>'
    '</section>'
)

DORABOTKA_EXTRA_FAQ = (
    "Подойдёт ли доработка для учебной, производственной и преддипломной практики?",
    "Да, работаем со всеми тремя видами практики — учебной, производственной и преддипломной. В заявке прикрепи методичку кафедры и индивидуальное задание, чтобы редактор свёл разделы и дневник по требованиям твоего направления.",
)

PLAN_DEEP = (
    '<section class="svx-section svx-deep" id="service-method">'
    '<div class="svx-deep-intro">'
    '<div>'
    '<p class="svx-eyebrow">Курсовая, ВКР, магистерская · от&nbsp;3&nbsp;000&nbsp;₽</p>'
    '<h2>Зачем выверять план заранее&nbsp;— <em>и&nbsp;что проверяет редактор.</em></h2>'
    '</div>'
    '<div class="svx-deep-prose">'
    '<p>Большинство возвратов на&nbsp;экваторе работы начинается ещё на&nbsp;этапе плана: тема сформулирована слишком широко, объект и&nbsp;предмет не&nbsp;разведены, а&nbsp;названия параграфов не&nbsp;отвечают задачам во&nbsp;введении. Исправить логику на&nbsp;двух страницах плана быстрее и&nbsp;спокойнее, чем переписывать готовую главу.</p>'
    '<p>Редактор сверяет замысел с&nbsp;методичкой твоей кафедры: уточняет аппарат исследования, собирает связное оглавление с&nbsp;пояснением к&nbsp;каждому разделу и&nbsp;отмечает спорные места, которые лучше согласовать с&nbsp;руководителем до&nbsp;начала написания.</p>'
    '</div>'
    '</div>'
    '<div class="svx-subhead"><h3>Примеры правки темы и&nbsp;плана</h3><span>Обезличенные фрагменты из&nbsp;редакторской работы</span></div>'
    '<div class="svx-diff-list">'
    '<article class="svx-diff-card">'
    '<div class="svx-diff-head"><span class="svx-diff-num">01</span><span class="svx-diff-kind">Объект, предмет и&nbsp;рамки темы</span></div>'
    '<div class="svx-diff-body">'
    '<div class="svx-diff-source">'
    '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · черновик плана</span>'
    '<p class="svx-diff-quote svx-diff-quote--plain">Тема «Цифровизация малого бизнеса». Объект: цифровизация. Предмет: малый бизнес в&nbsp;России. Цель: изучить цифровизацию малого бизнеса.</p></div>'
    '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span>'
    '<p>Объект и&nbsp;предмет перепутаны местами, цель повторяет название темы, нет отрасли, периода и&nbsp;измеримого фокуса&nbsp;— кафедра вернёт план на&nbsp;первой проверке.</p></div></div>'
    '</div>'
    '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
    '<div class="svx-diff-result">'
    '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span>'
    '<p>Два рабочих варианта темы с&nbsp;сужением до&nbsp;торговых предприятий за&nbsp;2023–2025&nbsp;гг., разведённые объект (процессы учёта и&nbsp;продаж) и&nbsp;предмет (инструменты автоматизации), а&nbsp;также конкретная цель для согласования с&nbsp;руководителем.</p></div>'
    '<div class="svx-diff-check"><strong>Критерий проверки</strong>'
    '<p>Предмет логически входит в&nbsp;объект, а&nbsp;из&nbsp;цели напрямую вытекают 4&nbsp;проверяемые задачи исследования.</p></div>'
    '</div>'
    '</div>'
    '</article>'
    '<article class="svx-diff-card">'
    '<div class="svx-diff-head"><span class="svx-diff-num">02</span><span class="svx-diff-kind">Связка задач и&nbsp;структуры глав</span></div>'
    '<div class="svx-diff-body">'
    '<div class="svx-diff-source">'
    '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · черновик оглавления</span>'
    '<p class="svx-diff-quote svx-diff-quote--plain">Во&nbsp;введении заявлено 5&nbsp;задач, в&nbsp;1-й главе&nbsp;— 4&nbsp;исторических параграфа, во&nbsp;2-й&nbsp;— общий «Анализ рынка», а&nbsp;практические рекомендации не&nbsp;поддержаны ни&nbsp;одной задачей.</p></div>'
    '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span>'
    '<p>Структура перегружена теорией и&nbsp;расходится с&nbsp;введением&nbsp;— при написании придётся либо переделывать оглавление, либо дописывать лишние 15–20&nbsp;страниц.</p></div></div>'
    '</div>'
    '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
    '<div class="svx-diff-result">'
    '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span>'
    '<p>Сократили 1-ю главу до&nbsp;трёх целевых параграфов, перевели 2-ю главу на&nbsp;показатели конкретной организации и&nbsp;закрепили за&nbsp;каждой задачей свой параграф и&nbsp;ожидаемый итог.</p></div>'
    '<div class="svx-diff-check"><strong>Критерий проверки</strong>'
    '<p>Каждая задача из&nbsp;введения соответствует конкретному разделу плана и&nbsp;завершается проверяемым выводом.</p></div>'
    '</div>'
    '</div>'
    '</article>'
    '<article class="svx-diff-card">'
    '<div class="svx-diff-head"><span class="svx-diff-num">03</span><span class="svx-diff-kind">Эмпирическая база и&nbsp;риски</span></div>'
    '<div class="svx-diff-body">'
    '<div class="svx-diff-source">'
    '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · план магистерской</span>'
    '<p class="svx-diff-quote svx-diff-quote--plain">Заложены сравнение трёх регионов по&nbsp;внутренней бухгалтерской отчётности и&nbsp;опрос 300&nbsp;сотрудников за&nbsp;три недели до&nbsp;предзащиты.</p></div>'
    '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что не&nbsp;так</span>'
    '<p>План формально звучит солидно, но&nbsp;нереализуем в&nbsp;доступный срок: внутренние отчёты компаний не&nbsp;публикуются, а&nbsp;собрать такую выборку студент не&nbsp;успеет.</p></div></div>'
    '</div>'
    '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
    '<div class="svx-diff-result">'
    '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало</span>'
    '<p>Перестроили 2-ю главу под открытую статистику и&nbsp;реалистичную выборку, подобрали допустимые методики и&nbsp;собрали список из&nbsp;4&nbsp;вопросов, которые стоит согласовать с&nbsp;руководителем до&nbsp;старта текста.</p></div>'
    '<div class="svx-diff-check"><strong>Критерий проверки</strong>'
    '<p>Под каждый аналитический параграф понятен реальный источник данных, доступный в&nbsp;сроки работы.</p></div>'
    '</div>'
    '</div>'
    '</article>'
    '</div>'
    '<p class="svx-diff-footnote">Учебные обезличенные примеры. Точные формулировки и&nbsp;число глав подбираем по&nbsp;методичке твоей кафедры и&nbsp;комментариям руководителя.</p>'
    '<div class="svx-subhead"><h3>Когда разбор темы и&nbsp;плана особенно полезен</h3><span>6&nbsp;рабочих ситуаций до&nbsp;старта текста</span></div>'
    '<ol class="svx-checks-list">'
    '<li><span>01</span><div>Есть только общее направление от&nbsp;кафедры, а&nbsp;точную формулировку темы нужно утвердить на&nbsp;ближайшей консультации.</div></li>'
    '<li><span>02</span><div>Руководитель вернул черновик оглавления с&nbsp;пометкой «нет логики» или «уточнить аппарат исследования», но&nbsp;без подробных пояснений.</div></li>'
    '<li><span>03</span><div>Пишешь курсовую, ВКР или диссертацию самостоятельно и&nbsp;хочешь опереться на&nbsp;выверенную структуру глав до&nbsp;поиска источников.</div></li>'
    '<li><span>04</span><div>Нужно заранее понять, какая эмпирическая база, методика или статистика реально потребуются для 2-й главы.</div></li>'
    '<li><span>05</span><div>Готовишь магистерскую или кандидатскую и&nbsp;нужно выстроить новизну, гипотезу и&nbsp;положения на&nbsp;защиту без внутренних противоречий.</div></li>'
    '<li><span>06</span><div>Хочешь спокойно обсудить с&nbsp;руководителем понятный документ с&nbsp;вариантами формулировок и&nbsp;списком вопросов до&nbsp;утверждения плана.</div></li>'
    '</ol>'
    '<div class="svx-subhead"><h3>Ориентир стоимости</h3><span>Состав разбора и&nbsp;срок подтверждаем до&nbsp;оплаты</span></div>'
    '<div class="svx-price-strip" aria-label="Ориентир стоимости разбора плана">'
    '<div><span>Курсовая и&nbsp;бакалавриат</span><strong>от&nbsp;3&nbsp;000&nbsp;₽</strong></div>'
    '<div><span>Магистерская и&nbsp;кандидатская</span><strong>5&nbsp;000&nbsp;₽</strong></div>'
    '<div><span>Разбор замечаний к&nbsp;главе</span><strong>от&nbsp;2&nbsp;500&nbsp;₽</strong></div>'
    '<div><span>1-я глава или полная работа</span><strong>по&nbsp;смете</strong></div>'
    '</div>'
    '</section>'
)

PLAN_RELATED_FINAL = (
    '<nav class="svx-related" aria-label="Полезные материалы и смежные услуги">'
    '<span>По&nbsp;теме</span>'
    '<a href="/audit-temy-vkr.html">Бесплатный аудит темы ВКР</a>'
    '<a href="/guide-obekt-predmet-cel-zadachi.html">Гайд: объект, предмет, цель и&nbsp;задачи</a>'
    '<a href="/guide-vkr-struktura.html">Гайд: структура ВКР по&nbsp;главам</a>'
    '<a href="/razbor-zamechaniy-nauchruka.html">Разбор замечаний от&nbsp;2&nbsp;500&nbsp;₽</a>'
    '</nav>'
    '<section class="svx-final" aria-label="Оценка темы и плана">'
    '<div>'
    '<p class="svx-eyebrow">Тема и&nbsp;план · от&nbsp;3&nbsp;000&nbsp;₽</p>'
    '<h2>Пришли тему и&nbsp;методичку&nbsp;— <em>проверим замысел до&nbsp;написания.</em></h2>'
    '<p>Посмотрим направление, варианты формулировок и&nbsp;требования кафедры: подскажем, достаточно&nbsp;ли разбора плана за&nbsp;1–2&nbsp;дня или лучше сразу посчитать смету на&nbsp;первую главу.</p>'
    '</div>'
    '<div class="svx-final-actions">'
    '<a class="svx-primary" href="https://t.me/academicsaloon?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20%D0%9F%D0%B8%D1%88%D1%83%20%D1%81%D0%BE%20%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B%20akademsalon.ru%20%28plan%29.%20%D0%9F%D0%BE%D0%B4%D1%81%D0%BA%D0%B0%D0%B6%D0%B8%D1%82%D0%B5%20%D0%BF%D0%BE%20%D0%B7%D0%B0%D0%B4%D0%B0%D1%87%D0%B5%3A%20" target="_blank" rel="noopener" data-tg-cta="final">'
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M20.7 4.4a1.2 1.2 0 0 0-1.26-.18L3.46 10.6a1.15 1.15 0 0 0 .08 2.15l3.94 1.25 1.5 4.74a1.05 1.05 0 0 0 1.75.42l2.18-2.16 4.02 2.95a1.2 1.2 0 0 0 1.88-.72l2.58-13.6a1.2 1.2 0 0 0-.69-1.23Zm-3.16 3.55-6.9 6.23-.35 2.75-.98-3.11 8.23-5.87Z"/></svg>'
    '<span>Отправить тему в&nbsp;Telegram</span></a>'
    '<a class="svx-final-secondary" href="configurator.html?service=pl">Заказать разбор плана на&nbsp;сайте&nbsp;<span aria-hidden="true">↗</span></a>'
    '<p class="svx-final-note">Ответим за&nbsp;15–30&nbsp;минут в&nbsp;рабочее время · Состав и&nbsp;цену фиксируем до&nbsp;оплаты</p>'
    '</div>'
    '</section>'
)

PLAN_EXTRA_FAQ = (
    "Что именно войдёт в письменный разбор плана и сколько он занимает?",
    "Обычно готовим разбор за 1–2 дня. В файле получишь уточнённые формулировки темы, объекта, предмета, цели и задач, развёрнутое оглавление с пояснением по каждому параграфу и список вопросов, которые стоит согласовать с руководителем.",
)


# =============================================================================
# 3. ANTI-SLOP & QUALITY GATES
# =============================================================================

VY_RE = re.compile(
    r'(?<![а-яёА-ЯЁ])(вас|вам|ваш[а-яё]*|пришлите|напишите|откройте|используйте|получаете|'
    r'можете|выбираете|сомневаетесь|хотите|пишете|найдите|посмотрите|ориентируйтесь|'
    r'добавьте|закрывайте|спросите|отправляйте)(?![а-яёА-ЯЁ])',
    re.I,
)
BAN_RE = re.compile(
    r'(?<![а-яёА-ЯЁ])(контур[а-яё]*|под ключ|комплексн[а-яё]*|уникальн[а-яё]*|пакет[а-яё]*|'
    r'кейс[а-яё]*|закрое[мт]|закрыть|закрыта|гарантиру[ею][мт]?|качественно|докрут[иа][а-яё]*|'
    r'прогон[ия][а-яё]*|скинь[а-яё]*|делегирова[а-яё]*|дорожн[а-яё]+\s+карт[а-яё]*|'
    r'честно\s+(?:скажем|подскажем|говорим)|без\s+лишн[а-яё]*|с\s+первого\s+раза|с\s+1\s+раза)(?![а-яёА-ЯЁ])',
    re.I,
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def strip_tags(frag: str) -> str:
    return re.sub(r'<[^>]+>', ' ', frag)


def add_faq_item_and_sync_ld(html: str, q: str, a: str) -> str:
    # 1. Insert 5th <details> inside <section class="svx-section svx-faq" id="service-faq">
    faq_pat = re.compile(r'(<section class="svx-section svx-faq" id="service-faq">[\s\S]*?)(</div>\s*</section>)')
    assert len(faq_pat.findall(html)) == 1, "Expected 1 .svx-faq section"
    item_html = f'<details><summary>{q}</summary><p>{a}</p></details>'
    html = faq_pat.sub(lambda m: m.group(1) + item_html + m.group(2), html, count=1)

    # 2. Append to existing FAQPage JSON-LD (exact 1-to-1 parity)
    ld_pat = re.compile(r'(<script type="application/ld\+json">)([^<]*"@type"\s*:\s*"FAQPage"[\s\S]*?)(</script>)')
    m_ld = ld_pat.search(html)
    assert m_ld, "Missing FAQPage JSON-LD"
    obj = json.loads(m_ld.group(2))
    obj["mainEntity"].append({
        "@type": "Question",
        "name": q,
        "acceptedAnswer": {"@type": "Answer", "text": a},
    })
    encoded = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    html = ld_pat.sub(lambda m: m.group(1) + encoded + m.group(3), html, count=1)
    return html


def transform_special_page(fn: str, html: str, special_css_ver: str) -> str:
    # 1. Link salon-special-v2.css before </head>
    link_tag = f'<link rel="stylesheet" href="/assets/css/salon-special-v2.css?v={special_css_ver}">'
    assert "salon-special-v2.css" not in html, f"{fn} already has salon-special-v2.css"
    html = html.replace("</head>", link_tag + "</head>", 1)

    # 2. Add anchor in svx-nav + insert svx-deep + replace svx-final + add 5th FAQ
    if fn == "dorabotka-otcheta-po-praktike.html":
        old_nav = '<a href="#service-deliverables">Что получишь</a><a href="#service-process">Что подготовить</a>'
        new_nav = '<a href="#service-deliverables">Что получишь</a><a href="#service-method">Как правим</a><a href="#service-process">Что подготовить</a>'
        assert old_nav in html
        html = html.replace(old_nav, new_nav, 1)

        anchor = '<section class="svx-prep svx-section" id="service-process">'
        assert anchor in html
        html = html.replace(anchor, DORABOTKA_DEEP + anchor, 1)

        final_pat = re.compile(r'<(?:aside|section) class="svx-final"[\s\S]*?</(?:aside|section)>')
        assert len(final_pat.findall(html)) == 1
        html = final_pat.sub(lambda _: DORABOTKA_RELATED_FINAL, html, count=1)

        html = add_faq_item_and_sync_ld(html, *DORABOTKA_EXTRA_FAQ)

    elif fn == "plan.html":
        old_nav = '<a href="#service-deliverables">Что получишь</a><a href="#service-process">Что подготовить</a>'
        new_nav = '<a href="#service-deliverables">Что получишь</a><a href="#service-method">Как разбираем</a><a href="#service-process">Что подготовить</a>'
        assert old_nav in html
        html = html.replace(old_nav, new_nav, 1)

        anchor = '<section class="svx-prep svx-section" id="service-process">'
        assert anchor in html
        html = html.replace(anchor, PLAN_DEEP + anchor, 1)

        final_pat = re.compile(r'<(?:aside|section) class="svx-final"[\s\S]*?</(?:aside|section)>')
        assert len(final_pat.findall(html)) == 1
        html = final_pat.sub(lambda _: PLAN_RELATED_FINAL, html, count=1)

        html = add_faq_item_and_sync_ld(html, *PLAN_EXTRA_FAQ)

    # Gate: zero vy / zero banned words in new editorial blocks
    for lbl, pat in [
        ("svx-deep", r'<section class="svx-section svx-deep"[\s\S]*?</section>'),
        ("svx-final", r'<section class="svx-final"[\s\S]*?</section>'),
    ]:
        m = re.search(pat, html)
        assert m, f"Missing {lbl} in {fn}"
        txt = strip_tags(m.group(0))
        vy = VY_RE.findall(txt)
        ban = BAN_RE.findall(txt)
        assert not vy, f"GATE FAIL ({fn} {lbl}): vy found: {vy}"
        assert not ban, f"GATE FAIL ({fn} {lbl}): ban found: {ban}"

    return html


def build() -> None:
    assert PARENT.is_dir(), f"Missing baseline release {PARENT}"

    # Gate 1: 0 !important in new UX polish stylesheet
    assert "!important" not in SALON_UX_POLISH_CSS, "salon-ux-polish-20261206.css must have 0 !important"

    # Patch december-consent.css (add .dg-consent--left rules cleanly, 0 !important)
    consent_css_orig = (PARENT / "assets/css/december-consent.css").read_text(encoding="utf-8")
    consent_left_block = """
@media (min-width: 801px) {
  #dg-consent.dg-consent--left {
    left: 20px;
    right: auto;
  }
}
@media (min-width: 1050px) {
  #dg-consent.dg-consent--left {
    max-width: calc(100vw - 472px);
  }
}
"""
    assert "dg-consent--left" not in consent_css_orig
    consent_css = consent_css_orig.rstrip() + "\n" + consent_left_block
    consent_non_allowed = re.sub(
        r'\.dg-consent\[hidden\]\s*\{[^}]*\}|@media\s+print\s*\{[\s\S]*?\}',
        '',
        consent_css,
    )
    assert "!important" not in consent_non_allowed, "december-consent.css layout rules must have 0 !important"

    # Patch december-consent.js (add smart left-docking for services.html sticky calculator panel)
    consent_js_orig = (PARENT / "assets/js/december-consent.js").read_text(encoding="utf-8")
    js_target = "    document.body.append(panel);"
    js_replacement = (
        "    const stickyDock = document.querySelector('.sv-editor-dock, .lb-route');\n"
        "    if (document.body.classList.contains('salon-catalogue') || (stickyDock && stickyDock.offsetParent !== null)) {\n"
        "      panel.classList.add('dg-consent--left');\n"
        "    }\n"
        "    document.body.append(panel);"
    )
    assert js_target in consent_js_orig
    consent_js = consent_js_orig.replace(js_target, js_replacement, 1)

    # Patch salon-products.js ("по вашему заданию" -> "по твоему заданию")
    products_js_orig = (PARENT / "assets/js/salon-products.js").read_text(encoding="utf-8")
    old_prod = "detail:'Ответы или решения по вашему заданию с пояснениями.'"
    new_prod = "detail:'Ответы или решения по твоему заданию с пояснениями.'"
    assert old_prod in products_js_orig, "Expected detail string in salon-products.js"
    products_js = products_js_orig.replace(old_prod, new_prod, 1)

    changed: dict[str, bytes] = {
        "assets/css/salon-ux-polish-20261206.css": SALON_UX_POLISH_CSS.encode("utf-8"),
        "assets/css/december-consent.css": consent_css.encode("utf-8"),
        "assets/js/december-consent.js": consent_js.encode("utf-8"),
        "assets/js/salon-products.js": products_js.encode("utf-8"),
    }

    ux_ver = "r297-" + sha(changed["assets/css/salon-ux-polish-20261206.css"])[:8]
    consent_css_ver = "r297-" + sha(changed["assets/css/december-consent.css"])[:8]
    consent_js_ver = "r297-" + sha(changed["assets/js/december-consent.js"])[:8]
    products_js_ver = "r297-" + sha(changed["assets/js/salon-products.js"])[:8]

    sp_css_bytes = (PARENT / "assets/css/salon-special-v2.css").read_bytes()
    special_css_ver = "r296-" + sha(sp_css_bytes)[:8]

    ux_link_tag = f'<link rel="stylesheet" href="/assets/css/salon-ux-polish-20261206.css?v={ux_ver}">'
    ux_pages = {"services.html", "knowledge.html", "configurator.html", "samples.html"}
    special_pages = {"dorabotka-otcheta-po-praktike.html", "plan.html"}

    stats = {"special": 0, "ux_pages": 0, "cache_busted": 0}

    for html_path in sorted(PARENT.glob("*.html")):
        fn = html_path.name
        orig = html_path.read_text(encoding="utf-8")
        html = orig

        if fn in special_pages:
            html = transform_special_page(fn, html, special_css_ver)
            stats["special"] += 1

        if fn in ux_pages:
            assert "salon-ux-polish-20261206.css" not in html
            html = html.replace("</head>", ux_link_tag + "</head>", 1)
            if fn == "services.html":
                old_vy = "Ответы или решения по вашему заданию с пояснениями."
                new_ty = "Ответы или решения по твоему заданию с пояснениями."
                assert old_vy in html, "Expected leftover vy in services.html"
                html = html.replace(old_vy, new_ty, 1)
            elif fn == "configurator.html":
                old_ph = 'placeholder="Например, курсовая о мотивации персонала"'
                new_ph = 'placeholder="Например, мотивация персонала"'
                assert old_ph in html, "Expected placeholder in configurator.html"
                html = html.replace(old_ph, new_ph, 1)
            stats["ux_pages"] += 1

        # Cache-bust december-consent.css, december-consent.js, salon-products.js across ALL pages
        html = re.sub(
            r'(assets/css/december-consent\.css)(?:\?v=[A-Za-z0-9._-]+)?',
            rf'\1?v={consent_css_ver}',
            html,
        )
        html = re.sub(
            r'(assets/js/december-consent\.js)(?:\?v=[A-Za-z0-9._-]+)?',
            rf'\1?v={consent_js_ver}',
            html,
        )
        html = re.sub(
            r'(assets/js/salon-products\.js)(?:\?[^"\']*)?',
            rf'\1?v={products_js_ver}',
            html,
        )

        if html != orig:
            assert html.count("</body>") == 1, f"Bad </body> count in {fn}"
            assert "/6let-ribbon.js" not in html, f"Ribbon leaked into {fn}"
            for lm in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', html):
                json.loads(lm.group(1))
            changed[fn] = html.encode("utf-8")
            stats["cache_busted"] += 1

    assert stats["special"] == 2
    assert stats["ux_pages"] == 4

    old_hashes: dict[str, str | None] = {}
    new_hashes: dict[str, str] = {}
    for rel, data in sorted(changed.items()):
        old_path = PARENT / rel
        old_hashes[rel] = sha(old_path.read_bytes()) if old_path.is_file() else None
        new_hashes[rel] = sha(data)

    tag = sha(json.dumps(new_hashes, sort_keys=True).encode("utf-8"))[:12]
    with tarfile.open(OUT_DIR / "payload.tar.gz", "w:gz") as tar:
        for rel, data in sorted(changed.items()):
            info = tarfile.TarInfo(name=rel)
            info.size = len(data)
            info.mode = 0o644
            tar.addfile(info, io.BytesIO(data))

    plan = {
        "previous": PREVIOUS,
        "tag": tag,
        "changed_count": len(changed),
        "stats": stats,
        "asset_versions": {
            "salon-ux-polish-20261206.css": ux_ver,
            "december-consent.css": consent_css_ver,
            "december-consent.js": consent_js_ver,
            "salon-products.js": products_js_ver,
        },
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILT release297-ux-polish-{tag[:8]} ({len(changed)} files)")
    print("STATS:", json.dumps(stats, ensure_ascii=False))
    print("ASSETS:", json.dumps(plan["asset_versions"], ensure_ascii=False))


if __name__ == "__main__":
    build()
