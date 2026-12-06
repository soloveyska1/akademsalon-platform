"""Build release298-order-seo-power over release297-ux-polish-5890a9b1.

Zero-friction order flow + 100% competitive search & AI-search architecture:
  1. Order-flow upgrades:
     - assets/js/salon-order.js: universal deep-link alias normalizers
       (article->rinc, phd->kandidat, vkr->diplom, law->jurisprudence,
       economics/management->hum, rn->rv, nk->nm, planWork aliases) +
       9 "vy -> ty" validation/UI fixes + "Пакет" -> "Комплект".
     - assets/js/app.js: remove conversion-blocking req:true from optional
       service sub-fields (ai.prompt, ai.sources, defense.when, commission0.when,
       defensepack.when) keeping all payload keys 100% intact + "vy -> ty" +
       "Комплект «К защите»".
     - assets/js/december-consent.js, assets/css/december-consent.css,
       assets/css/salon-ux-polish-20261206.css: left-dock #dg-consent on
       configurator.html (body.salon-intake) desktop >= 801px to clear the
       sticky right Telegram CTA + align 390px date/volume baselines (0 !important).
     - configurator.html: shorten 2 clipped mobile placeholders (#volume, #cfg4-originality).
     - Fix 8 legacy configurator deep-link hrefs across 8 HTML landing pages.
  2. Competitive Search & Content Architecture upgrades:
     - index.html & home-v4.html: 1-to-1 FAQPage JSON-LD for all 7 visible .hv-faq items.
     - services.html: razor-sharp 150-char "ty" meta/og/twitter description with price anchors.
     - 28 missing indexable pages: clean Russian BreadcrumbList JSON-LD (100% sitemap coverage).
     - 15 remaining guides (25/25 total): link december-growth.css + whisper-clean 2px left-rule
       <aside class="dg-cta-box"> with canonical https://t.me/academicsaloon?text=... and
       contextual internal links.
     - llms.txt: move paid services out of free tools, add shop.html (GIPSR-only note),
       add services.html, sync 2026 prices, eliminate "пакет".
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path
from urllib.parse import quote

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release297-ux-polish-5890a9b1"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent
ORIGIN = "https://akademsalon.ru"
DG_CSS_HREF = "/assets/css/december-growth.css?v=r296-17e80a30"
RIBBON = '<script src="/6let-ribbon.js" defer></script>'


# =============================================================================
# 1. SERVICES META DESCRIPTION (exact 150 chars, 100% "ty")
# =============================================================================

SERVICES_META_DESCRIPTION = (
    "Курсовые и отчёты от 14 000 ₽, ВКР от 40 000 ₽, рефераты и разбор от 2 500 ₽. "
    "Работа целиком, глава или правки — выбери формат и узнай цену до оплаты."
)
assert 135 <= len(SERVICES_META_DESCRIPTION) <= 158, len(SERVICES_META_DESCRIPTION)


# =============================================================================
# 2. INDEX & HOME-V4 FAQPAGE JSON-LD (1-to-1 with 7 visible .hv-faq items)
# =============================================================================

INDEX_FAQ_ITEMS = [
    (
        "Как понять, что вам можно доверять?",
        "До оплаты ты видишь в заказе состав работы, цену и срок. Платишь частями, онлайн через Robokassa. А до заказа можно почитать 72 отзыва и полистать примеры работ.",
    ),
    (
        "А антиплагиат и проверка на ИИ?",
        "Требования твоего вуза к оригинальности и проверке на ИИ записываем в задание до оплаты. Если работа их не пройдёт, доработаем бесплатно.",
    ),
    (
        "Что если преподаватель вернёт работу с замечаниями?",
        "Если результат не соответствует методичке или согласованному заданию, исправим бесплатно. Новые требования, новая глава или смена темы считаются отдельной задачей: сначала согласуем цену и срок.",
    ),
    (
        "Можно заказать только главу или правки?",
        "Да. Отдельную главу, введение и заключение, расчёты, оформление или доработку готового текста. Платишь только за выбранный объём.",
    ),
    (
        "Срок уже горит. Успеете?",
        "Сначала проверим, что реально успеть к твоей дате. Есть экспресс за 24 часа, он примерно вдвое дороже обычной цены. Если весь объём не успеть, предложим выполнимую часть.",
    ),
    (
        "Как я получу работу?",
        "Файлы приходят в личный кабинет на сайте, там же переписка и статус заказа. Большие работы можно получать частями.",
    ),
    (
        "Можно вернуть деньги?",
        "Стоимость части, к которой мы ещё не приступили, можно вернуть. Если работа уже идёт, вернём стоимость того, что не сделано. Подробно в правилах возврата.",
    ),
]


# =============================================================================
# 3. BREADCRUMBLIST MAP FOR ALL 28 MISSING INDEXABLE PAGES
# =============================================================================

BREADCRUMB_MAP_28: dict[str, list[tuple[str, str]]] = {
    # 2-level top hubs (8)
    "about.html": [("Главная", "/"), ("О Салоне", "/about.html")],
    "benefits.html": [("Главная", "/"), ("Выгоды", "/benefits.html")],
    "knowledge.html": [("Главная", "/"), ("Библиотека", "/knowledge.html")],
    "reviews.html": [("Главная", "/"), ("Отзывы", "/reviews.html")],
    "samples.html": [("Главная", "/"), ("Примеры работ", "/samples.html")],
    "services.html": [("Главная", "/"), ("Работы и цены", "/services.html")],
    "shop.html": [("Главная", "/"), ("Магазин материалов", "/shop.html")],
    "tools.html": [("Главная", "/"), ("Инструменты", "/tools.html")],
    # Benefits -> /benefits.html (5)
    "deposit.html": [("Главная", "/"), ("Выгоды", "/benefits.html"), ("Депозит", "/deposit.html")],
    "gift.html": [("Главная", "/"), ("Выгоды", "/benefits.html"), ("Подарочный сертификат", "/gift.html")],
    "loyalty.html": [("Главная", "/"), ("Выгоды", "/benefits.html"), ("Программа лояльности", "/loyalty.html")],
    "plus.html": [("Главная", "/"), ("Выгоды", "/benefits.html"), ("Салон+", "/plus.html")],
    "referral.html": [("Главная", "/"), ("Выгоды", "/benefits.html"), ("Клуб Салона", "/referral.html")],
    # Services -> /services.html (3)
    "avtorskiy-zakaz.html": [("Главная", "/"), ("Работы и цены", "/services.html"), ("Авторский заказ", "/avtorskiy-zakaz.html")],
    "plan.html": [("Главная", "/"), ("Работы и цены", "/services.html"), ("Разбор темы и плана", "/plan.html")],
    "vedenie.html": [("Главная", "/"), ("Работы и цены", "/services.html"), ("Форматы помощи", "/vedenie.html")],
    # Tools -> /tools.html (1)
    "dosie-nauchruka.html": [("Главная", "/"), ("Инструменты", "/tools.html"), ("Листик: разбор замечаний", "/dosie-nauchruka.html")],
    # About / process / terms / legal -> /about.html (11)
    "academic-integrity.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Академическая добросовестность", "/academic-integrity.html")],
    "guarantees.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Условия и гарантии", "/guarantees.html")],
    "oferta.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Публичная оферта", "/oferta.html")],
    "oplata.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Оплата и этапы", "/oplata.html")],
    "privacy.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Персональные данные", "/privacy.html")],
    "priyomnaya.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Задать вопрос", "/priyomnaya.html")],
    "prolog.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Как проходит заказ", "/prolog.html")],
    "refunds.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Отказ и возврат", "/refunds.html")],
    "requisites.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Реквизиты", "/requisites.html")],
    "specifikaciya.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Спецификация заказа", "/specifikaciya.html")],
    "terms.html": [("Главная", "/"), ("О Салоне", "/about.html"), ("Пользовательское соглашение", "/terms.html")],
}


# =============================================================================
# 4. 15 REMAINING GUIDES — WHISPER-CLEAN MARGIN CALLOUTS (canonical academicsaloon)
#    Format: filename -> (h3, p, tg_prefill_text, primary_btn_label, secondary_href, secondary_label)
# =============================================================================

GUIDE_CTAS_15: dict[str, tuple[str, str, str, str, str, str]] = {
    "guide-apellyaciya.html": (
        "Сомневаешься, есть&nbsp;ли основания для&nbsp;апелляции",
        "Пришли работу, методичку и&nbsp;комментарии комиссии&nbsp;— редактор проверит текст по&nbsp;критериям вуза и&nbsp;покажет, где спорная оценка, а&nbsp;где нужны правки. Разбор замечаний&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽, срок и&nbsp;объём назовём до&nbsp;оплаты.",
        "Привет! Нужен разбор работы и замечаний комиссии перед апелляцией — хочу понять, есть ли основания оспаривать оценку или что поправить.",
        "Разобрать в Telegram",
        "/razbor-zamechaniy-nauchruka.html",
        "О разборе замечаний",
    ),
    "guide-dnevnik-praktiki.html": (
        "Дневник и&nbsp;отчёт не&nbsp;складываются в&nbsp;одну картину",
        "Пришли методичку, календарный план и&nbsp;рабочие записи&nbsp;— свяжем дневник с&nbsp;разделами отчёта и&nbsp;приложениями. Доработка практики&nbsp;— от&nbsp;8&nbsp;000&nbsp;₽, полный текст с&nbsp;нуля&nbsp;— от&nbsp;14&nbsp;000&nbsp;₽.",
        "Привет! Нужна помощь с дневником и отчётом по практике: есть методичка и часть записей, хочу узнать цену и срок.",
        "Оценить в Telegram",
        "/dorabotka-otcheta-po-praktike.html",
        "Доработка практики",
    ),
    "guide-kursovaya-za-nedelyu.html": (
        "До&nbsp;сдачи неделя, а&nbsp;структуры ещё нет",
        "Пришли тему, методичку и&nbsp;дату сдачи&nbsp;— сначала проверим, что реально успеть. Можем собрать рабочий план от&nbsp;3&nbsp;000&nbsp;₽ или взять курсовую целиком (планово&nbsp;— от&nbsp;14&nbsp;000&nbsp;₽); цену и&nbsp;срок подтвердим до&nbsp;оплаты.",
        "Привет! До сдачи курсовой около недели, хочу проверить, что реально успеть: план, часть глав или всю работу.",
        "Проверить срок в Telegram",
        "/plan.html",
        "Разбор темы и плана",
    ),
    "guide-obekt-predmet-cel-zadachi.html": (
        "Сверим объект, предмет и&nbsp;план до&nbsp;написания глав",
        "Пришли тему, методичку и&nbsp;набросок введения&nbsp;— согласуем формулировки цели, задач и&nbsp;структуры, чтобы каждый параграф работал на&nbsp;итог. Разбор темы и&nbsp;плана&nbsp;— от&nbsp;3&nbsp;000&nbsp;₽, срок назовём до&nbsp;оплаты.",
        "Привет! Нужен разбор объекта, предмета, цели, задач и плана глав по моей теме — хочу согласовать логику до написания текста.",
        "Проверить план в Telegram",
        "/plan.html",
        "О разборе плана",
    ),
    "guide-otzyv-rukovoditelya-vkr.html": (
        "Руководитель вернул ВКР с&nbsp;критичным отзывом",
        "Пришли текст отзыва и&nbsp;черновик работы&nbsp;— разложим каждую претензию по&nbsp;приоритету и&nbsp;покажем, что поправить в&nbsp;главах, а&nbsp;что пояснить в&nbsp;докладе. Разбор замечаний&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽.",
        "Привет! Есть отзыв научного руководителя на ВКР с замечаниями — нужен разбор, что срочно поправить перед защитой.",
        "Разобрать отзыв в Telegram",
        "/razbor-zamechaniy-nauchruka.html",
        "Разбор замечаний",
    ),
    "guide-prakticheskaya-chast-kursovoy.html": (
        "Практическая глава встала на&nbsp;данных и&nbsp;расчётах",
        "Пришли тему, первую главу и&nbsp;методичку&nbsp;— подберём открытую статистику или отчётность, соберём таблицы и&nbsp;свяжем выводы с&nbsp;задачами. Курсовая целиком&nbsp;— от&nbsp;14&nbsp;000&nbsp;₽, отдельную часть оценим по&nbsp;объёму.",
        "Привет! Нужна помощь с практической частью курсовой: есть тема и методичка, хочу оценить расчёты и анализ.",
        "Оценить часть в Telegram",
        "/kursovaya-rabota.html",
        "Помощь с курсовой",
    ),
    "guide-prilozheniya-po-gost.html": (
        "Приложения, таблицы и&nbsp;ссылки сбивают нумерацию",
        "Пришли готовый файл и&nbsp;методичку кафедры&nbsp;— приведём приложения, подписи, оглавление и&nbsp;список литературы к&nbsp;требованиям ГОСТ и&nbsp;твоего вуза. Нормоконтроль&nbsp;— от&nbsp;5&nbsp;000&nbsp;₽.",
        "Привет! Нужно оформить приложения, таблицы и ссылки по ГОСТ и методичке вуза — хочу узнать цену и срок нормоконтроля.",
        "Оценить в Telegram",
        "/normokontrol-vkr.html",
        "О нормоконтроле",
    ),
    "guide-skolko-stoit-diplomnaya.html": (
        "Нужен точный расчёт именно по&nbsp;твоей ВКР",
        "Пришли тему, методичку, срок и&nbsp;то, что уже готово&nbsp;— назовём состав, цену и&nbsp;этапы до&nbsp;оплаты. Работа целиком от&nbsp;40&nbsp;000&nbsp;₽, отдельная глава от&nbsp;30&nbsp;000&nbsp;₽, разбор черновика от&nbsp;2&nbsp;500&nbsp;₽.",
        "Привет! Хочу узнать точную цену и этапы по моей ВКР: пришлю тему, методичку и дату сдачи.",
        "Рассчитать в Telegram",
        "/diplomnaya-rabota.html",
        "Условия по ВКР",
    ),
    "guide-skolko-stoit-kursovaya.html": (
        "Хочешь понять смету по&nbsp;своей курсовой",
        "Пришли тему, методичку и&nbsp;дату сдачи&nbsp;— посчитаем только выбранный объём и&nbsp;закрепим сумму до&nbsp;оплаты. Курсовая целиком&nbsp;— от&nbsp;14&nbsp;000&nbsp;₽, план&nbsp;— от&nbsp;3&nbsp;000&nbsp;₽, разбор черновика&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽.",
        "Привет! Хочу посчитать стоимость курсовой по моей теме и методичке — напишу требования и срок.",
        "Рассчитать в Telegram",
        "/kursovaya-rabota.html",
        "Условия по курсовой",
    ),
    "guide-temy-vkr.html": (
        "Тема звучит красиво, но&nbsp;непонятно, где брать данные",
        "Пришли направление и&nbsp;2–3&nbsp;варианта формулировки&nbsp;— проверим открытую статистику и&nbsp;источники для&nbsp;практической главы, затем соберём рабочий план. Разбор темы и&nbsp;плана&nbsp;— от&nbsp;3&nbsp;000&nbsp;₽.",
        "Привет! Выбираю тему ВКР, хочу проверить формулировку на наличие данных и собрать рабочий план.",
        "Проверить тему в Telegram",
        "/plan.html",
        "Разбор темы и плана",
    ),
    "guide-titulnyj-list.html": (
        "Оформим титульный лист и&nbsp;весь файл по&nbsp;методичке",
        "Пришли текст и&nbsp;требования кафедры&nbsp;— приведём в&nbsp;порядок поля, нумерацию, заголовки, таблицы и&nbsp;список литературы. Нормоконтроль&nbsp;— от&nbsp;5&nbsp;000&nbsp;₽, срок подтвердим до&nbsp;оплаты.",
        "Привет! Нужно оформить титульный лист и всю работу по методичке вуза — пришлю файл на оценку нормоконтроля.",
        "Оценить в Telegram",
        "/normokontrol-vkr.html",
        "О нормоконтроле",
    ),
    "guide-vvedenie-kursovoy.html": (
        "Нужна опора для&nbsp;введения под твои главы",
        "Пришли тему и&nbsp;методичку&nbsp;— сформулируем актуальность, цель, задачи и&nbsp;методы под структуру работы, или возьмём курсовую целиком. Разбор черновика&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽, курсовая&nbsp;— от&nbsp;14&nbsp;000&nbsp;₽.",
        "Привет! Нужна помощь с введением к курсовой (или с работой целиком) — пришлю тему и методичку на оценку.",
        "Написать в Telegram",
        "/kursovaya-rabota.html",
        "Помощь с курсовой",
    ),
    "guide-zaklyuchenie-kursovoy.html": (
        "Выводы не&nbsp;бьются с&nbsp;задачами из&nbsp;введения",
        "Пришли черновик курсовой&nbsp;— сверим заключение с&nbsp;целью и&nbsp;главами, уберём воду и&nbsp;добавим конкретные итоги по&nbsp;каждому разделу. Разбор черновика&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽, доработку оценим по&nbsp;объёму.",
        "Привет! Есть черновик курсовой, нужно проверить и доработать заключение так, чтобы выводы сходились с введением и главами.",
        "Проверить в Telegram",
        "/razbor-zamechaniy-nauchruka.html",
        "О разборе черновика",
    ),
    "guide-zaklyuchenie-vkr.html": (
        "Финальная сверка ВКР перед сдачей",
        "Пришли черновик&nbsp;— проверим, как заключение отвечает на&nbsp;задачи всех глав, и&nbsp;поможем дописать недостающие выводы. Разбор текста&nbsp;— от&nbsp;2&nbsp;500&nbsp;₽, отдельная глава&nbsp;— от&nbsp;30&nbsp;000&nbsp;₽, ВКР целиком&nbsp;— от&nbsp;40&nbsp;000&nbsp;₽.",
        "Привет! Заканчиваю ВКР, нужно проверить связь заключения с задачами глав или доработать финальную часть.",
        "Проверить ВКР в Telegram",
        "/diplomnaya-rabota.html",
        "Помощь с ВКР",
    ),
    "guide-zashchita-diploma.html": (
        "Соберём слайды и&nbsp;речь по&nbsp;твоему тексту ВКР",
        "Пришли готовую работу и&nbsp;регламент выступления&nbsp;— подготовим презентацию и&nbsp;доклад (от&nbsp;6&nbsp;000&nbsp;₽) или комплект к&nbsp;защите за&nbsp;9&nbsp;500&nbsp;₽ с&nbsp;разбором частых вопросов комиссии.",
        "Привет! Готовлюсь к защите ВКР: нужна презентация и речь по моему тексту (или комплект к защите за 9 500 ₽).",
        "Обсудить в Telegram",
        "/diplomnaya-rabota.html",
        "Условия по ВКР",
    ),
}


# =============================================================================
# 5. LEGACY CONFIGURATOR HREFS ACROSS 8 LANDING PAGES
# =============================================================================

BROKEN_CFG_HREFS: dict[str, tuple[str, str]] = {
    "diplomnaya-po-ekonomike.html": (
        'href="/configurator.html?product=diplom&discipline=economics"',
        'href="/configurator.html?product=diplom&amp;disc=hum&amp;result=whole"',
    ),
    "diplomnaya-po-psihologii.html": (
        'href="/configurator.html?product=diplom&discipline=psychology"',
        'href="/configurator.html?product=diplom&amp;disc=psychology&amp;result=whole"',
    ),
    "diplomnaya-po-yurisprudencii.html": (
        'href="/configurator.html?product=diplom&discipline=law"',
        'href="/configurator.html?product=diplom&amp;disc=jurisprudence&amp;result=whole"',
    ),
    "kandidatskaya-dissertaciya.html": (
        'href="/configurator.html?product=phd"',
        'href="/configurator.html?product=kandidat"',
    ),
    "kursovaya-po-informatike.html": (
        'href="/configurator.html?product=course&discipline=tech"',
        'href="/configurator.html?product=course&amp;disc=tech&amp;result=whole"',
    ),
    "kursovaya-po-menedzhmentu.html": (
        'href="/configurator.html?product=course&discipline=management"',
        'href="/configurator.html?product=course&amp;disc=hum&amp;result=whole"',
    ),
    "kursovaya-po-pedagogike.html": (
        'href="/configurator.html?product=course&discipline=pedagogy"',
        'href="/configurator.html?product=course&amp;disc=pedagogy&amp;result=whole"',
    ),
    "nauchnaya-statya.html": (
        'href="/configurator.html?product=article"',
        'href="/configurator.html?product=rinc"',
    ),
}


# =============================================================================
# 6. CSS APPEND FOR salon-ux-polish-20261206.css (0 !important)
# =============================================================================

UX_POLISH_R298_APPEND = """

/* --------------------------------------------------------------------------
   6. release298 — configurator.html consent clearance, chevron & 390px alignment
   -------------------------------------------------------------------------- */
body.salon-intake.ds-v4 #direct-order .intake-choice-end > span i {
  display: inline-flex;
  align-items: center;
  line-height: 1;
  transform: translateY(-2px);
}

@media (min-width: 801px) {
  html body.salon-intake #dg-consent:not([hidden]) {
    left: 20px;
    right: auto;
    bottom: 18px;
    max-width: min(560px, calc(100vw - 440px));
    transform-origin: left bottom;
  }
}

@media (max-width: 640px) {
  body.salon-intake .form-two.intake-dates {
    align-items: start;
  }

  body.salon-intake .form-two.intake-dates > div > label {
    display: flex;
    align-items: flex-end;
    min-height: 1.45em;
    line-height: 1.25;
    white-space: nowrap;
  }

  body.salon-intake .form-two.intake-dates > div > input:not(.sc-native-date),
  body.salon-intake .form-two.intake-dates > div > button.sc-date-trigger {
    min-height: 52px;
    height: 52px;
    box-sizing: border-box;
  }
}

@media (max-width: 420px) {
  body.salon-intake .form-two.intake-dates > div > button.sc-date-trigger {
    padding-inline: 10px;
    gap: 8px;
    font-size: 13px;
    line-height: 1.1;
    white-space: nowrap;
  }

  body.salon-intake .form-two.intake-dates > div > button.sc-date-trigger > span {
    white-space: nowrap;
  }

  body.salon-intake .form-two.intake-dates > div > button.sc-date-trigger > svg {
    width: 16px;
    height: 16px;
    flex-shrink: 0;
  }

  body.salon-intake .form-two.intake-dates > div > input#volume {
    padding-inline: 12px;
    font-size: 16px;
  }

  body.salon-intake .form-two.intake-dates > div:first-child input[type="date"] {
    font-size: 16px;
  }
}
"""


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


def make_breadcrumb_script(items: list[tuple[str, str]]) -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx,
                "name": name,
                "item": ORIGIN + path,
            }
            for idx, (name, path) in enumerate(items, start=1)
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "</script>"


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


def make_guide_cta(spec: tuple[str, str, str, str, str, str]) -> str:
    h3, p, tg_text, primary_label, sec_href, sec_label = spec
    assert sec_href.startswith("/") and sec_href.endswith(".html"), sec_href
    assert (PARENT / sec_href.lstrip("/")).is_file(), f"Missing target {sec_href}"
    tg_url = "https://t.me/academicsaloon?text=" + quote(tg_text, safe="")
    return (
        f'<aside class="dg-cta-box">'
        f'<h3>{h3}</h3>'
        f'<p>{p}</p>'
        f'<div class="dg-cta-actions">'
        f'<a class="dg-btn dg-btn--primary" href="{tg_url}" target="_blank" rel="noopener">{primary_label}</a>'
        f'<a class="dg-btn dg-btn--secondary" href="{sec_href}">{sec_label}</a>'
        f'</div></aside>'
    )


def assert_zero_important(css: str, name: str, allow_lines: tuple[str, ...] = ()) -> None:
    for line in css.splitlines():
        if "!important" in line:
            if any(tok in line for tok in allow_lines):
                continue
            raise AssertionError(f"Disallowed !important in {name}: {line.strip()}")


def validate_all_jsonld(html: str, name: str) -> None:
    blocks = re.findall(r'<script\s+type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S)
    for i, raw in enumerate(blocks):
        try:
            json.loads(raw)
        except Exception as exc:
            raise AssertionError(f"Invalid JSON-LD block #{i} in {name}: {exc}") from exc


# =============================================================================
# PATCHERS
# =============================================================================

def patch_salon_order_js(src: str) -> str:
    out = src
    out = replace_once(
        out,
        (
            "let svcCode=params.get('service')||(params.get('plan')==='1'?'pl':null)||(params.get('offer')||'').replace(/^svc_/,'');\n"
            "if(!svcCode)svcCode=({formatting:'nm',defense:'df',tutoring:'tu',ai_editing:'ai'}[params.get('result')])||null;\n"
            "serviceList.forEach(s=>{const o=document.createElement('option');o.value='service:'+s.id;o.textContent=s.label;$('product').append(o)});\n"
            "// Historical work URLs remain valid. A work-type entry now defaults to the whole project.\n"
            "const codes={dp:'diplom',ms:'master',ch:'chapter',kd:'kandidat',cr:'course',ce:'course_emp',pr:'practice',vk:'vak',sc:'scopus',rc:'rinc',sf:'self'};\n"
            "['course_emp','vak','scopus'].forEach(type=>{const t=C.types.find(x=>x.id===type);const o=document.createElement('option');o.value=type;o.textContent=t.label;$('product').append(o)});\n"
            "let initial=params.get('product')||params.get('type')||params.get('work')||params.get('workType')||codes[params.get('t')]||'';\n"
            "const initialService=serviceList.find(s=>s.id===svcCode||s.code===svcCode);"
        ),
        (
            "const svcAliases={rn:'rv',nk:'nm'};\n"
            "let svcCode=params.get('service')||(params.get('plan')==='1'?'pl':null)||(params.get('offer')||'').replace(/^svc_/,'');\n"
            "if(!svcCode)svcCode=({formatting:'nm',defense:'df',tutoring:'tu',ai_editing:'ai'}[params.get('result')])||null;\n"
            "if(svcCode&&svcAliases[svcCode])svcCode=svcAliases[svcCode];\n"
            "serviceList.forEach(s=>{const o=document.createElement('option');o.value='service:'+s.id;o.textContent=s.label;$('product').append(o)});\n"
            "// Historical work URLs remain valid. A work-type entry now defaults to the whole project.\n"
            "const codes={dp:'diplom',ms:'master',ch:'chapter',kd:'kandidat',cr:'course',ce:'course_emp',pr:'practice',vk:'vak',sc:'scopus',rc:'rinc',sf:'self',article:'rinc',phd:'kandidat',vkr:'diplom'};\n"
            "const productAliases={article:'rinc',phd:'kandidat',vkr:'diplom'};\n"
            "['course_emp','vak','scopus'].forEach(type=>{const t=C.types.find(x=>x.id===type);const o=document.createElement('option');o.value=type;o.textContent=t.label;$('product').append(o)});\n"
            "const rawInitial=params.get('product')||params.get('type')||params.get('work')||params.get('workType')||codes[params.get('t')]||'';\n"
            "if(!svcCode&&svcAliases[rawInitial])svcCode=svcAliases[rawInitial];\n"
            "let initial=productAliases[rawInitial]||rawInitial;\n"
            "const initialService=serviceList.find(s=>s.id===svcCode||s.code===svcCode);"
        ),
        "salon-order.js query aliases",
    )
    out = replace_once(
        out,
        (
            "const legacyDisc=params.get('disc')||params.get('discipline')||({h:'hum',l:'law',t:'tech',m:'med'}[params.get('d')]);\n"
            "if(legacyDisc)setValue('discipline',legacyDisc);"
        ),
        (
            "const discAliases={law:'jurisprudence',economics:'hum',management:'hum'};\n"
            "const rawDisc=params.get('disc')||params.get('discipline')||({h:'hum',l:'law',t:'tech',m:'med'}[params.get('d')]);\n"
            "const legacyDisc=discAliases[rawDisc]||rawDisc;\n"
            "if(legacyDisc){setValue('discipline',legacyDisc);if($('discipline').value!==legacyDisc&&rawDisc&&rawDisc!==legacyDisc)setValue('discipline',rawDisc)}"
        ),
        "salon-order.js discAliases",
    )
    out = replace_once(
        out,
        (
            "if(service?.id==='plan'&&['course','diplom','master','candidate'].includes(params.get('work'))){\n"
            " $('service-work').value=params.get('work');serviceAnswers.work=params.get('work');\n"
            "}"
        ),
        (
            "const planWork=({vkr:'diplom',phd:'candidate',kandidat:'candidate'}[params.get('work')]||params.get('work'));\n"
            "if(service?.id==='plan'&&['course','diplom','master','candidate'].includes(planWork)){\n"
            " $('service-work').value=planWork;serviceAnswers.work=planWork;\n"
            "}"
        ),
        "salon-order.js planWork",
    )
    pairs = [
        ("const empty=new Option('Выберите вариант','');", "const empty=new Option('Выбери вариант','');", "order.js empty option"),
        ("шите тему или коротко опишите задачу.':'Укажите контакт для расчёта.'", "ши тему или коротко опиши задачу.':'Укажи контакт для расчёта.'", "order.js topic/contact err"),
        ("fieldError('contact','Укажите корректный @ник Telegram, email, телефон или ссылку VK.');", "fieldError('contact','Укажи корректный @ник Telegram, email, телефон или ссылку VK.');", "order.js contact format"),
        ("fieldError('deadline','Дата уже прошла. Выберите сегодняшнюю или будущую дату.');", "fieldError('deadline','Дата уже прошла. Выбери сегодняшнюю или будущую дату.');", "order.js past deadline"),
        ("detail:'Состав работы и этапы согласуем по требованиям к вашему проекту.'", "detail:'Состав работы и этапы согласуем по требованиям к твоему проекту.'", "order.js fallback detail"),
        ("'Если важен конкретный час, укажите дату выше и время ниже. Экспресс после согласования задания, материалов и оплаты.'", "'Если важен конкретный час, укажи дату выше и время ниже. Экспресс после согласования задания, материалов и оплаты.'", "order.js express note"),
        ("Необязательно. Время относится к выбранной дате и вашему часовому поясу.", "Необязательно. Время относится к выбранной дате и твоему часовому поясу.", "order.js express clock"),
        (
            "a.scope==='diagnostic'?'Письменный разбор требований и материалов с порядком дальнейших действий. Это отдельная услуга по вашему выбору.':a.scope==='editing'?'Исправленный текст по вашим замечаниям и согласованному заданию.':a.scope==='part'&&a.p.id!=='chapter'?'Только указанная вами часть. Уточните нужный результат в поле «Объём» или описании.':a.p.detail;",
            "a.scope==='diagnostic'?'Письменный разбор требований и материалов с порядком дальнейших действий. Это отдельная услуга по твоему выбору.':a.scope==='editing'?'Исправленный текст по твоим замечаниям и согласованному заданию.':a.scope==='part'&&a.p.id!=='chapter'?'Только указанная тобой часть. Уточни нужный результат в поле «Объём» или описании.':a.p.detail;",
            "order.js summary detail",
        ),
        (
            "if(text){$('details').value=text;note.textContent='Замечания перенесены в задание. Проверьте их перед отправкой.'}else note.textContent='Текст не перенесён: прошло больше 10 минут или он недоступен. Вставьте замечания в задание.';",
            "if(text){$('details').value=text;note.textContent='Замечания перенесены в задание. Проверь их перед отправкой.'}else note.textContent='Текст не перенесён: прошло больше 10 минут или он недоступен. Вставь замечания в задание.';",
            "order.js remarks handoff",
        ),
        (
            "row.textContent='Пакет «К защите» вместо двух услуг: экономия '+P.money(cq.saving)+'.';",
            "row.textContent='Комплект «К защите» вместо двух услуг: экономия '+P.money(cq.saving)+'.';",
            "order.js bundle label",
        ),
    ]
    for old, new, label in pairs:
        out = replace_once(out, old, new, label)
    return out


def patch_app_js(src: str) -> str:
    out = src
    pairs = [
        (
            "desc:'Разберём требования, предложим логику глав и план самостоятельной работы. Если продолжите сопровождение, стоимость разбора зачтём полностью.',",
            "desc:'Разберём требования, предложим логику глав и план самостоятельной работы. Если продолжишь сопровождение, стоимость разбора зачтём полностью.',",
            "app.js plan desc",
        ),
        (
            "desc:'Проверим логику, фактические утверждения и связь с доступными источниками, затем внесём видимые редакторские правки. Для оценки нужны исходный текст, исходный запрос к ИИ и сведения об источниках; без обещаний обойти детекторы.',",
            "desc:'Проверим логику, фактические утверждения и связь с доступными источниками, затем внесём видимые редакторские правки. Приложи текст; если сохранились запрос к ИИ и список источников — добавь их, это ускорит оценку. Без обещаний обойти детекторы.',",
            "app.js ai desc",
        ),
        (
            "        { id:'prompt', label:'Какой исходный запрос был дан ИИ?', short:'Исходный prompt', type:'textarea', req:true,\n"
            "          ph:'Вставьте исходный запрос без персональных данных. Он нужен, чтобы увидеть, где ответ мог уйти от задачи.' },\n"
            "        { id:'sources', label:'Какие источники использованы или заявлены в тексте?', short:'Источники', type:'textarea', req:true,\n"
            "          ph:'Ссылки, список литературы или честно: «источники не указаны / неизвестны».' }",
            "        { id:'prompt', label:'Исходный запрос к ИИ, если сохранился', short:'Исходный prompt', type:'textarea',\n"
            "          ph:'Вставь запрос без персональных данных — так быстрее увидим, где ответ ушёл от задачи. Можно пропустить.' },\n"
            "        { id:'sources', label:'Источники в тексте, если есть', short:'Источники', type:'textarea',\n"
            "          ph:'Ссылки или список литературы, если они не в приложенном файле. Если источников нет — оставь поле пустым.' }",
            "app.js ai prompt+sources optional",
        ),
        (
            "desc:'Проверим структуру и доказательность вашего черновика, объясним каждое замечание и расставим исправления по приоритету.',",
            "desc:'Проверим структуру и доказательность твоего черновика, объясним каждое замечание и расставим исправления по приоритету.',",
            "app.js review desc",
        ),
        (
            "desc:'Индивидуальные занятия и разбор темы: методология, оформление, подготовка к сдаче — по вашему запросу.',",
            "desc:'Индивидуальные занятия и разбор темы: методология, оформление, подготовка к сдаче — по твоему запросу.',",
            "app.js tutor desc",
        ),
        (
            "desc:'Приведём ваш материал к требованиям методички и ГОСТ, составим лист технических несоответствий.',",
            "desc:'Приведём твой материал к требованиям методички и ГОСТ, составим лист технических несоответствий.',",
            "app.js norm desc",
        ),
        (
            "desc:'На основе вашего готового текста поможем собрать слайды и тезисы выступления, проведём репетицию вопросов.',",
            "desc:'На основе твоего готового текста поможем собрать слайды и тезисы выступления, проведём репетицию вопросов.',",
            "app.js defense desc",
        ),
        (
            "        { id:'when', label:'Когда защита?', short:'Защита', type:'text', req:true, ph:'Дата или «через 2 недели»' },\n"
            "        { id:'len', label:'Регламент доклада',",
            "        { id:'when', label:'Когда защита?', short:'Защита', type:'text', ph:'Дата, «через 2 недели» или пока без даты' },\n"
            "        { id:'len', label:'Регламент доклада',",
            "app.js defense when optional",
        ),
        (
            "        { id:'when', label:'Когда официальная сдача или защита?', short:'Дата защиты', type:'text', req:true,",
            "        { id:'when', label:'Когда официальная сдача или защита?', short:'Дата защиты', type:'text',",
            "app.js commission0 when optional",
        ),
        (
            "    { id:'defensepack', label:'Пакет «К защите»: оформление + выступление', from:9500, unit:'', code:'dp',\n"
            "      desc:'Нормоконтроль вашего текста, помощь со слайдами и тезисами, затем репетиция защиты. По отдельности — 11 000 ₽.',\n"
            "      ask:[\n"
            "        { id:'when', label:'Когда защита?', short:'Защита', type:'text', req:true, ph:'Дата или «через 2 недели»' }\n"
            "      ] }",
            "    { id:'defensepack', label:'Комплект «К защите»: оформление + выступление', from:9500, unit:'', code:'dp',\n"
            "      desc:'Нормоконтроль твоего текста, помощь со слайдами и тезисами, затем репетиция защиты. По отдельности — 11 000 ₽.',\n"
            "      ask:[\n"
            "        { id:'when', label:'Когда защита?', short:'Защита', type:'text', ph:'Дата, «через 2 недели» или пока без даты' }\n"
            "      ] }",
            "app.js defensepack",
        ),
    ]
    for old, new, label in pairs:
        out = replace_once(out, old, new, label)
    return out


def patch_december_consent_js(src: str) -> str:
    return replace_once(
        src,
        "if (document.body.classList.contains('salon-catalogue') || (stickyDock && stickyDock.offsetParent !== null)) {",
        "if (document.body.classList.contains('salon-catalogue') || document.body.classList.contains('salon-intake') || (stickyDock && stickyDock.offsetParent !== null)) {",
        "december-consent.js salon-intake left-dock",
    )


def patch_december_consent_css(src: str) -> str:
    out = replace_once(
        src,
        "@media (min-width: 801px) {\n  #dg-consent.dg-consent--left {\n    left: 20px;\n    right: auto;\n  }\n}",
        "@media (min-width: 801px) {\n  #dg-consent.dg-consent--left,\n  body.salon-intake #dg-consent {\n    left: 20px;\n    right: auto;\n  }\n}",
        "december-consent.css 801 left-dock",
    )
    out = replace_once(
        out,
        "@media (min-width: 1050px) {\n  #dg-consent.dg-consent--left {\n    max-width: calc(100vw - 472px);\n  }\n}",
        "@media (min-width: 1050px) {\n  #dg-consent.dg-consent--left,\n  body.salon-intake #dg-consent {\n    max-width: calc(100vw - 472px);\n  }\n}",
        "december-consent.css 1050 max-width",
    )
    assert_zero_important(out, "december-consent.css", allow_lines=(".dg-consent[hidden]", "display: none !important"))
    return out


def patch_ux_polish_css(src: str) -> str:
    out = src.rstrip() + "\n" + UX_POLISH_R298_APPEND.lstrip("\n")
    assert_zero_important(out, "salon-ux-polish-20261206.css")
    return out


def patch_llms_txt(src: str) -> str:
    out = src
    # 1. Sync & enrich Services section
    out = replace_once(
        out,
        "- [Отчёт по практике](https://akademsalon.ru/otchet-po-praktike.html): объяснение требований и проверка документов о реально пройденной практике",
        (
            "- [Отчёт по практике](https://akademsalon.ru/otchet-po-praktike.html): проект с нуля от 14 000 ₽ (7–14 дней), объяснение требований и проверка документов о реально пройденной практике\n"
            "- [Доработка отчёта по практике](https://akademsalon.ru/dorabotka-otcheta-po-praktike.html): от 8 000 ₽; работа с реальным отчётом, дневником, приложениями и замечаниями без вымышленных подписей и данных\n"
            "- [Проверка и редактура текста после ИИ](https://akademsalon.ru/redaktura-posle-ii.html): от 2 500 ₽; проверка фактов, источников, логики и стиля, видимые правки без обещаний обхода детекторов"
        ),
        "llms.txt practice + ai_editing services",
    )
    out = replace_once(
        out,
        "- [Научная статья](https://akademsalon.ru/nauchnaya-statya.html): рецензирование, редактура и издательская подготовка собственного текста автора",
        "- [Научная статья](https://akademsalon.ru/nauchnaya-statya.html): РИНЦ от 9 000 ₽, ВАК от 18 000 ₽, Scopus / WoS от 35 000 ₽; рецензирование, редактура и издательская подготовка собственного текста автора",
        "llms.txt article prices",
    )
    out = replace_once(
        out,
        "- [Разбор плана работы](https://akademsalon.ru/plan.html): 3 000, зачитывается в стоимость работы",
        "- [Разбор темы и плана](https://akademsalon.ru/plan.html): от 3 000 ₽ (курсовая и ВКР — 3 000 ₽, магистерская и кандидатская — 5 000 ₽; зачитывается в стоимость следующего этапа в течение 14 дней)",
        "llms.txt plan",
    )
    out = replace_once(
        out,
        "- [Нормоконтроль ВКР](https://akademsalon.ru/normokontrol-vkr.html): от 5 000 ₽; проверка оформления по методичке, единый список несоответствий и контроль финального файла",
        (
            "- [Нормоконтроль ВКР](https://akademsalon.ru/normokontrol-vkr.html): от 5 000 ₽; проверка оформления по методичке, единый список несоответствий и контроль финального файла\n"
            "- Подготовка к выступлению и защите (презентация и речь): от 6 000 ₽; комплект «К защите» (нормоконтроль + презентация и речь + репетиция) — 9 500 ₽\n"
            "- Отдельная глава (теоретическая или практическая): от 30 000 ₽ (7–21 день)\n"
            "- Репетиторство и консультации: от 3 000 ₽ / час"
        ),
        "llms.txt norm + defense + chapter + tutor",
    )
    out = replace_once(
        out,
        "- [Услуги и стоимость](https://akademsalon.ru/tariffs.html): открытые цены проектов с нуля и ориентиры по диагностике, редактуре и сопровождению; первый рабочий черновик возможен от 24 часов после проверки задания",
        (
            "- [Каталог работ и цен](https://akademsalon.ru/services.html): интерактивный каталог всех видов работ, калькулятор цены и сроков с выбором объёма и дополнений\n"
            "- [Услуги и стоимость](https://akademsalon.ru/tariffs.html): открытые цены проектов с нуля и ориентиры по диагностике, редактуре и сопровождению; первый рабочий черновик возможен от 24 часов после проверки задания"
        ),
        "llms.txt services catalogue",
    )
    # 2. Clean Free Tools: remove misplaced paid services & "пакетная", add GIPSR Shop section cleanly
    out = replace_once(
        out,
        (
            "## Бесплатные инструменты\n\n"
            "- [Проверка DOI и источников ВКР](https://akademsalon.ru/proverka-istochnikov-vkr.html): пакетная проверка до 20 DOI по Crossref; отсутствие записи не объявляется доказательством вымышленного источника\n"
            "- [Аудит темы ВКР](https://akademsalon.ru/audit-temy-vkr.html): локальный паспорт темы с проверкой цели, объекта, предмета, данных, периода, методов и задач\n"
            "- [Проверка текста на канцелярит и машинальность](https://akademsalon.ru/check.html): браузерный анализ с объяснением ограничений; текст не отправляется на сервер\n"
            "- [Редактура текста после ИИ](https://akademsalon.ru/redaktura-posle-ii.html): проверка фактов, источников, логики и стиля без обещаний обхода детекторов\n"
            "- [Доработка отчёта по практике](https://akademsalon.ru/dorabotka-otcheta-po-praktike.html): работа с реальным отчётом и замечаниями без вымышленных подписей, данных и прохождения практики\n"
            "- [Atom-лента новых материалов](https://akademsalon.ru/feed.xml): машиночитаемые обновления базы знаний"
        ),
        (
            "## Готовые материалы ГИПСР\n\n"
            "- [Магазин готовых учебных материалов ГИПСР](https://akademsalon.ru/shop.html): готовые разобранные материалы для студентов ГИПСР в форматах PDF и Word (отдельное направление, не путать с индивидуальной помощью по заданию для других вузов)\n\n"
            "## Бесплатные инструменты\n\n"
            "- [Все бесплатные инструменты](https://akademsalon.ru/tools.html): единый вход в проверку DOI, аудит темы ВКР и проверку стиля\n"
            "- [Проверка DOI и источников ВКР](https://akademsalon.ru/proverka-istochnikov-vkr.html): проверка до 20 DOI за один запрос по Crossref; отсутствие записи не объявляется доказательством вымышленного источника\n"
            "- [Аудит темы ВКР](https://akademsalon.ru/audit-temy-vkr.html): локальный паспорт темы с проверкой цели, объекта, предмета, данных, периода, методов и задач\n"
            "- [Проверка текста на канцелярит и машинальность](https://akademsalon.ru/check.html): браузерный анализ с объяснением ограничений; текст не отправляется на сервер\n"
            "- [Atom-лента новых материалов](https://akademsalon.ru/feed.xml): машиночитаемые обновления базы знаний"
        ),
        "llms.txt free tools & shop section",
    )
    # Guard assertions on llms.txt
    assert out.count("redaktura-posle-ii.html") == 1, "Duplicate redaktura-posle-ii.html in llms.txt"
    assert out.count("dorabotka-otcheta-po-praktike.html") == 1, "Duplicate dorabotka-otcheta-po-praktike.html in llms.txt"
    assert out.count("shop.html") == 1, "Missing shop.html in llms.txt"
    assert not re.search(r"(?<![а-яёА-ЯЁ])пакет", out, re.I), "Banned word пакет found in llms.txt"
    for must in ("от 2 500 ₽", "от 3 000 ₽", "от 5 000 ₽", "от 6 000 ₽", "9 500 ₽", "от 8 000 ₽", "от 9 000 ₽", "9 900 ₽", "от 14 000 ₽", "от 30 000 ₽", "от 40 000 ₽"):
        assert must in out, f"Missing price anchor {must} in llms.txt"
    return out


# =============================================================================
# MAIN BUILD
# =============================================================================

def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    changed: dict[str, bytes] = {}
    stats: dict[str, int] = {
        "js_patched": 0,
        "css_patched": 0,
        "broken_cfg_links_fixed": 0,
        "breadcrumbs_added": 0,
        "guides_cta_added": 0,
        "faq_jsonld_added": 0,
        "html_cache_busted": 0,
    }

    # --- Step 1: Patch JS & CSS assets and compute exact cache-bust versions ---
    asset_specs = [
        ("assets/js/salon-order.js", patch_salon_order_js, "js_patched"),
        ("assets/js/app.js", patch_app_js, "js_patched"),
        ("assets/js/december-consent.js", patch_december_consent_js, "js_patched"),
        ("assets/css/december-consent.css", patch_december_consent_css, "css_patched"),
        ("assets/css/salon-ux-polish-20261206.css", patch_ux_polish_css, "css_patched"),
    ]
    asset_versions: dict[str, str] = {}
    for rel, fn, stat_key in asset_specs:
        raw = (PARENT / rel).read_text(encoding="utf-8")
        new_txt = fn(raw)
        assert new_txt != raw, f"No-op patch for {rel}"
        data = new_txt.encode("utf-8")
        changed[rel] = data
        asset_versions[rel] = "r298-" + sha_bytes(data)[:8]
        stats[stat_key] += 1

    # --- Step 2: Patch llms.txt ---
    llms_old = (PARENT / "llms.txt").read_text(encoding="utf-8")
    llms_new = patch_llms_txt(llms_old)
    changed["llms.txt"] = llms_new.encode("utf-8")

    # --- Step 3: Process all root HTML files ---
    faq_script = make_faq_script(INDEX_FAQ_ITEMS)

    # Asset version regexes for cache-busting across every HTML page
    bust_patterns = [
        (
            re.compile(r'assets/js/salon-order\.js\?[^"\'\s>]+'),
            f'assets/js/salon-order.js?v={asset_versions["assets/js/salon-order.js"]}',
        ),
        (
            re.compile(r'assets/js/app\.js\?[^"\'\s>]+'),
            f'assets/js/app.js?v={asset_versions["assets/js/app.js"]}',
        ),
        (
            re.compile(r'/assets/js/december-consent\.js\?[^"\'\s>]+'),
            f'/assets/js/december-consent.js?v={asset_versions["assets/js/december-consent.js"]}',
        ),
        (
            re.compile(r'/assets/css/december-consent\.css\?[^"\'\s>]+'),
            f'/assets/css/december-consent.css?v={asset_versions["assets/css/december-consent.css"]}',
        ),
        (
            re.compile(r'/assets/css/salon-ux-polish-20261206\.css\?[^"\'\s>]+'),
            f'/assets/css/salon-ux-polish-20261206.css?v={asset_versions["assets/css/salon-ux-polish-20261206.css"]}',
        ),
    ]

    for html_path in sorted(PARENT.glob("*.html")):
        name = html_path.name
        orig = html_path.read_text(encoding="utf-8")
        txt = orig

        # 3a. configurator.html placeholders & crisp 1-line volume label
        if name == "configurator.html":
            txt = replace_once(
                txt,
                '<label for="volume">Объём, если известен</label><input id="volume" maxlength="100" placeholder="25 страниц, 1 глава…">',
                '<label for="volume">Объём работы</label><input id="volume" maxlength="100" placeholder="Напр., 25 стр.">',
                "configurator #volume label+placeholder",
            )
            txt = replace_once(
                txt,
                '<input id="cfg4-originality" maxlength="120" placeholder="Например, от 70% в Антиплагиат.ВУЗ">',
                '<input id="cfg4-originality" maxlength="120" placeholder="От 70%, Антиплагиат.ВУЗ">',
                "configurator #cfg4-originality placeholder",
            )

        if name == "guide-skolko-stoit-diplomnaya.html":
            assert txt.count("Прикрепите свою версию и замечания") == 2
            txt = txt.replace(
                "Прикрепите свою версию и замечания",
                "Прикрепи свою версию и замечания",
            )

        # 3b. Fix 8 legacy configurator hrefs
        if name in BROKEN_CFG_HREFS:
            old_h, new_h = BROKEN_CFG_HREFS[name]
            txt = replace_once(txt, old_h, new_h, f"{name} legacy cfg href")
            stats["broken_cfg_links_fixed"] += 1

        # 3c. index.html & home-v4.html FAQPage JSON-LD
        if name in ("index.html", "home-v4.html"):
            assert "FAQPage" not in txt, f"FAQPage already in {name}"
            for q, _a in INDEX_FAQ_ITEMS:
                assert q in txt, f"FAQ question not visible in {name}: {q}"
            txt = replace_once(txt, "</head>", faq_script + "\n</head>", f"{name} FAQPage JSON-LD")
            stats["faq_jsonld_added"] += 1

        # 3d. services.html crisp 150-char meta/og/twitter description
        if name == "services.html":
            txt = replace_once(
                txt,
                '<meta name="description" content="Рассчитайте ориентир для любой работы, срока и нужного объёма. Подписки, бонусы и дополнения в одной смете. Цены на курсовые, ВКР, рефераты и отчёты по практике. Работа целиком, отдельная глава, доработка или оформление. Выбери задачу и узнай условия до оплаты.">',
                f'<meta name="description" content="{SERVICES_META_DESCRIPTION}">',
                "services.html meta description",
            )
            txt = replace_once(
                txt,
                '<meta property="og:description" content="Цены на курсовые, ВКР, рефераты и отчёты по практике. Работа целиком, отдельная глава, доработка или оформление. Выбери задачу и узнай условия до оплаты.">',
                f'<meta property="og:description" content="{SERVICES_META_DESCRIPTION}">',
                "services.html og:description",
            )
            txt = replace_once(
                txt,
                '<meta name="twitter:description" content="Цены на курсовые, ВКР, рефераты и отчёты по практике. Работа целиком, отдельная глава, доработка или оформление. Выбери задачу и узнай условия до оплаты.">',
                f'<meta name="twitter:description" content="{SERVICES_META_DESCRIPTION}">',
                "services.html twitter:description",
            )

        # 3e. BreadcrumbList JSON-LD for all 28 missing indexable pages
        if name in BREADCRUMB_MAP_28:
            assert "BreadcrumbList" not in txt, f"BreadcrumbList already present in {name}"
            bc_script = make_breadcrumb_script(BREADCRUMB_MAP_28[name])
            txt = replace_once(txt, "</head>", bc_script + "\n</head>", f"{name} BreadcrumbList")
            stats["breadcrumbs_added"] += 1

        # 3f. 15 remaining guides -> december-growth.css + whisper-clean margin callout
        if name in GUIDE_CTAS_15:
            assert "dg-cta-box" not in txt, f"dg-cta-box already in {name}"
            assert '<article class="doc">' in txt, f"Missing article.doc in {name}"
            if "december-growth.css" not in txt:
                txt = replace_once(
                    txt,
                    "</head>",
                    f'<link rel="stylesheet" href="{DG_CSS_HREF}">\n</head>',
                    f"{name} december-growth.css link",
                )
            cta_html = make_guide_cta(GUIDE_CTAS_15[name])
            assert "t.me/akademsalon" not in cta_html, f"Wrong TG channel handle in {name}"
            assert "t.me/academicsaloon?text=" in cta_html, f"Missing academicsaloon handle in {name}"
            assert not re.search(r"(?<![а-яёА-ЯЁ])(?:пакет|вашего|вашему|вашим|выберите|укажите|пришлите)(?![а-яёА-ЯЁ])", cta_html, re.I), (
                f"Banned word/vy in guide CTA for {name}"
            )
            txt = replace_once(txt, "</article>", cta_html + "\n</article>", f"{name} dg-cta-box")
            stats["guides_cta_added"] += 1

        # 3g. Global asset cache-busting
        busted = txt
        for rx, repl in bust_patterns:
            busted = rx.sub(repl, busted)
        if busted != txt:
            stats["html_cache_busted"] += 1
        txt = busted

        if txt != orig:
            assert txt.count("</body>") == 1, f"Bad </body> count in {name}"
            assert RIBBON not in txt, f"Unexpected ribbon in {name}"
            validate_all_jsonld(txt, name)
            changed[name] = txt.encode("utf-8")

    # --- Step 4: Verify 100% BreadcrumbList coverage across sitemap.xml ---
    sitemap = (PARENT / "sitemap.xml").read_text(encoding="utf-8")
    locs = re.findall(r"<loc>(https://akademsalon\.ru/([^<]*))</loc>", sitemap)
    missing_after = []
    for _url, rel in locs:
        if not rel or rel == "index.html":
            continue
        content = changed[rel].decode("utf-8") if rel in changed else (PARENT / rel).read_text(encoding="utf-8")
        if "BreadcrumbList" not in content:
            missing_after.append(rel)
    assert not missing_after, f"Sitemap pages still missing BreadcrumbList: {missing_after}"
    assert stats["broken_cfg_links_fixed"] == 8
    assert stats["breadcrumbs_added"] == 28
    assert stats["guides_cta_added"] == 15
    assert stats["faq_jsonld_added"] == 2

    # --- Step 5: Compute deterministic tag, write payload.tar.gz & plan.json ---
    old_hashes: dict[str, str | None] = {}
    new_hashes: dict[str, str] = {}
    h_tag = hashlib.sha256()
    tar_path = OUT_DIR / "payload.tar.gz"
    with tarfile.open(tar_path, "w:gz") as tar:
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
        "workstream": "december-order-seo-20261206",
        "stats": stats,
        "asset_versions": asset_versions,
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release298-order-seo-power-{tag[:8]} ({len(changed)} files changed)")
    print("STATS:", json.dumps(stats, ensure_ascii=False))
    print("ASSETS:", json.dumps(asset_versions, ensure_ascii=False))
    print(f"SITEMAP BREADCRUMB COVERAGE: {len(locs)-1}/{len(locs)-1} (100%)")


if __name__ == "__main__":
    main()
