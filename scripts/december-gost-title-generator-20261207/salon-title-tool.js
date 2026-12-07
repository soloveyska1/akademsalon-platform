/* GOST 7.32-2017 Title Page Generator — 100% client-side, Word .doc + Print/PDF */
(function () {
  "use strict";

  const STORAGE_KEY = "salon_title_gost_v1";

  const MINISTRIES = {
    minobrnauki: "МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ",
    minpros: "МИНИСТЕРСТВО ПРОСВЕЩЕНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ",
    minzdrav: "МИНИСТЕРСТВО ЗДРАВООХРАНЕНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ",
    none: "",
    custom: ""
  };

  const PRESETS = {
    kursovaya: {
      label: "Курсовая работа",
      docHeading: "КУРСОВАЯ РАБОТА",
      subPrefix: "по дисциплине",
      fileSlug: "kursovaya",
      showApprove: false,
      showVariant: false,
      showPractice: false,
      showReviewer: false,
      disciplineLabel: "Дисциплина",
      disciplinePlaceholder: "Напр.: Финансовый менеджмент",
      sample: {
        discipline: "Финансовый менеджмент",
        topic: "Оценка финансовой устойчивости и пути повышения платёжеспособности коммерческой организации",
        variant: "",
        practiceType: "",
        practiceBase: "",
        showApproveBox: false,
        headDept: "",
        reviewer: ""
      }
    },
    vkr: {
      label: "ВКР / диплом",
      docHeading: "ВЫПУСКНАЯ КВАЛИФИКАЦИОННАЯ РАБОТА",
      subPrefix: "по направлению подготовки",
      fileSlug: "vkr",
      showApprove: true,
      showVariant: false,
      showPractice: false,
      showReviewer: false,
      disciplineLabel: "Направление подготовки (код и название)",
      disciplinePlaceholder: "Напр.: 38.03.01 «Экономика»",
      sample: {
        discipline: "38.03.01 «Экономика» (профиль «Финансы и кредит»)",
        topic: "Совершенствование системы управления оборотным капиталом торгового предприятия",
        variant: "",
        practiceType: "",
        practiceBase: "",
        showApproveBox: true,
        headDept: "д.э.н., проф. Смирнов И. В.",
        reviewer: ""
      }
    },
    magister: {
      label: "Магистерская",
      docHeading: "МАГИСТЕРСКАЯ ДИССЕРТАЦИЯ",
      subPrefix: "по направлению подготовки",
      fileSlug: "magisterskaya",
      showApprove: true,
      showVariant: false,
      showPractice: false,
      showReviewer: true,
      disciplineLabel: "Направление и программа магистратуры",
      disciplinePlaceholder: "Напр.: 37.04.01 «Психология»",
      sample: {
        discipline: "37.04.01 «Психология» (магистерская программа «Организационная психология»)",
        topic: "Взаимосвязь профессионального выгорания и копинг-стратегий у специалистов ИТ-сферы",
        variant: "",
        practiceType: "",
        practiceBase: "",
        showApproveBox: true,
        headDept: "д.психол.н., проф. Волкова Н. А.",
        reviewer: "к.психол.н., доц. Орлов Д. С."
      }
    },
    practice: {
      label: "Отчёт по практике",
      docHeading: "ОТЧЁТ О ПРОХОЖДЕНИИ ПРАКТИКИ",
      subPrefix: "",
      fileSlug: "otchet-po-praktike",
      showApprove: false,
      showVariant: false,
      showPractice: true,
      showReviewer: false,
      disciplineLabel: "Направление подготовки",
      disciplinePlaceholder: "Напр.: 38.03.02 «Менеджмент»",
      sample: {
        discipline: "38.03.02 «Менеджмент»",
        topic: "Производственная (преддипломная) практика",
        variant: "",
        practiceType: "Производственная (преддипломная) практика",
        practiceBase: "ООО «Волга-Логистик», г. Казань",
        showApproveBox: false,
        headDept: "",
        reviewer: ""
      }
    },
    referat: {
      label: "Реферат",
      docHeading: "РЕФЕРАТ",
      subPrefix: "по дисциплине",
      fileSlug: "referat",
      showApprove: false,
      showVariant: false,
      showPractice: false,
      showReviewer: false,
      disciplineLabel: "Дисциплина",
      disciplinePlaceholder: "Напр.: История России",
      sample: {
        discipline: "Философия науки",
        topic: "Критерии научности знания в современной эпистемологии",
        variant: "",
        practiceType: "",
        practiceBase: "",
        showApproveBox: false,
        headDept: "",
        reviewer: ""
      }
    },
    kontrolnaya: {
      label: "Контрольная",
      docHeading: "КОНТРОЛЬНАЯ РАБОТА",
      subPrefix: "по дисциплине",
      fileSlug: "kontrolnaya",
      showApprove: false,
      showVariant: true,
      showPractice: false,
      showReviewer: false,
      disciplineLabel: "Дисциплина",
      disciplinePlaceholder: "Напр.: Экономическая статистика",
      sample: {
        discipline: "Экономическая статистика",
        topic: "Статистический анализ динамики и структуры показателей предприятия",
        variant: "Вариант № 7",
        practiceType: "",
        practiceBase: "",
        showApproveBox: false,
        headDept: "",
        reviewer: ""
      }
    }
  };

  const DEFAULT_STATE = {
    type: "kursovaya",
    ministryKey: "minobrnauki",
    ministryCustom: "",
    uni: "Федеральное государственное автономное образовательное учреждение высшего образования «Казанский (Приволжский) федеральный университет»",
    faculty: "Институт управления, экономики и финансов",
    dept: "Кафедра финансовых рынков и финансовых институтов",
    discipline: PRESETS.kursovaya.sample.discipline,
    topic: PRESETS.kursovaya.sample.topic,
    variant: "",
    practiceBase: "",
    studentFio: "Соколова Анна Дмитриевна",
    studentGroup: "14.1-204",
    studentGender: "f",
    supervisorRole: "к.э.н., доцент",
    supervisorFio: "Петров Алексей Сергеевич",
    showApproveBox: false,
    headDept: "д.э.н., проф. Смирнов И. В.",
    reviewer: "",
    showGradeLine: true,
    city: "Казань",
    year: "2026",
    showGuides: true
  };

  const root = document.getElementById("title-app");
  if (!root) return;

  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");

  let state = loadState();

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object" && PRESETS[parsed.type]) {
          return Object.assign({}, DEFAULT_STATE, parsed);
        }
      }
    } catch (_) {}
    return Object.assign({}, DEFAULT_STATE);
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (_) {}
  }

  function getMinistryText() {
    if (state.ministryKey === "custom") return (state.ministryCustom || "").trim();
    return MINISTRIES[state.ministryKey] || "";
  }

  function setStatus(msg) {
    const el = $("ttl-status");
    if (!el) return;
    el.textContent = msg;
    clearTimeout(setStatus._t);
    setStatus._t = setTimeout(() => { el.textContent = ""; }, 4000);
  }

  function syncFormFromState() {
    const preset = PRESETS[state.type] || PRESETS.kursovaya;
    root.querySelectorAll(".dg-tab[data-wtype]").forEach((btn) => {
      btn.setAttribute("aria-selected", String(btn.dataset.wtype === state.type));
    });
    $("ttl-ministry").value = state.ministryKey;
    $("ttl-ministry-custom-wrap").hidden = state.ministryKey !== "custom";
    $("ttl-ministry-custom").value = state.ministryCustom;
    $("ttl-uni").value = state.uni;
    $("ttl-faculty").value = state.faculty;
    $("ttl-dept").value = state.dept;
    $("ttl-discipline-label").textContent = preset.disciplineLabel;
    $("ttl-discipline").placeholder = preset.disciplinePlaceholder;
    $("ttl-discipline").value = state.discipline;
    $("ttl-topic").value = state.topic;
    $("ttl-variant-wrap").hidden = !preset.showVariant;
    $("ttl-variant").value = state.variant;
    $("ttl-practice-wrap").hidden = !preset.showPractice;
    $("ttl-practice-base").value = state.practiceBase;
    $("ttl-student-fio").value = state.studentFio;
    $("ttl-student-group").value = state.studentGroup;
    $("ttl-student-gender").value = state.studentGender;
    $("ttl-sup-role").value = state.supervisorRole;
    $("ttl-sup-fio").value = state.supervisorFio;
    $("ttl-approve-wrap").hidden = !preset.showApprove;
    $("ttl-approve-check").checked = Boolean(state.showApproveBox);
    $("ttl-head-dept").value = state.headDept;
    $("ttl-head-dept").disabled = !state.showApproveBox;
    $("ttl-reviewer-wrap").hidden = !preset.showReviewer;
    $("ttl-reviewer").value = state.reviewer;
    $("ttl-grade-check").checked = Boolean(state.showGradeLine);
    $("ttl-city").value = state.city;
    $("ttl-year").value = state.year;
    $("ttl-guides").checked = Boolean(state.showGuides);
  }

  function buildDocParts() {
    const preset = PRESETS[state.type] || PRESETS.kursovaya;
    const ministry = getMinistryText();
    const verbDone = state.studentGender === "f" ? "Выполнила" : "Выполнил";
    const studRole = state.studentGender === "f" ? "студентка" : "студент";
    const supLabel = (state.type === "vkr" || state.type === "magister")
      ? "Научный руководитель"
      : "Проверил";

    let subtitle = "";
    if (state.type === "practice") {
      subtitle = state.discipline ? "по направлению подготовки " + state.discipline : "";
    } else if (state.discipline) {
      subtitle = preset.subPrefix + " «" + state.discipline.replace(/^[«"]|[»"]$/g, "") + "»";
      if (state.type === "vkr" || state.type === "magister") {
        subtitle = preset.subPrefix + " " + state.discipline;
      }
    }

    const topicDisplay = state.type === "practice"
      ? (state.topic || "Производственная практика")
      : (state.topic ? "«" + state.topic.replace(/^[«"]|[»"]$/g, "") + "»" : "");

    return {
      preset, ministry, verbDone, studRole, supLabel, subtitle, topicDisplay,
      showApprove: preset.showApprove && state.showApproveBox,
      showReviewer: preset.showReviewer && Boolean((state.reviewer || "").trim()),
      showPracticeBase: preset.showPractice && Boolean((state.practiceBase || "").trim()),
      showVariant: preset.showVariant && Boolean((state.variant || "").trim())
    };
  }

  function renderPreview() {
    const p = buildDocParts();
    const sheet = $("ttl-sheet");
    sheet.classList.toggle("is-guides", Boolean(state.showGuides));

    const inner = $("ttl-sheet-inner");
    const yearStr = (state.year || "2026").trim();
    const cityStr = (state.city || "").trim();
    const bottomText = cityStr && yearStr ? `${cityStr} — ${yearStr}` : (cityStr || yearStr);

    let topHtml = '<div class="ttl-top-block">';
    if (p.ministry) topHtml += `<div class="ttl-ministry">${esc(p.ministry)}</div>`;
    if (state.uni.trim()) topHtml += `<div class="ttl-uni">${esc(state.uni.trim())}</div>`;
    if (state.faculty.trim()) topHtml += `<div class="ttl-faculty">${esc(state.faculty.trim())}</div>`;
    if (state.dept.trim()) topHtml += `<div class="ttl-dept">${esc(state.dept.trim())}</div>`;
    if (p.showApprove) {
      topHtml += `<div class="ttl-approve"><div class="ttl-approve-head">«К защите допускаю»</div>`
        + `<div>Заведующий кафедрой</div>`
        + `<div><span class="ttl-sign-line"></span> ${esc(state.headDept.trim() || "И. О. Фамилия")}</div>`
        + `<div>«___» ____________ ${esc(yearStr)} г.</div></div>`;
    }
    topHtml += "</div>";

    let centerHtml = '<div class="ttl-center-block">';
    centerHtml += `<div class="ttl-work-type">${esc(p.preset.docHeading)}</div>`;
    if (p.subtitle) centerHtml += `<div class="ttl-subtitle">${esc(p.subtitle)}</div>`;
    if (p.topicDisplay) centerHtml += `<div class="ttl-topic">${esc(p.topicDisplay)}</div>`;
    if (p.showPracticeBase) centerHtml += `<div class="ttl-variant">База практики: ${esc(state.practiceBase.trim())}</div>`;
    if (p.showVariant) centerHtml += `<div class="ttl-variant">${esc(state.variant.trim())}</div>`;
    centerHtml += "</div>";

    let signHtml = '<div class="ttl-sign-block">';
    signHtml += `<div class="ttl-sign-group"><div class="ttl-sign-label">${esc(p.verbDone)}:</div>`
      + `<div>${esc(p.studRole)}${state.studentGroup.trim() ? " гр. " + esc(state.studentGroup.trim()) : ""}</div>`
      + `<div>${esc(state.studentFio.trim() || "Фамилия Имя Отчество")} <span class="ttl-sign-line"></span></div></div>`;

    signHtml += `<div class="ttl-sign-group"><div class="ttl-sign-label">${esc(p.supLabel)}:</div>`
      + (state.supervisorRole.trim() ? `<div>${esc(state.supervisorRole.trim())}</div>` : "")
      + `<div>${esc(state.supervisorFio.trim() || "Фамилия Имя Отчество")} <span class="ttl-sign-line"></span></div></div>`;

    if (p.showReviewer) {
      signHtml += `<div class="ttl-sign-group"><div class="ttl-sign-label">Рецензент:</div>`
        + `<div>${esc(state.reviewer.trim())} <span class="ttl-sign-line"></span></div></div>`;
    }
    if (state.showGradeLine) {
      signHtml += `<div class="ttl-sign-group"><div>Оценка: <span class="ttl-sign-line"></span> &nbsp; «___» ________ ${esc(yearStr)} г.</div></div>`;
    }
    signHtml += "</div>";

    const bottomHtml = `<div class="ttl-bottom-block">${esc(bottomText)}</div>`;
    inner.innerHTML = topHtml + centerHtml + signHtml + bottomHtml;
  }

  function buildWordHtml(forPrint) {
    const p = buildDocParts();
    const yearStr = (state.year || "2026").trim();
    const cityStr = (state.city || "").trim();
    const bottomText = cityStr && yearStr ? `${cityStr} — ${yearStr}` : (cityStr || yearStr);

    const approveBlock = p.showApprove
      ? `<table style="width:100%;border-collapse:collapse;border:none;margin-top:18pt;"><tr>`
        + `<td style="width:48%;border:none;"></td>`
        + `<td style="width:52%;border:none;font-size:12pt;line-height:1.35;text-align:left;">`
        + `<b>«К ЗАЩИТЕ ДОПУСКАЮ»</b><br>Заведующий кафедрой<br>`
        + `____________ ${esc(state.headDept.trim() || "И. О. Фамилия")}<br>`
        + `«___» ______________ ${esc(yearStr)} г.</td></tr></table>`
      : "";

    const reviewerBlock = p.showReviewer
      ? `<p style="margin:10pt 0 0 0;"><b>Рецензент:</b><br>${esc(state.reviewer.trim())} ____________</p>`
      : "";

    const gradeBlock = state.showGradeLine
      ? `<p style="margin:12pt 0 0 0;">Оценка: ______________ &nbsp;&nbsp; «___» __________ ${esc(yearStr)} г.</p>`
      : "";

    const nsAttrs = forPrint
      ? 'lang="ru"'
      : 'xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" xmlns="http://www.w3.org/TR/REC-html40" lang="ru"';

    const pageCss = forPrint
      ? `@page { size: A4 portrait; margin: 20mm 15mm 20mm 30mm; }
         html, body { margin: 0; padding: 0; background: #fff; color: #000; font-family: "Times New Roman", Times, serif; font-size: 14pt; line-height: 1.45; }
         .page { width: 100%; min-height: 255mm; display: flex; flex-direction: column; justify-content: space-between; }`
      : `@page Section1 { size: 210mm 297mm; margin: 20mm 15mm 20mm 30mm; mso-header-margin: 10mm; mso-footer-margin: 10mm; }
         div.Section1 { page: Section1; }
         body { font-family: "Times New Roman", serif; font-size: 14pt; line-height: 1.45; color: #000000; }`;

    const bodyContent = forPrint
      ? `<div class="page">
          <div style="text-align:center;">
            ${p.ministry ? `<p style="margin:0 0 4pt 0;font-size:12pt;text-transform:uppercase;">${esc(p.ministry)}</p>` : ""}
            ${state.uni.trim() ? `<p style="margin:0 0 6pt 0;font-size:13pt;"><b>${esc(state.uni.trim())}</b></p>` : ""}
            ${state.faculty.trim() ? `<p style="margin:0 0 3pt 0;font-size:13pt;">${esc(state.faculty.trim())}</p>` : ""}
            ${state.dept.trim() ? `<p style="margin:0;font-size:13pt;">${esc(state.dept.trim())}</p>` : ""}
            ${approveBlock}
          </div>
          <div style="text-align:center;margin:24pt 0;">
            <p style="margin:0 0 8pt 0;font-size:16pt;letter-spacing:0.5pt;"><b>${esc(p.preset.docHeading)}</b></p>
            ${p.subtitle ? `<p style="margin:0 0 8pt 0;font-size:14pt;">${esc(p.subtitle)}</p>` : ""}
            ${p.topicDisplay ? `<p style="margin:6pt 0 0 0;font-size:15pt;"><b>${esc(p.topicDisplay)}</b></p>` : ""}
            ${p.showPracticeBase ? `<p style="margin:8pt 0 0 0;font-size:14pt;">База практики: ${esc(state.practiceBase.trim())}</p>` : ""}
            ${p.showVariant ? `<p style="margin:8pt 0 0 0;font-size:14pt;">${esc(state.variant.trim())}</p>` : ""}
          </div>
          <div>
            <table style="width:100%;border-collapse:collapse;border:none;margin-bottom:26pt;"><tr>
              <td style="width:45%;border:none;"></td>
              <td style="width:55%;border:none;font-size:13pt;line-height:1.4;text-align:left;">
                <p style="margin:0 0 10pt 0;"><b>${esc(p.verbDone)}:</b><br>${esc(p.studRole)}${state.studentGroup.trim() ? " гр. " + esc(state.studentGroup.trim()) : ""}<br>${esc(state.studentFio.trim())} ____________</p>
                <p style="margin:0;"><b>${esc(p.supLabel)}:</b><br>${state.supervisorRole.trim() ? esc(state.supervisorRole.trim()) + "<br>" : ""}${esc(state.supervisorFio.trim())} ____________</p>
                ${reviewerBlock}
                ${gradeBlock}
              </td>
            </tr></table>
            <p style="margin:0;text-align:center;font-size:14pt;">${esc(bottomText)}</p>
          </div>
        </div>`
      : `<div class="Section1">
          <div style="text-align:center;">
            ${p.ministry ? `<p align="center" style="margin:0 0 4pt 0;font-size:12pt;text-transform:uppercase;">${esc(p.ministry)}</p>` : ""}
            ${state.uni.trim() ? `<p align="center" style="margin:0 0 6pt 0;font-size:13pt;"><b>${esc(state.uni.trim())}</b></p>` : ""}
            ${state.faculty.trim() ? `<p align="center" style="margin:0 0 3pt 0;font-size:13pt;">${esc(state.faculty.trim())}</p>` : ""}
            ${state.dept.trim() ? `<p align="center" style="margin:0;font-size:13pt;">${esc(state.dept.trim())}</p>` : ""}
          </div>
          ${approveBlock}
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p align="center" style="margin:24pt 0 8pt 0;font-size:16pt;"><b>${esc(p.preset.docHeading)}</b></p>
          ${p.subtitle ? `<p align="center" style="margin:0 0 8pt 0;font-size:14pt;">${esc(p.subtitle)}</p>` : ""}
          ${p.topicDisplay ? `<p align="center" style="margin:6pt 0 0 0;font-size:15pt;"><b>${esc(p.topicDisplay)}</b></p>` : ""}
          ${p.showPracticeBase ? `<p align="center" style="margin:8pt 0 0 0;font-size:14pt;">База практики: ${esc(state.practiceBase.trim())}</p>` : ""}
          ${p.showVariant ? `<p align="center" style="margin:8pt 0 0 0;font-size:14pt;">${esc(state.variant.trim())}</p>` : ""}
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <table style="width:100%;border-collapse:collapse;border:none;margin-top:24pt;"><tr>
            <td style="width:45%;border:none;"></td>
            <td style="width:55%;border:none;font-size:13pt;line-height:1.4;text-align:left;">
              <p style="margin:0 0 10pt 0;"><b>${esc(p.verbDone)}:</b><br>${esc(p.studRole)}${state.studentGroup.trim() ? " гр. " + esc(state.studentGroup.trim()) : ""}<br>${esc(state.studentFio.trim())} ____________</p>
              <p style="margin:0;"><b>${esc(p.supLabel)}:</b><br>${state.supervisorRole.trim() ? esc(state.supervisorRole.trim()) + "<br>" : ""}${esc(state.supervisorFio.trim())} ____________</p>
              ${reviewerBlock}
              ${gradeBlock}
            </td>
          </tr></table>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p style="margin:0;line-height:1.0;">&nbsp;</p>
          <p align="center" style="margin:28pt 0 0 0;font-size:14pt;">${esc(bottomText)}</p>
        </div>`;

    return `<!DOCTYPE html><html ${nsAttrs}><head><meta charset="utf-8"><title>${esc(p.preset.docHeading)}</title><style>${pageCss}</style></head><body>${bodyContent}</body></html>`;
  }

  function downloadWord() {
    const p = buildDocParts();
    const html = "\uFEFF" + buildWordHtml(false);
    const blob = new Blob([html], { type: "application/msword;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `titulnyj-list-${p.preset.fileSlug}-${(state.year || "2026").replace(/\D/g, "") || "2026"}.doc`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
    setStatus("Файл Word (.doc) скачан — открой его в MS Word или LibreOffice.");
  }

  function printPdf() {
    const html = buildWordHtml(true);
    const frame = document.createElement("iframe");
    frame.setAttribute("aria-hidden", "true");
    frame.style.position = "fixed";
    frame.style.right = "0";
    frame.style.bottom = "0";
    frame.style.width = "0";
    frame.style.height = "0";
    frame.style.border = "0";
    document.body.appendChild(frame);
    const doc = frame.contentDocument || frame.contentWindow.document;
    doc.open();
    doc.write(html);
    doc.close();
    frame.contentWindow.focus();
    setTimeout(() => {
      try { frame.contentWindow.print(); } catch (_) {}
      setTimeout(() => frame.remove(), 1200);
    }, 180);
    setStatus("Открыто окно печати А4 — выбери «Сохранить как PDF» или принтер.");
  }

  function copyPlainText() {
    const p = buildDocParts();
    const lines = [];
    if (p.ministry) lines.push(p.ministry);
    if (state.uni.trim()) lines.push(state.uni.trim());
    if (state.faculty.trim()) lines.push(state.faculty.trim());
    if (state.dept.trim()) lines.push(state.dept.trim());
    lines.push("");
    lines.push(p.preset.docHeading);
    if (p.subtitle) lines.push(p.subtitle);
    if (p.topicDisplay) lines.push(p.topicDisplay);
    if (p.showPracticeBase) lines.push("База практики: " + state.practiceBase.trim());
    if (p.showVariant) lines.push(state.variant.trim());
    lines.push("");
    lines.push(`${p.verbDone}: ${p.studRole}${state.studentGroup.trim() ? " гр. " + state.studentGroup.trim() : ""} ${state.studentFio.trim()}`);
    lines.push(`${p.supLabel}: ${state.supervisorRole.trim()} ${state.supervisorFio.trim()}`.replace(/\s+/g, " "));
    if (p.showReviewer) lines.push(`Рецензент: ${state.reviewer.trim()}`);
    lines.push("");
    lines.push(`${state.city.trim()} — ${state.year.trim()}`.replace(/^ — | — $/g, ""));
    const text = lines.join("\n");
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => setStatus("Текст титульного листа скопирован в буфер."));
    } else {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
      setStatus("Текст титульного листа скопирован в буфер.");
    }
  }

  // Bind events
  root.querySelectorAll(".dg-tab[data-wtype]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const nextType = btn.dataset.wtype;
      if (!PRESETS[nextType] || nextType === state.type) return;
      const prevSample = PRESETS[state.type].sample;
      const nextSample = PRESETS[nextType].sample;
      // Swap sample topic/discipline only if user hasn't typed custom text or matches previous preset sample
      if (!state.discipline || state.discipline === prevSample.discipline) state.discipline = nextSample.discipline;
      if (!state.topic || state.topic === prevSample.topic) state.topic = nextSample.topic;
      if (!state.variant || state.variant === prevSample.variant) state.variant = nextSample.variant;
      if (!state.practiceBase || state.practiceBase === prevSample.practiceBase) state.practiceBase = nextSample.practiceBase;
      if (!state.reviewer || state.reviewer === prevSample.reviewer) state.reviewer = nextSample.reviewer;
      state.showApproveBox = Boolean(nextSample.showApproveBox);
      if (nextSample.headDept && (!state.headDept || state.headDept === prevSample.headDept)) {
        state.headDept = nextSample.headDept;
      }
      state.type = nextType;
      syncFormFromState();
      renderPreview();
      saveState();
    });
  });

  const fieldBindings = [
    ["ttl-ministry", "ministryKey", "change"],
    ["ttl-ministry-custom", "ministryCustom", "input"],
    ["ttl-uni", "uni", "input"],
    ["ttl-faculty", "faculty", "input"],
    ["ttl-dept", "dept", "input"],
    ["ttl-discipline", "discipline", "input"],
    ["ttl-topic", "topic", "input"],
    ["ttl-variant", "variant", "input"],
    ["ttl-practice-base", "practiceBase", "input"],
    ["ttl-student-fio", "studentFio", "input"],
    ["ttl-student-group", "studentGroup", "input"],
    ["ttl-student-gender", "studentGender", "change"],
    ["ttl-sup-role", "supervisorRole", "input"],
    ["ttl-sup-fio", "supervisorFio", "input"],
    ["ttl-head-dept", "headDept", "input"],
    ["ttl-reviewer", "reviewer", "input"],
    ["ttl-city", "city", "input"],
    ["ttl-year", "year", "input"]
  ];

  fieldBindings.forEach(([id, key, ev]) => {
    const el = $(id);
    if (!el) return;
    el.addEventListener(ev, () => {
      state[key] = el.value;
      if (key === "ministryKey") {
        $("ttl-ministry-custom-wrap").hidden = state.ministryKey !== "custom";
      }
      renderPreview();
      saveState();
    });
  });

  $("ttl-approve-check").addEventListener("change", (e) => {
    state.showApproveBox = e.target.checked;
    $("ttl-head-dept").disabled = !state.showApproveBox;
    renderPreview();
    saveState();
  });

  $("ttl-grade-check").addEventListener("change", (e) => {
    state.showGradeLine = e.target.checked;
    renderPreview();
    saveState();
  });

  $("ttl-guides").addEventListener("change", (e) => {
    state.showGuides = e.target.checked;
    renderPreview();
    saveState();
  });

  $("ttl-btn-doc").addEventListener("click", downloadWord);
  $("ttl-btn-print").addEventListener("click", printPdf);
  $("ttl-btn-copy").addEventListener("click", copyPlainText);

  $("ttl-btn-sample").addEventListener("click", () => {
    const curType = state.type;
    const s = PRESETS[curType].sample;
    state = Object.assign({}, DEFAULT_STATE, {
      type: curType,
      discipline: s.discipline,
      topic: s.topic,
      variant: s.variant,
      practiceBase: s.practiceBase,
      showApproveBox: Boolean(s.showApproveBox),
      headDept: s.headDept || DEFAULT_STATE.headDept,
      reviewer: s.reviewer
    });
    syncFormFromState();
    renderPreview();
    saveState();
    setStatus("Подставлен готовый пример по ГОСТ 7.32-2017.");
  });

  $("ttl-btn-clear").addEventListener("click", () => {
    state = Object.assign({}, state, {
      ministryCustom: "", uni: "", faculty: "", dept: "", discipline: "",
      topic: "", variant: "", practiceBase: "", studentFio: "", studentGroup: "",
      supervisorRole: "", supervisorFio: "", headDept: "", reviewer: "", city: ""
    });
    syncFormFromState();
    renderPreview();
    saveState();
    setStatus("Поля очищены — заполни данные своего вуза.");
  });

  syncFormFromState();
  renderPreview();
})();
