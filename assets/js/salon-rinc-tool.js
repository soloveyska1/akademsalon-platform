(() => {
  'use strict';

  const STORAGE_KEY = 'salon_rinc_builder_v1';

  const FORMATS = {
    rinc: {
      id: 'rinc',
      label: 'Статья РИНЦ',
      pages: '6–8 стр.',
      chars: '10–16 тыс.',
      absMin: 80,
      absMax: 160,
      sources: '10–15 ист.',
      orig: '75–80%',
      rows: [
        { num: '01', cls: 'rn-s-head', title: 'УДК + шапка RU/EN + аннотация', note: 'Заголовок, автор, вуз, аннотация 80–160 слов и 5–7 ключевых слов на двух языках', stat: '0,8–1 стр.', sub: '12%' },
        { num: '02', cls: 'rn-s-intro', title: 'Introduction / Введение', note: 'Актуальность проблемы, краткий обзор 4–6 работ и чёткая цель статьи', stat: '1–1,5 стр.', sub: '18%' },
        { num: '03', cls: 'rn-s-meth', title: 'Methods / Материалы и методы', note: 'Выборка, период данных, методики расчёта или правовая база', stat: '1 стр.', sub: '16%' },
        { num: '04', cls: 'rn-s-res', title: 'Results / Результаты исследования', note: 'Главный раздел: 1–2 таблицы или графика и интерпретация полученных цифр', stat: '2–2,5 стр.', sub: '34%' },
        { num: '05', cls: 'rn-s-end', title: 'Discussion & Conclusion / Выводы', note: 'Сопоставление с другими авторами, ограничения и практические выводы', stat: '0,8–1 стр.', sub: '12%' },
        { num: '06', cls: 'rn-s-end', title: 'Список литературы (ГОСТ Р 7.0.5-2008)', note: '10–15 актуальных источников за последние 5 лет, желательно с DOI и eLIBRARY', stat: '0,5–0,8 стр.', sub: '8%' }
      ]
    },
    vak: {
      id: 'vak',
      label: 'Статья ВАК',
      pages: '9–12 стр.',
      chars: '18–26 тыс.',
      absMin: 150,
      absMax: 250,
      sources: '15–25 ист.',
      orig: '80–85%',
      rows: [
        { num: '01', cls: 'rn-s-head', title: 'УДК + шифр ВАК + шапка RU/EN', note: 'Развёрнутая структурированная аннотация 150–250 слов и научный перевод Abstract', stat: '1–1,5 стр.', sub: '12%' },
        { num: '02', cls: 'rn-s-intro', title: 'Введение и обзор литературы', note: 'Научный пробел в отечественных и зарубежных публикациях, гипотеза и цель', stat: '2 стр.', sub: '18%' },
        { num: '03', cls: 'rn-s-meth', title: 'Методология и эмпирическая база', note: 'Воспроизводимая методика, критерии отбора выборки и статистический аппарат', stat: '1,5–2 стр.', sub: '17%' },
        { num: '04', cls: 'rn-s-res', title: 'Результаты и авторская модель', note: 'Оригинальные расчёты, таблицы с p-value / динамикой, элементы научной новизны', stat: '3–4 стр.', sub: '33%' },
        { num: '05', cls: 'rn-s-end', title: 'Обсуждение и заключение', note: 'Сравнение с рецензируемыми статьями последних 3–5 лет и выводы для практики', stat: '1–1,5 стр.', sub: '12%' },
        { num: '06', cls: 'rn-s-end', title: 'Список литературы + References', note: '15–25 источников (включая статьи ВАК и зарубежные с DOI) по ГОСТ и транслитерации', stat: '1 стр.', sub: '8%' }
      ]
    },
    conf: {
      id: 'conf',
      label: 'Тезисы конференции',
      pages: '3–5 стр.',
      chars: '5–9 тыс.',
      absMin: 50,
      absMax: 100,
      sources: '5–10 ист.',
      orig: '70–75%',
      rows: [
        { num: '01', cls: 'rn-s-head', title: 'УДК + краткая шапка RU/EN', note: 'Заголовок, автор, научный руководитель, краткая аннотация 50–100 слов', stat: '0,5 стр.', sub: '15%' },
        { num: '02', cls: 'rn-s-intro', title: 'Постановка задачи', note: 'Суть проблемы и цель доклада в 2–3 ёмких абзацах', stat: '0,7 стр.', sub: '20%' },
        { num: '03', cls: 'rn-s-meth', title: 'Ход работы и данные', note: 'Короткое описание объекта, выборки или метода оценки', stat: '0,7 стр.', sub: '20%' },
        { num: '04', cls: 'rn-s-res', title: 'Ключевой результат', note: 'Одна компактная таблица или схема и главный вывод выступления', stat: '1,2 стр.', sub: '30%' },
        { num: '05', cls: 'rn-s-end', title: 'Выводы и список литературы', note: '3 конкретных тезиса в заключении и 5–10 источников по ГОСТ', stat: '0,6 стр.', sub: '15%' }
      ]
    }
  };

  const PRESETS = {
    economics: {
      label: 'Экономика и финансы',
      udk: '336.64',
      titleRu: 'Оценка резервов ускорения оборачиваемости оборотного капитала средних торговых компаний в 2024–2026 гг.',
      titleEn: 'Assessment of Reserves for Accelerating Working Capital Turnover in Medium-Sized Retail Companies in 2024–2026',
      authorRu: 'Смирнов Алексей Дмитриевич',
      authorEn: 'Smirnov Aleksey Dmitrievich',
      affilRu: 'ФГАОУ ВО «Казанский (Приволжский) федеральный университет», г. Казань',
      affilEn: 'Kazan (Volga Region) Federal University, Kazan, Russia',
      email: 'a.smirnov@example.ru',
      advisorRu: 'Петрова Е. В., канд. экон. наук, доцент',
      absRu: 'Цель исследования — определить количественные резервы сокращения финансового цикла средних торговых предприятий в условиях высокой стоимости заёмного финансирования. В работе применены коэффициентный анализ финансовой отчётности 18 компаний за 2023–2025 гг., сравнительная оценка структуры складских запасов и моделирование платёжного календаря. Установлено, что сегментация дебиторской задолженности по срокам просрочки, пересмотр лимитов отсрочки платежа и перевод остатков на ABC/XYZ-контроль позволяют ускорить оборачиваемость оборотных активов на 11–14 % без снижения объёма выручки и сократить потребность в краткосрочном кредитовании. Полученные результаты применимы в финансовом планировании региональных торговых сетей.',
      absEn: 'The purpose of the study is to quantify reserves for shortening the cash conversion cycle of medium-sized trading companies under high borrowing costs. The paper applies financial ratio analysis across 18 companies for 2023–2025, inventory structure benchmarking, and payment calendar modeling. The findings show that segmenting overdue receivables, revising trade credit limits, and introducing ABC/XYZ inventory control accelerate working capital turnover by 11–14% without reducing revenue while lowering short-term financing needs. The results can be applied in corporate financial planning for regional retail businesses.',
      kwRu: 'оборотный капитал, оборачиваемость активов, финансовый цикл, дебиторская задолженность, управление запасами, торговые предприятия',
      kwEn: 'working capital, asset turnover, cash conversion cycle, accounts receivable, inventory management, retail enterprises',
      bib: [
        'Шеремет А. Д. Анализ и диагностика финансово-хозяйственной деятельности предприятия : учебник. — 2-е изд., доп. — М. : ИНФРА-М, 2024. — 374 с.',
        'Ковалёв В. В. Финансовый менеджмент: теория и практика. — 3-е изд. — М. : Проспект, 2023. — 1104 с.',
        'Иванова О. С. Управление оборотным капиталом торговых организаций в условиях высокой ключевой ставки // Финансы и кредит. — 2025. — Т. 31, № 4. — С. 112–126.'
      ]
    },
    psychology: {
      label: 'Психология',
      udk: '159.944',
      titleRu: 'Взаимосвязь профессионального выгорания и копинг-стратегий у специалистов IT-сферы при удалённой занятости',
      titleEn: 'Relationship Between Professional Burnout and Coping Strategies Among Remote IT Specialists',
      authorRu: 'Волкова Мария Сергеевна',
      authorEn: 'Volkova Maria Sergeevna',
      affilRu: 'ФГБОУ ВО «Московский государственный психолого-педагогический университет», г. Москва',
      affilEn: 'Moscow State University of Psychology and Education, Moscow, Russia',
      email: 'm.volkova@example.ru',
      advisorRu: 'Соколов И. Н., канд. психол. наук, доцент',
      absRu: 'Статья посвящена эмпирическому изучению связи между выраженностью синдрома профессионального выгорания и предпочитаемыми копинг-стратегиями у сотрудников IT-компаний, работающих в удалённом формате. В исследовании приняли участие 64 специалиста в возрасте 23–38 лет со стажем не менее одного года; использовались опросник MBI (адаптация Н. Е. Водопьяновой) и методика способов совладающего поведения Р. Лазаруса, статистическая проверка проведена по ранговому критерию Спирмена. Выявлена значимая отрицательная связь между проблемно-ориентированным планированием и эмоциональным истощением (r = −0,46; p < 0,01). Результаты могут использоваться в программах психологической профилактики выгорания в распределённых командах.',
      absEn: 'The article presents an empirical study of the relationship between occupational burnout and preferred coping strategies among remote IT specialists. The sample included 64 professionals aged 23–38 with at least one year of remote experience, assessed with the MBI inventory and the Ways of Coping Questionnaire; Spearman rank correlation was applied. A statistically significant negative correlation was found between planful problem-solving and emotional exhaustion (r = −0.46; p < 0.01), whereas avoidance coping correlated positively with depersonalization. The findings can support targeted burnout prevention programs in distributed IT teams.',
      kwRu: 'профессиональное выгорание, копинг-стратегии, удалённая работа, IT-специалисты, эмоциональное истощение, стрессоустойчивость',
      kwEn: 'professional burnout, coping strategies, remote work, IT specialists, emotional exhaustion, stress resilience',
      bib: [
        'Водопьянова Н. Е., Старченкова Е. С. Синдром выгорания: диагностика и профилактика : практ. пособие. — 3-е изд. — М. : Юрайт, 2024. — 299 с.',
        'Крюкова Т. Л. Психология совладающего поведения в разные периоды жизни. — Кострома : КГУ, 2023. — 284 с.',
        'Леонова А. Б., Кузнецова А. С. Психологические ресурсы профилактики стресса при гибридной занятости // Психологический журнал. — 2025. — Т. 46, № 2. — С. 48–60.'
      ]
    },
    law: {
      label: 'Юриспруденция',
      udk: '347.451',
      titleRu: 'Разграничение гражданско-правовой ответственности продавца и цифрового агрегатора в дистанционной торговле РФ',
      titleEn: 'Delimitation of Civil Liability Between Sellers and Digital Aggregators in Russian Distance Retail',
      authorRu: 'Кузнецов Илья Андреевич',
      authorEn: 'Kuznetsov Ilya Andreevich',
      affilRu: 'ФГБОУ ВО «Уральский государственный юридический университет имени В. Ф. Яковлева», г. Екатеринбург',
      affilEn: 'Ural State Law University named after V. F. Yakovlev, Yekaterinburg, Russia',
      email: 'i.kuznetsov@example.ru',
      advisorRu: 'Морозов Д. П., д-р юрид. наук, профессор',
      absRu: 'В статье анализируются пробелы правового регулирования гражданско-правовой ответственности владельцев маркетплейсов перед потребителями при дистанционной купле-продаже товаров в Российской Федерации. На основе формально-юридического анализа норм ГК РФ, Закона РФ № 2300-1 и обзора 42 решений судов общей юрисдикции за 2023–2026 гг. систематизированы типовые основания споров о недостоверных сведениях, просрочке доставки и возврате некачественного товара. Обоснована необходимость закрепления субсидиарной ответственности цифрового агрегатора при нарушении обязанности по верификации карточки продавца и контроля обязательной маркировки. Выводы адресованы правоприменителям и разработчикам поправок в потребительское законодательство.',
      absEn: 'The paper examines regulatory gaps in the civil liability of online marketplace operators toward consumers in Russian distance retail. Using doctrinal legal analysis of the Civil Code of the Russian Federation, Law No. 2300-1, and a review of 42 general-jurisdiction court decisions from 2023–2026, the study classifies recurring disputes over inaccurate product disclosures, delivery delays, and defective goods returns. The author justifies introducing subsidiary liability of digital aggregators whenever seller verification or mandatory labeling controls are breached. The proposals are relevant to legal practitioners and consumer law reform.',
      kwRu: 'дистанционная торговля, защита прав потребителей, цифровой агрегатор, маркетплейс, гражданско-правовая ответственность, судебная практика',
      kwEn: 'distance retail, consumer protection, digital aggregator, online marketplace, civil liability, judicial practice',
      bib: [
        'Гражданский кодекс Российской Федерации (часть вторая) от 26.01.1996 № 14-ФЗ (ред. от 2025 г.) // Собрание законодательства РФ. — 1996. — № 5. — Ст. 410.',
        'О защите прав потребителей : Закон РФ от 07.02.1992 № 2300-1 // Ведомости СНД и ВС РФ. — 1992. — № 15. — Ст. 766.',
        'Бычков А. И. Правовой статус владельца агрегатора информации о товарах и услугах // Хозяйство и право. — 2024. — № 9. — С. 34–45.'
      ]
    },
    pedagogy: {
      label: 'Педагогика и логопедия',
      udk: '376.37',
      titleRu: 'Использование приёмов наглядного моделирования в развитии связной речи дошкольников с ОНР III уровня',
      titleEn: 'Visual Modeling Techniques in Developing Coherent Speech Among Preschoolers With Level III General Speech Underdevelopment',
      authorRu: 'Николаева Анна Олеговна',
      authorEn: 'Nikolaeva Anna Olegovna',
      affilRu: 'ФГБОУ ВО «Российский государственный педагогический университет им. А. И. Герцена», г. Санкт-Петербург',
      affilEn: 'Herzen State Pedagogical University of Russia, Saint Petersburg, Russia',
      email: 'a.nikolaeva@example.ru',
      advisorRu: 'Белова Т. В., канд. пед. наук, доцент',
      absRu: 'Цель исследования — экспериментально проверить результативность цикла логопедических занятий с применением мнемотаблиц и графических схем при формировании связной монологической речи у детей 5–6 лет с ОНР III уровня. В педагогическом эксперименте участвовали 20 воспитанников дошкольной организации; диагностика проводилась по методике В. П. Глухова на констатирующем и контрольном этапах с оценкой полноты пересказа и логической связности высказывания. По итогам формирующей работы доля детей со средним и высоким уровнем пересказа увеличилась с 35 % до 75 %, сократилось число аграмматизмов и пауз поиска слов. Материалы применимы в подгрупповой работе учителя-логопеда в рамках ФОП ДО.',
      absEn: 'The study experimentally evaluates a series of speech therapy sessions using mnemonic tables and graphic story maps to develop coherent monologic speech in children aged 5–6 with Level III general speech underdevelopment. Twenty preschoolers participated in pre- and post-intervention diagnostics using V. P. Glukhov’s methodology, measuring retelling completeness and narrative cohesion. Following the intervention, the share of children achieving medium and high retelling scores rose from 35% to 75%, with markedly fewer grammatical errors and word-finding pauses. The framework is applicable in preschool speech therapy practice.',
      kwRu: 'связная речь, общее недоразвитие речи, старшие дошкольники, наглядное моделирование, мнемотаблицы, логопедическая работа',
      kwEn: 'coherent speech, general speech underdevelopment, preschoolers, visual modeling, mnemonic tables, speech therapy',
      bib: [
        'Глухов В. П. Формирование связной речи детей дошкольного возраста с общим недоразвитием речи. — 3-е изд. — М. : АРКТИ, 2023. — 168 с.',
        'Филичева Т. Б., Туманова Т. В. Коррекционно-развивающая работа с дошкольниками с ОНР в условиях ФОП ДО // Дефектология. — 2024. — № 5. — С. 22–31.',
        'Нищева Н. В. Современная система коррекционной работы в группе компенсирующей направленности. — СПб. : Детство-Пресс, 2024. — 624 с.'
      ]
    },
    it: {
      label: 'Информатика и IT',
      udk: '004.415',
      titleRu: 'Проектирование легковесного веб-модуля автоматической маршрутизации заявок и контроля SLA в службе поддержки',
      titleEn: 'Design of a Lightweight Web Module for Automated Ticket Routing and SLA Control in Technical Support',
      authorRu: 'Захаров Денис Игоревич',
      authorEn: 'Zakharov Denis Igorevich',
      affilRu: 'ФГАОУ ВО «Университет ИТМО», г. Санкт-Петербург',
      affilEn: 'ITMO University, Saint Petersburg, Russia',
      email: 'd.zakharov@example.ru',
      advisorRu: 'Громов С. А., канд. техн. наук, доцент',
      absRu: 'Рассматривается задача сокращения времени первичной реакции корпоративной службы технической поддержки без внедрения тяжёлых проприетарных Service Desk платформ и дорогостоящего лицензирования. Предложена архитектура легковесного веб-сервиса на базе REST API, очереди приоритетов и детерминированного движка правил маршрутизации с фоновым контролем таймеров SLA и автоматической эскалацией. Функциональное и нагрузочное тестирование на потоке из 1 200 обращений показало снижение среднего времени назначения исполнителя на 34 % и уменьшение доли просроченных инцидентов в 1,8 раза при стабильной задержке ответа. Решение может быть развёрнуто в IT-подразделениях средних производственных компаний.',
      absEn: 'The paper addresses reducing first-response time in corporate technical support without deploying heavyweight proprietary Service Desk suites or costly enterprise licenses. A lightweight web service architecture based on a REST API, priority queues, deterministic routing rules, and background SLA timer monitoring with automated escalation is proposed. Functional and load testing on 1,200 tickets demonstrated a 34% reduction in average assignment time and a 1.8x decrease in SLA breaches under stable response latency. The module is suitable for deployment in mid-sized industrial IT departments.',
      kwRu: 'веб-сервис, служба поддержки, маршрутизация заявок, контроль SLA, архитектура программного обеспечения, REST API',
      kwEn: 'web service, technical support, ticket routing, SLA monitoring, software architecture, REST API',
      bib: [
        'Фаулер М. Архитектура корпоративных программных приложений. — М. : Вильямс, 2023. — 544 с.',
        'Клеппман М. Высоконагруженные приложения. Программирование, масштабирование, поддержка. — СПб. : Питер, 2024. — 640 с.',
        'Орлов А. В. Модели приоритизации инцидентов в автоматизированных системах технической поддержки // Программная инженерия. — 2025. — Т. 16, № 3. — С. 142–150.'
      ]
    },
    management: {
      label: 'Менеджмент и маркетинг',
      udk: '339.138',
      titleRu: 'Влияние бесплатных интерактивных веб-инструментов на органическую конверсию в сегменте образовательных услуг',
      titleEn: 'Impact of Free Interactive Web Tools on Organic Conversion in the Educational Services Segment',
      authorRu: 'Орлова Екатерина Павловна',
      authorEn: 'Orlova Ekaterina Pavlovna',
      affilRu: 'ФГАОУ ВО «Национальный исследовательский университет „Высшая школа экономики“», г. Москва',
      affilEn: 'HSE University, Moscow, Russia',
      email: 'e.orlova@example.ru',
      advisorRu: 'Романов В. К., канд. экон. наук, доцент',
      absRu: 'Исследуется роль бесплатных браузерных утилит как точки первого доверительного контакта в воронке привлечения клиентов образовательных и консалтинговых проектов. Методология включает сравнительный анализ поведенческих метрик, возвращаемости аудитории и стоимости привлечения заявки (CAC) по данным веб-аналитики и поисковых систем за 2024–2025 гг. Установлено, что тематические калькуляторы и интерактивные шаблоны повышают глубину просмотра в 2,1 раза, увеличивают среднее время сессии на 64 % и заметно снижают зависимость компании от платного рекламного трафика. Выводы представляют практический интерес для руководителей маркетинга в сфере EdTech и академического сопровождения.',
      absEn: 'The study investigates the role of free browser-based utilities as a trust-building entry point in customer acquisition funnels for educational and consulting projects. The methodology combines comparative analysis of behavioral metrics, repeat visits, and customer acquisition cost (CAC) using web analytics and search console data for 2024–2025. Thematic calculators and interactive templates increase page depth by 2.1x, extend average session duration by 64%, and markedly reduce dependence on paid advertising traffic. The findings are relevant to marketing managers in EdTech and academic advisory services.',
      kwRu: 'контент-маркетинг, интерактивные инструменты, органический трафик, конверсия, стоимость привлечения клиента, образовательные услуги',
      kwEn: 'content marketing, interactive tools, organic traffic, conversion rate, customer acquisition cost, educational services',
      bib: [
        'Котлер Ф., Картаджайя Х., Сетиаван А. Маркетинг 5.0. Технологии следующего поколения. — М. : Бомбора, 2023. — 272 с.',
        'Березин И. С. Маркетинговый анализ. Рынок. Фирма. Товар. Продвижение. — М. : Вершина, 2024. — 480 с.',
        'Сафонова М. А. Оценка эффективности контент-маркетинга на рынке онлайн-образования // Маркетинг в России и за рубежом. — 2025. — № 2. — С. 61–70.'
      ]
    },
    gmu: {
      label: 'ГМУ и социология',
      udk: '352.075',
      titleRu: 'Оценка доступности электронных муниципальных услуг для граждан разных возрастных групп в 2023–2025 гг.',
      titleEn: 'Assessment of Digital Municipal Service Accessibility Across Age Groups in 2023–2025',
      authorRu: 'Фёдоров Артём Викторович',
      authorEn: 'Fedorov Artem Viktorovich',
      affilRu: 'ФГБОУ ВО «Российская академия народного хозяйства и государственной службы», г. Москва',
      affilEn: 'RANEPA, Moscow, Russia',
      email: 'a.fedorov@example.ru',
      advisorRu: 'Тихонова Л. М., канд. социол. наук, доцент',
      absRu: 'Статья направлена на выявление организационных, интерфейсных и цифровых барьеров при получении муниципальных услуг в электронной форме гражданами различных возрастных когорт. В качестве эмпирической базы использованы данные открытой статистики региональных порталов госуслуг за 2023–2025 гг. и результаты анкетирования 180 жителей городского округа по стратифицированной выборке. Показано, что упрощение экранных форм, понятные подсказки и проактивные статусные уведомления повышают долю завершённых обращений без очного визита в МФЦ на 18 %. Предложен сводный индекс доступности для регулярного мониторинга качества муниципальных цифровых сервисов.',
      absEn: 'The paper identifies organizational, interface, and digital barriers faced by citizens of different age cohorts when accessing electronic municipal services. The empirical base combines open regional government portal statistics for 2023–2025 with a stratified survey of 180 urban district residents. Findings indicate that simplified web forms, clear inline guidance, and proactive status notifications raise the share of fully digital submissions without in-person visits by 18%. A composite accessibility index is proposed for ongoing monitoring of municipal digital service quality.',
      kwRu: 'муниципальные услуги, цифровизация управления, электронное правительство, доступность сервисов, удовлетворённость граждан, ГМУ',
      kwEn: 'municipal services, digital governance, e-government, service accessibility, citizen satisfaction, public administration',
      bib: [
        'Об организации предоставления государственных и муниципальных услуг : Федер. закон от 27.07.2010 № 210-ФЗ // Собрание законодательства РФ. — 2010. — № 31. — Ст. 4179.',
        'Василенко И. А. Государственное и муниципальное управление : учебник. — 6-е изд. — М. : Юрайт, 2024. — 494 с.',
        'Добролюбова Е. И. Цифровая зрелость органов местного самоуправления: показатели и барьеры // Вопросы государственного и муниципального управления. — 2025. — № 1. — С. 87–104.'
      ]
    }
  };

  const els = {
    segBtns: Array.from(document.querySelectorAll('[data-rn-fmt]')),
    disc: document.getElementById('rn-disc'),
    udk: document.getElementById('rn-udk'),
    titleRu: document.getElementById('rn-title-ru'),
    titleEn: document.getElementById('rn-title-en'),
    authorRu: document.getElementById('rn-author-ru'),
    authorEn: document.getElementById('rn-author-en'),
    affilRu: document.getElementById('rn-affil-ru'),
    affilEn: document.getElementById('rn-affil-en'),
    email: document.getElementById('rn-email'),
    advisorRu: document.getElementById('rn-advisor-ru'),
    absRu: document.getElementById('rn-abs-ru'),
    absEn: document.getElementById('rn-abs-en'),
    kwRu: document.getElementById('rn-kw-ru'),
    kwEn: document.getElementById('rn-kw-en'),
    absRuMeta: document.getElementById('rn-abs-ru-meta'),
    absEnMeta: document.getElementById('rn-abs-en-meta'),
    btnSample: document.getElementById('rn-btn-sample'),
    btnClear: document.getElementById('rn-btn-clear'),
    tabBtns: Array.from(document.querySelectorAll('[data-rn-tab]')),
    metaLine: document.getElementById('rn-meta-line'),
    panelSheet: document.getElementById('rn-panel-sheet'),
    panelImrad: document.getElementById('rn-panel-imrad'),
    sheet: document.getElementById('rn-sheet'),
    stackBar: document.getElementById('rn-stack-bar'),
    ledgerList: document.getElementById('rn-ledger-list'),
    summaryGrid: document.getElementById('rn-summary-grid'),
    btnDoc: document.getElementById('rn-btn-doc'),
    btnCopyHead: document.getElementById('rn-btn-copy-head'),
    btnCopyImrad: document.getElementById('rn-btn-copy-imrad'),
    status: document.getElementById('rn-status')
  };

  if (!els.titleRu || !els.sheet) return;

  const state = {
    fmt: 'rinc',
    disc: 'economics',
    udk: '',
    titleRu: '',
    titleEn: '',
    authorRu: '',
    authorEn: '',
    affilRu: '',
    affilEn: '',
    email: '',
    advisorRu: '',
    absRu: '',
    absEn: '',
    kwRu: '',
    kwEn: '',
    activeTab: 'sheet'
  };

  function esc(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function countWords(str) {
    const m = String(str || '').trim().match(/[А-ЯЁа-яёA-Za-z0-9-]+/g);
    return m ? m.length : 0;
  }

  function pluralWords(n) {
    const mod100 = n % 100;
    const mod10 = n % 10;
    if (mod100 >= 11 && mod100 <= 14) return 'слов';
    if (mod10 === 1) return 'слово';
    if (mod10 >= 2 && mod10 <= 4) return 'слова';
    return 'слов';
  }

  function trimDot(str) {
    return String(str || '').trim().replace(/[.。]+$/, '');
  }

  function showStatus(msg) {
    if (!els.status) return;
    els.status.textContent = msg;
    clearTimeout(showStatus._t);
    showStatus._t = setTimeout(() => {
      if (els.status.textContent === msg) els.status.textContent = '';
    }, 4500);
  }

  function applyPreset(key) {
    const p = PRESETS[key] || PRESETS.economics;
    state.disc = key;
    state.udk = p.udk;
    state.titleRu = p.titleRu;
    state.titleEn = p.titleEn;
    state.authorRu = p.authorRu;
    state.authorEn = p.authorEn;
    state.affilRu = p.affilRu;
    state.affilEn = p.affilEn;
    state.email = p.email;
    state.advisorRu = p.advisorRu;
    state.absRu = p.absRu;
    state.absEn = p.absEn;
    state.kwRu = p.kwRu;
    state.kwEn = p.kwEn;
    syncInputs();
    render();
    saveState();
  }

  function syncInputs() {
    els.segBtns.forEach((b) => b.setAttribute('aria-pressed', b.dataset.rnFmt === state.fmt ? 'true' : 'false'));
    if (els.disc) els.disc.value = state.disc;
    els.udk.value = state.udk;
    els.titleRu.value = state.titleRu;
    els.titleEn.value = state.titleEn;
    els.authorRu.value = state.authorRu;
    els.authorEn.value = state.authorEn;
    els.affilRu.value = state.affilRu;
    els.affilEn.value = state.affilEn;
    els.email.value = state.email;
    els.advisorRu.value = state.advisorRu;
    els.absRu.value = state.absRu;
    els.absEn.value = state.absEn;
    els.kwRu.value = state.kwRu;
    els.kwEn.value = state.kwEn;
  }

  function getBibList() {
    return (PRESETS[state.disc] || PRESETS.economics).bib;
  }

  function renderSheet() {
    const f = FORMATS[state.fmt] || FORMATS.rinc;
    const udkClean = state.udk.trim() || '336.64';
    const tRu = state.titleRu.trim() || 'Заголовок научной статьи на русском языке';
    const tEn = state.titleEn.trim() || 'Scientific Article Title in English';
    const aRu = state.authorRu.trim() || 'Фамилия Имя Отчество';
    const aEn = state.authorEn.trim() || 'Surname Name Patronymic';
    const afRu = state.affilRu.trim() || 'Название вуза, город';
    const afEn = state.affilEn.trim() || 'University Name, City, Russia';
    const mail = state.email.trim();
    const adv = state.advisorRu.trim();
    const absRu = state.absRu.trim() || 'Краткое содержание цели, методов, главных результатов и практической значимости статьи.';
    const absEn = state.absEn.trim() || 'Concise summary of the objective, methodology, main findings, and practical significance.';
    const kwRu = trimDot(state.kwRu) || 'ключевое слово 1, ключевое слово 2, ключевое слово 3';
    const kwEn = trimDot(state.kwEn) || 'keyword 1, keyword 2, keyword 3';
    const bib = getBibList();

    const ruWords = countWords(state.absRu);
    const enWords = countWords(state.absEn);
    const ruOk = ruWords >= f.absMin && ruWords <= f.absMax;
    const enOk = enWords >= Math.round(f.absMin * 0.85) && enWords <= Math.round(f.absMax * 1.15);

    if (els.absRuMeta) {
      els.absRuMeta.textContent = `${ruWords}\u00A0${pluralWords(ruWords)} (норма ${f.absMin}–${f.absMax})`;
      els.absRuMeta.className = `rn-field-meta ${ruOk ? 'is-ok' : 'is-warn'}`;
    }
    if (els.absEnMeta) {
      els.absEnMeta.textContent = `${enWords}\u00A0${pluralWords(enWords)}`;
      els.absEnMeta.className = `rn-field-meta ${enOk ? 'is-ok' : 'is-warn'}`;
    }

    els.sheet.innerHTML = `
      <p class="rn-udk">УДК ${esc(udkClean)}</p>
      <h3 class="rn-paper-h1">${esc(tRu)}</h3>
      <p class="rn-paper-author"><strong>${esc(aRu)}</strong><br>${esc(afRu)}${mail ? `<br>e-mail: ${esc(mail)}` : ''}${adv ? `<br><em>Научный руководитель:</em> ${esc(adv)}` : ''}</p>
      <p class="rn-no-indent"><strong>Аннотация.</strong> ${esc(absRu)}</p>
      <p class="rn-no-indent"><strong>Ключевые слова:</strong> ${esc(kwRu)}.</p>
      <hr class="rn-paper-divider">
      <h3 class="rn-paper-h1">${esc(tEn)}</h3>
      <p class="rn-paper-author"><strong>${esc(aEn)}</strong><br>${esc(afEn)}</p>
      <p class="rn-no-indent"><strong>Abstract.</strong> ${esc(absEn)}</p>
      <p class="rn-no-indent"><strong>Keywords:</strong> ${esc(kwEn)}.</p>
      <hr class="rn-paper-divider">
      <h4 class="rn-paper-h2">Введение</h4>
      <p>Актуальность проблемы в рамках темы «${esc(tRu)}» определяется обновлением практики и методических подходов. В существующих публикациях [1; 2] подробно описаны базовые модели, однако прикладные показатели за 2024–2026 гг. требуют уточнения. Цель настоящей статьи — систематизировать факторы влияния и сформулировать обоснованные предложения.</p>
      <h4 class="rn-paper-h2">Материалы и методы</h4>
      <p>Информационную базу составили профильные рецензируемые публикации [1–3], статистические данные и результаты авторской оценки. Применены сравнительный, аналитический и расчётный методы.</p>
      <h4 class="rn-paper-h2">Результаты исследования</h4>
      <p>[Здесь размести 1–2 таблицы или рисунка без точки в конце подписи и разбери ключевые количественные показатели.]</p>
      <h4 class="rn-paper-h2">Обсуждение и заключение</h4>
      <p>Полученные данные согласуются с выводами профильных авторов [3] и уточняют прикладные рекомендации. В заключение сформулируй 2–3 вывода с цифрами, отвечающих на цель статьи.</p>
      <h4 class="rn-paper-h2">Список литературы</h4>
      <ol class="rn-bib">${bib.map((b) => `<li>${esc(b)}</li>`).join('')}</ol>
    `;

    state._sheetMeta = `УДК ${udkClean} · Аннотация ${ruWords}\u00A0сл. · ${f.pages}`;
    state._imradMeta = `${f.label} · ${f.chars}\u00A0зн. · ${f.sources}`;
    syncMeta();
  }

  function renderImradPanel() {
    const f = FORMATS[state.fmt] || FORMATS.rinc;
    els.stackBar.innerHTML = f.rows
      .map((r) => `<span class="${r.cls}" style="width:${r.sub}" title="${esc(r.title)}: ${r.stat}"></span>`)
      .join('');

    els.ledgerList.innerHTML = f.rows.map((r) => `
      <li class="rn-ledger-row">
        <span class="rn-ledger-num">${r.num}</span>
        <div class="rn-ledger-main">
          <strong>${esc(r.title)}</strong>
          <span>${esc(r.note)}</span>
        </div>
        <div class="rn-ledger-stat">
          <strong>${esc(r.stat)}</strong>
          <small>${esc(r.sub)}</small>
        </div>
      </li>
    `).join('');

    els.summaryGrid.innerHTML = `
      <div><span class="rn-stat-val">${esc(f.pages)}</span><span class="rn-stat-lbl">рекомендуемый объём</span></div>
      <div><span class="rn-stat-val">${esc(f.chars)}</span><span class="rn-stat-lbl">знаков с пробелами</span></div>
      <div><span class="rn-stat-val">${esc(f.sources)}</span><span class="rn-stat-lbl">источников ГОСТ</span></div>
      <div><span class="rn-stat-val">${esc(f.orig)}</span><span class="rn-stat-lbl">оригинальность</span></div>
    `;
  }

  function syncMeta() {
    if (!els.metaLine) return;
    els.metaLine.textContent = state.activeTab === 'imrad' ? (state._imradMeta || '') : (state._sheetMeta || '');
  }

  function setTab(tab) {
    state.activeTab = tab;
    els.tabBtns.forEach((b) => b.setAttribute('aria-selected', b.dataset.rnTab === tab ? 'true' : 'false'));
    if (els.panelSheet) els.panelSheet.hidden = tab !== 'sheet';
    if (els.panelImrad) els.panelImrad.hidden = tab !== 'imrad';
    syncMeta();
  }

  function getHeaderPlainText() {
    const lines = [
      `УДК ${state.udk.trim() || '336.64'}`,
      '',
      (state.titleRu.trim() || 'ЗАГОЛОВОК СТАТЬИ').toUpperCase(),
      state.authorRu.trim(),
      state.affilRu.trim(),
      state.email.trim() ? `e-mail: ${state.email.trim()}` : '',
      state.advisorRu.trim() ? `Научный руководитель: ${state.advisorRu.trim()}` : '',
      '',
      `Аннотация. ${state.absRu.trim()}`,
      `Ключевые слова: ${trimDot(state.kwRu)}.`,
      '',
      (state.titleEn.trim() || 'ARTICLE TITLE').toUpperCase(),
      state.authorEn.trim(),
      state.affilEn.trim(),
      '',
      `Abstract. ${state.absEn.trim()}`,
      `Keywords: ${trimDot(state.kwEn)}.`
    ].filter((x, i, arr) => x !== '' || (i > 0 && arr[i - 1] !== ''));
    return lines.join('\n').trim();
  }

  function getImradPlainText() {
    const f = FORMATS[state.fmt] || FORMATS.rinc;
    const lines = [
      `ПЛАН СТАТЬИ ПО IMRAD (${f.label.toUpperCase()})`,
      `Объём: ${f.pages} (${f.chars} знаков) · Источников: ${f.sources} · Оригинальность: ${f.orig}`,
      ''
    ];
    f.rows.forEach((r) => {
      lines.push(`${r.num}. ${r.title} — ${r.stat} (${r.sub})`);
      lines.push(`   ${r.note}`);
    });
    return lines.join('\n');
  }

  function downloadWord() {
    const f = FORMATS[state.fmt] || FORMATS.rinc;
    const bib = getBibList();
    const udk = state.udk.trim() || '336.64';
    const tRu = state.titleRu.trim() || 'Заголовок научной статьи';
    const tEn = state.titleEn.trim() || 'Scientific Article Title';
    const mail = state.email.trim();
    const adv = state.advisorRu.trim();

    const docHtml = `\uFEFF<!DOCTYPE html>
<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" lang="ru">
<head>
<meta charset="UTF-8">
<title>${esc(f.label)} — Шаблон IMRAD</title>
<style>
@page Section1 { size: 210mm 297mm; margin: 20mm 20mm 20mm 20mm; }
div.Section1 { page: Section1; }
body { font-family: "Times New Roman", serif; font-size: 14pt; line-height: 150%; color: #000000; }
p { margin: 0 0 6pt 0; text-indent: 1.25cm; text-align: justify; line-height: 150%; }
p.no-ind { text-indent: 0; }
p.center { text-indent: 0; text-align: center; }
h1 { font-size: 14pt; font-weight: bold; text-align: center; text-transform: uppercase; margin: 8pt 0 8pt 0; }
h2 { font-size: 14pt; font-weight: bold; text-align: left; margin: 12pt 0 6pt 0; }
ol { margin: 4pt 0 0 0; padding-left: 20pt; }
li { margin-bottom: 4pt; text-align: justify; }
</style>
</head>
<body>
<div class="Section1">
<p class="no-ind"><b>УДК ${esc(udk)}</b></p>
<h1>${esc(tRu)}</h1>
<p class="center"><b>${esc(state.authorRu.trim())}</b><br>${esc(state.affilRu.trim())}${mail ? `<br>e-mail: ${esc(mail)}` : ''}${adv ? `<br><i>Научный руководитель:</i> ${esc(adv)}` : ''}</p>
<p class="no-ind"><b>Аннотация.</b> ${esc(state.absRu.trim())}</p>
<p class="no-ind"><b>Ключевые слова:</b> ${esc(trimDot(state.kwRu))}.</p>
<br>
<h1>${esc(tEn)}</h1>
<p class="center"><b>${esc(state.authorEn.trim())}</b><br>${esc(state.affilEn.trim())}</p>
<p class="no-ind"><b>Abstract.</b> ${esc(state.absEn.trim())}</p>
<p class="no-ind"><b>Keywords:</b> ${esc(trimDot(state.kwEn))}.</p>

<h2>Введение</h2>
<p>Актуальность проблемы «${esc(tRu)}» определяется современными задачами отрасли и необходимостью уточнения прикладных данных. В научной литературе [1; 2] раскрыты базовые теоретические модели, однако вопросы практического внедрения требуют дополнительного анализа. Цель работы — систематизировать ключевые факторы и предложить обоснованные меры.</p>

<h2>Материалы и методы</h2>
<p>В исследовании использованы рецензируемые публикации [1–3], данные профильной статистики и расчётные методы оценки. [Уточни свою выборку, период и методику.]</p>

<h2>Результаты исследования</h2>
<p>[Вставь 1–2 таблицы или графика (подпись без точки в конце) и опиши полученные количественные результаты.]</p>

<h2>Обсуждение и заключение</h2>
<p>Полученные результаты дополняют выводы предшествующих исследований [3] и позволяют сформулировать 2–3 конкретных вывода, отвечающих на цель статьи.</p>

<h2>Список литературы</h2>
<ol>${bib.map((b) => `<li>${esc(b)}</li>`).join('')}</ol>
</div>
</body>
</html>`;

    const blob = new Blob([docHtml], { type: 'application/msword;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `shablon-stati-${state.fmt}-imrad.doc`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
    showStatus('Шаблон статьи Word (.doc) скачан: УДК, шапка RU/EN, аннотация, IMRAD и список литературы по ГОСТ.');
  }

  async function copyText(text, msg) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(text);
      } else {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }
      showStatus(msg);
    } catch {
      showStatus('Не удалось скопировать автоматически — выдели текст в окне предпросмотра.');
    }
  }

  function render() {
    renderSheet();
    renderImradPanel();
  }

  function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch {}
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return false;
      const saved = JSON.parse(raw);
      if (saved && FORMATS[saved.fmt]) {
        Object.assign(state, saved);
        return true;
      }
    } catch {}
    return false;
  }

  // Wiring
  els.segBtns.forEach((b) => {
    b.addEventListener('click', () => {
      if (!FORMATS[b.dataset.rnFmt]) return;
      state.fmt = b.dataset.rnFmt;
      els.segBtns.forEach((x) => x.setAttribute('aria-pressed', x.dataset.rnFmt === state.fmt ? 'true' : 'false'));
      render();
      saveState();
    });
  });

  if (els.disc) {
    els.disc.addEventListener('change', () => {
      applyPreset(els.disc.value);
      showStatus(`Подставлен образец и УДК для направления «${PRESETS[els.disc.value]?.label || ''}».`);
    });
  }

  [
    [els.udk, 'udk'], [els.titleRu, 'titleRu'], [els.titleEn, 'titleEn'],
    [els.authorRu, 'authorRu'], [els.authorEn, 'authorEn'], [els.affilRu, 'affilRu'],
    [els.affilEn, 'affilEn'], [els.email, 'email'], [els.advisorRu, 'advisorRu'],
    [els.absRu, 'absRu'], [els.absEn, 'absEn'], [els.kwRu, 'kwRu'], [els.kwEn, 'kwEn']
  ].forEach(([el, k]) => {
    if (!el) return;
    el.addEventListener('input', () => {
      state[k] = el.value;
      render();
      saveState();
    });
  });

  els.tabBtns.forEach((b) => b.addEventListener('click', () => setTab(b.dataset.rnTab)));
  if (els.btnSample) els.btnSample.addEventListener('click', () => { applyPreset(state.disc); showStatus('Подставлен готовый образец научной статьи.'); });
  if (els.btnClear) {
    els.btnClear.addEventListener('click', () => {
      ['udk', 'titleRu', 'titleEn', 'authorRu', 'authorEn', 'affilRu', 'affilEn', 'email', 'advisorRu', 'absRu', 'absEn', 'kwRu', 'kwEn'].forEach((k) => { state[k] = ''; });
      syncInputs();
      render();
      try { localStorage.removeItem(STORAGE_KEY); } catch {}
      showStatus('Поля очищены.');
    });
  }
  if (els.btnDoc) els.btnDoc.addEventListener('click', downloadWord);
  if (els.btnCopyHead) els.btnCopyHead.addEventListener('click', () => copyText(getHeaderPlainText(), 'Шапка RU/EN, УДК и аннотация скопированы.'));
  if (els.btnCopyImrad) els.btnCopyImrad.addEventListener('click', () => copyText(getImradPlainText(), 'Структура IMRAD и лимиты объёма скопированы.'));

  if (!loadState()) {
    applyPreset('economics');
  } else {
    syncInputs();
    render();
  }
  setTab('sheet');
})();
