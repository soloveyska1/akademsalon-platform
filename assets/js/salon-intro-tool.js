(() => {
  'use strict';

  const STORAGE_KEY = 'salon_intro_builder_v1';

  const WORK_TYPES = {
    kursovaya: {
      id: 'kursovaya',
      label: 'Курсовая работа',
      docTitle: 'курсовой работы',
      docNom: 'Курсовая работа',
      defaultPages: 30,
      minPages: 20,
      maxPages: 50,
      chapters: 2,
      defaultHypo: false,
      sourcesRange: [20, 25],
      shares: { intro: 0.08, ch1: 0.42, ch2: 0.42, ch3: 0, outro: 0.08 },
      chTitles: [
        'Теоретические основы исследования проблемы',
        'Анализ состояния и направления совершенствования'
      ],
      chNotes: [
        '2–3 параграфа: понятия, классификации, нормативная и теоретическая база',
        '2–3 параграфа: эмпирический анализ, расчёты и прикладные предложения'
      ]
    },
    vkr: {
      id: 'vkr',
      label: 'ВКР бакалавра',
      docTitle: 'выпускной квалификационной работы',
      docNom: 'Выпускная квалификационная работа',
      defaultPages: 65,
      minPages: 50,
      maxPages: 95,
      chapters: 3,
      defaultHypo: true,
      sourcesRange: [40, 55],
      shares: { intro: 0.08, ch1: 0.30, ch2: 0.35, ch3: 0.20, outro: 0.07 },
      chTitles: [
        'Теоретические и методические основы исследования',
        'Анализ текущего состояния на базе исследования',
        'Разработка рекомендаций и оценка их эффективности'
      ],
      chNotes: [
        '2–3 параграфа: обзор подходов, нормативная рамка, методика оценки',
        '2–3 параграфа: характеристика базы, диагностика, выявленные проблемы',
        '2 параграфа: конкретные мероприятия, расчёт эффекта и рисков'
      ]
    },
    magister: {
      id: 'magister',
      label: 'Магистерская диссертация',
      docTitle: 'магистерской диссертации',
      docNom: 'Магистерская диссертация',
      defaultPages: 85,
      minPages: 70,
      maxPages: 120,
      chapters: 3,
      defaultHypo: true,
      sourcesRange: [60, 80],
      shares: { intro: 0.09, ch1: 0.28, ch2: 0.33, ch3: 0.23, outro: 0.07 },
      chTitles: [
        'Теоретико-методологические основания исследования',
        'Эмпирический анализ и верификация модели',
        'Авторская методика и апробация результатов'
      ],
      chNotes: [
        '3 параграфа: отечественные и зарубежные концепции, пробелы в науке',
        '2–3 параграфа: методология, выборка, статистический или сравнительный анализ',
        '2–3 параграфа: авторская модель, апробация и научно-практическая новизна'
      ]
    },
    referat: {
      id: 'referat',
      label: 'Реферат / проект',
      docTitle: 'учебной работы',
      docNom: 'Реферат',
      defaultPages: 18,
      minPages: 12,
      maxPages: 30,
      chapters: 2,
      defaultHypo: false,
      sourcesRange: [10, 15],
      shares: { intro: 0.10, ch1: 0.42, ch2: 0.38, ch3: 0, outro: 0.10 },
      chTitles: [
        'История вопроса и ключевые понятия',
        'Современная практика и основные тенденции'
      ],
      chNotes: [
        '1–2 параграфа: определения, подходы, обзор ключевых публикаций',
        '1–2 параграфа: примеры, сравнение кейсов и актуальные выводы'
      ]
    }
  };

  const METHODS_LIST = [
    { id: 'lit', label: 'анализ научной литературы' },
    { id: 'comp', label: 'сравнительный анализ' },
    { id: 'stat', label: 'статистический анализ' },
    { id: 'survey', label: 'анкетирование и опрос' },
    { id: 'case', label: 'кейс-метод' },
    { id: 'legal', label: 'формально-юридический анализ' },
    { id: 'model', label: 'моделирование' },
    { id: 'exp', label: 'экспериментальная проверка' }
  ];

  const DISCIPLINES = {
    economics: {
      label: 'Экономика и финансы',
      topic: 'Совершенствование управления оборотным капиталом торгового предприятия',
      base: 'финансовая отчётность ООО «Вектор-Трейд» за 2023–2025 гг.',
      obj: 'финансово-хозяйственная деятельность торгового предприятия ООО «Вектор-Трейд»',
      subj: 'система управления оборотным капиталом торгового предприятия',
      goal: 'разработка научно обоснованных рекомендаций по повышению эффективности управления оборотным капиталом ООО «Вектор-Трейд»',
      tasks: [
        'изучить теоретические основы и показатели эффективности использования оборотного капитала;',
        'провести финансовый анализ состава, структуры и оборачиваемости оборотных средств ООО «Вектор-Трейд» за 2023–2025 гг.;',
        'выявить узкие места в управлении дебиторской задолженностью и товарными запасами;',
        'разработать систему мер по оптимизации оборотного капитала и оценить экономический эффект их внедрения.'
      ],
      hypo: 'внедрение дифференцированной кредитной политики и ABC/XYZ-управления запасами позволит сократить финансовый цикл предприятия не менее чем на 12–15 % без снижения объёма выручки',
      novelty: 'уточнена методика экспресс-оценки резервов высвобождения оборотных средств для средних торговых компаний в условиях высокой ключевой ставки',
      methods: ['lit', 'comp', 'stat', 'model']
    },
    law: {
      label: 'Юриспруденция',
      topic: 'Правовое регулирование защиты прав потребителей при дистанционной торговле в Российской Федерации',
      base: 'нормы ГК РФ, Закона РФ № 2300-1 и судебная практика РФ за 2023–2026 гг.',
      obj: 'общественные отношения, складывающиеся в сфере дистанционной розничной купли-продажи товаров через цифровые площадки',
      subj: 'правовое регулирование дистанционной торговли и практика защиты прав потребителей в РФ',
      goal: 'выявление пробелов правового регулирования дистанционной торговли и формулирование предложений по совершенствованию законодательства РФ',
      tasks: [
        'раскрыть правовую природу и признаки договора дистанционной купли-продажи;',
        'проанализировать статус маркетплейсов и распределение ответственности перед потребителем;',
        'обобщить актуальную судебную практику по спорам о возврате товаров и ненадлежащей информации;',
        'сформулировать предложения по уточнению норм Закона РФ «О защите прав потребителей».'
      ],
      hypo: 'законодательное закрепление субсидиарной ответственности владельцев агрегаторов за недостоверные сведения о товаре снизит долю неразрешённых потребительских споров',
      novelty: 'систематизированы критерии разграничения ответственности продавца и цифрового агрегатора на основе судебных актов 2023–2026 гг.',
      methods: ['lit', 'legal', 'comp', 'case']
    },
    psychology: {
      label: 'Психология',
      topic: 'Взаимосвязь профессионального выгорания и копинг-стратегий у сотрудников IT-сферы',
      base: 'данные эмпирической выборки из 64 специалистов IT-компаний в возрасте 23–38 лет',
      obj: 'эмоциональное состояние и стрессоустойчивость специалистов сферы информационных технологий',
      subj: 'взаимосвязь уровня профессионального выгорания и предпочитаемых копинг-стратегий у сотрудников IT-сферы',
      goal: 'эмпирическое выявление связи между выраженностью синдрома выгорания и копинг-стратегиями для разработки программы психологической профилактики',
      tasks: [
        'обобщить отечественные и зарубежные подходы к изучению профессионального выгорания и совладающего поведения;',
        'подобрать диагностический инструментарий (MBI, опросник способов совладания Лазаруса) и сформировать выборку;',
        'провести эмпирическое исследование и статистическую проверку корреляционных связей (коэффициент Спирмена);',
        'разработать практические рекомендации по профилактике выгорания в удалённых командах.'
      ],
      hypo: 'сотрудники с преобладанием проблемно-ориентированных копинг-стратегий демонстрируют статистически значимо более низкий уровень эмоционального истощения',
      novelty: 'выявлены специфические предикторы выгорания у специалистов, работающих в гибридном и полностью удалённом формате',
      methods: ['lit', 'survey', 'stat', 'comp']
    },
    pedagogy: {
      label: 'Педагогика и логопедия',
      topic: 'Формирование связной монологической речи у детей старшего дошкольного возраста с ОНР III уровня',
      base: 'опытно-экспериментальные данные МБДОУ «Детский сад № 42» по группе из 20 дошкольников 5–6 лет',
      obj: 'процесс коррекционно-развивающей работы по развитию речи у детей старшего дошкольного возраста с общим недоразвитием речи',
      subj: 'система педагогических условий и приёмов наглядного моделирования в развитии связной речи у дошкольников с ОНР III уровня',
      goal: 'теоретическое обоснование и экспериментальная проверка эффективности системы упражнений с мнемотаблицами для развития связной речи',
      tasks: [
        'рассмотреть психолого-педагогические особенности становления связной речи у старших дошкольников с ОНР;',
        'провести констатирующую диагностику исходного уровня связной монологической речи воспитанников;',
        'разработать и апробировать цикл логопедических занятий с использованием мнемотехники;',
        'оценить динамику речевых показателей на контрольном этапе эксперимента.'
      ],
      hypo: 'системное применение мнемотаблиц и графических схем пересказа достоверно повышает связность и лексическую полноту высказываний у дошкольников с ОНР III уровня',
      novelty: 'адаптирована поэтапная матрица наглядных опор для подгрупповых логопедических занятий в соответствии с ФОП ДО',
      methods: ['lit', 'exp', 'stat', 'comp']
    },
    management: {
      label: 'Менеджмент и маркетинг',
      topic: 'Повышение эффективности цифровых каналов привлечения клиентов в сфере образовательных услуг',
      base: 'данные веб-аналитики и CRM онлайн-школы «Профиль» за 2024–2025 гг.',
      obj: 'система маркетинговых коммуникаций образовательной организации',
      subj: 'система оценки и оптимизации цифровых каналов привлечения и удержания слушателей',
      goal: 'разработка стратегии перераспределения маркетинговых каналов для снижения стоимости привлечения клиента (CAC) и роста конверсии',
      tasks: [
        'изучить современные модели воронки продаж и оценки эффективности digital-маркетинга;',
        'провести аудит текущих каналов трафика, конверсии и стоимости заявки онлайн-школы «Профиль»;',
        'определить точки потерь на этапах первого касания и прогрева аудитории;',
        'сформировать план оптимизации контент-маркетинга и рассчитать прогнозный ROMI.'
      ],
      hypo: 'комбинация органического контент-маркетинга и интерактивных лид-магнитов снизит среднюю стоимость целевой заявки на 20–25 % в горизонте двух кварталов',
      novelty: 'предложена прикладная модель оценки вклада бесплатных веб-инструментов в органическую конверсию на рынке EdTech',
      methods: ['lit', 'comp', 'stat', 'case']
    },
    it: {
      label: 'Информатика и IT',
      topic: 'Разработка веб-сервиса автоматизированного учёта заявок и контроля SLA для службы поддержки',
      base: 'данные IT-отдела производственной компании ООО «ТехноСфера»',
      obj: 'процесс обработки обращений пользователей и контроля сроков реакции в корпоративной службе поддержки',
      subj: 'архитектура и программная реализация веб-сервиса автоматизированного учёта заявок',
      goal: 'проектирование и разработка веб-приложения для автоматизации регистрации, эскалации и аналитики заявок с соблюдением SLA',
      tasks: [
        'проанализировать существующие решения класса Service Desk и сформулировать функциональные требования;',
        'спроектировать реляционную модель данных, REST API и ролевую модель доступа;',
        'реализовать серверную и клиентскую части веб-сервиса с автоматическим контролем сроков SLA;',
        'провести нагрузочное и функциональное тестирование разработанного решения.'
      ],
      hypo: 'автоматическая категоризация заявок и контроль таймеров SLA сократят среднее время первичной реакции службы поддержки не менее чем на 30 %',
      novelty: 'разработан легковесный модуль приоритизации инцидентов без зависимости от платных проприетарных платформ',
      methods: ['lit', 'comp', 'model', 'exp']
    },
    gmu: {
      label: 'ГМУ и социология',
      topic: 'Цифровизация предоставления муниципальных услуг как фактор повышения удовлетворённости граждан',
      base: 'отчёты администрации муниципального образования и открытые порталы за 2023–2025 гг.',
      obj: 'система предоставления государственных и муниципальных услуг на местном уровне',
      subj: 'организационно-управленческий механизм перевода муниципальных услуг в электронный формат',
      goal: 'оценка результативности цифровизации муниципальных услуг и разработка мер по устранению административных барьеров',
      tasks: [
        'изучить нормативно-правовые основы и показатели цифровой зрелости муниципальных органов власти;',
        'проанализировать долю электронных обращений и сроки оказания массовых социально значимых услуг;',
        'выявить ключевые барьеры при получении электронных услуг различными возрастными группами граждан;',
        'предложить организационные меры по упрощению регламентов и повышению качества обратной связи.'
      ],
      hypo: 'внедрение проактивных уведомлений и упрощение экранных форм заявлений повышают долю завершённых электронных обращений граждан',
      novelty: 'предложен сводный индекс доступности электронных муниципальных услуг с учётом цифровых навыков заявителей',
      methods: ['lit', 'legal', 'stat', 'survey']
    }
  };

  const els = {
    segBtns: Array.from(document.querySelectorAll('[data-iv-type]')),
    disc: document.getElementById('iv-disc'),
    topic: document.getElementById('iv-topic'),
    base: document.getElementById('iv-base'),
    pagesRange: document.getElementById('iv-pages-range'),
    pagesNum: document.getElementById('iv-pages-num'),
    hypoCheck: document.getElementById('iv-hypo-check'),
    obj: document.getElementById('iv-obj'),
    subj: document.getElementById('iv-subj'),
    goal: document.getElementById('iv-goal'),
    tasks: document.getElementById('iv-tasks'),
    hypoWrap: document.getElementById('iv-hypo-wrap'),
    hypo: document.getElementById('iv-hypo'),
    novelty: document.getElementById('iv-novelty'),
    methodsBox: document.getElementById('iv-methods'),
    btnAutoDerive: document.getElementById('iv-btn-derive'),
    btnSample: document.getElementById('iv-btn-sample'),
    btnClear: document.getElementById('iv-btn-clear'),
    tabBtns: Array.from(document.querySelectorAll('[data-iv-tab]')),
    panelIntro: document.getElementById('iv-panel-intro'),
    panelVolume: document.getElementById('iv-panel-volume'),
    sheet: document.getElementById('iv-sheet'),
    metaLine: document.getElementById('iv-meta-line'),
    stackBar: document.getElementById('iv-stack-bar'),
    stackLegend: document.getElementById('iv-stack-legend'),
    ledgerList: document.getElementById('iv-ledger-list'),
    summaryGrid: document.getElementById('iv-summary-grid'),
    btnDoc: document.getElementById('iv-btn-doc'),
    btnCopyIntro: document.getElementById('iv-btn-copy-intro'),
    btnCopyPlan: document.getElementById('iv-btn-copy-plan'),
    status: document.getElementById('iv-status')
  };

  if (!els.topic || !els.sheet) return;

  const state = {
    workType: 'vkr',
    disc: 'economics',
    topic: '',
    base: '',
    pages: 65,
    includeHypo: true,
    obj: '',
    subj: '',
    goal: '',
    tasks: '',
    hypo: '',
    novelty: '',
    methods: ['lit', 'comp', 'stat', 'model'],
    activeTab: 'intro'
  };

  function esc(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function cleanTopic(raw) {
    return String(raw || '').trim().replace(/[«»""]/g, '').replace(/\.+$/, '');
  }

  function lowerFirst(str) {
    const s = String(str || '').trim();
    if (!s) return '';
    if (/^[А-ЯЁA-Z]{2,}/.test(s)) return s;
    return s.charAt(0).toLowerCase() + s.slice(1);
  }

  function stripDot(str) {
    return String(str || '').trim().replace(/\.+$/, '');
  }

  function formatInt(n) {
    return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00A0');
  }

  function showStatus(msg) {
    if (!els.status) return;
    els.status.textContent = msg;
    clearTimeout(showStatus._t);
    showStatus._t = setTimeout(() => {
      if (els.status.textContent === msg) els.status.textContent = '';
    }, 4500);
  }

  function applySample(discKey, preserveWorkType) {
    const d = DISCIPLINES[discKey] || DISCIPLINES.economics;
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    state.disc = discKey;
    state.topic = d.topic;
    state.base = d.base;
    state.obj = d.obj;
    state.subj = d.subj;
    state.goal = d.goal;
    state.tasks = d.tasks.join('\n');
    state.hypo = d.hypo;
    state.novelty = d.novelty;
    state.methods = d.methods.slice();
    if (!preserveWorkType) {
      state.pages = wt.defaultPages;
      state.includeHypo = wt.defaultHypo;
    }
    syncInputsFromState();
    render();
    saveState();
  }

  function autoDeriveFromTopic() {
    const t = cleanTopic(state.topic);
    if (!t) {
      showStatus('Сначала введи тему работы — тогда подскажем объект, предмет и задачи.');
      els.topic.focus();
      return;
    }
    const basePart = state.base.trim() ? ` на примере ${stripDot(state.base)}` : '';
    const tLow = lowerFirst(t);
    const subjGuess = tLow.replace(/^(совершенствование|разработка|анализ|оценка|повышение|формирование|исследование|изучение|оптимизация|развитие)\s+/i, '');
    state.obj = `процессы и система отношений, связанные с темой «${t}»${basePart}`;
    state.subj = `${subjGuess || tLow} как предмет научно-практического анализа`;
    state.goal = `всесторонний анализ темы «${t}» и разработка обоснованных практических рекомендаций${basePart}`;
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const tasks = [
      `раскрыть теоретические основы и понятийный аппарат по проблеме «${tLow}»;`,
      `провести анализ текущего состояния изучаемого объекта${basePart} и выявить ключевые проблемы;`
    ];
    if (wt.chapters >= 3) {
      tasks.push('определить факторы влияния и систематизировать резервы развития;');
      tasks.push('разработать практические рекомендации и оценить ожидаемый эффект от их внедрения.');
    } else {
      tasks.push('сформулировать обоснованные выводы и направления совершенствования.');
    }
    state.tasks = tasks.join('\n');
    syncInputsFromState();
    render();
    saveState();
    showStatus('Объект, предмет, цель и задачи собраны по твоей теме — при необходимости подправь формулировки.');
  }

  function renderMethodsChips() {
    if (!els.methodsBox) return;
    els.methodsBox.innerHTML = METHODS_LIST.map((m) => {
      const active = state.methods.includes(m.id);
      return `<button type="button" class="iv-chip" data-iv-method="${m.id}" aria-pressed="${active ? 'true' : 'false'}">${esc(m.label)}</button>`;
    }).join('');
  }

  function syncInputsFromState() {
    els.segBtns.forEach((b) => {
      const active = b.dataset.ivType === state.workType;
      b.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    if (els.disc) els.disc.value = state.disc;
    els.topic.value = state.topic;
    els.base.value = state.base;
    els.pagesRange.min = String(wt.minPages);
    els.pagesRange.max = String(wt.maxPages);
    els.pagesRange.value = String(state.pages);
    els.pagesNum.min = String(wt.minPages);
    els.pagesNum.max = String(wt.maxPages);
    els.pagesNum.value = String(state.pages);
    els.hypoCheck.checked = Boolean(state.includeHypo);
    if (els.hypoWrap) els.hypoWrap.hidden = !state.includeHypo;
    els.obj.value = state.obj;
    els.subj.value = state.subj;
    els.goal.value = state.goal;
    els.tasks.value = state.tasks;
    els.hypo.value = state.hypo;
    els.novelty.value = state.novelty;
    renderMethodsChips();
  }

  function computeVolumePlan() {
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const total = Math.max(wt.minPages, Math.min(wt.maxPages, Number(state.pages) || wt.defaultPages));
    const introP = Math.max(2, Math.round(total * wt.shares.intro));
    const outroP = Math.max(2, Math.round(total * wt.shares.outro));
    const ch1P = Math.max(5, Math.round(total * wt.shares.ch1));
    let ch2P = Math.max(5, Math.round(total * wt.shares.ch2));
    let ch3P = wt.chapters >= 3 ? Math.max(4, total - introP - outroP - ch1P - ch2P) : 0;
    if (wt.chapters < 3) {
      ch2P = Math.max(5, total - introP - outroP - ch1P);
    }

    const rows = [
      {
        num: '01',
        cls: 'iv-seg-intro',
        short: 'Введение',
        title: 'Введение',
        note: 'Актуальность, объект, предмет, цель, задачи, методы, структура',
        pages: introP,
        pct: Math.round((introP / total) * 100)
      },
      {
        num: '02',
        cls: 'iv-seg-ch1',
        short: 'Глава 1',
        title: `Глава 1. ${wt.chTitles[0]}`,
        note: wt.chNotes[0],
        pages: ch1P,
        pct: Math.round((ch1P / total) * 100)
      },
      {
        num: '03',
        cls: 'iv-seg-ch2',
        short: 'Глава 2',
        title: `Глава 2. ${wt.chTitles[1]}`,
        note: wt.chNotes[1],
        pages: ch2P,
        pct: Math.round((ch2P / total) * 100)
      }
    ];
    if (wt.chapters >= 3) {
      rows.push({
        num: '04',
        cls: 'iv-seg-ch3',
        short: 'Глава 3',
        title: `Глава 3. ${wt.chTitles[2]}`,
        note: wt.chNotes[2],
        pages: ch3P,
        pct: Math.round((ch3P / total) * 100)
      });
    }
    rows.push({
      num: wt.chapters >= 3 ? '05' : '04',
      cls: 'iv-seg-outro',
      short: 'Заключение',
      title: 'Заключение',
      note: 'Выводы по каждой задаче из введения и итог достижения цели',
      pages: outroP,
      pct: Math.round((outroP / total) * 100)
    });

    const minSources = Math.round(wt.sourcesRange[0] + ((total - wt.minPages) / Math.max(1, wt.maxPages - wt.minPages)) * (wt.sourcesRange[1] - wt.sourcesRange[0]));
    const charsApprox = total * 1800;
    const wordsApprox = total * 255;

    return { total, rows, minSources, charsApprox, wordsApprox, introPages: introP, introPct: Math.round((introP / total) * 100), chapters: wt.chapters };
  }

  function buildIntroBlocks() {
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const vol = computeVolumePlan();
    const topicClean = cleanTopic(state.topic) || 'укажи тему исследования';
    const baseClean = stripDot(state.base);
    const objClean = stripDot(state.obj) || 'укажи объект исследования';
    const subjClean = stripDot(state.subj) || 'укажи предмет исследования';
    const goalClean = stripDot(state.goal) || `изучение проблемы «${topicClean}» и разработка практических рекомендаций`;
    const taskLines = String(state.tasks || '')
      .split('\n')
      .map((s) => s.trim().replace(/^[-•—–\d.)]+\s*/, '').replace(/[;.]$/, ''))
      .filter(Boolean);
    const methodsNames = METHODS_LIST.filter((m) => state.methods.includes(m.id)).map((m) => m.label);
    const methodsText = methodsNames.length ? methodsNames.join(', ') : 'анализ научной литературы, систематизация и обобщение данных';

    const blocks = [];
    blocks.push({
      lead: 'Актуальность темы исследования.',
      text: `Современные изменения в исследуемой области повышают практическую и научную значимость темы «${topicClean}». В условиях обновления методических подходов и нормативных требований возникает потребность в системном анализе накопленной практики и поиске обоснованных решений${baseClean ? ` (источник данных: ${lowerFirst(baseClean)})` : ''}. Этим обусловлен выбор темы настоящей ${wt.docTitle}.`
    });
    blocks.push({
      lead: 'Объект исследования',
      text: `— ${lowerFirst(objClean)}.`
    });
    blocks.push({
      lead: 'Предмет исследования',
      text: `— ${lowerFirst(subjClean)}.`
    });
    blocks.push({
      lead: 'Цель работы',
      text: `— ${lowerFirst(goalClean)}.`
    });
    blocks.push({
      lead: 'Для достижения поставленной цели в работе решаются следующие задачи:',
      list: taskLines.length ? taskLines : [
        'изучить теоретические и методические основы исследуемой проблемы',
        'провести анализ текущего состояния объекта исследования',
        'разработать обоснованные предложения и оценить их значимость'
      ]
    });
    blocks.push({
      lead: 'Методы исследования.',
      text: `При выполнении работы использованы следующие методы: ${methodsText}.`
    });
    if (baseClean) {
      blocks.push({
        lead: 'Информационную и эмпирическую базу исследования',
        text: `составили ${lowerFirst(baseClean)}, а также профильные научные публикации и статистические материалы последних лет.`
      });
    }
    if (state.includeHypo && stripDot(state.hypo)) {
      blocks.push({
        lead: 'Гипотеза исследования',
        text: `заключается в предположении о том, что ${lowerFirst(stripDot(state.hypo))}.`
      });
    }
    if (state.includeHypo && stripDot(state.novelty)) {
      blocks.push({
        lead: 'Элементы научной новизны:',
        text: `${lowerFirst(stripDot(state.novelty))}.`
      });
    }
    blocks.push({
      lead: 'Практическая значимость работы',
      text: `состоит в том, что сформулированные выводы и предложения могут быть использованы в прикладной деятельности по изучаемому профилю и в дальнейшем исследовании смежных вопросов.`
    });
    const chWord = vol.chapters === 3 ? 'трёх глав' : 'двух глав';
    blocks.push({
      lead: 'Структура работы.',
      text: `${wt.docNom} объёмом ${vol.total} страниц состоит из введения, ${chWord}, заключения, списка использованных источников (не менее ${vol.minSources} наименований) и приложений.`
    });

    return blocks;
  }

  function renderIntroPreview() {
    const blocks = buildIntroBlocks();
    const html = [
      '<h3 class="iv-sheet-h">ВВЕДЕНИЕ</h3>',
      ...blocks.map((b) => {
        if (b.list) {
          const items = b.list.map((it, idx) => {
            const punct = idx === b.list.length - 1 ? '.' : ';';
            return `<li>${esc(it)}${punct}</li>`;
          }).join('');
          return `<p><strong>${esc(b.lead)}</strong></p><ul>${items}</ul>`;
        }
        return `<p><strong>${esc(b.lead)}</strong> ${esc(b.text)}</p>`;
      })
    ].join('');
    els.sheet.innerHTML = html;

    const plain = getIntroPlainText(blocks);
    const words = plain.trim().split(/\s+/).filter(Boolean).length;
    const chars = plain.length;
    const pagesEst = Math.max(0.8, chars / 1800).toFixed(1).replace('.', ',');
    const vol = computeVolumePlan();
    state._introMeta = `${words}\u00A0слов · ~${pagesEst}\u00A0стр. А4 (ориентир: ${vol.introPages}\u00A0стр.)`;
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const chLabel = vol.chapters === 3 ? '3\u00A0главы' : '2\u00A0главы';
    state._volumeMeta = `Всего ${vol.total}\u00A0стр. · ${wt.label} · ${chLabel}`;
    syncMetaLine();
  }

  function syncMetaLine() {
    if (!els.metaLine) return;
    els.metaLine.textContent = state.activeTab === 'volume' ? (state._volumeMeta || '') : (state._introMeta || '');
  }

  function renderVolumePanel() {
    const vol = computeVolumePlan();
    els.stackBar.innerHTML = vol.rows
      .map((r) => `<span class="${r.cls}" style="width:${Math.max(4, r.pct)}%" title="${esc(r.short)}: ${r.pages} стр. (${r.pct}%)"></span>`)
      .join('');

    els.stackLegend.innerHTML = vol.rows
      .map((r) => `<span class="iv-legend-item"><i class="iv-legend-dot ${r.cls}" aria-hidden="true"></i>${esc(r.short)}\u00A0${r.pct}%</span>`)
      .join('');

    els.ledgerList.innerHTML = vol.rows.map((r) => `
      <li class="iv-ledger-row">
        <span class="iv-ledger-num">${r.num}</span>
        <div class="iv-ledger-main">
          <strong>${esc(r.title)}</strong>
          <span>${esc(r.note)}</span>
        </div>
        <div class="iv-ledger-pages">
          <strong>${r.pages}\u00A0стр.</strong>
          <small>${r.pct}% объёма</small>
        </div>
      </li>
    `).join('') + `
      <li class="iv-ledger-row">
        <span class="iv-ledger-num">${vol.chapters >= 3 ? '06' : '05'}</span>
        <div class="iv-ledger-main">
          <strong>Список литературы и приложения</strong>
          <span>Не входят в основной текстовый объём, но проверяются на свежесть (&le;\u00A05\u00A0лет)</span>
        </div>
        <div class="iv-ledger-pages">
          <strong>${vol.minSources}+\u00A0ист.</strong>
          <small>по ГОСТ 7.0.5</small>
        </div>
      </li>
    `;

    els.summaryGrid.innerHTML = `
      <div class="iv-stat">
        <span class="iv-stat-val">${vol.total}\u00A0стр.</span>
        <span class="iv-stat-lbl">основной объём</span>
      </div>
      <div class="iv-stat">
        <span class="iv-stat-val">~${formatInt(vol.charsApprox)}</span>
        <span class="iv-stat-lbl">знаков с пробелами</span>
      </div>
      <div class="iv-stat">
        <span class="iv-stat-val">${vol.minSources}+</span>
        <span class="iv-stat-lbl">источников (мин.)</span>
      </div>
      <div class="iv-stat">
        <span class="iv-stat-val">${vol.introPct}%</span>
        <span class="iv-stat-lbl">доля введения</span>
      </div>
    `;
  }

  function getIntroPlainText(blocks) {
    const list = blocks || buildIntroBlocks();
    const lines = ['ВВЕДЕНИЕ', ''];
    list.forEach((b) => {
      if (b.list) {
        lines.push(b.lead);
        b.list.forEach((it, idx) => {
          const punct = idx === b.list.length - 1 ? '.' : ';';
          lines.push(`— ${it}${punct}`);
        });
      } else {
        lines.push(`${b.lead} ${b.text}`);
      }
      lines.push('');
    });
    return lines.join('\n').trim();
  }

  function getPlanPlainText() {
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const vol = computeVolumePlan();
    const topicClean = cleanTopic(state.topic) || 'Тема работы';
    const lines = [
      `ПЛАН И ОБЪЁМ ГЛАВ (${wt.label.toUpperCase()})`,
      `Тема: «${topicClean}»`,
      `Целевой объём: ${vol.total} стр. (~${formatInt(vol.charsApprox)} знаков) · Минимум ${vol.minSources} источников`,
      ''
    ];
    vol.rows.forEach((r) => {
      lines.push(`${r.num}. ${r.title} — ${r.pages} стр. (${r.pct}%)`);
      lines.push(`   ${r.note}`);
    });
    lines.push(`Список использованных источников — от ${vol.minSources} наименований по ГОСТ Р 7.0.5-2008`);
    lines.push('Приложения (таблицы, анкеты, графики, акты)');
    return lines.join('\n');
  }

  function buildWordHtml() {
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const vol = computeVolumePlan();
    const blocks = buildIntroBlocks();
    const topicClean = cleanTopic(state.topic) || 'Тема работы';

    const planRowsHtml = vol.rows.map((r) => `
      <tr>
        <td style="padding:5pt 6pt;border-bottom:1px solid #cccccc;">${esc(r.title)}</td>
        <td style="padding:5pt 6pt;border-bottom:1px solid #cccccc;text-align:right;white-space:nowrap;">${r.pages} стр. (${r.pct}%)</td>
      </tr>
    `).join('');

    const introBodyHtml = blocks.map((b) => {
      if (b.list) {
        const lis = b.list.map((it, idx) => {
          const punct = idx === b.list.length - 1 ? '.' : ';';
          return `<p class="list-item">— ${esc(it)}${punct}</p>`;
        }).join('');
        return `<p><b>${esc(b.lead)}</b></p>${lis}`;
      }
      return `<p><b>${esc(b.lead)}</b> ${esc(b.text)}</p>`;
    }).join('\n');

    return `\uFEFF<!DOCTYPE html>
<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" lang="ru">
<head>
<meta charset="UTF-8">
<title>${esc(wt.docNom)} — Введение и структура</title>
<style>
@page Section1 {
  size: 210mm 297mm;
  margin: 20mm 15mm 20mm 30mm;
}
div.Section1 { page: Section1; }
body {
  font-family: "Times New Roman", serif;
  font-size: 14pt;
  line-height: 150%;
  color: #000000;
}
h1 {
  font-size: 14pt;
  font-weight: bold;
  text-align: center;
  text-transform: uppercase;
  margin: 0 0 14pt 0;
}
p {
  margin: 0 0 6pt 0;
  text-indent: 1.25cm;
  text-align: justify;
  line-height: 150%;
}
p.meta {
  text-indent: 0;
  text-align: left;
  font-size: 12pt;
  color: #333333;
  margin-bottom: 10pt;
}
p.list-item {
  text-indent: 1.25cm;
  margin: 0 0 4pt 0;
}
table.plan {
  width: 100%;
  border-collapse: collapse;
  font-size: 13pt;
  margin: 10pt 0 14pt 0;
}
.page-break {
  page-break-before: always;
}
</style>
</head>
<body>
<div class="Section1">
<h1>СОДЕРЖАНИЕ (ОРИЕНТИР ПО ОБЪЁМУ)</h1>
<p class="meta"><b>Вид работы:</b> ${esc(wt.label)} · <b>Тема:</b> «${esc(topicClean)}» · <b>Целевой объём:</b> ${vol.total} стр. · <b>Источников:</b> от ${vol.minSources}</p>
<table class="plan">
${planRowsHtml}
<tr>
  <td style="padding:5pt 6pt;border-bottom:1px solid #cccccc;">Список использованных источников (ГОСТ Р 7.0.5-2008)</td>
  <td style="padding:5pt 6pt;border-bottom:1px solid #cccccc;text-align:right;white-space:nowrap;">от ${vol.minSources} ист.</td>
</tr>
<tr>
  <td style="padding:5pt 6pt;">Приложения</td>
  <td style="padding:5pt 6pt;text-align:right;white-space:nowrap;">по методичке</td>
</tr>
</table>

<div class="page-break"></div>
<h1>ВВЕДЕНИЕ</h1>
${introBodyHtml}
</div>
</body>
</html>`;
  }

  function downloadWord() {
    const html = buildWordHtml();
    const blob = new Blob([html], { type: 'application/msword;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `vvedenie-i-plan-${state.workType}-gost.doc`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
    showStatus('Файл Word (.doc) скачан: в нём план с объёмами глав и готовый черновик введения с полями ГОСТ 30/15/20/20 мм.');
  }

  async function copyText(text, okMsg) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(text);
      } else {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }
      showStatus(okMsg);
    } catch {
      showStatus('Не удалось скопировать автоматически — выдели текст в окне предпросмотра.');
    }
  }

  function setTab(tabName) {
    state.activeTab = tabName;
    els.tabBtns.forEach((b) => {
      b.setAttribute('aria-selected', b.dataset.ivTab === tabName ? 'true' : 'false');
    });
    if (els.panelIntro) els.panelIntro.hidden = tabName !== 'intro';
    if (els.panelVolume) els.panelVolume.hidden = tabName !== 'volume';
    syncMetaLine();
  }

  function render() {
    renderIntroPreview();
    renderVolumePanel();
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {}
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return false;
      const saved = JSON.parse(raw);
      if (saved && WORK_TYPES[saved.workType]) {
        Object.assign(state, saved);
        return true;
      }
    } catch {}
    return false;
  }

  // Event wiring
  els.segBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const next = btn.dataset.ivType;
      if (!WORK_TYPES[next]) return;
      state.workType = next;
      const wt = WORK_TYPES[next];
      state.pages = wt.defaultPages;
      state.includeHypo = wt.defaultHypo;
      syncInputsFromState();
      render();
      saveState();
    });
  });

  if (els.disc) {
    els.disc.addEventListener('change', () => {
      applySample(els.disc.value, true);
      showStatus(`Подставлен образец по направлению «${DISCIPLINES[els.disc.value]?.label || ''}».`);
    });
  }

  const bindField = (el, key) => {
    if (!el) return;
    el.addEventListener('input', () => {
      state[key] = el.value;
      render();
      saveState();
    });
  };
  bindField(els.topic, 'topic');
  bindField(els.base, 'base');
  bindField(els.obj, 'obj');
  bindField(els.subj, 'subj');
  bindField(els.goal, 'goal');
  bindField(els.tasks, 'tasks');
  bindField(els.hypo, 'hypo');
  bindField(els.novelty, 'novelty');

  function updatePages(val) {
    const wt = WORK_TYPES[state.workType] || WORK_TYPES.vkr;
    const n = Math.max(wt.minPages, Math.min(wt.maxPages, parseInt(val, 10) || wt.defaultPages));
    state.pages = n;
    els.pagesRange.value = String(n);
    els.pagesNum.value = String(n);
    render();
    saveState();
  }

  els.pagesRange.addEventListener('input', () => updatePages(els.pagesRange.value));
  els.pagesNum.addEventListener('change', () => updatePages(els.pagesNum.value));

  els.hypoCheck.addEventListener('change', () => {
    state.includeHypo = els.hypoCheck.checked;
    if (els.hypoWrap) els.hypoWrap.hidden = !state.includeHypo;
    render();
    saveState();
  });

  if (els.methodsBox) {
    els.methodsBox.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-iv-method]');
      if (!btn) return;
      const id = btn.dataset.ivMethod;
      const idx = state.methods.indexOf(id);
      if (idx >= 0) state.methods.splice(idx, 1);
      else state.methods.push(id);
      renderMethodsChips();
      render();
      saveState();
    });
  }

  els.tabBtns.forEach((b) => {
    b.addEventListener('click', () => setTab(b.dataset.ivTab));
  });

  if (els.btnAutoDerive) els.btnAutoDerive.addEventListener('click', autoDeriveFromTopic);
  if (els.btnSample) {
    els.btnSample.addEventListener('click', () => {
      applySample(state.disc, true);
      showStatus('Подставлен готовый академический образец.');
    });
  }
  if (els.btnClear) {
    els.btnClear.addEventListener('click', () => {
      state.topic = '';
      state.base = '';
      state.obj = '';
      state.subj = '';
      state.goal = '';
      state.tasks = '';
      state.hypo = '';
      state.novelty = '';
      syncInputsFromState();
      render();
      try { localStorage.removeItem(STORAGE_KEY); } catch {}
      showStatus('Поля очищены.');
    });
  }

  if (els.btnDoc) els.btnDoc.addEventListener('click', downloadWord);
  if (els.btnCopyIntro) {
    els.btnCopyIntro.addEventListener('click', () => copyText(getIntroPlainText(), 'Текст введения скопирован в буфер обмена.'));
  }
  if (els.btnCopyPlan) {
    els.btnCopyPlan.addEventListener('click', () => copyText(getPlanPlainText(), 'План с объёмами глав скопирован в буфер обмена.'));
  }

  // Init
  if (!loadState()) {
    applySample('economics', false);
  } else {
    syncInputsFromState();
    render();
  }
  setTab('intro');
})();
