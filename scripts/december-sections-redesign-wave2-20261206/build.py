#!/usr/bin/env python3
"""
Release 308 — Deep Sections Editorial Craft (akademsalon.ru)
Immutable overlay over release307-sections-redesign-8c4af180.

Upgrades (58 HTML pages + 1 CSS + 1 defer JS + 1 workspace JS polish):
1. All 50 Library Guide pages (guide-*.html, 25 canonical + 25 -v4):
   - Whisper-quiet hairline editorial utility strip (.lr-reader-actions) replacing 6 chunky pills + soft mobile fade
   - Plain muted tabular-nums reading time (zero lavender pill) + clean '← Все материалы'
   - Scrollbar-free left TOC with bottom fade mask; slim mobile TOC so H1 sits in top third of 390px
   - Defer floating '☰ Разделы' (.sx-contents) until scrolled past top TOC (zero paragraph-1 overlap on 390px!)
   - Quiet hover/focus section-share link (.sx-section-share)
   - Open-paper hairline tables (zero vertical Excel gridlines, tabular-nums)
   - Straight left-rule callouts (.doc-note, blockquote, .sx-example) — kills curved border-left hooks + Dark AAA
   - Calm editorial mid-guide .read-cta + 100% calm 'ты / твой' across all 50 guides
   - High-contrast #cbb8ff links in Dark Mode (AAA > 9:1)
2. priyomnaya.html, oplata.html, guarantees.html (body.salon-experience.salon-support):
   - Fix muddy olive-green Dark Mode specificity bug -> unified velvet plum-graphite palette
   - Fix live mobile text collision 'Вся суммаили' in oplata.html -> 'Вся сумма <br>или'
   - Refocus priyomnaya.html on the user's question form (calm tinted Listik sidebar, primary CTA above fold,
     remove fake ↗ from 'Только для ответа тебе', tighten 'Добавить имя', 2x2 topic chips on 390px)
3. dashboard.html (body.salon-workspace + assets/js/salon-workspace.js):
   - Fix live mobile text collision 'Твоя работа.Твой ритм.' -> proper space + mobile breathing room
   - Hide floating Listik FAB on mobile login screen so legal consent text is never covered
   - Deep velvet midnight left split in Dark Mode instead of glaring neon violet
   - Crisp inline Telegram SVG icon in 'Продолжить в Telegram'
4. komissiya-0.html (body.salon-commission):
   - Velvet dark-mode question card & botanical sticky note (kills blinding #fff card in Dark Mode)
   - Fix 'Лучше задуматься↗' text-arrow collision with generous right clearance
   - Custom editorial <select> chevron on #gz-work (Light & Dark)
   - Accurate action arrows (↓ for scroll-to-rehearsal, ↻ for 'Нужно доработать', → for 'Скопировать ссылку')
5. benefits.html, services.html, index.html:
   - benefits.html 390px: 2x2 grid for work selector chips (fixes clipped 'Магист')
   - services.html 390px: remove 2-line clamp on .sv-row-copy > small (kills 'издания....' & 'анализо...')
   - services.html 1440px: tighter right configurator vertical rhythm + aligned Direction/Date controls
   - index.html desktop #calc: gracefully yield Listik FAB on hover/focus so 'За сутки ×2' is never covered
"""

import glob
import hashlib
import os
import re
import shutil

BASE_RELEASE = "/var/www/academic_saloon/releases/release307-sections-redesign-8c4af180"
RELEASES_DIR = "/var/www/academic_saloon/releases"
CSS_REL = "assets/css/salon-wave2-craft.css"
JS_REL = "assets/js/salon-wave2-craft.js"

WAVE2_JS = """(function () {
  function syncGuideFab() {
    var root = document.body;
    if (!root) return;
    if (window.scrollY > 360) root.classList.add("r308-scrolled");
    else root.classList.remove("r308-scrolled");
  }

  function bindCalcYield() {
    var calc = document.getElementById("calc");
    if (!calc || !document.body.classList.contains("salon-home")) return;
    var active = false;
    function setFocus(on) {
      if (active === on) return;
      active = on;
      document.body.classList.toggle("hv-calc-focus", on);
    }
    calc.addEventListener("mouseenter", function () { setFocus(true); });
    calc.addEventListener("mouseleave", function () {
      if (!calc.contains(document.activeElement)) setFocus(false);
    });
    calc.addEventListener("focusin", function () { setFocus(true); });
    calc.addEventListener("focusout", function () {
      setTimeout(function () {
        if (!calc.contains(document.activeElement)) setFocus(false);
      }, 60);
    });
  }

  function init() {
    if (document.querySelector("[data-guide-reader]")) {
      syncGuideFab();
      window.addEventListener("scroll", syncGuideFab, { passive: true });
    }
    bindCalcYield();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
"""

WAVE2_CSS = """/* ==========================================================================
   Academic Salon — Wave 2 Deep Editorial Craft (release308)
   Pure cascade specificity · Light & Dark AAA · Mobile 390px 0px overflow
   ========================================================================== */

/* --------------------------------------------------------------------------
   1. LIBRARY GUIDE READER (50 guide-*.html pages)
   -------------------------------------------------------------------------- */
body.salon-learning.ds-v4 .lr-reader-top {
  padding: 6px 0 10px;
}

body.salon-learning.ds-v4 .lr-reader-top a::before {
  content: "← ";
  margin-right: 4px;
  opacity: 0.72;
}

body.salon-learning.ds-v4 .lr-reader-top span {
  padding: 0;
  border-radius: 0;
  background: transparent;
  color: var(--ds-muted);
  font: 500 13px/1.3 var(--sans);
  font-variant-numeric: tabular-nums;
}

/* Whisper-quiet hairline utility strip instead of 6 chunky white pill boxes */
body.salon-learning.ds-v4 .lr-reader-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 2px 6px;
  margin: 2px 0 26px;
  padding: 5px 0;
  border-top: 1px solid var(--ds-line);
  border-bottom: 1px solid var(--ds-line);
}

body.salon-learning.ds-v4 .lr-reader-actions button {
  min-height: 36px;
  padding: 0 10px;
  border: 1px solid transparent;
  border-radius: 8px;
  background: transparent;
  color: var(--ds-muted);
  font: 500 13px/1.2 var(--sans);
  transition: color 0.15s ease, background-color 0.15s ease, border-color 0.15s ease;
}

body.salon-learning.ds-v4 .lr-reader-actions button:hover {
  border-color: transparent;
  background: color-mix(in srgb, var(--ds-violet) 7%, transparent);
  color: var(--ds-violet);
}

body.salon-learning.ds-v4 .lr-reader-actions button[aria-pressed="true"] {
  border-color: color-mix(in srgb, var(--ds-violet) 32%, transparent);
  background: var(--ds-violet-soft);
  color: var(--ds-violet);
  font-weight: 600;
}

/* Scrollbar-free left TOC with subtle bottom fade */
body.salon-learning.ds-v4 .lr-reading-nav {
  scrollbar-width: none;
}

body.salon-learning.ds-v4 .lr-reading-nav::-webkit-scrollbar {
  display: none;
}

@media (min-width: 981px) {
  body.salon-learning.ds-v4 .lr-reading-nav [data-reader-toc] {
    max-height: calc(100dvh - 230px);
    overflow-y: auto;
    scrollbar-width: none;
    padding-bottom: 28px;
    -webkit-mask-image: linear-gradient(to bottom, #000 0%, #000 88%, transparent 100%);
    mask-image: linear-gradient(to bottom, #000 0%, #000 88%, transparent 100%);
  }
  body.salon-learning.ds-v4 .lr-reading-nav [data-reader-toc]::-webkit-scrollbar {
    display: none;
  }
}

/* Quiet hover/focus section-share micro-link instead of loud line under every H2 */
body.salon-learning.ds-v4 .lr-reader article.doc .sx-section-share {
  margin: 2px 0 8px;
  opacity: 0.42;
  transition: opacity 0.16s ease;
}

body.salon-learning.ds-v4 .lr-reader article.doc .sx-section-share:hover,
body.salon-learning.ds-v4 .lr-reader article.doc .sx-section-share:focus-within,
body.salon-learning.ds-v4 .lr-reader article.doc h2:hover + .sx-section-share {
  opacity: 1;
}

body.salon-learning.ds-v4 .lr-reader .sx-section-share button {
  min-height: 26px;
  padding: 2px 0;
  border: 0;
  background: transparent;
  font-size: 12px;
  color: var(--ds-muted);
}

body.salon-learning.ds-v4 .lr-reader .sx-section-share button:hover {
  color: var(--ds-violet);
}

/* Open-paper hairline tables (zero vertical Excel borders) */
body.salon-learning.ds-v4 .lr-reader .lr-table-scroll {
  margin: 24px 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  box-shadow: none;
}

body.salon-learning.ds-v4 .lr-reader article.doc table {
  width: 100%;
  border-collapse: collapse;
  background: transparent;
  border: 0;
}

body.salon-learning.ds-v4 .lr-reader article.doc th,
body.salon-learning.ds-v4 .lr-reader article.doc td {
  border-left: 0;
  border-right: 0;
  border-top: 0;
  border-bottom: 1px solid var(--ds-line);
  padding: 13px 16px 13px 0;
  background: transparent;
  font-variant-numeric: tabular-nums;
}

body.salon-learning.ds-v4 .lr-reader article.doc th {
  border-bottom: 1.5px solid var(--ds-line-2);
  font: 600 12px/1.35 var(--sans);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ds-muted);
}

body.salon-learning.ds-v4 .lr-reader article.doc th:last-child,
body.salon-learning.ds-v4 .lr-reader article.doc td:last-child {
  padding-right: 0;
}

/* Straight left-rule callouts (eliminates curved left-border hooks) */
body.salon-learning.ds-v4 .lr-reader .doc-note,
body.salon-learning.ds-v4 .lr-reader article.doc .sx-example,
body.salon-learning.ds-v4 .lr-reader article.doc blockquote {
  max-width: none;
  border: 1px solid var(--ds-line);
  border-left: 3px solid var(--ds-violet);
  border-radius: 4px 16px 16px 4px;
  background: var(--ds-mist);
}

/* Calm editorial mid-article .read-cta (harmonizes with bottom dark card) */
body.salon-learning.ds-v4 .lr-reader .read-cta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px 20px;
  flex-wrap: wrap;
  margin: 28px 0;
  padding: 18px 22px;
  border: 1px solid var(--ds-line);
  border-left: 3px solid var(--ds-violet);
  border-radius: 4px 16px 16px 4px;
  background: var(--ds-mist);
  color: var(--ds-ink);
  box-shadow: none;
}

body.salon-learning.ds-v4 .lr-reader .read-cta p {
  margin: 0;
  font: 500 15.5px/1.45 var(--sans);
  color: var(--ds-ink);
}

body.salon-learning.ds-v4 .lr-reader article.doc .read-cta a {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 40px;
  padding: 0 18px;
  border-radius: 999px;
  background: var(--ds-violet);
  color: #ffffff;
  font: 600 14px/1.2 var(--sans);
  text-decoration: none;
  white-space: nowrap;
  transition: background-color 0.15s ease, transform 0.15s ease;
}

body.salon-learning.ds-v4 .lr-reader article.doc .read-cta a:hover {
  background: #3d25a8;
  color: #ffffff;
  transform: translateY(-1px);
}

/* Dark Mode AAA parity for guide readers */
:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader-actions button:hover {
  background: rgba(203, 184, 255, 0.1);
  color: #e4daff;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader .doc-note,
:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc .sx-example,
:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc blockquote,
:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader .read-cta {
  background: #231c36;
  border-color: #3d315e;
  border-left-color: #cbb8ff;
  color: #ebe6f7;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader .read-cta p {
  color: #f3effb;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc .read-cta a {
  background: #cbb8ff;
  color: #19132b;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc .read-cta a:hover {
  background: #ded2ff;
  color: #19132b;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader :is(article.doc a:not([class]), .doc-meta a, .lr-next-all, .lr-reader-top a, .lr-related-tool) {
  color: #cbb8ff;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader :is(article.doc a:not([class]), .doc-meta a, .lr-next-all, .lr-reader-top a):hover {
  color: #eae3ff;
}

/* Mobile 390px: sleek reader chrome so H1 lands in top third & FAB never covers para 1 */
@media (max-width: 760px) {
  body.salon-learning.ds-v4 .lr-reader-actions {
    flex-wrap: nowrap;
    margin: 2px -12px 14px;
    padding: 4px 28px 4px 12px;
    overflow-x: auto;
    scrollbar-width: none;
    -webkit-mask-image: linear-gradient(90deg, #000 86%, transparent);
    mask-image: linear-gradient(90deg, #000 86%, transparent);
  }
  body.salon-learning.ds-v4 .lr-reader-actions button {
    min-height: 40px;
    padding: 0 9px;
    font-size: 13px;
  }
  body.salon-learning.ds-v4 .lr-reading-nav {
    margin: 0 0 18px;
    padding: 0 0 12px;
    border: 0;
    border-bottom: 1px solid var(--ds-line);
    border-radius: 0;
    background: transparent;
    box-shadow: none;
  }
  body.salon-learning.ds-v4 .lr-reading-nav details > summary {
    min-height: 44px;
    padding: 4px 0;
    color: var(--ds-ink);
  }
  body.salon-learning.ds-v4 .lr-reading-nav .lr-related-tool {
    margin-top: 6px;
    padding: 6px 0;
    min-height: 36px;
    border-radius: 0;
    background: transparent;
    font-size: 13.5px;
  }
  body.salon-learning.ds-v4 .lr-reading-nav .lr-related-tool::after {
    content: "↗";
    margin-left: 5px;
  }
  /* Hide floating Разделы pill until user scrolls past top inline TOC */
  body.salon-learning.ds-v4:not(.r308-scrolled) .sx-contents {
    opacity: 0;
    pointer-events: none;
    transform: translateY(14px);
  }
  body.salon-learning.ds-v4 .sx-contents {
    transition: opacity 0.2s ease, transform 0.2s ease;
  }
}

/* --------------------------------------------------------------------------
   2. SUPPORT PAGES (priyomnaya, oplata, guarantees): Velvet Dark + Focus Form
   -------------------------------------------------------------------------- */
:root[data-theme="dark"] body.salon-experience.salon-support {
  --paper: #16141d;
  --sheet: #1f1c29;
  --canvas: #16141d;
  --canvas-deep: #1c1926;
  --soft: #2a233d;
  --line: #372f4b;
  --ink: #f3eff9;
  --ink-2: #f3eff9;
  --text: #dfd9ec;
  --muted: #b8afc9;
  --quiet: #b8afc9;
  --accent: #cbb8ff;
  --lime: #d6f6a6;
}

/* Priyomnaya: bring submit CTA cleanly above 900px fold & calm down Listik sidebar */
body.salon-support .sp-intro {
  margin: 12px 0 18px;
}

body.salon-support .sp-question-desk {
  padding: 20px 26px;
}

body.salon-support .sp-topic-choices {
  margin: 12px 0 8px;
}

body.salon-support .sp-topic-hint {
  min-height: 20px;
  margin-bottom: 10px;
}

body.salon-support .sp-question-desk textarea {
  min-height: 76px;
}

body.salon-support .sp-question-desk .sp-field {
  margin-bottom: 10px;
}

body.salon-support .sp-name {
  margin-top: 2px;
}

body.salon-support .sp-name summary {
  min-height: 36px;
  justify-content: flex-start;
  gap: 8px;
}

body.salon-support .sp-name summary::after {
  margin-left: auto;
}

body.salon-support .sp-listik-card {
  background: var(--soft);
  border: 1px solid var(--line);
  color: var(--ink);
}

body.salon-support .sp-listik-card h2 {
  color: var(--ink);
}

body.salon-support .sp-listik-card > .sp-kicker {
  color: var(--accent);
}

body.salon-support .sp-listik-card > p {
  color: var(--muted);
}

body.salon-support .sp-listik-card > .sp-button {
  background: var(--sheet);
  color: var(--accent);
  border: 1px solid var(--line);
}

body.salon-support .sp-listik-card > .sp-button:hover {
  border-color: var(--accent);
  background: var(--paper);
}

@media (max-width: 520px) {
  body.salon-support .sp-topic-choices {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
  }
  body.salon-support .sp-topic-choices button {
    min-height: 44px;
    width: 100%;
    text-align: center;
    font-size: 12.5px;
  }
}

/* --------------------------------------------------------------------------
   3. DASHBOARD AUTH (dashboard.html): Calm Dark Split + Mobile Space & Zero FAB
   -------------------------------------------------------------------------- */
:root[data-theme="dark"] body.salon-workspace .ws-login-story {
  background:
    radial-gradient(62% 68% at 14% 14%, rgba(124, 90, 255, 0.26), transparent 64%),
    linear-gradient(156deg, #211552 0%, #160e38 62%, #110b2b 100%);
  border-right: 1px solid rgba(255, 255, 255, 0.08);
}

body.salon-workspace .ws-login-main .ws-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}

body.salon-workspace .ws-tg-ico {
  width: 18px;
  height: 18px;
  flex: none;
}

@media (max-width: 760px) {
  body.salon-workspace .ws-login-story h1 em {
    margin-left: 0.22em;
  }
  body.salon-workspace:has(.ws-login) .sa-launch,
  body.salon-workspace:has(.ws-login) .assistant-launcher {
    display: none;
  }
}

/* --------------------------------------------------------------------------
   4. KOMISSIYA-0 (komissiya-0.html): Velvet Dark Card + Sticky Clearance + Select
   -------------------------------------------------------------------------- */
body.salon-commission .gz-sticky {
  padding: 18px 42px 18px 22px;
}

body.salon-commission .gz-sticky > span {
  right: 12px;
  top: 10px;
  font-size: 17px;
  line-height: 1;
}

:root[data-theme="dark"] body.salon-commission .gz-question-sheet {
  background: #211c30;
  border: 1px solid #3f355c;
  color: #f3effa;
  box-shadow: 0 20px 38px -18px rgba(4, 2, 14, 0.72);
}

:root[data-theme="dark"] body.salon-commission .gz-shadow-sheet {
  background: #31274a;
}

:root[data-theme="dark"] body.salon-commission .gz-question-sheet > p {
  color: #f3effa;
}

:root[data-theme="dark"] body.salon-commission .gz-question-sheet em,
:root[data-theme="dark"] body.salon-commission .gz-big-quote {
  color: #cbb8ff;
}

:root[data-theme="dark"] body.salon-commission .gz-sheet-kicker,
:root[data-theme="dark"] body.salon-commission .gz-sheet-foot {
  color: #aea4c2;
}

:root[data-theme="dark"] body.salon-commission .gz-sheet-line {
  background: #3a3154;
}

:root[data-theme="dark"] body.salon-commission .gz-sticky {
  background: #21301e;
  border: 1px solid #3b5436;
  color: #d6f6a6;
}

:root[data-theme="dark"] body.salon-commission .gz-sticky em {
  color: #d6f6a6;
}

body.salon-commission .gz-trainer-rail select {
  appearance: none;
  -webkit-appearance: none;
  padding: 10px 38px 10px 14px;
  border-radius: 12px;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%234f4668' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 12px center;
  background-size: 16px 16px;
}

:root[data-theme="dark"] body.salon-commission .gz-trainer-rail select {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%23cdc6e6' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
}

@media (max-width: 760px) {
  body.salon-commission .gz-sticky {
    padding: 12px 32px 12px 16px;
  }
}

/* --------------------------------------------------------------------------
   5. BENEFITS 390px + SERVICES CONFIGURATOR + INDEX #CALC LISTIK YIELD
   -------------------------------------------------------------------------- */
@media (max-width: 520px) {
  body.salon-rewards.ds-v4 .bn-hero .bn-chips {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
    margin-inline: 0;
    padding-inline: 0;
    overflow: visible;
  }
  body.salon-rewards.ds-v4 .bn-hero .bn-chips .bn-chip {
    width: 100%;
    min-height: 52px;
    justify-content: center;
  }
}

/* Services 390px: remove 2-line clamp so descriptions never show 'издания....' */
@media (max-width: 640px) {
  body.salon-catalogue.ds-v4 .sv-row-copy > small {
    display: block;
    -webkit-line-clamp: unset;
    overflow: visible;
  }
}

/* Services desktop right panel: cleaner rhythm without cramped inner scrollbar */
@media (min-width: 1040px) {
  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor-head {
    padding: 16px 22px 10px;
  }
  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor-body {
    padding: 12px 22px 28px;
    -webkit-mask-image: linear-gradient(to bottom, #000 0%, #000 calc(100% - 22px), transparent 100%);
    mask-image: linear-gradient(to bottom, #000 0%, #000 calc(100% - 22px), transparent 100%);
  }
  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-result {
    margin-bottom: 12px;
    padding: 10px 14px;
  }
  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-fieldset {
    margin-bottom: 12px;
  }
  body.salon-catalogue.ds-v4 .sv-editor-dock .sv-editor-footer {
    padding: 14px 22px 16px;
  }
  body.salon-catalogue.ds-v4 .sv-editor-dock .salon-select-trigger,
  body.salon-catalogue.ds-v4 .sv-editor-dock .sc-date-trigger {
    min-height: 46px;
    padding-block: 8px;
    font-size: 14px;
  }
}

/* Index desktop #calc: gracefully yield Listik FAB so 'За сутки x2' is unobstructed */
body.salon-home.hv-calc-focus .sa-launch,
body.salon-home.hv-calc-focus .assistant-launcher {
  opacity: 0;
  pointer-events: none;
  transform: translateY(8px) scale(0.95);
  transition: opacity 0.18s ease, transform 0.18s ease;
}
"""

READ_CTA_TY_MAP = [
    ("Разберём ваш отчёт", "Разберём твой отчёт"),
    ("Разберём вашу ситуацию", "Разберём твою ситуацию"),
    ("Проверим ваш комплект", "Проверим твой комплект"),
    ("Не знаете, что должна написать организация?", "Не знаешь, что должна написать организация?"),
    ("Составим план под ваш срок", "Составим план под твой срок"),
    ("Проверим ваш файл", "Проверим твой файл"),
    ("Разберём вашу тему", "Разберём твою тему"),
    ("Проверим ваш отчёт", "Проверим твой отчёт"),
    ("Разберём вашу главу", "Разберём твою главу"),
    ("Разберём вашу презентацию", "Разберём твою презентацию"),
    ("Нужна рецензия, а образца под вашу тему нет?", "Нужна рецензия, а образца под твою тему нет?"),
    ("Разберём вашу работу", "Разберём твою работу"),
    ("Разберём вашу защиту", "Разберём твою защиту"),
    ("Разберём вашу статью", "Разберём твою статью"),
    ("Хотите понять цену именно вашей работы?", "Хочешь понять цену именно твоей работы?"),
    ("Покажем расчёт по вашей ВКР", "Покажем расчёт по твоей ВКР"),
    ("Хотите понять цену именно вашей курсовой?", "Хочешь понять цену именно твоей курсовой?"),
    ("Покажем расчёт по вашей работе", "Покажем расчёт по твоей работе"),
    ("Проверим ваш список", "Проверим твой список"),
    ("Тема есть, но непонятно, потянете ли вы её?", "Тема есть, но непонятно, потянешь ли её?"),
    ("Проверим вашу тему", "Проверим твою тему"),
    ("Проверим ваш титул", "Проверим твой титул"),
    ("Разберём вашу структуру", "Разберём твою структуру"),
    ("Проверим ваше заключение", "Проверим твоё заключение"),
    ("Проверим ваши выводы", "Проверим твои выводы"),
    ("Разберём вашу подготовку", "Разберём твою подготовку"),
]


def inject_css(html: str, css_href: str) -> str:
    tag = f'<link rel="stylesheet" href="{css_href}">'
    if "salon-wave2-craft.css" in html:
        return re.sub(r'<link rel="stylesheet" href="/assets/css/salon-wave2-craft\.css[^"]*">', tag, html)
    assert "</head>" in html, "Missing </head>"
    return html.replace("</head>", f"  {tag}\n</head>", 1)


def inject_js(html: str, js_src: str) -> str:
    tag = f'<script defer src="{js_src}"></script>'
    if "salon-wave2-craft.js" in html:
        return re.sub(r'<script defer src="/assets/js/salon-wave2-craft\.js[^"]*"></script>', tag, html)
    assert "</body>" in html, "Missing </body>"
    return html.replace("</body>", f"{tag}</body>", 1)


def main():
    assert "!important" not in WAVE2_CSS, "FORBIDDEN: !important in WAVE2_CSS!"

    src_release = os.path.realpath(BASE_RELEASE)
    assert os.path.isdir(src_release), f"Missing base release: {src_release}"

    css_hash = hashlib.sha256(WAVE2_CSS.encode("utf-8")).hexdigest()[:8]
    css_href = f"/assets/css/salon-wave2-craft.css?v=r308-{css_hash}"
    js_hash = hashlib.sha256(WAVE2_JS.encode("utf-8")).hexdigest()[:8]
    js_src = f"/assets/js/salon-wave2-craft.js?v=r308-{js_hash}"

    h = hashlib.sha256()
    h.update(os.path.basename(src_release).encode("utf-8"))
    h.update(WAVE2_CSS.encode("utf-8"))
    h.update(WAVE2_JS.encode("utf-8"))
    tag8 = h.hexdigest()[:8]

    dst_release = os.path.join(RELEASES_DIR, f"release308-deep-sections-craft-{tag8}")
    if os.path.exists(dst_release):
        shutil.rmtree(dst_release)

    print(f"Cloning {src_release} -> {dst_release}")
    shutil.copytree(src_release, dst_release, symlinks=True)

    # 0. Write new CSS & JS
    with open(os.path.join(dst_release, CSS_REL), "w", encoding="utf-8") as f:
        f.write(WAVE2_CSS)
    with open(os.path.join(dst_release, JS_REL), "w", encoding="utf-8") as f:
        f.write(WAVE2_JS)
    print(f"Wrote {CSS_REL} (v=r308-{css_hash}) and {JS_REL} (v=r308-{js_hash})")

    touched = 0

    # 1. All 50 guide-*.html pages
    guide_paths = sorted(glob.glob(os.path.join(dst_release, "guide-*.html")))
    assert len(guide_paths) == 50, f"Expected 50 guide files, found {len(guide_paths)}"
    ty_fixes = 0
    for gp in guide_paths:
        s = open(gp, encoding="utf-8").read()
        for old_t, new_t in READ_CTA_TY_MAP:
            if old_t in s:
                s = s.replace(old_t, new_t)
                ty_fixes += 1
        # Verify no residual "вы/ваш" in .read-cta
        for m in re.finditer(r'<div class="read-cta"[^>]*>.*?</div>', s, re.S):
            low = m.group(0).lower()
            assert "ваш" not in low and " вы " not in low, f"Residual вы/ваш in {os.path.basename(gp)}: {m.group(0)}"
        s = inject_css(s, css_href)
        s = inject_js(s, js_src)
        open(gp, "w", encoding="utf-8").write(s)
        touched += 1
    print(f"Updated {len(guide_paths)} guide pages ({ty_fixes} read-cta 'вы->ты' rewrites + reader CSS/JS)")

    # 2. priyomnaya.html
    p = os.path.join(dst_release, "priyomnaya.html")
    s = open(p, encoding="utf-8").read()
    old_priv = '<span class="sp-private">↗ Только для ответа тебе</span>'
    new_priv = '<span class="sp-private">Только для ответа тебе</span>'
    assert old_priv in s, "priyomnaya.html: .sp-private not found"
    s = s.replace(old_priv, new_priv, 1)
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched += 1
    print("Updated priyomnaya.html (calm sidebar, above-fold CTA, removed fake ↗, velvet dark)")

    # 3. oplata.html (fix live 390px collision 'Вся суммаили')
    p = os.path.join(dst_release, "oplata.html")
    s = open(p, encoding="utf-8").read()
    old_h2 = '<h2 id="sp-payment-title">Вся сумма<br>или <em>по частям.</em></h2>'
    new_h2 = '<h2 id="sp-payment-title">Вся сумма <br>или <em>по&nbsp;частям.</em></h2>'
    assert old_h2 in s, "oplata.html: sp-payment-title not found"
    s = s.replace(old_h2, new_h2, 1)
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched += 1
    print("Updated oplata.html (fixed 'Вся суммаили' mobile collision + velvet dark)")

    # 4. guarantees.html (velvet dark parity)
    p = os.path.join(dst_release, "guarantees.html")
    s = open(p, encoding="utf-8").read()
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched += 1
    print("Updated guarantees.html (velvet dark parity)")

    # 5. dashboard.html + assets/js/salon-workspace.js
    ws_js_path = os.path.join(dst_release, "assets/js/salon-workspace.js")
    ws_js = open(ws_js_path, encoding="utf-8").read()
    old_ws_h1 = '<h1>Твоя работа.<br><em>Твой ритм.</em></h1>'
    new_ws_h1 = '<h1>Твоя работа. <br><em>Твой ритм.</em></h1>'
    assert old_ws_h1 in ws_js, "salon-workspace.js: login H1 not found"
    ws_js = ws_js.replace(old_ws_h1, new_ws_h1, 1)

    tg_svg = (
        '<svg class="ws-tg-ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<path d="M21.4 4.6 3.5 11.5c-1.2.5-1.2 1.2-.2 1.5l4.6 1.4 10.6-6.7c.5-.3 1-.1.6.2l-8.6 7.8-.3 4.8c.5 0 .7-.2 1-.5l2.3-2.2 4.8 3.5c.9.5 1.5.2 1.7-.8l3.1-14.6c.3-1.3-.5-1.9-1.7-1.3Z"/>'
        '</svg>'
    )
    old_tg = "btn('tg-login','Продолжить в Telegram '+icon('arrow'),'','ws-primary')"
    new_tg = f"btn('tg-login','{tg_svg}Продолжить в Telegram','','ws-primary')"
    assert old_tg in ws_js, "salon-workspace.js: tg-login btn not found"
    ws_js = ws_js.replace(old_tg, new_tg, 1)
    open(ws_js_path, "w", encoding="utf-8").write(ws_js)

    p = os.path.join(dst_release, "dashboard.html")
    s = open(p, encoding="utf-8").read()
    s, n_ws = re.subn(r'assets/js/salon-workspace\.js[^"]*', f'assets/js/salon-workspace.js?v=r308-{tag8}', s)
    assert n_ws >= 1, "dashboard.html: salon-workspace.js tag not found"
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched += 1
    print("Updated dashboard.html + salon-workspace.js (space fix, Telegram icon, velvet dark, zero mobile FAB overlap)")

    # 6. komissiya-0.html
    p = os.path.join(dst_release, "komissiya-0.html")
    s = open(p, encoding="utf-8").read()
    replacements = [
        ('<a class="gz-button" href="#rehearsal">Попробовать бесплатно <span aria-hidden="true">↗</span></a>',
         '<a class="gz-button" href="#rehearsal">Попробовать бесплатно <span aria-hidden="true">↓</span></a>'),
        ('data-answer="practice">Нужно доработать <span aria-hidden="true">↗</span></button>',
         'data-answer="practice">Нужно доработать <span aria-hidden="true">↻</span></button>'),
        ('<button type="button" data-share hidden>Скопировать ссылку <span aria-hidden="true">↗</span></button>',
         '<button type="button" data-share hidden>Скопировать ссылку <span aria-hidden="true">→</span></button>'),
    ]
    for old_k, new_k in replacements:
        assert old_k in s, f"komissiya-0.html: missing {old_k}"
        s = s.replace(old_k, new_k, 1)
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched += 1
    print("Updated komissiya-0.html (velvet dark card, sticky clearance, custom select, accurate action arrows)")

    # 7. benefits.html, services.html, index.html
    for fn, needs_js in [("benefits.html", False), ("services.html", False), ("index.html", True)]:
        p = os.path.join(dst_release, fn)
        s = open(p, encoding="utf-8").read()
        s = inject_css(s, css_href)
        if needs_js:
            s = inject_js(s, js_src)
        open(p, "w", encoding="utf-8").write(s)
        touched += 1
    print("Updated benefits.html (2x2 mobile chips), services.html (zero line-clamp dots + tighter panel), index.html (#calc FAB yield)")

    print(f"\nBUILD_OK {dst_release} touched={touched} css={css_href} js={js_src}")


if __name__ == "__main__":
    main()
