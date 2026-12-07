#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build release313-gost-title-generator from release312-seo-ctr-depth-links-b1824ccc.
- Create viral free tool: generator-titulnogo-lista-gost.html + salon-title-tool.css + salon-title-tool.js
- Integrate into tools.html (card #7), guide-titulnyj-list.html, guide-normocontrol.html,
  generator-spiska-literatury-gost.html, kalkulyator-rechi-zashchity-vkr.html
- Add to sitemap.xml (103 -> 104 pages) & feed.xml
- Strict 104/104 post-build zero-error audit (zero !important, zero «вы», zero banned words, zero inlinks=1)
"""
import hashlib
import json
import os
import re
import shutil
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser

SRC_RELEASE = "/var/www/academic_saloon/releases/release312-seo-ctr-depth-links-b1824ccc"
RELEASES_DIR = "/var/www/academic_saloon/releases"
ASSETS_SRC = "/tmp/release313"
TODAY = "2026-12-07"
BANNED_WORDS = ["контур", "под ключ", "уникальн", "комплексн", "закроем задачу", "прокачаем", "без лишних шагов"]

TITLE_STR = "Генератор титульного листа курсовой и ВКР по ГОСТ 2026 онлайн"
DESC_STR = "Бесплатный онлайн-генератор титульного листа по ГОСТ 7.32-2017: курсовая, ВКР, магистерская, реферат и практика. Живой предпросмотр А4, скачать Word и PDF."
CANON_URL = "https://akademsalon.ru/generator-titulnogo-lista-gost.html"
OG_IMG = "https://akademsalon.ru/assets/img/og/og-normokontrol.png"

TITLE_MAIN_HTML = """<main id="main" class="lr-main lt-main">
  <nav class="lr-subnav" aria-label="Полезное"><a href="knowledge.html">Библиотека</a><a href="tools.html" aria-current="page">Инструменты</a><a href="samples.html">Примеры работ</a></nav>
  <a class="lt-back" href="tools.html">← Все инструменты</a>
  <header class="lt-hero">
    <p class="lr-kicker">БЕСПЛАТНО · БЕЗ РЕГИСТРАЦИИ · WORD (.DOC) И PDF</p>
    <h1>Генератор титульного листа по&nbsp;ГОСТ&nbsp;2026</h1>
    <p>Собери титульный лист для курсовой, ВКР, магистерской, практики, реферата или контрольной&nbsp;— поля 30/15/20/20&nbsp;мм и&nbsp;Times New Roman 14&nbsp;пт. Лист А4 обновляется сразу, скачать можно в&nbsp;Word (.doc) или PDF.</p>
  </header>

  <div class="dg-tool-app" id="title-app">
    <span class="dg-eyebrow">Вид работы</span>
    <div class="dg-tabs" role="tablist" aria-label="Вид учебной работы">
      <button type="button" class="dg-tab" role="tab" data-wtype="kursovaya" aria-selected="true">Курсовая работа</button>
      <button type="button" class="dg-tab" role="tab" data-wtype="vkr" aria-selected="false">ВКР / диплом</button>
      <button type="button" class="dg-tab" role="tab" data-wtype="magister" aria-selected="false">Магистерская</button>
      <button type="button" class="dg-tab" role="tab" data-wtype="practice" aria-selected="false">Отчёт по&nbsp;практике</button>
      <button type="button" class="dg-tab" role="tab" data-wtype="referat" aria-selected="false">Реферат</button>
      <button type="button" class="dg-tab" role="tab" data-wtype="kontrolnaya" aria-selected="false">Контрольная</button>
    </div>

    <div class="ttl-layout">
      <div class="ttl-pane-form">
        <div class="dg-field-grid">
          <div class="dg-field dg-span-2">
            <label class="dg-label" for="ttl-ministry">Учредитель / ведомство</label>
            <select class="dg-select" id="ttl-ministry">
              <option value="minobrnauki">Минобрнауки России (большинство вузов)</option>
              <option value="minpros">Минпросвещения России (педвузы)</option>
              <option value="minzdrav">Минздрав России (медвузы)</option>
              <option value="none">Без шапки ведомства (частные вузы)</option>
              <option value="custom">Своя строка ведомства</option>
            </select>
          </div>

          <div class="dg-field dg-span-2 ttl-hidden-row" id="ttl-ministry-custom-wrap" hidden>
            <label class="dg-label" for="ttl-ministry-custom">Своё название ведомства / учредителя</label>
            <input class="dg-input" id="ttl-ministry-custom" type="text" placeholder="Напр.: Правительство Российской Федерации">
          </div>

          <div class="dg-field dg-span-2">
            <label class="dg-label" for="ttl-uni">Полное название вуза</label>
            <textarea class="dg-textarea ttl-textarea" id="ttl-uni" rows="2" placeholder="ФГАОУ ВО «...»"></textarea>
          </div>

          <div class="dg-field dg-span-2">
            <label class="dg-label" for="ttl-faculty">Институт / факультет <span class="dg-opt">(если есть)</span></label>
            <input class="dg-input" id="ttl-faculty" type="text" placeholder="Институт экономики и управления">
          </div>

          <div class="dg-field dg-span-2">
            <label class="dg-label" for="ttl-dept">Кафедра</label>
            <input class="dg-input" id="ttl-dept" type="text" placeholder="Кафедра финансов">
          </div>

          <div class="dg-field dg-span-2">
            <label class="dg-label" id="ttl-discipline-label" for="ttl-discipline">Дисциплина</label>
            <input class="dg-input" id="ttl-discipline" type="text" placeholder="Напр.: Финансовый менеджмент">
          </div>

          <div class="dg-field dg-span-2">
            <label class="dg-label" for="ttl-topic">Тема работы</label>
            <textarea class="dg-textarea ttl-textarea" id="ttl-topic" rows="2" placeholder="Введи точную формулировку темы из задания"></textarea>
          </div>

          <div class="dg-field dg-span-2 ttl-hidden-row" id="ttl-practice-wrap" hidden>
            <label class="dg-label" for="ttl-practice-base">База практики <span class="dg-opt">(организация, город)</span></label>
            <input class="dg-input" id="ttl-practice-base" type="text" placeholder="ООО «Волга-Логистик», г. Казань">
          </div>

          <div class="dg-field dg-span-2 ttl-hidden-row" id="ttl-variant-wrap" hidden>
            <label class="dg-label" for="ttl-variant">Вариант / номер задания</label>
            <input class="dg-input" id="ttl-variant" type="text" placeholder="Вариант № 7">
          </div>

          <div class="dg-field">
            <label class="dg-label" for="ttl-student-fio">Студент (ФИО)</label>
            <input class="dg-input" id="ttl-student-fio" type="text" placeholder="Иванова Мария Алексеевна">
          </div>

          <div class="dg-field">
            <label class="dg-label" for="ttl-student-group">Группа / курс</label>
            <input class="dg-input" id="ttl-student-group" type="text" placeholder="14.1-204">
          </div>

          <div class="dg-field">
            <label class="dg-label" for="ttl-student-gender">Форма подписи</label>
            <select class="dg-select" id="ttl-student-gender">
              <option value="f">Выполнила · студентка</option>
              <option value="m">Выполнил · студент</option>
            </select>
          </div>

          <div class="dg-field">
            <label class="dg-label" for="ttl-sup-role">Степень и должность руководителя</label>
            <input class="dg-input" id="ttl-sup-role" type="text" placeholder="к.э.н., доцент">
          </div>

          <div class="dg-field dg-span-2">
            <label class="dg-label" for="ttl-sup-fio">Научный руководитель / преподаватель (ФИО)</label>
            <input class="dg-input" id="ttl-sup-fio" type="text" placeholder="Петров Алексей Сергеевич">
          </div>

          <div class="dg-field dg-span-2 ttl-hidden-row" id="ttl-approve-wrap" hidden>
            <label class="ttl-check-row"><input type="checkbox" id="ttl-approve-check"> Добавить гриф «К защите допускаю» (заведующий кафедрой)</label>
            <input class="dg-input" id="ttl-head-dept" type="text" placeholder="д.э.н., проф. Смирнов И. В." aria-label="Заведующий кафедрой">
          </div>

          <div class="dg-field dg-span-2 ttl-hidden-row" id="ttl-reviewer-wrap" hidden>
            <label class="dg-label" for="ttl-reviewer">Рецензент <span class="dg-opt">(необязательно)</span></label>
            <input class="dg-input" id="ttl-reviewer" type="text" placeholder="к.психол.н., доц. Орлов Д. С.">
          </div>

          <div class="dg-field">
            <label class="dg-label" for="ttl-city">Город</label>
            <input class="dg-input" id="ttl-city" type="text" placeholder="Казань">
          </div>

          <div class="dg-field">
            <label class="dg-label" for="ttl-year">Год сдачи</label>
            <input class="dg-input" id="ttl-year" type="text" inputmode="numeric" maxlength="4" placeholder="2026">
          </div>

          <div class="dg-field dg-span-2">
            <label class="ttl-check-row"><input type="checkbox" id="ttl-grade-check" checked> Показывать строку для оценки и даты проверки</label>
          </div>
        </div>

        <div class="ttl-utility-row">
          <div class="ttl-utility-btns">
            <button type="button" class="ttl-link-btn" id="ttl-btn-sample">Подставить пример</button>
            <button type="button" class="ttl-link-btn" id="ttl-btn-clear">Очистить поля</button>
          </div>
          <span class="ttl-spec-line">Данные хранятся только в&nbsp;твоём браузере</span>
        </div>
      </div>

      <div class="ttl-pane-preview">
        <div class="ttl-stage-head">
          <span class="ttl-spec-line">А4 · 210×297&nbsp;мм · Поля 30/15/20/20&nbsp;мм · 14&nbsp;пт</span>
          <label class="ttl-guide-toggle"><input type="checkbox" id="ttl-guides" checked> Показать поля ГОСТ</label>
        </div>

        <div class="ttl-mat">
          <div class="ttl-sheet is-guides" id="ttl-sheet" aria-label="Предпросмотр титульного листа А4">
            <span class="ttl-margin-tag ttl-tag-left" aria-hidden="true">30 мм</span>
            <span class="ttl-margin-tag ttl-tag-top" aria-hidden="true">20 мм</span>
            <span class="ttl-margin-tag ttl-tag-right" aria-hidden="true">15 мм</span>
            <span class="ttl-margin-tag ttl-tag-bottom" aria-hidden="true">20 мм</span>
            <div class="ttl-sheet-inner" id="ttl-sheet-inner"></div>
          </div>
        </div>

        <div class="ttl-actions">
          <button type="button" class="dg-btn dg-btn-primary" id="ttl-btn-doc">Скачать Word (.doc)</button>
          <button type="button" class="dg-btn dg-btn-secondary" id="ttl-btn-print">Печать / PDF (А4)</button>
          <button type="button" class="dg-btn dg-btn-ghost" id="ttl-btn-copy">Скопировать текст</button>
        </div>
        <p class="ttl-status" id="ttl-status" role="status" aria-live="polite"></p>
      </div>
    </div>

    <section class="dg-section" aria-labelledby="ttl-rules-heading">
      <span class="dg-eyebrow">ГОСТ 7.32-2017 · Четыре правила первой страницы</span>
      <h2 class="dg-split-h2" id="ttl-rules-heading">Что проверяет нормоконтроль <em>на&nbsp;титульнике</em></h2>
      <ol class="dg-rule-list">
        <li class="dg-rule-item"><span class="dg-rule-num">01</span><div><strong>Поля под подшивку 30/15/20/20&nbsp;мм.</strong> Левое поле всегда шире (30&nbsp;мм), чтобы при переплёте текст не&nbsp;уходил в&nbsp;корешок; правое&nbsp;— 15&nbsp;мм, верхнее и&nbsp;нижнее&nbsp;— по&nbsp;20&nbsp;мм. Генератор зашивает эти поля сразу внутрь Word-файла.</div></li>
        <li class="dg-rule-item"><span class="dg-rule-num">02</span><div><strong>Номер страницы скрыт, но&nbsp;лист считается первым.</strong> На&nbsp;титульном листе цифру «1» не&nbsp;ставят, а&nbsp;следующая страница (содержание или введение) получает номер «2». Подробнее о&nbsp;разрывах разделов&nbsp;— в&nbsp;<a href="guide-titulnyj-list.html">гайде по&nbsp;титульному листу</a>.</div></li>
        <li class="dg-rule-item"><span class="dg-rule-num">03</span><div><strong>Никаких точек в&nbsp;конце заголовков и&nbsp;переносов слов.</strong> После названия вуза, вида работы и&nbsp;формулировки темы точка не&nbsp;ставится. В&nbsp;нижней строке «Казань — 2026» слово «г.» обычно не&nbsp;добавляют.</div></li>
        <li class="dg-rule-item"><span class="dg-rule-num">04</span><div><strong>Методичка кафедры всегда главнее общего ГОСТа.</strong> Перед распечаткой сверь порядок реквизитов с&nbsp;приложением из&nbsp;методички своего вуза: в&nbsp;скачанном файле Word легко поправить любой абзац за&nbsp;секунду.</div></li>
      </ol>
    </section>

    <section class="dg-section dg-bridge" aria-labelledby="ttl-bridge-heading">
      <div>
        <span class="dg-eyebrow">Если нужно выровнять весь документ целиком</span>
        <h2 class="dg-split-h2" id="ttl-bridge-heading">Титульник готов. <em>А&nbsp;что с&nbsp;остальными 60&nbsp;страницами?</em></h2>
        <p class="dg-bridge-copy">Пришли черновик и&nbsp;методичку кафедры&nbsp;— приведём всю курсовую или ВКР к&nbsp;нормоконтролю: автооглавление, таблицы, формулы, приложения, сноски и&nbsp;список литературы. От&nbsp;5&nbsp;000&nbsp;₽, срок и&nbsp;цену фиксируем до&nbsp;оплаты.</p>
      </div>
      <div class="dg-bridge-links">
        <a class="dg-btn dg-btn-primary" href="/normokontrol-vkr.html">Нормоконтроль по&nbsp;ГОСТ →</a>
        <a class="dg-link-quiet" href="/generator-spiska-literatury-gost.html">Генератор списка литературы</a>
        <a class="dg-link-quiet" href="/kalkulyator-rechi-zashchity-vkr.html">Калькулятор речи защиты</a>
      </div>
    </section>

    <section class="dg-section" aria-labelledby="tool-faq-heading">
      <span class="dg-eyebrow">Частые вопросы</span>
      <h2 class="dg-split-h2" id="tool-faq-heading">Коротко <em>о&nbsp;главном</em></h2>
      <div class="dg-faq-list">
        <details><summary>Откроется ли скачанный файл Word (.doc) в Microsoft Word и LibreOffice без съехавших полей?</summary><p>Да. Внутри файла прописаны стандартные параметры страницы А4 (210×297 мм), поля по ГОСТ 7.32-2017 (левое 30 мм, правое 15 мм, верхнее и нижнее по 20 мм), шрифт Times New Roman и кодировка UTF-8 с BOM — кириллица и таблица подписей открываются корректно в Microsoft Word, LibreOffice Writer, OnlyOffice и Google Документах.</p></details>
        <details><summary>Как объединить скачанный титульный лист со своей курсовой или ВКР без сбоя нумерации?</summary><p>Открой скачанный титульник, скопируй его в начало основного документа, поставь курсор в конец титульной страницы и вставь «Разрыв раздела (следующая страница)». Затем в колонтитуле второй страницы отключи «Как в предыдущем» и включи нумерацию со 2-й страницы — на титульном листе номер останется скрытым.</p></details>
        <details><summary>Чем отличается титульный лист ВКР и магистерской от титульника курсовой?</summary><p>На титульном листе ВКР и магистерской диссертации вместо дисциплины указывают код и название направления подготовки (например, 38.03.01 «Экономика»), в верхнем правом блоке добавляют гриф допуска заведующего кафедрой («К защите допускаю»), а в магистратуре иногда добавляют строку рецензента. Переключи вкладку вверху генератора — все нужные блоки подставятся автоматически.</p></details>
        <details><summary>Нужно ли ставить кавычки вокруг темы работы и точку в конце?</summary><p>Точка в конце темы, названия вуза и заголовка «КУРСОВАЯ РАБОТА» по ГОСТ не ставится. Кавычки «ёлочки» вокруг темы используют в большинстве вузовских методичек — генератор добавляет их аккуратно и автоматически, а в скачанном файле Word при желании их легко убрать.</p></details>
        <details><summary>Отправляются ли мои ФИО и тема работы на сервер?</summary><p>Нет. Генератор работает полностью локально в твоём браузере без регистрации и передачи данных на сервер. Поля сохраняются только в локальной памяти вкладки, чтобы не пропали при случайном обновлении, и полностью очищаются кнопкой «Очистить поля».</p></details>
      </div>
    </section>
  </div>
</main>"""

TITLE_WEBAPP_LD = {
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "name": "Генератор титульного листа курсовой и ВКР по ГОСТ 2026 онлайн",
    "description": DESC_STR,
    "url": CANON_URL,
    "applicationCategory": "EducationalApplication",
    "operatingSystem": "All",
    "inLanguage": "ru",
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "RUB"},
    "publisher": {
        "@type": "Organization",
        "name": "Академический Салон",
        "url": "https://akademsalon.ru/",
        "sameAs": [
            "https://t.me/akademsalon",
            "https://t.me/academicsaloon",
            "https://vk.com/academicsaloon",
            "https://yandex.ru/maps/org/40810333729/"
        ]
    }
}

TITLE_FAQ_LD = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": "Откроется ли скачанный файл Word (.doc) в Microsoft Word и LibreOffice без съехавших полей?",
            "acceptedAnswer": {"@type": "Answer", "text": "Да. Внутри файла прописаны стандартные параметры страницы А4 (210×297 мм), поля по ГОСТ 7.32-2017 (левое 30 мм, правое 15 мм, верхнее и нижнее по 20 мм), шрифт Times New Roman и кодировка UTF-8 с BOM — кириллица и таблица подписей открываются корректно в Microsoft Word, LibreOffice Writer, OnlyOffice и Google Документах."}
        },
        {
            "@type": "Question",
            "name": "Как объединить скачанный титульный лист со своей курсовой или ВКР без сбоя нумерации?",
            "acceptedAnswer": {"@type": "Answer", "text": "Открой скачанный титульник, скопируй его в начало основного документа, поставь курсор в конец титульной страницы и вставь «Разрыв раздела (следующая страница)». Затем в колонтитуле второй страницы отключи «Как в предыдущем» и включи нумерацию со 2-й страницы — на титульном листе номер останется скрытым."}
        },
        {
            "@type": "Question",
            "name": "Чем отличается титульный лист ВКР и магистерской от титульника курсовой?",
            "acceptedAnswer": {"@type": "Answer", "text": "На титульном листе ВКР и магистерской диссертации вместо дисциплины указывают код и название направления подготовки (например, 38.03.01 «Экономика»), в верхнем правом блоке добавляют гриф допуска заведующего кафедрой («К защите допускаю»), а в магистратуре иногда добавляют строку рецензента. Переключи вкладку вверху генератора — все нужные блоки подставятся автоматически."}
        },
        {
            "@type": "Question",
            "name": "Нужно ли ставить кавычки вокруг темы работы и точку в конце?",
            "acceptedAnswer": {"@type": "Answer", "text": "Точка в конце темы, названия вуза и заголовка «КУРСОВАЯ РАБОТА» по ГОСТ не ставится. Кавычки «ёлочки» вокруг темы используют в большинстве вузовских методичек — генератор добавляет их аккуратно и автоматически, а в скачанном файле Word при желании их легко убрать."}
        },
        {
            "@type": "Question",
            "name": "Отправляются ли мои ФИО и тема работы на сервер?",
            "acceptedAnswer": {"@type": "Answer", "text": "Нет. Генератор работает полностью локально в твоём браузере без регистрации и передачи данных на сервер. Поля сохраняются только в локальной памяти вкладки, чтобы не пропали при случайном обновлении, и полностью очищаются кнопкой «Очистить поля»."}
        },
    ]
}

TITLE_BREADCRUMB_LD = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://akademsalon.ru/"},
        {"@type": "ListItem", "position": 2, "name": "Бесплатные инструменты", "item": "https://akademsalon.ru/tools.html"},
        {"@type": "ListItem", "position": 3, "name": "Генератор титульного листа по ГОСТ"}
    ]
}

def replace_exact(txt, old, new, label):
    if old not in txt:
        raise RuntimeError(f"Anchor missing for {label}: {old[:120]!r}")
    return txt.replace(old, new, 1)

def main():
    tmp_dir = "/tmp/release313-build"
    if os.path.exists(tmp_dir):
        shutil.rmtree(tmp_dir)
    print(f"Cloning {SRC_RELEASE} -> {tmp_dir}")
    shutil.copytree(SRC_RELEASE, tmp_dir, symlinks=True)

    # 1. Install CSS & JS assets (assert zero !important!)
    css_bytes = open(os.path.join(ASSETS_SRC, "salon-title-tool.css"), "rb").read()
    js_bytes = open(os.path.join(ASSETS_SRC, "salon-title-tool.js"), "rb").read()
    assert b"!important" not in css_bytes, "Forbidden !important in salon-title-tool.css!"
    css_hash = hashlib.sha256(css_bytes).hexdigest()[:8]
    js_hash = hashlib.sha256(js_bytes).hexdigest()[:8]
    open(os.path.join(tmp_dir, "assets/css/salon-title-tool.css"), "wb").write(css_bytes)
    open(os.path.join(tmp_dir, "assets/js/salon-title-tool.js"), "wb").write(js_bytes)

    # 2. Build generator-titulnogo-lista-gost.html from verified generator-spiska-literatury-gost.html shell
    shell = open(os.path.join(tmp_dir, "generator-spiska-literatury-gost.html"), encoding="utf-8").read()
    html = shell
    html = re.sub(r"<title>[\s\S]*?</title>", f"<title>{TITLE_STR}</title>", html, count=1)
    html = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', rf'\g<1>{DESC_STR}\g<2>', html, count=1)
    html = re.sub(r'(<link\s+rel="canonical"\s+href=")[^"]*(")', rf'\g<1>{CANON_URL}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+property="og:url"\s+content=")[^"]*(")', rf'\g<1>{CANON_URL}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+property="og:title"\s+content=")[^"]*(")', rf'\g<1>{TITLE_STR}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+property="og:description"\s+content=")[^"]*(")', rf'\g<1>{DESC_STR}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+property="og:image"\s+content=")[^"]*(")', rf'\g<1>{OG_IMG}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+property="og:image:alt"\s+content=")[^"]*(")', rf'\g<1>{TITLE_STR}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+(?:name|property)="twitter:title"\s+content=")[^"]*(")', rf'\g<1>{TITLE_STR}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+(?:name|property)="twitter:description"\s+content=")[^"]*(")', rf'\g<1>{DESC_STR}\g<2>', html, count=1)
    html = re.sub(r'(<meta\s+(?:name|property)="twitter:image"\s+content=")[^"]*(")', rf'\g<1>{OG_IMG}\g<2>', html, count=1)

    # Inject stylesheet right after salon-viral-tools.css
    html = re.sub(
        r'(<link rel="stylesheet" href="/assets/css/salon-viral-tools\.css[^"]*">)',
        rf'\g<1><link rel="stylesheet" href="/assets/css/salon-title-tool.css?v=r313-{css_hash}">',
        html, count=1
    )
    assert f"salon-title-tool.css?v=r313-{css_hash}" in html, "Failed to inject salon-title-tool.css"

    # Replace tool JS
    html = re.sub(
        r'<script defer src="/assets/js/salon-gost-tool\.js[^"]*"></script>',
        f'<script defer src="/assets/js/salon-title-tool.js?v=r313-{js_hash}"></script>',
        html, count=1
    )
    assert f"salon-title-tool.js?v=r313-{js_hash}" in html, "Failed to inject salon-title-tool.js"

    # Replace JSON-LD scripts cleanly
    html = re.sub(r'<script type="application/ld\+json">[\s\S]*?</script>', "", html)
    lds = "".join(
        '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
        for o in (TITLE_WEBAPP_LD, TITLE_FAQ_LD, TITLE_BREADCRUMB_LD)
    )
    html = replace_exact(html, "</head>", lds + "</head>", "inject JSON-LD")

    # Highlight Библиотека in top nav (.sh-nav) & fix footer «вы» -> «ты»
    html = re.sub(
        r'(<nav class="sh-nav"[\s\S]*?)<a href="knowledge\.html">Библиотека</a>',
        r'\g<1><a href="knowledge.html" aria-current="true">Библиотека</a>',
        html, count=1
    )
    html = html.replace(
        "Вы участвуете в содержательных решениях и проверяете результат.",
        "Ты участвуешь в содержательных решениях и проверяешь результат."
    )
    html = html.replace(
        "Вы&nbsp;участвуете в&nbsp;содержательных решениях и&nbsp;проверяете результат.",
        "Ты&nbsp;участвуешь в&nbsp;содержательных решениях и&nbsp;проверяешь результат."
    )

    # Replace <main>...</main>
    html = re.sub(r"<main\b[\s\S]*?</main>", TITLE_MAIN_HTML, html, count=1)
    open(os.path.join(tmp_dir, "generator-titulnogo-lista-gost.html"), "w", encoding="utf-8").write(html)

    # 3. Update tools.html (card #7 spanning full width + footer «ты» + non-breaking prices)
    fp = os.path.join(tmp_dir, "tools.html")
    t = open(fp, encoding="utf-8").read()
    t = replace_exact(t, "Шесть бесплатных инструментов.", "Семь бесплатных инструментов.", "tools.html count")
    t = t.replace("Вы участвуете в содержательных решениях и проверяете результат.", "Ты участвуешь в содержательных решениях и проверяешь результат.")
    t = t.replace("Вы&nbsp;участвуете в&nbsp;содержательных решениях и&nbsp;проверяете результат.", "Ты&nbsp;участвуешь в&nbsp;содержательных решениях и&nbsp;проверяете результат.")
    t = t.replace("от 2 500 ₽", "от&nbsp;2&nbsp;500&nbsp;₽").replace("от 5 000 ₽", "от&nbsp;5&nbsp;000&nbsp;₽")
    if "lt-card-wide" not in t:
        t = replace_exact(t, "</head>", "<style>.lt-directory .lt-card-wide{grid-column:1/-1}</style>\n</head>", "tools.html wide style")
    card7 = (
        '<a class="lt-card-wide" href="generator-titulnogo-lista-gost.html">'
        '<span class="lt-symbol lt-sym--blue" aria-hidden="true">А4</span>'
        '<div><h2>Титульный лист по&nbsp;ГОСТ</h2>'
        '<p>Собери титульник для курсовой, ВКР, магистерской, практики или реферата с&nbsp;живым превью А4 и&nbsp;полями 30/15/20/20&nbsp;мм.</p>'
        '<small>Скачать Word (.doc) и&nbsp;PDF · бесплатно · без&nbsp;регистрации</small></div>'
        '<b aria-hidden="true">↗</b></a>'
    )
    t = replace_exact(t, '<b aria-hidden="true">↗</b></a></div><aside class="lr-help">', '<b aria-hidden="true">↗</b></a>' + card7 + '</div><aside class="lr-help">', "tools.html card7")
    open(fp, "w", encoding="utf-8").write(t)

    # 4. Update guide-titulnyj-list.html (sidebar tool + inline callout right before <h2>Базовые параметры)
    fp = os.path.join(tmp_dir, "guide-titulnyj-list.html")
    gt = open(fp, encoding="utf-8").read()
    gt = replace_exact(
        gt,
        '<a class="lr-related-tool" href="generator-spiska-literatury-gost.html">Генератор списка по ГОСТ →</a>',
        '<a class="lr-related-tool" href="generator-titulnogo-lista-gost.html">Собрать титульник А4 →</a>',
        "guide-titulnyj-list sidebar"
    )
    gt = replace_exact(
        gt,
        "<h2>Базовые параметры страницы</h2>",
        '<div class="read-cta" data-inline-cta><p>Нужен готовый титульник прямо сейчас без ручной вёрстки полей?</p>'
        '<a href="generator-titulnogo-lista-gost.html">Открыть бесплатный генератор титульного листа (Word и PDF) <span aria-hidden="true">&rarr;</span></a></div>\n'
        '  <h2>Базовые параметры страницы</h2>',
        "guide-titulnyj-list inline tool link"
    )
    open(fp, "w", encoding="utf-8").write(gt)

    # 5. Crosslink from sibling tools & guide-normocontrol.html
    fp = os.path.join(tmp_dir, "generator-spiska-literatury-gost.html")
    gs = open(fp, encoding="utf-8").read()
    gs = replace_exact(
        gs,
        '<a class="dg-link-quiet" href="/dorabotka-vkr.html">Доработка ВКР по&nbsp;замечаниям</a>',
        '<a class="dg-link-quiet" href="/generator-titulnogo-lista-gost.html">Генератор титульного листа</a>\n      <a class="dg-link-quiet" href="/dorabotka-vkr.html">Доработка ВКР по&nbsp;замечаниям</a>',
        "gost tool crosslink"
    )
    open(fp, "w", encoding="utf-8").write(gs)

    fp = os.path.join(tmp_dir, "kalkulyator-rechi-zashchity-vkr.html")
    kr = open(fp, encoding="utf-8").read()
    kr = replace_exact(
        kr,
        '<a class="dg-link-quiet" href="/komissiya-0.html">Репетиция «Комиссия №0» →</a>',
        '<a class="dg-link-quiet" href="/komissiya-0.html">Репетиция «Комиссия №0» →</a>\n      <a class="dg-link-quiet" href="/generator-titulnogo-lista-gost.html">Генератор титульного листа ГОСТ</a>',
        "speech tool crosslink"
    )
    open(fp, "w", encoding="utf-8").write(kr)

    fp = os.path.join(tmp_dir, "guide-normocontrol.html")
    gn = open(fp, encoding="utf-8").read()
    gn = replace_exact(
        gn,
        '<aside class="dg-cta-box">',
        '<p>Полезные бесплатные инструменты: <a class="link" href="generator-titulnogo-lista-gost.html">генератор титульного листа по ГОСТ (Word и PDF)</a> и <a class="link" href="generator-spiska-literatury-gost.html">генератор списка литературы</a>.</p>\n<aside class="dg-cta-box">',
        "guide-normocontrol crosslink"
    )
    open(fp, "w", encoding="utf-8").write(gn)

    # 6. Update sitemap.xml (103 -> 104 pages) & feed.xml
    sm_fp = os.path.join(tmp_dir, "sitemap.xml")
    sm = open(sm_fp, encoding="utf-8").read()
    if CANON_URL not in sm:
        new_url_block = (
            f"  <url>\n"
            f"    <loc>{CANON_URL}</loc>\n"
            f"    <lastmod>{TODAY}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n"
            f"    <priority>0.8</priority>\n"
            f"  </url>\n"
        )
        sm = replace_exact(sm, "</urlset>", new_url_block + "</urlset>", "sitemap insert")
    for touched_fn in ["tools.html", "guide-titulnyj-list.html", "guide-normocontrol.html", "generator-spiska-literatury-gost.html", "kalkulyator-rechi-zashchity-vkr.html"]:
        u = f"https://akademsalon.ru/{touched_fn}"
        sm = re.sub(rf"(<url>\s*<loc>{re.escape(u)}</loc>\s*<lastmod>)[^<]+(</lastmod>)", rf"\g<1>{TODAY}\g<2>", sm, count=1)
    ET.fromstring(sm)
    open(sm_fp, "w", encoding="utf-8").write(sm)

    feed_fp = os.path.join(tmp_dir, "feed.xml")
    feed = open(feed_fp, encoding="utf-8").read()
    feed = re.sub(r"<updated>[^<]+</updated>", "<updated>2026-12-07T20:15:00Z</updated>", feed, count=1)
    if CANON_URL not in feed:
        entry = (
            f"  <entry>\n"
            f"    <title>{TITLE_STR}</title>\n"
            f"    <link rel=\"alternate\" type=\"text/html\" href=\"{CANON_URL}\" />\n"
            f"    <id>{CANON_URL}</id>\n"
            f"    <published>2026-12-07T20:15:00Z</published>\n"
            f"    <updated>2026-12-07T20:15:00Z</updated>\n"
            f"    <summary type=\"text\">{DESC_STR}</summary>\n"
            f"  </entry>\n"
        )
        feed = replace_exact(feed, "  <entry>", entry + "  <entry>", "feed insert")
    ET.fromstring(feed)
    open(feed_fp, "w", encoding="utf-8").write(feed)

    # 7. STRICT 104/104 ZERO-TOLERANCE POST-BUILD AUDIT
    locs = re.findall(r"<loc>(https://akademsalon\.ru(?:/[^<]*)?)</loc>", sm)
    assert len(locs) == 104, f"Expected 104 sitemap URLs, got {len(locs)}"
    pages = ["index.html" if not u.replace("https://akademsalon.ru", "").strip("/") else u.replace("https://akademsalon.ru", "").strip("/") for u in locs]
    page_set = set(pages)

    class LinkParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = set()
        def handle_starttag(self, tag, attrs):
            ad = dict(attrs)
            if tag == "a" and ad.get("href"):
                self.links.add(ad["href"])

    inlinks = Counter()
    bad_can = bad_og = missing_og = stale_head = schema_err = broken = 0
    for fn in pages:
        h_txt = open(os.path.join(tmp_dir, fn), encoding="utf-8").read()
        exp = "https://akademsalon.ru/" if fn == "index.html" else f"https://akademsalon.ru/{fn}"
        mc = re.search(r'<link\s+rel="canonical"\s+href="([^"]+)"', h_txt)
        if not mc or mc.group(1) != exp:
            bad_can += 1
            print("BAD_CAN:", fn, mc.group(1) if mc else None)
        mo = re.search(r'<meta\s+property="og:url"\s+content="([^"]+)"', h_txt)
        if not mo:
            missing_og += 1
        elif mo.group(1) != exp:
            bad_og += 1
        if fn != "dorabotka-otcheta-po-praktike.html" and "dorabotka-otcheta-po-praktike" in h_txt[:5000]:
            stale_head += 1
        for m in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', h_txt):
            try:
                json.loads(m.group(1))
            except Exception as e:
                schema_err += 1
                print("SCHEMA_ERR:", fn, e)
        lp = LinkParser()
        lp.feed(h_txt)
        seen = set()
        for href in lp.links:
            h = href.split("#")[0].split("?")[0].strip()
            if not h or (h.startswith("http") and not h.startswith("https://akademsalon.ru")):
                continue
            if h.startswith("mailto:") or h.startswith("tel:") or h.startswith("javascript:"):
                continue
            h = h.replace("https://akademsalon.ru", "").lstrip("/") or "index.html"
            if h.endswith(".html") and not os.path.exists(os.path.join(tmp_dir, h)):
                broken += 1
                print("BROKEN:", fn, "->", h)
            if h in page_set and h != fn:
                seen.add(h)
        for tgt in seen:
            inlinks[tgt] += 1

    # Check new page voice («ты» across BOTH <main> AND <footer>, zero banned words)
    new_full_visible = re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", html)
    new_full_visible = re.sub(r"<[^>]+>", " ", new_full_visible)
    vy_hits = re.findall(r"\b[Вв]ы\b|\b[Вв]аш[а-яё]*\b|\b[Вв]ам\b|\b[Вв]ас\b", new_full_visible)
    assert not vy_hits, f"Pronoun leakage in new tool (incl. footer): {vy_hits}"
    new_main = re.sub(r"<[^>]+>", " ", TITLE_MAIN_HTML)
    for bw in BANNED_WORDS:
        assert bw not in new_main.lower(), f"Banned word {bw!r} in new tool!"

    in1 = [fn for fn in pages if inlinks[fn] <= 1]
    t_in = inlinks["generator-titulnogo-lista-gost.html"]
    print(f"NEW_TOOL_INLINKS={t_in}, INLINKS_EQ_1={len(in1)}, TOTAL_PAGES={len(pages)}")
    assert bad_can == 0 and bad_og == 0 and missing_og == 0 and stale_head == 0 and schema_err == 0 and broken == 0
    assert len(in1) == 0, f"Found in=1 pages: {in1}"
    assert t_in >= 5, f"Expected >=5 inlinks for new tool, got {t_in}"

    h = hashlib.sha256()
    for fn in ["generator-titulnogo-lista-gost.html", "assets/css/salon-title-tool.css", "assets/js/salon-title-tool.js", "tools.html", "guide-titulnyj-list.html", "sitemap.xml", "feed.xml"]:
        h.update(fn.encode())
        h.update(open(os.path.join(tmp_dir, fn), "rb").read())
    short = h.hexdigest()[:8]
    final_dir = os.path.join(RELEASES_DIR, f"release313-gost-title-generator-{short}")
    if os.path.exists(final_dir):
        shutil.rmtree(final_dir)
    shutil.move(tmp_dir, final_dir)
    print("POST-BUILD AUDIT 104/104 PASS: bad_can=0 bad_og=0 missing_og=0 stale_head=0 schema_err=0 broken=0 inlinks_eq_1=0")
    print(f"BUILD_OK {final_dir}")

if __name__ == "__main__":
    main()
