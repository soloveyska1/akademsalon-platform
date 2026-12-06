"""Build release301-new-landings over release300-full16-6392b3b2.

Launch 2 zero-cannibalization high-intent commercial landing pages on salon-special-v2.css:
  1. podgotovka-k-zashchite-vkr.html — Презентация, речь и подготовка к защите ВКР от 6 000 ₽
     (комплект «К защите» 9 500 ₽, репетиция «Комиссия № 0» от 9 900 ₽).
  2. preddiplomnaya-praktika.html — Отчёт по преддипломной практике под 2-ю главу ВКР
     (разбор от 2 500 ₽, доработка от 8 000 ₽, подготовка от 14 000 ₽).
  3. Wire both pages seamlessly into the live ecosystem:
     - sitemap.xml: add both URLs (78 -> 80) + update lastmod=2026-12-06 on all refreshed pages.
     - llms.txt: link both new commercial pages under ## Услуги и цены.
     - Contextual internal links from guide-rech-na-zashchitu, guide-prezentaciya-k-zashchite,
       guide-zashchita-diploma, guide-harakteristika-s-praktiki, diplomnaya-rabota, otchet-po-praktike.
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
PREVIOUS = "release300-full16-6392b3b2"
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


NEW_SPECIAL_PAGES = {
    "podgotovka-k-zashchite-vkr.html": {
        "slug": "podgotovka-k-zashchite-vkr.html",
        "title": "Презентация, речь и подготовка к защите ВКР — от 6 000 ₽",
        "description": (
            "Соберём презентацию и речь на защиту диплома или ВКР по твоему "
            "тексту от 6 000 ₽: чистые слайды, тайминг 5–10 минут, комплект "
            "«К защите» за 9 500 ₽."
        ),
        "breadcrumb_name": "Подготовка к защите ВКР",
        "service_name": "Презентация, речь и подготовка к защите диплома и ВКР",
        "service_low_price": "6000",
        "service_desc": (
            "Подготовка презентации, устной речи с таймингом 5–10 минут, "
            "комплекта «К защите» и репетиции с оппонентом «Комиссия №\u00a00» "
            "по готовому тексту диплома, ВКР или курсовой."
        ),
        "hero_eyebrow": "Защита диплома, ВКР и&nbsp;курсовой · от&nbsp;6&nbsp;000&nbsp;₽",
        "hero_h1_plain": "Презентация и&nbsp;речь к&nbsp;защите ВКР.<br>",
        "hero_h1_em": "Ясный тайминг и&nbsp;чистые слайды.",
        "hero_lead": (
            "Работаем по&nbsp;твоему готовому тексту ВКР, диплома или курсовой: "
            "выносим главные цифры и&nbsp;таблицы на&nbsp;10–14&nbsp;слайдов, "
            "пишем устный доклад на&nbsp;5–10&nbsp;минут и&nbsp;готовим "
            "аргументированные ответы на&nbsp;вопросы ГЭК."
        ),
        "price_strong": "от&nbsp;6&nbsp;000&nbsp;₽",
        "price_note": "Презентация и&nbsp;речь за&nbsp;2–4&nbsp;дня. Комплект «К&nbsp;защите» с&nbsp;нормоконтролем: 9&nbsp;500&nbsp;₽.",
        "primary_cta_href": "/configurator.html?service=defense",
        "primary_cta_label": "Заказать презентацию и&nbsp;речь",
        "secondary_cta_href": "/configurator.html?service=defensepack",
        "secondary_cta_label": "Комплект «К&nbsp;защите» · 9&nbsp;500&nbsp;₽ →",
        "facts": ["◷ Срок 2–4&nbsp;дня", "↳ .pptx + PDF + речь с&nbsp;таймингом"],
        "tg_prefill": (
            "Здравствуйте! Нужна презентация и речь на защиту ВКР. "
            "Прикреплю текст работы и методичку: "
        ),
        "demo_tabs": [
            (
                "Слайды",
                "Полотно текста из&nbsp;Word",
                "На&nbsp;слайде три абзаца 12&nbsp;pt и&nbsp;мелкий скриншот таблицы из&nbsp;11&nbsp;столбцов.",
                "Убираем шум, оставляем суть",
                "Пересобираем 4&nbsp;главных показателя в&nbsp;векторную диаграмму с&nbsp;заголовком-выводом.",
                "Читаемый экран за&nbsp;5&nbsp;секунд",
                "Комиссия сразу видит динамику и&nbsp;слушает докладчика, а&nbsp;не&nbsp;вчитывается в&nbsp;мелкий шрифт.",
            ),
            (
                "Речь",
                "Канцелярит на&nbsp;12&nbsp;минут",
                "4&nbsp;минуты уходит на&nbsp;теорию, а&nbsp;на&nbsp;собственные расчёты остаётся 90&nbsp;секунд.",
                "Сокращаем и&nbsp;выставляем тайминг",
                "Пишем 950&nbsp;слов живой речи ровно на&nbsp;7&nbsp;минут с&nbsp;отметками переключения слайдов.",
                "Уверенное выступление в&nbsp;регламенте",
                "Председатель не&nbsp;перебивает доклад&nbsp;— ключевые результаты звучат вовремя.",
            ),
            (
                "Вопросы ГЭК",
                "Неожиданное уточнение комиссии",
                "Спрашивают про границы периода и&nbsp;ставку расчёта&nbsp;— приходится листать распечатку.",
                "Готовим ответы с&nbsp;номерами страниц",
                "Разбираем 12&nbsp;вероятных вопросов по&nbsp;главам и&nbsp;отзыву с&nbsp;ссылками на&nbsp;таблицы.",
                "Спокойный ответ по&nbsp;фактам",
                "Отвечаешь за&nbsp;2–3&nbsp;фразы с&nbsp;опорой на&nbsp;свои цифры и&nbsp;таблицы.",
            ),
        ],
        "deep_eyebrow": "Защита ВКР · от&nbsp;6&nbsp;000&nbsp;₽",
        "deep_h2": "Почему на&nbsp;защите сбиваются&nbsp;— <em>и&nbsp;что меняем в&nbsp;докладе.</em>",
        "deep_prose": [
            (
                "Сильная дипломная работа часто теряет балл на&nbsp;самой защите из-за перегруженных слайдов, "
                "канцелярского текста речи и&nbsp;растерянности на&nbsp;уточняющих вопросах. "
                "Редактор читает твой готовый файл, сверяет каждую цифру и&nbsp;переводит 70&nbsp;страниц "
                "в&nbsp;собранное выступление на&nbsp;5–10&nbsp;минут."
            ),
            (
                "Ты&nbsp;получаешь редактируемый PowerPoint (.pptx), резервный PDF, текст речи с&nbsp;пометками "
                "слайдов и&nbsp;при выборе комплекта «К&nbsp;защите»&nbsp;— нормоконтроль текста и&nbsp;разбор "
                "вопросов ГЭК. Оценку комиссии не&nbsp;обещаем, но&nbsp;убираем технические и&nbsp;логические сбои."
            ),
        ],
        "diffs_subhead": ("Примеры редактуры доклада и&nbsp;слайдов", "Обезличенные фрагменты из&nbsp;работы редакторов"),
        "diffs": [
            (
                "01",
                "Слайд с&nbsp;результатами 2-й главы",
                "Было · полотно текста из&nbsp;Word",
                "На&nbsp;слайд скопированы три абзаца из&nbsp;главы шрифтом 12&nbsp;pt и&nbsp;мутный скриншот сводной таблицы из&nbsp;11&nbsp;столбцов&nbsp;— со&nbsp;второго ряда не&nbsp;видно ни&nbsp;одной цифры.",
                "Экран перегружен: члены ГЭК пытаются разобрать мелкие ячейки и&nbsp;теряют нить доклада.",
                "Вынесли заголовок-вывод «Выручка выросла на&nbsp;18%, но&nbsp;маржа снизилась на&nbsp;3,4&nbsp;п.&nbsp;п.», пересобрали 4&nbsp;ключевых показателя в&nbsp;векторную диаграмму и&nbsp;убрали детали в&nbsp;раздатку.",
                "Комиссия считывает главный вывод за&nbsp;5&nbsp;секунд и&nbsp;видит прямую связь с&nbsp;расчётами.",
            ),
            (
                "02",
                "Устная речь и&nbsp;регламент 7&nbsp;минут",
                "Было · канцелярит на&nbsp;12&nbsp;минут",
                "«В&nbsp;рамках проведённого нами исследования был осуществлён всесторонний анализ теоретико-методологических основ…»&nbsp;— 4&nbsp;минуты уходит на&nbsp;теорию, на&nbsp;собственные расчёты остаётся 90&nbsp;секунд.",
                "Регламент нарушен, устную речь тяжело произносить вслух, а&nbsp;практическая часть скомкана в&nbsp;конце.",
                "Короткие фразы под естественное дыхание (950&nbsp;слов&nbsp;— ровно 7&nbsp;минут), блок теории сжат до&nbsp;одного абзаца, 65% времени отдано анализу 2-й главы и&nbsp;эффекту мер, расставлены маркеры «[Слайд&nbsp;5]».",
                "Доклад укладывается в&nbsp;минуту регламента, а&nbsp;главные расчёты звучат чётко и&nbsp;вовремя.",
            ),
            (
                "03",
                "Ответы на&nbsp;вопросы комиссии",
                "Было · растерянность на&nbsp;уточнении",
                "Член ГЭК спрашивает: «Почему взяты данные за&nbsp;2022–2024&nbsp;годы и&nbsp;откуда ставка дисконтирования&nbsp;16%?» Студент листает распечатку и&nbsp;отвечает: «Так было в&nbsp;методичке».",
                "Без опоры на&nbsp;таблицы и&nbsp;методику даже верный расчёт выглядит неубедительно.",
                "Заранее разобрали 12&nbsp;вероятных вопросов по&nbsp;тексту и&nbsp;рецензии: короткие ответы на&nbsp;2–3&nbsp;фразы со&nbsp;ссылками на&nbsp;таблицы (стр.&nbsp;48, табл.&nbsp;2.4) и&nbsp;прямым обоснованием ставки.",
                "Даже на&nbsp;строгий вопрос отвечаешь спокойно, опираясь на&nbsp;свои расчёты и&nbsp;номера страниц.",
            ),
        ],
        "check_subhead": ("6&nbsp;вещей, которые выверяем до&nbsp;выхода на&nbsp;защиту", "Единый стандарт подготовки к&nbsp;выступлению"),
        "checks": [
            "Логика 10–14&nbsp;слайдов: от&nbsp;актуальности и&nbsp;цели к&nbsp;цифрам 2-й главы и&nbsp;итоговому эффекту без пустых декоративных экранов.",
            "Таблицы и&nbsp;графики из&nbsp;твоей работы: векторные диаграммы и&nbsp;сверка каждой цифры с&nbsp;текстом глав без расхождений.",
            "Речь под регламент 5–10&nbsp;минут: короткие фразы для живого чтения, подсчёт времени и&nbsp;отметки переключения слайдов.",
            "Раздаточный материал для&nbsp;комиссии: при требовании кафедры готовим чистый PDF под печать с&nbsp;единой нумерацией.",
            "Вопросы ГЭК и&nbsp;ответы на&nbsp;рецензию: в&nbsp;комплекте «К&nbsp;защите» разбираем замечания из&nbsp;отзыва и&nbsp;готовим спокойные тезисы ответов.",
            "Требования вуза и&nbsp;честные границы: соблюдаем правила кафедры; оценку всегда ставит ГЭК, а&nbsp;мы&nbsp;убираем технические и&nbsp;логические сбои.",
        ],
        "price_strip": [
            ("Презентация и&nbsp;речь", "от&nbsp;6&nbsp;000&nbsp;₽"),
            ("Нормоконтроль отдельно", "от&nbsp;5&nbsp;000&nbsp;₽"),
            ("Комплект «К&nbsp;защите»", "9&nbsp;500&nbsp;₽"),
            ("Комиссия №&nbsp;0 (репетиция)", "от&nbsp;9&nbsp;900&nbsp;₽"),
        ],
        "faqs": [
            (
                "Что нужно прислать, чтобы заказать презентацию и речь на защиту?",
                "Достаточно готового текста ВКР, диплома или курсовой, методички кафедры с требованиями к слайдам и точного регламента выступления — обычно это 5–7 или 7–10 минут. Если уже есть отзыв руководителя или рецензия, прикрепи их тоже, чтобы сразу учесть замечания.",
            ),
            (
                "Чем комплект «К защите» за 9 500 ₽ отличается от заказа презентации отдельно?",
                "Отдельно от 6 000 ₽ делаем презентацию и тезисы доклада по готовому тексту. В комплект «К защите» за 9 500 ₽ входят нормоконтроль работы по методичке, презентация, речь и репетиция вопросов ГЭК — это на 1 500 ₽ дешевле, чем заказывать услуги по отдельности (11 000 ₽).",
            ),
            (
                "В каком формате я получу презентацию — смогу ли сам поправить слайды перед защитой?",
                "Передаём редактируемый файл PowerPoint (.pptx) и копию в PDF на случай, если в аудитории окажется другая версия программы. Все графики и таблицы остаются редактируемыми, шрифты подбираем стандартные, чтобы вёрстка не поехала на чужом проекторе.",
            ),
            (
                "Кому нужна репетиция «Комиссия № 0» и сколько она стоит?",
                "«Комиссия № 0» подходит, когда важно проверить себя вслух до реальной защиты: независимый оппонент заранее читает твою работу, слушает доклад, задаёт строгие вопросы по методологии и расчётам и выдаёт список уязвимых мест. Стоимость — 9 900 ₽ для курсовой, 19 900 ₽ для ВКР и 29 900 ₽ для магистерской.",
            ),
            (
                "Можно ли успеть сделать презентацию и речь, если защита через 2–3 дня?",
                "Стандартный срок на презентацию и речь — 2–4 дня, но при готовом финальном тексте можем взять срочную задачу и быстрее. Напиши в Telegram, прикрепи файл и укажи дату защиты — за 15–30 минут в рабочее время ответим, успеваем ли вычитать цифры и собрать слайды в твой срок, и назовём точную цену до оплаты.",
            ),
        ],
        "related_links": [
            ("/guide-prezentaciya-k-zashchite.html", "Гайд: как собрать презентацию к&nbsp;защите"),
            ("/guide-rech-na-zashchitu.html", "Гайд: структура речи на&nbsp;защиту диплома"),
            ("/komissiya-0.html", "Репетиция с&nbsp;оппонентом · Комиссия №&nbsp;0"),
            ("/normokontrol-vkr.html", "Нормоконтроль ВКР по&nbsp;ГОСТ"),
        ],
        "final_eyebrow": "Защита ВКР · от&nbsp;6&nbsp;000&nbsp;₽ · комплект 9&nbsp;500&nbsp;₽",
        "final_h2": "Пришли готовую работу и&nbsp;дату защиты&nbsp;— <em>назовём срок и&nbsp;состав до&nbsp;оплаты.</em>",
        "final_p": (
            "Посмотрим объём глав, таблицы и&nbsp;требования кафедры: подскажем, хватит&nbsp;ли презентации "
            "с&nbsp;речью от&nbsp;6&nbsp;000&nbsp;₽, выгоднее&nbsp;ли комплект «К&nbsp;защите» за&nbsp;9&nbsp;500&nbsp;₽ "
            "или лучше добавить репетицию с&nbsp;оппонентом."
        ),
        "final_tg_label": "Отправить работу в&nbsp;Telegram",
        "final_secondary_href": "/configurator.html?service=defensepack",
        "final_secondary_label": "Оформить комплект «К&nbsp;защите» на&nbsp;сайте",
    },
    "preddiplomnaya-praktika.html": {
        "slug": "preddiplomnaya-praktika.html",
        "title": "Отчёт по преддипломной практике под ВКР — от 14 000 ₽",
        "description": (
            "Подготовим отчёт, дневник и проект характеристики по "
            "преддипломной практике от 14 000 ₽ под 2-ю главу твоей ВКР. "
            "Доработка черновика — от 8 000 ₽."
        ),
        "breadcrumb_name": "Преддипломная практика",
        "service_name": "Отчёт по преддипломной практике под будущую ВКР",
        "service_low_price": "14000",
        "service_desc": (
            "Подготовка и доработка отчёта, дневника и проекта характеристики "
            "по преддипломной практике на реальных данных базы или открытой "
            "официальной отчётности со связкой под 2-ю главу будущей ВКР."
        ),
        "hero_eyebrow": "Преддипломная практика · от&nbsp;14&nbsp;000&nbsp;₽",
        "hero_h1_plain": "Отчёт по&nbsp;преддипломной практике.<br>",
        "hero_h1_em": "Сразу под вторую главу ВКР.",
        "hero_lead": (
            "Собираем отчёт, календарный дневник и&nbsp;проект характеристики "
            "на&nbsp;реальных данных твоей организации или открытой официальной "
            "отчётности&nbsp;— чтобы таблицы и&nbsp;выводы легли в&nbsp;диплом "
            "без двойной работы. Печати и&nbsp;подписи не&nbsp;делаем."
        ),
        "price_strong": "от&nbsp;14&nbsp;000&nbsp;₽",
        "price_note": "Подготовка с&nbsp;нуля за&nbsp;7–14&nbsp;дней. Доработка черновика: от&nbsp;8&nbsp;000&nbsp;₽, разбор: от&nbsp;2&nbsp;500&nbsp;₽.",
        "primary_cta_href": "/configurator.html?product=practice&amp;result=whole",
        "primary_cta_label": "Посчитать отчёт по&nbsp;практике",
        "secondary_cta_href": "/configurator.html?product=practice&amp;result=editing",
        "secondary_cta_label": "Доработка готового отчёта · от&nbsp;8&nbsp;000&nbsp;₽ →",
        "facts": ["◷ Срок 7–14&nbsp;дней", "↳ Отчёт + дневник + проект характеристики"],
        "tg_prefill": (
            "Здравствуйте! Нужен отчёт по преддипломной практике под будущую ВКР. "
            "Прикреплю задание, методичку и материалы базы: "
        ),
        "demo_tabs": [
            (
                "Связка с&nbsp;ВКР",
                "Общий пересказ о&nbsp;компании",
                "14&nbsp;страниц занимает история ООО и&nbsp;копия должностной инструкции без связи с&nbsp;темой диплома.",
                "Выстраиваем под 2-ю главу ВКР",
                "Сжимаем профиль до&nbsp;3&nbsp;страниц и&nbsp;строим расчётную динамику показателей за&nbsp;3&nbsp;года.",
                "Готовая аналитика для диплома",
                "После защиты практики таблицы и&nbsp;выводы переходят во&nbsp;2-ю главу ВКР без переделки.",
            ),
            (
                "Данные",
                "«Условные» цифры без источника",
                "Организация не&nbsp;выдала управленческую отчётность, в&nbsp;черновике стоят округлённые цифры.",
                "Берём официальный реестр",
                "Поднимаем отчётность из&nbsp;ГИР&nbsp;БО ФНС за&nbsp;3&nbsp;года, Росстат или КАД&nbsp;Арбитр с&nbsp;выгрузками.",
                "Проверяемая база цифр",
                "Каждую строку легко подтвердить на&nbsp;защите: реальный ИНН и&nbsp;открытые документы.",
            ),
            (
                "Бланки",
                "Разрозненный дневник и&nbsp;отзыв",
                "В&nbsp;дневнике каждый день «сбор материала», в&nbsp;характеристике нет кодов компетенций ПК.",
                "Синхронизируем весь комплект",
                "Расписываем дневник по&nbsp;датам приказа и&nbsp;добавляем компетенции из&nbsp;методички.",
                "Готово под подпись базы",
                "Руководитель от&nbsp;организации проверяет и&nbsp;подписывает аккуратные бланки за&nbsp;один визит.",
            ),
        ],
        "deep_eyebrow": "Преддипломная практика · под 2-ю главу ВКР",
        "deep_h2": "Почему преддипломный отчёт приходится переписывать&nbsp;— <em>и&nbsp;как связываем его с&nbsp;ВКР.</em>",
        "deep_prose": [
            (
                "Когда преддипломную практику сдают на&nbsp;случайном материале, через месяц приходится "
                "заново собирать статистику и&nbsp;переделывать аналитику для диплома. Мы&nbsp;начинаем "
                "с&nbsp;утверждённой темы и&nbsp;оглавления твоей ВКР, чтобы таблицы и&nbsp;выводы отчёта "
                "сразу стали опорой для выпускной работы."
            ),
            (
                "Опираемся на&nbsp;реальные файлы твоей организации или открытую официальную отчётность "
                "(ГИР&nbsp;БО, Росстат, судебные базы, публичные регламенты). Печати, подписи и&nbsp;вымышленные "
                "организации не&nbsp;изготавливаем&nbsp;— заверяешь готовые бланки на&nbsp;своей базе практики."
            ),
        ],
        "diffs_subhead": ("Примеры переработки преддипломного комплекта", "Обезличенные фрагменты из&nbsp;работы редакторов"),
        "diffs": [
            (
                "01",
                "Аналитический раздел под 2-ю главу ВКР",
                "Было · общий пересказ о&nbsp;компании",
                "Тема ВКР&nbsp;— управление дебиторской задолженностью, а&nbsp;в&nbsp;отчёте 14&nbsp;страниц занимает история создания ООО, оргструктура и&nbsp;копия должностной инструкции менеджера.",
                "Отчёт не&nbsp;даёт эмпирической опоры для диплома&nbsp;— придётся собирать анализ заново перед предзащитой.",
                "Сжали характеристику организации до&nbsp;3&nbsp;страниц, построили динамику дебиторской задолженности за&nbsp;2022–2024&nbsp;гг., посчитали оборачиваемость и&nbsp;выделили 3&nbsp;проблемы под 3-ю главу ВКР.",
                "После защиты практики переносишь готовые таблицы и&nbsp;выводы во&nbsp;2-ю главу диплома без двойной работы.",
            ),
            (
                "02",
                "Данные, когда база не&nbsp;выдаёт отчётность",
                "Было · «условные» таблицы без источника",
                "Организация не&nbsp;выдала управленческую отчётность, и&nbsp;в&nbsp;черновике появились округлённые цифры без ссылок на&nbsp;документы&nbsp;— руководитель сразу усомнился в&nbsp;достоверности.",
                "Вымышленные показатели легко вскрываются проверкой отчётности по&nbsp;ИНН прямо на&nbsp;кафедре.",
                "Подняли бухгалтерскую отчётность этой&nbsp;же организации из&nbsp;ГИР&nbsp;БО ФНС за&nbsp;3&nbsp;года, добавили отраслевые средние Росстата и&nbsp;оформили выгрузки в&nbsp;приложениях со&nbsp;ссылками.",
                "Каждую цифру легко подтвердить на&nbsp;защите: комиссия видит реальный ИНН, открытый реестр и&nbsp;прозрачный расчёт.",
            ),
            (
                "03",
                "Синхронизация бланков преддипломной практики",
                "Было · разрозненные формулировки в&nbsp;бланках",
                "В&nbsp;дневнике каждый день записано «сбор материала к&nbsp;ВКР», в&nbsp;проекте характеристики нет кодов профессиональных компетенций (ПК), а&nbsp;даты этапов расходятся с&nbsp;приказом кафедры.",
                "Кафедра возвращает комплект из-за противоречий в&nbsp;датах и&nbsp;отсутствия компетенций программы практики.",
                "Расписали дневник по&nbsp;дням с&nbsp;привязкой к&nbsp;пунктам индивидуального задания, добавили в&nbsp;проект характеристики коды компетенций из&nbsp;методички и&nbsp;оставили чистые поля под подпись базы.",
                "Руководителю от&nbsp;организации остаётся проверить и&nbsp;подписать аккуратные бланки за&nbsp;один визит.",
            ),
        ],
        "check_subhead": ("6&nbsp;узлов преддипломной практики под контролем", "Что проверяем в&nbsp;каждом комплекте перед передачей"),
        "checks": [
            "Связка с&nbsp;планом будущей ВКР: сначала смотрим утверждённую тему и&nbsp;оглавление диплома, чтобы разделы работали на&nbsp;2-ю главу.",
            "Проверка фактической базы: опираемся на&nbsp;материалы организации или открытые реестры ГИР&nbsp;БО, Росстата и&nbsp;судебные базы.",
            "Календарный дневник и&nbsp;индивидуальное задание: единая хронология по&nbsp;датам приказа без повторов и&nbsp;расхождений.",
            "Проект характеристики: текст с&nbsp;нужными кодами компетенций из&nbsp;программы практики; подписи и&nbsp;печати ставишь на&nbsp;реальной базе.",
            "Приложения и&nbsp;сквозные ссылки: привязываем выгрузки, формы отчётности и&nbsp;регламенты к&nbsp;упоминаниям в&nbsp;тексте.",
            "Оформление по&nbsp;методичке кафедры: поля, титульные листы, нумерация таблиц, автооглавление и&nbsp;список источников по&nbsp;ГОСТ.",
        ],
        "price_strip": [
            ("Письменный разбор", "от&nbsp;2&nbsp;500&nbsp;₽"),
            ("Нормоконтроль ГОСТ", "от&nbsp;5&nbsp;000&nbsp;₽"),
            ("Доработка отчёта", "от&nbsp;8&nbsp;000&nbsp;₽"),
            ("Подготовка под ВКР", "от&nbsp;14&nbsp;000&nbsp;₽"),
        ],
        "faqs": [
            (
                "Как отчёт по преддипломной практике связывается с будущей ВКР?",
                "Перед стартом просим прислать тему и план диплома вместе с методичкой по практике. Аналитические таблицы, расчёты показателей и выводы строим под задачи 2-й главы ВКР, чтобы после защиты практики материал перешёл в диплом без переделки.",
            ),
            (
                "Что делать, если организация не выдаёт внутреннюю бухгалтерскую отчётность?",
                "Работаем по открытой официальной информации твоей базы практики: берём отчётность из ГИР БО ФНС, отраслевые данные Росстата, судебные базы (КАД Арбитр, СудАкт) или публичные локальные регламенты. Вымышленных цифр и несуществующих компаний не используем.",
            ),
            (
                "Входят ли в работу печати, подписи и справки от организации?",
                "Нет, печати, подписи и вымышленные организации мы не изготавливаем. Мы готовим сам отчёт, календарный дневник, приложения и проект характеристики с нужными кодами компетенций, а подпись и печать ты получаешь на своей реальной базе практики.",
            ),
            (
                "Можно ли заказать только доработку готового отчёта или проверку бланков?",
                "Да. Если черновик уже собран и нужно понять, что исправить перед сдачей, подойдёт письменный разбор от 2 500 ₽ за 1–2 дня. Если требуется переработать главы, синхронизировать дневник и поправить оформление — оформим доработку от 8 000 ₽ за 3–7 дней.",
            ),
            (
                "Какие документы нужны, чтобы узнать точную цену и срок?",
                "Пришли методичку кафедры, индивидуальное задание на практику, тему будущей ВКР и материалы, которые уже удалось собрать на базе. За 15–30 минут в рабочее время оценим объём и зафиксируем точную сумму и срок до оплаты.",
            ),
        ],
        "related_links": [
            ("/otchet-po-praktike.html", "Общие условия по&nbsp;отчёту по&nbsp;практике"),
            ("/dorabotka-otcheta-po-praktike.html", "Доработка готового отчёта от&nbsp;8&nbsp;000&nbsp;₽"),
            ("/guide-dnevnik-praktiki.html", "Гайд: как заполнить дневник практики"),
            ("/diplomnaya-rabota.html", "Дипломная работа и&nbsp;ВКР от&nbsp;40&nbsp;000&nbsp;₽"),
        ],
        "final_eyebrow": "Преддипломная практика · от&nbsp;14&nbsp;000&nbsp;₽",
        "final_h2": "Пришли задание и&nbsp;тему ВКР&nbsp;— <em>назовём срок и&nbsp;стоимость до&nbsp;оплаты.</em>",
        "final_p": (
            "Посмотрим методичку и&nbsp;материалы твоей базы практики: подскажем, хватит&nbsp;ли разбора "
            "от&nbsp;2&nbsp;500&nbsp;₽, доработки от&nbsp;8&nbsp;000&nbsp;₽ или лучше собрать полный отчёт "
            "от&nbsp;14&nbsp;000&nbsp;₽ сразу под вторую главу диплома."
        ),
        "final_tg_label": "Отправить задание в&nbsp;Telegram",
        "final_secondary_href": "/configurator.html?product=practice&amp;result=whole",
        "final_secondary_label": "Посчитать отчёт на&nbsp;сайте",
    },
}


# Pages updated in release296..301 -> refresh lastmod to 2026-12-06 in sitemap.xml
REFRESHED_2026_12_06 = {
    "", "index.html", "services.html", "shop.html", "knowledge.html", "samples.html",
    "reviews.html", "about.html", "plan.html", "dorabotka-otcheta-po-praktike.html",
    "redaktura-posle-ii.html", "razbor-zamechaniy-nauchruka.html", "normokontrol-vkr.html",
    "komissiya-0.html", "kursovaya-rabota.html", "kursovaya-po-ekonomike.html",
    "kursovaya-po-yurisprudencii.html", "kursovaya-po-menedzhmentu.html",
    "kursovaya-po-psihologii.html", "kursovaya-po-pedagogike.html", "kursovaya-po-informatike.html",
    "diplomnaya-rabota.html", "diplomnaya-po-ekonomike.html", "diplomnaya-po-yurisprudencii.html",
    "diplomnaya-po-psihologii.html", "magisterskaya-dissertaciya.html",
    "kandidatskaya-dissertaciya.html", "otchet-po-praktike.html", "nauchnaya-statya.html",
    "referat.html", "guide-apellyaciya.html", "guide-dnevnik-praktiki.html",
    "guide-kursovaya-za-nedelyu.html", "guide-obekt-predmet-cel-zadachi.html",
    "guide-otzyv-rukovoditelya-vkr.html", "guide-prakticheskaya-chast-kursovoy.html",
    "guide-prilozheniya-po-gost.html", "guide-skolko-stoit-diplomnaya.html",
    "guide-skolko-stoit-kursovaya.html", "guide-temy-vkr.html", "guide-titulnyj-list.html",
    "guide-vvedenie-kursovoy.html", "guide-zaklyuchenie-kursovoy.html",
    "guide-zaklyuchenie-vkr.html", "guide-zashchita-diploma.html",
    "guide-rech-na-zashchitu.html", "guide-prezentaciya-k-zashchite.html",
    "guide-harakteristika-s-praktiki.html", "guide-rinc-statya.html",
    "podgotovka-k-zashchite-vkr.html", "preddiplomnaya-praktika.html",
}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_once(text: str, old: str, new: str, label: str) -> str:
    c = text.count(old)
    if c != 1:
        raise AssertionError(f"Expected count==1 for {label}, got {c}")
    return text.replace(old, new, 1)


def build_special_page(template_html: str, spec: dict) -> str:
    slug = spec["slug"]
    url = f"{ORIGIN}/{slug}"
    tg_url = "https://t.me/academicsaloon?text=" + quote(spec["tg_prefill"], safe="")

    # 1. Clean head: replace title, meta desc, canonical, og/twitter, and JSON-LD blocks
    head_end = template_html.find("</head>")
    assert head_end != -1
    head = template_html[:head_end]
    rest = template_html[head_end:]

    head = re.sub(r"<title>.*?</title>", f'<title>{spec["title"]}</title>', head, count=1, flags=re.S)
    head = re.sub(r'<meta\s+name="description"\s+content="[^"]*">', f'<meta name="description" content="{spec["description"]}">', head, count=1)
    head = re.sub(r'<link\s+rel="canonical"\s+href="[^"]*"\s*/?>', f'<link rel="canonical" href="{url}">', head, count=1)
    head = re.sub(r'<meta\s+property="og:title"\s+content="[^"]*">', f'<meta property="og:title" content="{spec["title"]}">', head, count=1)
    head = re.sub(r'<meta\s+property="og:description"\s+content="[^"]*">', f'<meta property="og:description" content="{spec["description"]}">', head, count=1)
    head = re.sub(r'<meta\s+property="og:url"\s+content="[^"]*">', f'<meta property="og:url" content="{url}">', head, count=1)
    head = re.sub(r'<meta\s+name="twitter:title"\s+content="[^"]*">', f'<meta name="twitter:title" content="{spec["title"]}">', head, count=1)
    head = re.sub(r'<meta\s+name="twitter:description"\s+content="[^"]*">', f'<meta name="twitter:description" content="{spec["description"]}">', head, count=1)
    # Strip template JSON-LD blocks & inject fresh page-specific Service + FAQPage + BreadcrumbList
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

    # 2. Build semantic native svx-* <main>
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

    main_inner = (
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
    # Also strip any template JSON-LD blocks that lived inside <body>
    rest_new = re.sub(r'<script\s+type="application/ld\+json"[^>]*>.*?</script>\s*', "", rest_new, flags=re.S)
    full_html = head + rest_new

    # Automated gates on generated page
    assert full_html.count("</body>") == 1
    assert RIBBON not in full_html
    assert "t.me/akademsalon?text=" not in full_html
    assert "t.me/academicsaloon?text=" in full_html
    ld_types = [json.loads(raw).get("@type") for raw in re.findall(r'<script\s+type="application/ld\+json"[^>]*>(.*?)</script>', full_html, re.S)]
    assert ld_types == ["Service", "FAQPage", "BreadcrumbList"], f"Unexpected JSON-LD in {slug}: {ld_types}"
    plain = re.sub(r"<[^>]+>", " ", main_inner).replace("&nbsp;", " ")
    banned = re.search(r"(?<![а-яёА-ЯЁ])(?:пакет|под\s+ключ|гарантируем|уникальный|честно:|вашего|вашему|вашим|выберите|укажите|пришлите)(?![а-яёА-ЯЁ])", plain, re.I)
    assert not banned, f"Banned/vy in {slug}: {banned.group(0)}"
    return full_html


def patch_sitemap(xml: str) -> str:
    out = xml
    # 1. Refresh lastmod to 2026-12-06 on refreshed pages
    def upd(m):
        url = m.group(1)
        rel = url.replace(ORIGIN + "/", "")
        if rel in REFRESHED_2026_12_06:
            return f"<url><loc>{url}</loc><lastmod>2026-12-06</lastmod></url>"
        return m.group(0)
    out = re.sub(r"<url><loc>(https://akademsalon\.ru/[^<]*)</loc>(?:<lastmod>[^<]*</lastmod>)?</url>", upd, out)
    # 2. Add 2 brand-new pages cleanly before </urlset>
    add_xml = (
        f"<url><loc>{ORIGIN}/podgotovka-k-zashchite-vkr.html</loc><lastmod>2026-12-06</lastmod></url>"
        f"<url><loc>{ORIGIN}/preddiplomnaya-praktika.html</loc><lastmod>2026-12-06</lastmod></url>"
    )
    assert "podgotovka-k-zashchite-vkr.html" not in out
    assert "preddiplomnaya-praktika.html" not in out
    out = replace_once(out, "</urlset>", add_xml + "</urlset>", "sitemap add 2 new landings")
    locs = re.findall(r"<loc>([^<]+)</loc>", out)
    assert len(locs) == 80, f"Expected 80 URLs in sitemap.xml, got {len(locs)}"
    return out


def patch_llms(txt: str) -> str:
    out = replace_once(
        txt,
        "- Подготовка к выступлению и защите (презентация и речь): от 6 000 ₽; комплект «К защите» (нормоконтроль + презентация и речь + репетиция) — 9 500 ₽",
        "- [Подготовка к защите ВКР (презентация и речь)](https://akademsalon.ru/podgotovka-k-zashchite-vkr.html): от 6 000 ₽ (2–4 дня); комплект «К защите» (нормоконтроль + презентация + речь + репетиция вопросов) — 9 500 ₽",
        "llms.txt link podgotovka-k-zashchite-vkr",
    )
    out = replace_once(
        out,
        "- [Доработка отчёта по практике](https://akademsalon.ru/dorabotka-otcheta-po-praktike.html): от 8 000 ₽; работа с реальным отчётом, дневником, приложениями и замечаниями без вымышленных подписей и данных",
        (
            "- [Доработка отчёта по практике](https://akademsalon.ru/dorabotka-otcheta-po-praktike.html): от 8 000 ₽; работа с реальным отчётом, дневником, приложениями и замечаниями без вымышленных подписей и данных\n"
            "- [Отчёт по преддипломной практике под ВКР](https://akademsalon.ru/preddiplomnaya-praktika.html): от 14 000 ₽ (7–14 дней); аналитическая база сразу под 2-ю главу будущей ВКР, дневник и проект характеристики без вымышленных печатей"
        ),
        "llms.txt add preddiplomnaya-praktika",
    )
    return out


def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    template = (PARENT / "dorabotka-otcheta-po-praktike.html").read_text(encoding="utf-8")
    changed: dict[str, bytes] = {}

    # 1. Generate 2 new commercial special pages
    for slug, spec in NEW_SPECIAL_PAGES.items():
        assert not (PARENT / slug).exists(), f"{slug} already exists!"
        html = build_special_page(template, spec)
        changed[slug] = html.encode("utf-8")

    # 2. Update sitemap.xml & llms.txt
    changed["sitemap.xml"] = patch_sitemap((PARENT / "sitemap.xml").read_text(encoding="utf-8")).encode("utf-8")
    changed["llms.txt"] = patch_llms((PARENT / "llms.txt").read_text(encoding="utf-8")).encode("utf-8")

    # 3. High-intent contextual internal links from existing guides & money pages
    link_patches = [
        (
            "guide-rech-na-zashchitu.html",
            '<a class="dg-btn dg-btn--secondary" href="/normokontrol-vkr.html">Комплект к защите</a>',
            '<a class="dg-btn dg-btn--secondary" href="/podgotovka-k-zashchite-vkr.html">Комплект к защите</a>',
        ),
        (
            "guide-prezentaciya-k-zashchite.html",
            '<a class="dg-btn dg-btn--secondary" href="/diplomnaya-rabota.html">Комплект к защите</a>',
            '<a class="dg-btn dg-btn--secondary" href="/podgotovka-k-zashchite-vkr.html">Комплект к защите</a>',
        ),
        (
            "guide-zashchita-diploma.html",
            '<a class="dg-btn dg-btn--secondary" href="/diplomnaya-rabota.html">Условия по ВКР</a>',
            '<a class="dg-btn dg-btn--secondary" href="/podgotovka-k-zashchite-vkr.html">Подготовка к защите</a>',
        ),
        (
            "guide-harakteristika-s-praktiki.html",
            '<a class="dg-btn dg-btn--secondary" href="/otchet-po-praktike.html">Подробнее об отчёте</a>',
            '<a class="dg-btn dg-btn--secondary" href="/preddiplomnaya-praktika.html">Преддипломная практика</a>',
        ),
        (
            "diplomnaya-rabota.html",
            '<a href="/guide-rech-na-zashchitu.html">Доклад и&nbsp;тайминг на&nbsp;защите</a></nav>',
            '<a href="/podgotovka-k-zashchite-vkr.html">Презентация и&nbsp;речь к&nbsp;защите</a><a href="/guide-rech-na-zashchitu.html">Доклад и&nbsp;тайминг на&nbsp;защите</a></nav>',
        ),
        (
            "otchet-po-praktike.html",
            '<a href="/plan.html">Структура и&nbsp;план работы</a></nav>',
            '<a href="/preddiplomnaya-praktika.html">Преддипломная практика под&nbsp;ВКР</a><a href="/plan.html">Структура и&nbsp;план работы</a></nav>',
        ),
    ]
    for fn, old, new in link_patches:
        t = (PARENT / fn).read_text(encoding="utf-8")
        t = replace_once(t, old, new, f"{fn} internal link")
        assert t.count("</body>") == 1 and RIBBON not in t
        changed[fn] = t.encode("utf-8")

    # 4. Pack payload.tar.gz & plan.json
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
        "workstream": "december-new-landings-20261206",
        "stats": {"new_landings": 2, "sitemap_urls": 80, "contextual_links_updated": len(link_patches)},
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release301-new-landings-{tag[:8]} ({len(changed)} files: 2 new pages + sitemap 80 URLs + llms + 6 internal links)")


if __name__ == "__main__":
    main()
