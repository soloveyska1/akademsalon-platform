(() => {
  'use strict';

  const STORAGE_KEY = 'salon_ai_risk_v1';

  const WORK_NORMS = {
    kursovaya: { label: 'Курсовая работа', orig: '60–70%', citeMax: 'до 20–25%', note: 'Обычно проверяют по базовым модулям вуза; важны живые ссылки на свежую литературу 2021–2026 гг.' },
    vkr: { label: 'ВКР бакалавра', orig: '65–75%', citeMax: 'до 20–25%', note: 'В большинстве вузов включён модуль «Сгенерированный текст» (ИИ) и проверка перефразирований.' },
    magister: { label: 'Магистерская', orig: '75–85%', citeMax: 'до 15–20%', note: 'Повышенные требования к авторской аналитике, новизне, ссылкам на англоязычные и рецензируемые статьи.' },
    statya: { label: 'Статья РИНЦ / ВАК', orig: '75–85%', citeMax: 'до 15%', note: 'Редакции журналов проверяют текст до рецензирования и отклоняют статьи с шаблонным введением.' }
  };

  const AI_CLICHES = [
    { re: /в современном мире/gi, tip: 'назови конкретный период (например, «в 2023–2026 гг.») и отрасль' },
    { re: /на сегодняшний день/gi, tip: 'замени на точную дату, год или «по данным за 2025 год»' },
    { re: /играет ключевую роль/gi, tip: 'объясни конкретно, на какой показатель и как именно влияет фактор' },
    { re: /является неотъемлемой частью/gi, tip: 'убери штамп и назови конкретную функцию элемента в системе' },
    { re: /носит многогранный характер/gi, tip: 'перечисли 2–3 реальных аспекта вместо общей формулы' },
    { re: /следует отметить,?\s+что/gi, tip: 'начни предложение сразу с факта или вывода' },
    { re: /важно отметить,?\s+что/gi, tip: 'удали вводный «костыль» — важная мысль заметна без ярлыка' },
    { re: /стоит подчеркнуть,?\s+что/gi, tip: 'перейди сразу к сути утверждения с опорой на цифру или источник' },
    { re: /нельзя не отметить/gi, tip: 'убери двойное отрицание и назови сам факт' },
    { re: /в заключение стоит отметить/gi, tip: 'замени на прямой итог: «По результатам расчёта установлено, что...»' },
    { re: /подводя итог вышесказанному/gi, tip: 'назови конкретный вывод главы вместо шаблонного мостика' },
    { re: /в рамках данного исследования/gi, tip: 'сократи до «в работе» или убери, если контекст уже ясен' },
    { re: /в условиях стремительн[а-яё]+\s+[а-яё]+/gi, tip: 'конкретизируй рыночное или нормативное изменение' },
    { re: /динамично развивающ[а-яё]+/gi, tip: 'подкрепи темп роста цифрой (напр., «+14 % за год»)' },
    { re: /комплексн[а-яё]+\s+подход[а-яё]*/gi, tip: 'укажи, какие именно 2–3 метода или меры объединены' },
    { re: /данный феномен/gi, tip: 'повтори точный термин своей специальности' },
    { re: /оказывает значительное влияние/gi, tip: 'замени на измеримый эффект или направление связи' },
    { re: /способствует повышению эффективности/gi, tip: 'укажи, что именно снизится или вырастет (сроки, издержки, доля)' },
    { re: /таким образом,?\s+можно сделать вывод/gi, tip: 'сократи до «следовательно, ...» с опорой на расчёт' },
    { re: /с одной стороны[\s\S]{0,90}с другой стороны/gi, tip: 'частая симметричная связка нейросети — разнеси аргументы по смыслу' },
    { re: /не вызывает сомнений/gi, tip: 'в академическом тексте тезис доказывают ссылкой, а не уверенным тоном' },
    { re: /особую актуальность приобретает/gi, tip: 'приведи конкретную статистику или изменение закона, создающее проблему' },
    { re: /в данной статье|в данном разделе/gi, tip: 'сократи до «ниже рассмотрены...» или «в параграфе...»' }
  ];

  const ARTIFACT_RULES = [
    { re: /\*\*[^*\n]{2,120}\*\*/g, name: 'Markdown **жирный**', tip: 'удали звёздочки — при копировании из чат-бота они выдают сырую вставку' },
    { re: /(?:^|\n)\s*#{1,4}\s+[^\n]+/g, name: 'Markdown-заголовок ###', tip: 'замени решётки на стили заголовков Word (Заголовок 1 / 2)' },
    { re: /"[^"\n]{2,100}"/g, name: 'Прямые кавычки "..."', tip: 'замени на русские кавычки-«ёлочки» (убираются кнопкой очистки ниже)' },
    { re: /\[(?:вставить|указать|ссылка|источник|год|данные|\.\.\.)[^\]]*\]/gi, name: 'Незаполненная заглушка [...]', tip: 'подставь реальную цифру или ссылку на источник' },
    { re: /\b20XX\b|\bXXXX\b/gi, name: 'Заглушка года 20XX', tip: 'укажи фактический год из отчётности или источника' }
  ];

  const BUREAU_RE = /(?<![а-яёa-z])[а-яё]{5,}(?:ование|ение|ание|ствование|изация|ость)(?:[ауеомях]|ями|ами)?(?![а-яёa-z])/gi;
  const BUREAU_EXCEPT = new Set(['исследование', 'исследования', 'исследовании', 'управление', 'управления', 'образование', 'образования', 'решение', 'решения', 'значение', 'значения', 'изменение', 'изменения', 'направление', 'направления', 'предложение', 'предложения', 'требование', 'требования', 'содержание', 'содержания', 'введение', 'введения', 'заключение', 'заключения', 'приложение', 'приложения', 'население', 'положение', 'отношение', 'отношения', 'деятельность', 'деятельности', 'эффективность', 'эффективности', 'стоимость', 'стоимости', 'возможность', 'возможности', 'необходимость', 'особенность', 'особенности']);

  const CHECKLIST_ITEMS = [
    'Все источники из текста действительно существуют и открываются в eLIBRARY, CyberLeninka или КонсультантПлюс.',
    'На каждую цифру, формулу и цитату стоит ссылка в квадратных скобках [1] или подстрочная сноска, и номер есть в списке литературы.',
    'Прямые дословные цитаты оформлены в «ёлочках» и не превышают 1–2 абзаца подряд (иначе система засчитает как заимствование).',
    'В файле нет «скрытых символов», белых букв, подмен кириллицы на латиницу (Антиплагиат.ВУЗ помечает это знаком «Подозрительный документ»).',
    'Удалены артефакты чат-ботов: звёздочки **, решётки ###, маркеры «—» вместо отступов и пустые вводные абзацы.',
    'Практическая глава содержит реальные таблицы, расчёты или эмпирику по базе исследования, а не общие рассуждения.',
    'Терминология едина по всей работе — нет переводных калек из англоязычной литературы и резкой смены стиля между главами.',
    'Перед отправкой на кафедру проверена итоговая версия файла в PDF/DOCX: объём, сноски и оглавление совпадают.'
  ];

  const SAMPLE_AI_TEXT = `### 1.1. Теоретические основы цифровой трансформации

В современном мире цифровая трансформация **играет ключевую роль** в развитии малого и среднего бизнеса. На сегодняшний день внедрение аналитических систем является неотъемлемой частью управления предприятием в условиях стремительной цифровизации экономики.

Следует отметить, что данный феномен носит многогранный характер и оказывает значительное влияние на операционную устойчивость компании. С одной стороны, автоматизация способствует повышению эффективности бизнес-процессов, а с другой стороны, требует комплексного подхода к обеспечению функционирования и совершенствованию регулирования внутренней инфраструктуры.

Важно отметить, что в рамках данного исследования особую актуальность приобретает оценка "цифровой зрелости" торговых сетей за [указать период] год. В заключение стоит отметить, что рассмотренные тенденции не вызывают сомнений и открывают широкие перспективы для дальнейшего развития.`;

  const els = {
    segBtns: Array.from(document.querySelectorAll('[data-ai-type]')),
    input: document.getElementById('ai-input'),
    counter: document.getElementById('ai-counter'),
    btnSample: document.getElementById('ai-btn-sample'),
    btnClear: document.getElementById('ai-btn-clear'),
    signalsList: document.getElementById('ai-signals-list'),
    tabBtns: Array.from(document.querySelectorAll('[data-ai-tab]')),
    metaLine: document.getElementById('ai-meta-line'),
    panelAnalyze: document.getElementById('ai-panel-analyze'),
    panelChecklist: document.getElementById('ai-panel-checklist'),
    verdict: document.getElementById('ai-verdict'),
    verdictTitle: document.getElementById('ai-verdict-title'),
    verdictScore: document.getElementById('ai-verdict-score'),
    verdictNote: document.getElementById('ai-verdict-note'),
    previewText: document.getElementById('ai-preview-text'),
    fixesWrap: document.getElementById('ai-fixes-wrap'),
    fixesList: document.getElementById('ai-fixes-list'),
    origTitle: document.getElementById('ai-orig-title'),
    origRange: document.getElementById('ai-orig-range'),
    origNote: document.getElementById('ai-orig-note'),
    progFill: document.getElementById('ai-prog-fill'),
    checklistBox: document.getElementById('ai-checklist'),
    btnCopyReport: document.getElementById('ai-btn-copy-report'),
    btnCleanText: document.getElementById('ai-btn-clean'),
    status: document.getElementById('ai-status')
  };

  if (!els.input || !els.previewText) return;

  const state = {
    workType: 'vkr',
    text: '',
    activeTab: 'analyze',
    checks: CHECKLIST_ITEMS.map(() => false)
  };

  function esc(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function showStatus(msg) {
    if (!els.status) return;
    els.status.textContent = msg;
    clearTimeout(showStatus._t);
    showStatus._t = setTimeout(() => {
      if (els.status.textContent === msg) els.status.textContent = '';
    }, 4500);
  }

  function formatInt(n) {
    return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00A0');
  }

  function analyze(rawText) {
    const text = String(rawText || '');
    const words = text.match(/[А-ЯЁа-яёA-Za-z0-9-]+/g) || [];
    const wordCount = words.length;
    const sentences = text
      .split(/[.!?]+(?:\s+|$)/)
      .map((s) => s.trim())
      .filter((s) => (s.match(/[А-ЯЁа-яёA-Za-z0-9]+/g) || []).length >= 3);

    // Burstiness (std dev / mean of sentence lengths)
    let avgSent = 0;
    let burstiness = 0;
    if (sentences.length >= 2) {
      const lens = sentences.map((s) => (s.match(/[А-ЯЁа-яёA-Za-z0-9-]+/g) || []).length);
      avgSent = lens.reduce((a, b) => a + b, 0) / lens.length;
      const variance = lens.reduce((a, b) => a + Math.pow(b - avgSent, 2), 0) / lens.length;
      burstiness = avgSent > 0 ? Math.sqrt(variance) / avgSent : 0;
    }

    // Collect non-overlapping highlight spans
    const spans = [];
    const foundCliches = [];
    const foundArts = [];
    let bureauCount = 0;

    AI_CLICHES.forEach((rule) => {
      rule.re.lastIndex = 0;
      let m;
      while ((m = rule.re.exec(text)) !== null) {
        spans.push({ start: m.index, end: m.index + m[0].length, kind: 'cliche', match: m[0], tip: rule.tip });
        foundCliches.push({ match: m[0], tip: rule.tip });
      }
    });

    ARTIFACT_RULES.forEach((rule) => {
      rule.re.lastIndex = 0;
      let m;
      while ((m = rule.re.exec(text)) !== null) {
        spans.push({ start: m.index, end: m.index + m[0].length, kind: 'art', match: m[0], tip: rule.tip, name: rule.name });
        foundArts.push({ match: m[0], name: rule.name, tip: rule.tip });
      }
    });

    BUREAU_RE.lastIndex = 0;
    let bm;
    while ((bm = BUREAU_RE.exec(text)) !== null) {
      const low = bm[0].toLowerCase();
      if (BUREAU_EXCEPT.has(low)) continue;
      bureauCount += 1;
      spans.push({ start: bm.index, end: bm.index + bm[0].length, kind: 'bureau', match: bm[0], tip: 'отглагольное существительное — при избытке лучше заменить активным глаголом' });
    }

    // In-text citations: [1], [12, с. 5], (Иванов, 2024)
    const citations = text.match(/\[\s*\d+(?:\s*[-–,]\s*(?:с\.\s*)?\d+)*\s*\]|\([А-ЯЁA-Z][а-яёa-z-]+,\s*20\d{2}\)/g) || [];
    const citeCount = citations.length;

    // Resolve overlapping spans (priority: art > cliche > bureau)
    const prio = { art: 3, cliche: 2, bureau: 1 };
    spans.sort((a, b) => a.start - b.start || prio[b.kind] - prio[a.kind] || (b.end - b.start) - (a.end - a.start));
    const merged = [];
    let lastEnd = 0;
    for (const sp of spans) {
      if (sp.start >= lastEnd) {
        merged.push(sp);
        lastEnd = sp.end;
      }
    }

    // Score risk (0..100, purely stylistic/structural indicator — NOT an official Antiplagiat score)
    const per100Cliche = wordCount > 0 ? (foundCliches.length / wordCount) * 100 : 0;
    const bureauPct = wordCount > 0 ? (bureauCount / wordCount) * 100 : 0;
    let riskPoints = 0;
    riskPoints += Math.min(48, foundCliches.length * 9);
    riskPoints += Math.min(28, foundArts.length * 10);
    if (bureauPct > 6) riskPoints += 12;
    else if (bureauPct > 3.5) riskPoints += 6;
    if (sentences.length >= 4 && burstiness < 0.25) riskPoints += 10;
    if (wordCount >= 40 && citeCount === 0) riskPoints += 10;
    riskPoints = Math.min(100, Math.round(riskPoints));

    let tier = 'ok';
    let tierTitle = 'Спокойный академический стиль';
    let tierNote = 'Явных шаблонных связок нейросетей и артефактов копирования не видно. Проверь источники и чек-лист перед загрузкой в систему вуза.';
    if (wordCount < 25) {
      tier = 'ok';
      tierTitle = 'Вставь фрагмент текста от 1–2 абзацев';
      tierNote = 'Для точного разбора ритма и штампов лучше вставить 150–1 500 слов (или нажми «Подставить пример» слева).';
    } else if (riskPoints >= 45) {
      tier = 'over';
      tierTitle = 'Высокая концентрация маркеров ИИ и штампов';
      tierNote = 'Такой фрагмент бросается в глаза и научному руководителю, и модулю ИИ. Убери выделенные связки, почисти разметку и добавь конкретные цифры со ссылками.';
    } else if (riskPoints >= 20) {
      tier = 'warn';
      tierTitle = 'Есть шаблонные связки — нужна вычитка';
      tierNote = 'Основа читаемая, но встречаются характерные клише или нехватка ссылок. Пройдись по списку замен ниже за 10–15 минут.';
    }

    return {
      text,
      wordCount,
      sentCount: sentences.length,
      avgSent,
      burstiness,
      foundCliches,
      foundArts,
      bureauCount,
      bureauPct,
      citeCount,
      per100Cliche,
      merged,
      riskPoints,
      tier,
      tierTitle,
      tierNote
    };
  }

  function renderHighlighted(text, spans) {
    if (!text.trim()) {
      return '<span style="color:var(--t-muted)">Здесь появится твой текст с мягкой подсветкой шаблонных связок, артефактов чат-бота и канцелярита.</span>';
    }
    let out = '';
    let pos = 0;
    for (const sp of spans) {
      if (sp.start > pos) out += esc(text.slice(pos, sp.start));
      out += `<mark class="ai-mark ai-mark--${sp.kind}" title="${esc(sp.tip)}">${esc(text.slice(sp.start, sp.end))}</mark>`;
      pos = sp.end;
    }
    if (pos < text.length) out += esc(text.slice(pos));
    return out;
  }

  function render() {
    const res = analyze(state.text);
    const norm = WORK_NORMS[state.workType] || WORK_NORMS.vkr;

    // Counter
    els.counter.textContent = `${formatInt(state.text.length)} / 15\u00A0000\u00A0зн. · ${formatInt(res.wordCount)}\u00A0слов · ${res.sentCount}\u00A0предл.`;

    // Left signals ledger
    const clicheCls = res.foundCliches.length >= 4 ? 'is-over' : res.foundCliches.length >= 1 ? 'is-warn' : 'is-ok';
    const artCls = res.foundArts.length >= 2 ? 'is-over' : res.foundArts.length === 1 ? 'is-warn' : 'is-ok';
    const rhythmUniform = res.sentCount >= 4 && res.burstiness < 0.25;
    const rhythmCls = (res.bureauPct > 6 || rhythmUniform) ? 'is-warn' : 'is-ok';
    const citeMissing = res.wordCount >= 40 && res.citeCount === 0;
    const citeCls = citeMissing ? 'is-warn' : 'is-ok';

    const rhythmText = res.sentCount < 2
      ? 'Недостаточно предложений для оценки ритма'
      : `Ср. длина ${res.avgSent.toFixed(1).replace('.', ',')} сл. · разброс ${Math.round(res.burstiness * 100)}% · канцелярит ${res.bureauPct.toFixed(1).replace('.', ',')}%`;

    els.signalsList.innerHTML = `
      <li class="ai-signal-row">
        <span class="ai-signal-num">01</span>
        <div class="ai-signal-body">
          <strong>Шаблонные связки нейросетей</strong>
          <span>${res.foundCliches.length ? 'Найдены характерные общие клише («в современном мире», «играет ключевую роль» и др.)' : 'Характерных LLM-клише в фрагменте не обнаружено'}</span>
        </div>
        <span class="ai-signal-val ${clicheCls}">${res.foundCliches.length}\u00A0шт.</span>
      </li>
      <li class="ai-signal-row">
        <span class="ai-signal-num">02</span>
        <div class="ai-signal-body">
          <strong>Артефакты копирования из чат-бота</strong>
          <span>${res.foundArts.length ? 'В тексте остались **звёздочки**, ###, прямые кавычки или заглушки [...]' : 'Разметки Markdown и незаполненных заглушек нет'}</span>
        </div>
        <span class="ai-signal-val ${artCls}">${res.foundArts.length}\u00A0шт.</span>
      </li>
      <li class="ai-signal-row">
        <span class="ai-signal-num">03</span>
        <div class="ai-signal-body">
          <strong>Ритм фраз и канцелярит</strong>
          <span>${esc(rhythmText)}</span>
        </div>
        <span class="ai-signal-val ${rhythmCls}">${rhythmUniform ? 'Ровный' : res.bureauPct > 6 ? 'Тяжёлый' : 'Норма'}</span>
      </li>
      <li class="ai-signal-row">
        <span class="ai-signal-num">04</span>
        <div class="ai-signal-body">
          <strong>Ссылки на источники в тексте</strong>
          <span>${citeMissing ? 'Во фрагменте нет сносок [1] или (Автор, год) — научрук спросит, откуда данные' : res.citeCount > 0 ? 'Внутритекстовые ссылки присутствуют — сверь их номера со списком литературы' : 'Вставь абзац с теорией или расчётами для проверки ссылок'}</span>
        </div>
        <span class="ai-signal-val ${citeCls}">${res.citeCount}\u00A0шт.</span>
      </li>
    `;

    // Verdict banner
    els.verdict.className = `ai-verdict is-${res.tier}`;
    els.verdictTitle.textContent = res.tierTitle;
    els.verdictScore.textContent = res.wordCount >= 25 ? `Индекс маркеров: ${res.riskPoints} / 100` : 'Готов к проверке';
    els.verdictNote.textContent = res.tierNote;

    // Highlighted preview
    els.previewText.innerHTML = renderHighlighted(state.text, res.merged);

    // Concrete replacement tips (deduped, up to 6 items)
    const uniqueFixes = [];
    const seen = new Set();
    for (const item of [...res.foundArts, ...res.foundCliches]) {
      const k = (item.name || item.match).toLowerCase();
      if (seen.has(k)) continue;
      seen.add(k);
      uniqueFixes.push(item);
      if (uniqueFixes.length >= 6) break;
    }

    if (uniqueFixes.length) {
      els.fixesWrap.hidden = false;
      els.fixesList.innerHTML = uniqueFixes.map((it) => {
        const cleanMatch = it.match.trim().replace(/\s+/g, ' ');
        const clipped = cleanMatch.length > 32
          ? cleanMatch.slice(0, 32).replace(/\s+\S*$/, '') + '…'
          : cleanMatch;
        const label = it.name ? `${it.name} («${clipped}»)` : `«${clipped}»`;
        return `<li><span class="ai-fix-bad">${esc(label)}</span> — <span class="ai-fix-hint">${esc(it.tip)}</span></li>`;
      }).join('');
    } else {
      els.fixesWrap.hidden = true;
      els.fixesList.innerHTML = '';
    }

    // Checklist tab
    const doneCount = state.checks.filter(Boolean).length;
    const pct = Math.round((doneCount / CHECKLIST_ITEMS.length) * 100);
    els.origTitle.textContent = `${norm.label}: ориентир оригинальности ${norm.orig}`;
    els.origRange.textContent = `Цитирование ${norm.citeMax} · закрыто ${doneCount} из ${CHECKLIST_ITEMS.length}`;
    els.origNote.textContent = norm.note;
    els.progFill.style.width = `${pct}%`;

    els.checklistBox.innerHTML = CHECKLIST_ITEMS.map((txt, idx) => {
      const checked = state.checks[idx];
      return `<li><label class="ai-chk-label${checked ? ' is-done' : ''}"><input type="checkbox" data-ai-chk="${idx}"${checked ? ' checked' : ''}><span>${esc(txt)}</span></label></li>`;
    }).join('');

    // Context-aware meta line
    state._analyzeMeta = res.wordCount >= 25
      ? `Маркеров: ${res.foundCliches.length + res.foundArts.length} · Индекс ${res.riskPoints}/100`
      : 'Локальный разбор · 0 байт на сервер';
    state._checklistMeta = `Чек-лист: ${doneCount} из ${CHECKLIST_ITEMS.length} · ${norm.orig}`;
    syncMeta();
  }

  function syncMeta() {
    if (!els.metaLine) return;
    els.metaLine.textContent = state.activeTab === 'checklist' ? (state._checklistMeta || '') : (state._analyzeMeta || '');
  }

  function setTab(tab) {
    state.activeTab = tab;
    els.tabBtns.forEach((b) => b.setAttribute('aria-selected', b.dataset.aiTab === tab ? 'true' : 'false'));
    if (els.panelAnalyze) els.panelAnalyze.hidden = tab !== 'analyze';
    if (els.panelChecklist) els.panelChecklist.hidden = tab !== 'checklist';
    syncMeta();
  }

  function cleanChatArtifacts() {
    if (!state.text.trim()) {
      showStatus('Сначала вставь текст для очистки.');
      return;
    }
    let cleaned = state.text
      .replace(/(?:^|\n)\s*#{1,6}\s+/g, (m) => m.startsWith('\n') ? '\n' : '')
      .replace(/\*\*([^*\n]+)\*\*/g, '$1')
      .replace(/__([^_\n]+)__/g, '$1')
      .replace(/"([^"\n]+)"/g, '«$1»')
      .replace(/[ \t]{2,}/g, ' ')
      .replace(/\n{3,}/g, '\n\n')
      .trim();
    if (cleaned === state.text.trim()) {
      showStatus('Артефактов Markdown и прямых кавычек в тексте не найдено.');
      return;
    }
    state.text = cleaned;
    els.input.value = cleaned;
    render();
    saveState();
    showStatus('Очистили **звёздочки**, решётки ### и заменили прямые кавычки на «ёлочки».');
  }

  async function copyReport() {
    const res = analyze(state.text);
    const norm = WORK_NORMS[state.workType] || WORK_NORMS.vkr;
    const lines = [
      `РАЗБОР ТЕКСТА ПЕРЕД АНТИПЛАГИАТОМ (${norm.label.toUpperCase()})`,
      `Объём фрагмента: ${res.wordCount} слов (${res.sentCount} предл.) · Индекс маркеров: ${res.riskPoints}/100`,
      `Ориентир оригинальности: ${norm.orig} · Цитирование: ${norm.citeMax}`,
      '',
      `1. Шаблонные связки ИИ: ${res.foundCliches.length} шт.`,
      `2. Артефакты разметки/кавычек: ${res.foundArts.length} шт.`,
      `3. Канцелярит: ${res.bureauCount} слов (${res.bureauPct.toFixed(1)}%) · разброс длины фраз: ${Math.round(res.burstiness * 100)}%`,
      `4. Внутритекстовые ссылки [1]: ${res.citeCount} шт.`,
      ''
    ];
    if (res.foundCliches.length || res.foundArts.length) {
      lines.push('Что поправить в первую очередь:');
      const seen = new Set();
      [...res.foundArts, ...res.foundCliches].forEach((it) => {
        const k = (it.name || it.match).toLowerCase();
        if (seen.has(k)) return;
        seen.add(k);
        lines.push(`— «${it.match}»: ${it.tip}`);
      });
    } else {
      lines.push('Явных клише и артефактов разметки не найдено.');
    }
    const report = lines.join('\n');
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(report);
      } else {
        const ta = document.createElement('textarea');
        ta.value = report;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }
      showStatus('Отчёт с перечнем правок скопирован в буфер обмена.');
    } catch {
      showStatus('Не удалось скопировать автоматически.');
    }
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        workType: state.workType,
        text: state.text.slice(0, 15000),
        checks: state.checks
      }));
    } catch {}
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return false;
      const saved = JSON.parse(raw);
      if (saved && WORK_NORMS[saved.workType]) {
        state.workType = saved.workType;
        if (typeof saved.text === 'string') state.text = saved.text;
        if (Array.isArray(saved.checks) && saved.checks.length === CHECKLIST_ITEMS.length) {
          state.checks = saved.checks.map(Boolean);
        }
        return true;
      }
    } catch {}
    return false;
  }

  // Wiring
  els.segBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const next = btn.dataset.aiType;
      if (!WORK_NORMS[next]) return;
      state.workType = next;
      els.segBtns.forEach((b) => b.setAttribute('aria-pressed', b.dataset.aiType === next ? 'true' : 'false'));
      render();
      saveState();
    });
  });

  els.input.addEventListener('input', () => {
    state.text = els.input.value;
    render();
    saveState();
  });

  els.tabBtns.forEach((b) => b.addEventListener('click', () => setTab(b.dataset.aiTab)));

  if (els.checklistBox) {
    els.checklistBox.addEventListener('change', (e) => {
      const inp = e.target.closest('[data-ai-chk]');
      if (!inp) return;
      const idx = Number(inp.dataset.aiChk);
      if (Number.isInteger(idx) && idx >= 0 && idx < state.checks.length) {
        state.checks[idx] = inp.checked;
        render();
        saveState();
      }
    });
  }

  if (els.btnSample) {
    els.btnSample.addEventListener('click', () => {
      state.text = SAMPLE_AI_TEXT;
      els.input.value = SAMPLE_AI_TEXT;
      setTab('analyze');
      render();
      saveState();
      showStatus('Подставлен демонстрационный фрагмент с типичными маркерами нейросети.');
    });
  }

  if (els.btnClear) {
    els.btnClear.addEventListener('click', () => {
      state.text = '';
      els.input.value = '';
      render();
      saveState();
      showStatus('Поле очищено.');
    });
  }

  if (els.btnCopyReport) els.btnCopyReport.addEventListener('click', copyReport);
  if (els.btnCleanText) els.btnCleanText.addEventListener('click', cleanChatArtifacts);

  // Init with rich sample on first visit so visitor immediately sees highlighted intelligence
  if (!loadState()) {
    state.text = SAMPLE_AI_TEXT;
  }
  els.segBtns.forEach((b) => b.setAttribute('aria-pressed', b.dataset.aiType === state.workType ? 'true' : 'false'));
  els.input.value = state.text;
  setTab('analyze');
  render();
})();
