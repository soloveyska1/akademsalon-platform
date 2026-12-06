"""Build release303-head-intent over release302-dorabotka-rinc-667d2e4d.

Align head commercial pages (index, services, and all 16 salon-entry catalog pages)
with real transactional search intent («заказать ВКР», «заказать курсовую работу»,
exact price anchors) while keeping calm editorial «ты» and honest boundaries:
- Upgrade title / description / OG / Twitter / H1 on index, services, and 16 entry pages.
- Expand homepage <nav class="hv-catalog"> with release301/release302 commercial landings.
- Eliminate referat/esse cannibalization ahead of dedicated esse-na-zakaz.html.
- Apply 2 micro-typography polishes from release302 critic (e-mail non-breaking hyphen,
  Word Joiner on 60–90 / 25–40 ranges).
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import tarfile
from pathlib import Path

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release302-dorabotka-rinc-667d2e4d"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent
RIBBON = '<script src="/6let-ribbon.js" defer></script>'

PAGE_UPGRADES: dict[str, dict[str, str]] = {
    "index.html": {
        "title": "Заказать курсовую и дипломную работу (ВКР) | Академический Салон",
        "description": (
            "Заказать курсовую от 14 000 ₽, ВКР и диплом от 40 000 ₽, "
            "отчёт по практике или доработку. Посчитай цену до оплаты, посмотри примеры работ и отзывы."
        ),
    },
    "services.html": {
        "title": "Заказать курсовую, ВКР, реферат: цены 2026 | Академический Салон",
        "description": (
            "Цены на заказ курсовых и отчётов (от 14 000 ₽), ВКР и дипломов (от 40 000 ₽), "
            "доработки (от 9 000 ₽), рефератов и разбора (от 2 500 ₽). Смета до оплаты."
        ),
    },
    "diplomnaya-rabota.html": {
        "title": "Заказать дипломную работу и ВКР — цена от 40 000 ₽ | Салон",
        "description": (
            "Заказать дипломную работу или ВКР от 40 000 ₽: план, теоретическая и практическая главы, "
            "расчёты, оформление по ГОСТ и правки. Точная смета до оплаты."
        ),
        "old_h1": "<h1>Дипломная работа / ВКР<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать дипломную и&nbsp;ВКР<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "diplomnaya-po-psihologii.html": {
        "title": "Заказать ВКР и дипломную по психологии — от 40 000 ₽",
        "old_h1": "<h1>ВКР по психологии<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать ВКР по&nbsp;психологии<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "diplomnaya-po-ekonomike.html": {
        "title": "Заказать ВКР и дипломную по экономике — от 40 000 ₽",
        "old_h1": "<h1>ВКР по экономике<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать ВКР по&nbsp;экономике<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "diplomnaya-po-yurisprudencii.html": {
        "title": "Заказать ВКР и диплом по юриспруденции — от 40 000 ₽",
        "old_h1": "<h1>ВКР по юриспруденции<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать ВКР по&nbsp;праву<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-rabota.html": {
        "title": "Заказать курсовую работу — цена от 14 000 ₽ | Академический Салон",
        "description": (
            "Заказать курсовую работу от 14 000 ₽ (14–30 дней): план, теория, практика, "
            "список литературы и оформление по методичке. Точная смета до оплаты."
        ),
        "old_h1": "<h1>Курсовая работа<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую работу<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-po-psihologii.html": {
        "title": "Заказать курсовую по психологии — от 14 000 ₽, SPSS и ГОСТ",
        "old_h1": "<h1>Курсовая по психологии<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую по&nbsp;психологии<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-po-ekonomike.html": {
        "title": "Заказать курсовую по экономике — от 14 000 ₽, расчёты и РСБУ",
        "old_h1": "<h1>Курсовая по экономике<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую по&nbsp;экономике<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-po-yurisprudencii.html": {
        "title": "Заказать курсовую по юриспруденции — от 14 000 ₽, кодексы 2026",
        "old_h1": "<h1>Курсовая по юриспруденции<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую по&nbsp;праву<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-po-pedagogike.html": {
        "title": "Заказать курсовую по педагогике — от 14 000 ₽, ФГОС 2026",
        "old_h1": "<h1>Курсовая по педагогике<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую по&nbsp;педагогике<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-po-menedzhmentu.html": {
        "title": "Заказать курсовую по менеджменту — от 14 000 ₽, SWOT и KPI",
        "old_h1": "<h1>Курсовая по менеджменту<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую по&nbsp;менеджменту<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "kursovaya-po-informatike.html": {
        "title": "Заказать курсовую по информатике — от 14 000 ₽, БД и схемы",
        "old_h1": "<h1>Курсовая по информатике<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать курсовую по&nbsp;информатике<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "otchet-po-praktike.html": {
        "title": "Заказать отчёт по практике от 14 000 ₽ — дневник и правки",
        "old_h1": "<h1>Отчёт по практике<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать отчёт по&nbsp;практике<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "magisterskaya-dissertaciya.html": {
        "title": "Заказать магистерскую диссертацию — от 60 000 ₽ по этапам",
        "old_h1": "<h1>Магистерская диссертация<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Магистерская диссертация<br><em>По&nbsp;этапам, в&nbsp;твоём объёме.</em></h1>",
    },
    "kandidatskaya-dissertaciya.html": {
        "title": "Кандидатская диссертация на заказ — от 200 000 ₽ по этапам",
        "old_h1": "<h1>Кандидатская диссертация<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Кандидатская диссертация<br><em>По&nbsp;этапам, в&nbsp;твоём объёме.</em></h1>",
    },
    "nauchnaya-statya.html": {
        "title": "Заказать научную статью РИНЦ и ВАК — от 9 000 ₽, IMRAD",
        "old_h1": "<h1>Научная статья<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать научную статью<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
    "referat.html": {
        "title": "Заказать реферат от 2 500 ₽ — источники и ГОСТ за 3–7 дней",
        "old_h1": "<h1>Реферат<br><em>В твоём объёме.</em></h1>",
        "new_h1": "<h1>Заказать реферат<br><em>В&nbsp;твоём объёме.</em></h1>",
    },
}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_once(text: str, old: str, new: str, label: str) -> str:
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}"
    return text.replace(old, new, 1)


def patch_meta(html: str, title: str, desc: str | None) -> str:
    out = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1, flags=re.S)
    for attr in ('property="og:title"', 'name="twitter:title"'):
        out = re.sub(rf'<meta\s+{attr}\s+content="[^"]*"\s*/?>', f'<meta {attr} content="{title}">', out, count=1)
    if desc is not None:
        out = re.sub(r'<meta\s+name="description"\s+content="[^"]*"\s*/?>', f'<meta name="description" content="{desc}">', out, count=1)
        for attr in ('property="og:description"', 'name="twitter:description"'):
            out = re.sub(rf'<meta\s+{attr}\s+content="[^"]*"\s*/?>', f'<meta {attr} content="{desc}">', out, count=1)
    return out


def main() -> None:
    assert PARENT.is_dir(), f"Missing parent release: {PARENT}"
    changed: dict[str, bytes] = {}

    for fn, spec in PAGE_UPGRADES.items():
        html = (PARENT / fn).read_text(encoding="utf-8")
        html = patch_meta(html, spec["title"], spec.get("description"))
        if "old_h1" in spec:
            html = replace_once(html, spec["old_h1"], spec["new_h1"], f"{fn} H1")
        if fn == "index.html":
            old_li = '    <li><a href="komissiya-0.html#rehearsal">Тренажёр вопросов к защите</a></li>\n  </ul>'
            new_li = (
                '    <li><a href="dorabotka-vkr.html">Доработка ВКР и диплома</a></li>\n'
                '    <li><a href="dorabotka-kursovoy.html">Доработка курсовой работы</a></li>\n'
                '    <li><a href="preddiplomnaya-praktika.html">Преддипломная практика под ВКР</a></li>\n'
                '    <li><a href="podgotovka-k-zashchite-vkr.html">Подготовка к защите ВКР</a></li>\n'
                '    <li><a href="komissiya-0.html#rehearsal">Тренажёр вопросов к защите</a></li>\n  </ul>'
            )
            html = replace_once(html, old_li, new_li, "index.html hv-catalog add 4 commercial pages")
        assert html.count("</body>") == 1 and RIBBON not in html
        changed[fn] = html.encode("utf-8")

    # Micro-typography polishes from release302 critic
    gr = (PARENT / "guide-rinc-statya.html").read_text(encoding="utf-8")
    assert gr.count("e-mail:") >= 2
    gr = gr.replace("e-mail:", "e&#8209;mail:")
    changed["guide-rinc-statya.html"] = gr.encode("utf-8")

    dv = (PARENT / "dorabotka-vkr.html").read_text(encoding="utf-8")
    dv = dv.replace("60–90&nbsp;страниц", "60&#8288;–&#8288;90&nbsp;страниц")
    changed["dorabotka-vkr.html"] = dv.encode("utf-8")

    dk = (PARENT / "dorabotka-kursovoy.html").read_text(encoding="utf-8")
    dk = dk.replace("25–40&nbsp;страниц", "25&#8288;–&#8288;40&nbsp;страниц")
    changed["dorabotka-kursovoy.html"] = dk.encode("utf-8")

    # Pack payload.tar.gz & plan.json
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
        "workstream": "december-head-intent-20261206",
        "stats": {"pages_upgraded": len(PAGE_UPGRADES), "typography_polishes": 3},
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILD OK -> release303-head-intent-{tag[:8]} ({len(changed)} files)")


if __name__ == "__main__":
    main()
