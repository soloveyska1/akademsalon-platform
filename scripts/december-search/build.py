"""Build the December search overlay from the active release's original files."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = "https://akademsalon.ru/"
GUIDE = "guide-kursovaya-za-nedelyu.html"
DIPLOMA = "diplomnaya-rabota.html"
REMARKS = "razbor-zamechaniy-nauchruka.html"
DATE = "2026-12-05"
EDITORIAL = ("index.html", "home-v4.html", GUIDE, DIPLOMA, REMARKS)
PAGES = (*EDITORIAL, "configurator.html")
ASSETS = {"consent-choice.js": "assets/js/search-consent-choice.js",
          "consent-choice.css": "assets/css/search-consent-choice.css"}


def replace_one(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected exactly one occurrence of {old[:85]!r}")
    return source.replace(old, new)


def metadata(page, title, description):
    for pattern, value in (
        (r"(<title>)[^<]*(</title>)", title),
        (r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*(")', description),
        (r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*(")', title),
    ):
        page, count = re.subn(pattern, lambda m: m[1] + value + m[2], page)
        expected = 1 if "<title>" in pattern else (3 if "description" in pattern else 2)
        if count != expected:
            raise ValueError(f"Expected {expected} matching metadata tags, found {count}")
    return page


def home(page):
    page = metadata(page, "Академический Салон — помощь с курсовой и ВКР",
                    "Помощь с курсовой, главой ВКР и замечаниями научрука. Посмотрите цены и примеры работ. Пришлите тему и срок через форму или в Telegram.")
    page, count = re.subn(r"<!-- promo-1111 -->.*?<!-- /promo-1111 -->", "", page, flags=re.S)
    if count != 2:
        raise ValueError("Unexpected November campaign markup")
    for label, url in (("Диплом, ВКР", DIPLOMA), ("Курсовая работа", "kursovaya-rabota.html")):
        old = f'<th scope="row">{label}</th>'
        page = replace_one(page, old, f'<th scope="row"><a href="{url}">{label}</a></th>')
    note = '<p class="hv-price-note">В цену уже входят оформление по методичке и исправления по заданию.</p>'
    page = replace_one(page, note, note + '\n    <p class="hv-price-note">До сдачи курсовой неделя? Открой <a href="/' + GUIDE +
                       '">план на семь дней</a>. Если главу уже вернули, посмотри, как проходит <a href="/' + REMARKS +
                       '">разбор замечаний научрука</a>.</p>')
    old = "В библиотеке документы можно полистать целиком."
    return replace_one(page, old, old + ' Для ГИПСР есть отдельный <a href="/shop.html">каталог учебных материалов с образцами страниц</a>.')


def guide(page):
    title = "Можно ли написать курсовую за неделю? План на 7 дней"
    desc = "Что реально успеть за неделю до сдачи курсовой. Как проверить тему и данные, распределить главы на семь дней и согласовать с научруком то, что требует больше времени."
    page = metadata(page, title, desc)
    page = replace_one(page, "<h1>Как написать курсовую за неделю: план на 7 дней</h1>", f"<h1>{title}</h1>")
    page = replace_one(page, "План на семь дней для ситуации, когда тема определена, а источники и данные доступны.",
                       "Да, за неделю можно собрать черновик, если тему утвердили, источники под рукой и данные для практической части уже собраны.")
    page = replace_one(page, "За семь дней можно подготовить рабочий черновик, если тема утверждена, а источники и данные доступны. Сначала сверьте методичку: она задаёт объём, структуру и оформление. План ниже распределяет работу по дням и фиксирует результат каждого этапа. Оценку и приёмку определяет вуз.",
                       "Сначала сверьте три вещи с методичкой кафедры: что нужно сдать, какие данные понадобятся для анализа и когда руководитель сможет посмотреть черновик. Если опрос ещё предстоит, согласуйте к ближайшей дате теоретическую главу и план исследования. Ниже — график для работы с готовыми данными.</p>\n  <p>Если черновик уже вернули с комментариями, начните со списка правок. Вот <a href=\"/" + REMARKS + "\">пример разбора замечаний научного руководителя</a> с очередностью исправлений.")
    page = replace_one(page, "Обновлено 11 сентября 2026", "Обновлено 5 декабря 2026")
    pattern = r'(<script type="application/ld\+json">)(.*?)(</script>)'
    articles = []
    def align(match):
        data = json.loads(match[2])
        if data.get("@type") != "Article":
            return match[0]
        articles.append(True)
        data.update(headline=title, description=desc, dateModified=DATE)
        return match[1] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + match[3]
    page = re.sub(pattern, align, page, flags=re.S)
    if len(articles) != 1:
        raise ValueError("Article schema missing")
    return page


def diploma(page):
    page = metadata(page, "Дипломная работа и ВКР — помощь с главой, планом и правками",
                    "Помощь с ВКР по требованиям кафедры. Выберите отдельную главу, доработку черновика или весь проект. Цена полного объёма от 40 000 ₽, стоимость части рассчитываем отдельно.")
    old = "Соберём работу вокруг твоей темы и требований кафедры. Можно заказать весь проект, отдельную главу или доработку."
    page = replace_one(page, old, "К ближайшей встрече с научруком можно подготовить план ВКР, разобрать одну главу или доработать свой черновик. Выбери объём и укажи дату, к которой нужен результат.")
    old = "Данные исследования и содержательные решения согласуем с тобой."
    return replace_one(page, old, 'Если сдаёшь первую главу, приложи утверждённую тему, план и требования к источникам. Уже получил комментарии? Посмотри <a href="/' + REMARKS + '">пример письменного разбора замечаний к ВКР</a>. ' + old)


def remarks(page):
    page = metadata(page, "Замечания научрука к ВКР и курсовой — разбор от 2 500 ₽",
                    "Письменный разбор замечаний научного руководителя к вашей главе. Получите список правок по приоритету и критерии проверки. От 2 500 ₽. Доработка текста согласуется отдельно.")
    page = replace_one(page, "<h1>Разбор замечаний.<br><em>Понятный план правок.</em></h1>",
                       "<h1>Разбор замечаний научрука<br><em>к ВКР и курсовой</em></h1>")
    return replace_one(page, "Переведём замечания руководителя в конкретные задачи: что изменить, с чего начать и как проверить результат.",
                       "Пришли свою главу и комментарии руководителя. Рядом с каждым замечанием укажем, какой фрагмент исправить, в каком порядке и по чему проверить результат перед повторной сдачей.")


def sitemap(source):
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    tree = ET.fromstring(source)
    before = [node.text for node in tree.findall("s:url/s:loc", ns)]
    if BASE + "shop.html" in before:
        raise ValueError("Recheck shop sitemap policy")
    for page in ("", GUIDE, DIPLOMA, REMARKS):
        pattern = r"(<loc>" + re.escape(BASE + page) + r"</loc><lastmod>)[^<]*(</lastmod>)"
        source, count = re.subn(pattern, lambda m: m[1] + DATE + m[2], source)
        if count != 1:
            raise ValueError(f"Missing sitemap entry {page}")
    source = replace_one(source, "</urlset>", "<url><loc>" + BASE + "shop.html</loc></url></urlset>")
    after = [node.text for node in ET.fromstring(source).findall("s:url/s:loc", ns)]
    if after != before + [BASE + "shop.html"] or len(set(after)) != len(after):
        raise ValueError("Unexpected sitemap delta")
    return source


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build(src, dst):
    dst.mkdir(parents=True, exist_ok=True)
    old, new = {}, {}
    for local, filename in ASSETS.items():
        data = Path(__file__).with_name(local).read_bytes().replace(b"\r\n", b"\n")
        target = dst / filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        new[filename] = sha(data)
    for name in (*PAGES, "sitemap.xml"):
        data = (src / name).read_bytes()
        page = data.decode("utf-8")
        old[name] = sha(data)
        transform = {"index.html": home, "home-v4.html": home, GUIDE: guide, DIPLOMA: diploma, REMARKS: remarks, "sitemap.xml": sitemap}.get(name)
        if transform:
            page = transform(page)
        if name != "sitemap.xml":
            for asset, path in ASSETS.items():
                url = f'/{path}?v={new[path][:12]}'
                if asset.endswith(".css"):
                    page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{url}"></head>')
                else:
                    page = replace_one(page, "</body>", f'<script defer src="{url}"></script></body>')
        data = page.encode("utf-8")
        (dst / name).write_bytes(data)
        new[name] = sha(data)
    return {"old": old, "new": new, "changed": sorted(new)}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("manifest", type=Path)
    args = cli.parse_args()
    args.manifest.write_text(json.dumps(build(args.source, args.output), indent=2) + "\n", encoding="utf-8")
