#!/usr/bin/env python3
"""
Release 307 — Editorial Sections Redesign (akademsalon.ru)
Immutable overlay over current live release (release306-semantic-wave2-9d3c6947).

Upgrades:
1. index.html:
   - .hv-terms-grid: 6 boxy SaaS cards -> open-paper 2-col hairline Editorial Terms Ledger
   - .hv-catalog: 46-pill soup -> 4-col Swiss Architectural Editorial Directory (all 46 hrefs preserved!)
2. services.html:
   - .sv-details-links: 26-pill cloud -> 3-col Architectural Directory (all 26 hrefs preserved!)
   - #cat-count: quiet tabular-nums counter (zero pill)
   - #sv-helper-slot: balanced into left .sv-help column under CTA
3. tools.html:
   - Fix overflowing "ГОСТ" badge -> unified Literata workshop marks (Аа, ?, [1], ✓, §, 5′)
     in 3 calm semantic pairs (Sapphire / Sage / Lavender, Light & Dark AAA, zero rosy pink)
   - De-link static metadata lines (.lt-directory small -> muted tabular-nums)
   - Non-breaking spaces in numbers & units
4. knowledge.html:
   - Unified .lr-subnav linear tab bar matching tools.html (zero floating pills)
   - .lb-route steps: translucent night-glass rows (eliminating 3 stark white boxes inside dark hero)
   - .lb-hero-links: clean middot separator between links
   - .lb-card: plain uppercase editorial kicker (zero pill) + quiet bottom-right arrow instead of 25x "Читать разбор"
5. reviews.html:
   - Calm var(--ink) italic H1 parity
   - Hide apologetic #rc-kind-note caption
   - Edge-to-edge .rc-chat band (eliminating card-in-card beige nesting)
   - Prevent orphan ↗ wrap on "Скриншот переписки"
   - Custom editorial <select> chevron (Light & Dark AAA)
6. All 16 salon-entry pages:
   - Replace lingering reddish #f6e9e7 / #9b5d64 .sen-guide-1 card with calm Academic Sapphire (Light & Dark)
   - Restyle .sen-related from wrapping pills into crisp hairline editorial index strip (horizontal scroll on mobile)
7. Surgical polish:
   - guarantees.html: ↗ -> → on the 4 in-page case toggle buttons
   - samples.html: single-row desktop .sm-facts (no orphan 2nd-line chip)
   - magisterskaya-po-psihologii.html: trim 1 line of hero lead so CTA <= 880px
   - kursovaya-po-finansam.html: "Безупречная исходная база" -> "Проверенная исходная база"
"""

import hashlib
import os
import re
import shutil
import sys

BASE_RELEASE = "/var/www/academic_saloon/releases/release306-semantic-wave2-9d3c6947"
RELEASES_DIR = "/var/www/academic_saloon/releases"
CSS_REL = "assets/css/salon-sections-v2.css"
JS_REL = "assets/js/salon-sections-v2.js"

SECTIONS_JS = """(function () {
  var mq = window.matchMedia("(max-width: 640px)");
  function syncCatalogGroups() {
    var groups = document.querySelectorAll(".hv-catalog details.hv-dir-group");
    if (!groups.length) return;
    if (mq.matches) {
      groups.forEach(function (el, idx) {
        if (idx === 0) el.setAttribute("open", "");
        else el.removeAttribute("open");
      });
    } else {
      groups.forEach(function (el) {
        el.setAttribute("open", "");
      });
    }
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", syncCatalogGroups);
  } else {
    syncCatalogGroups();
  }
  if (mq.addEventListener) mq.addEventListener("change", syncCatalogGroups);
})();
"""

SALON_ENTRY_PAGES = [
    "diplomnaya-po-ekonomike.html",
    "diplomnaya-po-psihologii.html",
    "diplomnaya-po-yurisprudencii.html",
    "diplomnaya-rabota.html",
    "kandidatskaya-dissertaciya.html",
    "kursovaya-po-ekonomike.html",
    "kursovaya-po-informatike.html",
    "kursovaya-po-menedzhmentu.html",
    "kursovaya-po-pedagogike.html",
    "kursovaya-po-psihologii.html",
    "kursovaya-po-yurisprudencii.html",
    "kursovaya-rabota.html",
    "magisterskaya-dissertaciya.html",
    "nauchnaya-statya.html",
    "otchet-po-praktike.html",
    "referat.html",
]

SECTIONS_CSS = """/* ==========================================================================
   Academic Salon — Editorial Sections Redesign v2 (release307)
   Pure cascade specificity · Light & Dark AAA · Mobile 390px 0px overflow
   ========================================================================== */

/* --------------------------------------------------------------------------
   1. HOMEPAGE: Open-Paper 2-Col Editorial Terms Ledger (.hv-terms-grid)
   -------------------------------------------------------------------------- */
body.ds-v4 .hv-terms-grid {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  column-gap: clamp(32px, 5vw, 76px);
  row-gap: 0;
}

body.ds-v4 .hv-terms-grid li {
  display: grid;
  grid-template-columns: 32px minmax(0, 1fr);
  column-gap: 18px;
  row-gap: 6px;
  align-items: start;
  padding: 26px 0;
  border: 0;
  border-top: 1px solid var(--ds-line);
  border-radius: 0;
  background: transparent;
  box-shadow: none;
  transform: none;
  transition: border-color 0.16s ease;
}

body.ds-v4 .hv-terms-grid li:nth-last-child(-n+2) {
  border-bottom: 1px solid var(--ds-line);
}

body.ds-v4 .hv-terms-grid li:hover {
  border-top-color: var(--ds-line-2);
  transform: none;
}

body.ds-v4 .hv-terms-grid .ds-ico {
  grid-column: 1;
  grid-row: 1 / span 2;
  width: 28px;
  height: 28px;
  padding: 0;
  margin-top: 2px;
  border-radius: 0;
  background: transparent;
  color: var(--ds-violet);
}

body.ds-v4 .hv-terms-grid .ds-ico svg {
  width: 22px;
  height: 22px;
}

body.ds-v4 .hv-terms-grid .ds-title {
  grid-column: 2;
  margin: 0;
  font-size: 18px;
  line-height: 1.3;
  letter-spacing: -0.01em;
}

body.ds-v4 .hv-terms-grid .ds-text {
  grid-column: 2;
  margin: 0;
  font-size: 15px;
  line-height: 1.58;
  max-width: 46ch;
}

body.ds-v4 .hv-terms-not {
  margin-top: 32px;
}

:root[data-theme="dark"] body.ds-v4 .hv-terms-grid .ds-ico {
  color: #cbb8ff;
}

@media (max-width: 760px) {
  body.ds-v4 .hv-terms-grid {
    grid-template-columns: 1fr;
    gap: 0;
  }
  body.ds-v4 .hv-terms-grid li {
    grid-template-columns: 28px minmax(0, 1fr);
    column-gap: 14px;
    padding: 20px 0;
    border-radius: 0;
  }
  body.ds-v4 .hv-terms-grid li:nth-last-child(2) {
    border-bottom: 0;
  }
  body.ds-v4 .hv-terms-grid .ds-ico {
    width: 24px;
    height: 24px;
    border-radius: 0;
  }
  body.ds-v4 .hv-terms-grid .ds-ico svg {
    width: 20px;
    height: 20px;
  }
}

/* --------------------------------------------------------------------------
   2. HOMEPAGE: 4-Col Swiss Architectural Editorial Directory (.hv-catalog)
   -------------------------------------------------------------------------- */
body.ds-v4 .hv-catalog {
  padding-block: clamp(40px, 5vw, 64px) clamp(44px, 5.5vw, 68px);
  border-top: 1px solid var(--ds-line);
}

body.ds-v4 .hv-catalog-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 12px 28px;
  margin-bottom: clamp(26px, 3.2vw, 38px);
}

body.ds-v4 .hv-catalog-eyebrow {
  display: block;
  margin: 0 0 8px;
  font: 600 10.5px/1.3 var(--sans);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--ds-muted);
}

body.ds-v4 .hv-catalog h2 {
  margin: 0;
  font-family: var(--display);
  font-size: clamp(25px, 1.15rem + 1.15vw, 34px);
  line-height: 1.12;
  letter-spacing: -0.02em;
  font-weight: 500;
  color: var(--ds-ink);
}

body.ds-v4 .hv-catalog-all {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 44px;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font: 600 14.5px/1.25 var(--sans);
  color: var(--ds-violet);
  text-decoration: none;
  border-bottom: 1.5px solid color-mix(in srgb, var(--ds-violet) 32%, transparent);
  transition: color 0.15s ease, border-color 0.15s ease;
}

body.ds-v4 .hv-catalog-all:hover {
  border-bottom-color: var(--ds-violet);
}

body.ds-v4 .hv-catalog-grid {
  display: grid;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.05fr) minmax(0, 1.28fr) minmax(0, 0.95fr);
  gap: clamp(24px, 3.2vw, 44px);
  align-items: start;
}

body.ds-v4 .hv-dir-group {
  min-width: 0;
}

body.ds-v4 .hv-dir-group summary {
  list-style: none;
  pointer-events: none;
  display: flex;
  align-items: baseline;
  gap: 8px;
  padding: 0 0 11px;
  margin: 0 0 10px;
  border-bottom: 1px solid var(--ds-line);
  font: 600 11px/1.3 var(--sans);
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--ds-muted);
}

body.ds-v4 .hv-dir-group summary::-webkit-details-marker {
  display: none;
}

body.ds-v4 .hv-dir-num {
  font-variant-numeric: tabular-nums;
  color: var(--ds-violet);
  font-weight: 700;
}

body.ds-v4 .hv-catalog ul.hv-dir-list {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1px;
  margin: 0;
  padding: 0;
  list-style: none;
}

body.ds-v4 .hv-catalog ul.hv-dir-list a {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  min-height: 34px;
  padding: 5px 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font: 450 14px/1.38 var(--sans);
  color: var(--ds-ink);
  text-decoration: none;
  transition: color 0.15s ease;
}

body.ds-v4 .hv-catalog ul.hv-dir-list a:hover {
  color: var(--ds-violet);
}

body.ds-v4 .hv-dir-sub {
  margin-top: 14px;
}

body.ds-v4 .hv-dir-sub:first-of-type {
  margin-top: 2px;
}

body.ds-v4 .hv-dir-sub-label {
  display: block;
  margin: 0 0 5px;
  font: 600 11px/1.3 var(--sans);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ds-muted);
}

body.ds-v4 .hv-catalog ul.hv-dir-inline {
  display: flex;
  flex-wrap: wrap;
  gap: 2px 14px;
  margin: 0;
  padding: 0;
  list-style: none;
}

body.ds-v4 .hv-catalog ul.hv-dir-inline a {
  display: inline-flex;
  align-items: center;
  min-height: 32px;
  padding: 2px 0;
  border: 0;
  border-bottom: 1px solid transparent;
  border-radius: 0;
  background: transparent;
  font: 450 13.5px/1.4 var(--sans);
  color: var(--ds-ink);
  text-decoration: none;
  transition: color 0.15s ease, border-color 0.15s ease;
}

body.ds-v4 .hv-catalog ul.hv-dir-inline a:hover {
  color: var(--ds-violet);
  border-bottom-color: var(--ds-violet);
}

body.ds-v4 .hv-dir-divider {
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px solid var(--ds-line);
}

body.ds-v4 .hv-dir-arrow {
  color: var(--ds-muted);
  font-size: 13px;
  transition: transform 0.16s ease, color 0.16s ease;
}

body.ds-v4 .hv-catalog ul.hv-dir-list a:hover .hv-dir-arrow {
  color: var(--ds-violet);
  transform: translate(2px, -2px);
}

:root[data-theme="dark"] body.ds-v4 .hv-catalog-all,
:root[data-theme="dark"] body.ds-v4 .hv-dir-num,
:root[data-theme="dark"] body.ds-v4 .hv-catalog ul.hv-dir-list a:hover,
:root[data-theme="dark"] body.ds-v4 .hv-catalog ul.hv-dir-list a:hover .hv-dir-arrow,
:root[data-theme="dark"] body.ds-v4 .hv-catalog ul.hv-dir-inline a:hover {
  color: #cbb8ff;
}

:root[data-theme="dark"] body.ds-v4 .hv-catalog ul.hv-dir-inline a:hover,
:root[data-theme="dark"] body.ds-v4 .hv-catalog-all:hover {
  border-bottom-color: #cbb8ff;
}

@media (max-width: 1080px) {
  body.ds-v4 .hv-catalog-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 28px 36px;
  }
}

@media (max-width: 640px) {
  body.ds-v4 .hv-catalog-grid {
    grid-template-columns: 1fr;
    gap: 0;
  }
  body.ds-v4 .hv-dir-group {
    border-bottom: 1px solid var(--ds-line);
  }
  body.ds-v4 .hv-dir-group summary {
    pointer-events: auto;
    cursor: pointer;
    justify-content: space-between;
    align-items: center;
    min-height: 52px;
    padding: 14px 0;
    margin: 0;
    border-bottom: 0;
    color: var(--ds-ink);
    font-size: 12.5px;
  }
  body.ds-v4 .hv-dir-group summary::after {
    content: "+";
    margin-left: auto;
    font: 400 20px/1 var(--sans);
    color: var(--ds-violet);
    transition: transform 0.18s ease;
  }
  body.ds-v4 .hv-dir-group[open] summary::after {
    transform: rotate(45deg);
  }
  body.ds-v4 .hv-dir-group > ul,
  body.ds-v4 .hv-dir-group > div {
    padding-bottom: 14px;
  }
  body.ds-v4 .hv-catalog ul.hv-dir-list a {
    min-height: 44px;
    padding: 4px 0;
    font-size: 14.5px;
    border-top: 1px solid color-mix(in srgb, var(--ds-line) 55%, transparent);
  }
  body.ds-v4 .hv-catalog ul.hv-dir-list li:first-child a {
    border-top: 0;
  }
  body.ds-v4 .hv-catalog ul.hv-dir-inline a {
    min-height: 44px;
    font-size: 14.5px;
  }
}

/* --------------------------------------------------------------------------
   3. SERVICES: 3-Col Architectural Directory + Quiet Counter + Left Helper
   -------------------------------------------------------------------------- */
body.salon-catalogue.ds-v4 #cat-count {
  padding: 0;
  border-radius: 0;
  background: transparent;
  color: var(--sv-muted);
  font: 500 13.5px/1.3 var(--sans);
  font-variant-numeric: tabular-nums;
}

body.salon-catalogue.ds-v4 .sv-help #sv-helper-slot {
  margin-top: 20px;
}

body.salon-catalogue.ds-v4 .sv-details-links {
  display: block;
  margin-top: clamp(28px, 4vw, 44px);
  padding: clamp(28px, 3.6vw, 40px) 0 clamp(32px, 4vw, 48px);
  border-top: 1px solid var(--sv-line);
}

body.salon-catalogue.ds-v4 .sv-details-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 20px;
  margin-bottom: 22px;
}

body.salon-catalogue.ds-v4 .sv-details-eyebrow {
  margin: 0;
  font: 600 11px/1.3 var(--sans);
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--sv-muted);
}

body.salon-catalogue.ds-v4 .sv-details-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: clamp(22px, 3.2vw, 44px);
  align-items: start;
}

body.salon-catalogue.ds-v4 .sv-details-col h3 {
  display: flex;
  align-items: baseline;
  gap: 8px;
  margin: 0 0 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--sv-line);
  font: 600 11px/1.3 var(--sans);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--sv-muted);
}

body.salon-catalogue.ds-v4 .sv-details-col h3 span {
  font-variant-numeric: tabular-nums;
  color: var(--sv-accent);
  font-weight: 700;
}

body.salon-catalogue.ds-v4 .sv-details-col ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 2px 16px;
}

body.salon-catalogue.ds-v4 .sv-details-links .sv-details-col a {
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  padding: 3px 0;
  border: 0;
  border-bottom: 1px solid transparent;
  border-radius: 0;
  background: transparent;
  font: 450 14px/1.4 var(--sans);
  color: var(--sv-ink);
  text-decoration: none;
  transition: color 0.15s ease, border-color 0.15s ease;
}

body.salon-catalogue.ds-v4 .sv-details-links .sv-details-col a:hover {
  border-bottom-color: var(--sv-accent);
  color: var(--sv-accent);
}

:root[data-theme="dark"] body.salon-catalogue.ds-v4 .sv-details-col h3 span,
:root[data-theme="dark"] body.salon-catalogue.ds-v4 .sv-details-links .sv-details-col a:hover {
  color: #cbb8ff;
}

:root[data-theme="dark"] body.salon-catalogue.ds-v4 .sv-details-links .sv-details-col a:hover {
  border-bottom-color: #cbb8ff;
}

@media (max-width: 760px) {
  body.salon-catalogue.ds-v4 .sv-details-grid {
    grid-template-columns: 1fr;
    gap: 24px;
  }
  body.salon-catalogue.ds-v4 .sv-details-links .sv-details-col a {
    min-height: 44px;
    font-size: 14.5px;
  }
}

/* --------------------------------------------------------------------------
   4. TOOLS: Unified Literata Marks (3 Semantic Pairs) + Calm Metadata
   -------------------------------------------------------------------------- */
body.salon-learning .lt-directory {
  gap: 16px;
}

body.salon-learning .lt-directory > a {
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.2s ease;
}

body.salon-learning .lt-directory > a:hover {
  box-shadow: 0 18px 36px -28px rgba(48, 24, 140, 0.32);
}

body.salon-learning .lt-directory .lt-symbol {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  overflow: hidden;
  font-family: Literata, Georgia, serif;
  font-size: 23px;
  font-weight: 500;
  line-height: 1;
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.02em;
}

body.salon-learning .lt-directory > a .lt-symbol.lt-sym--blue {
  background: #e3ecfb;
  color: #284d91;
}

body.salon-learning .lt-directory > a .lt-symbol.lt-sym--sage {
  background: #e2eed8;
  color: #2e5938;
}

body.salon-learning .lt-directory > a .lt-symbol.lt-sym--violet {
  background: #ece6ff;
  color: #5435b4;
}

:root[data-theme="dark"] body.salon-learning .lt-directory > a .lt-symbol.lt-sym--blue {
  background: #19263c;
  color: #9fc2fb;
  border: 1px solid #30476e;
}

:root[data-theme="dark"] body.salon-learning .lt-directory > a .lt-symbol.lt-sym--sage {
  background: #1c2b22;
  color: #b2dca9;
  border: 1px solid #334f3c;
}

:root[data-theme="dark"] body.salon-learning .lt-directory > a .lt-symbol.lt-sym--violet {
  background: #282040;
  color: #cbb8ff;
  border: 1px solid #483970;
}

body.salon-learning .lt-directory small {
  display: block;
  font-size: 12.5px;
  line-height: 1.4;
  color: var(--lr-muted);
  font-variant-numeric: tabular-nums;
}

body.salon-learning .lt-directory b {
  transition: transform 0.16s ease, color 0.16s ease;
}

body.salon-learning .lt-directory > a:hover b {
  transform: translate(2px, -2px);
}

/* Unified bottom active underline on tools.html subnav */
body.salon-learning .lr-subnav a {
  position: relative;
}

body.salon-learning .lr-subnav a[aria-current="page"]::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: -17px;
  height: 2px;
  background: currentColor;
  border-radius: 2px 2px 0 0;
}

/* --------------------------------------------------------------------------
   5. KNOWLEDGE: Unified Subnav + Night-Glass Route Steps + Zero Pill Cards
   -------------------------------------------------------------------------- */
body.salon-learning.ds-v4 .lr-subnav {
  display: flex;
  flex-wrap: nowrap;
  gap: 24px;
  margin: 0 0 22px;
  padding: 2px 0 0;
  border: 0;
  border-bottom: 1px solid var(--ds-line);
  overflow-x: auto;
  scrollbar-width: none;
}

body.salon-learning.ds-v4 .lr-subnav a {
  position: relative;
  display: inline-flex;
  align-items: center;
  flex: none;
  min-height: 44px;
  padding: 6px 0 12px;
  border: 0;
  border-radius: 0;
  background: transparent;
  color: var(--ds-muted);
  font: 500 14.5px/1.2 var(--sans);
  text-decoration: none;
  white-space: nowrap;
}

body.salon-learning.ds-v4 .lr-subnav a:hover {
  border-color: transparent;
  color: var(--ds-ink);
}

body.salon-learning.ds-v4 .lr-subnav a[aria-current] {
  border-color: transparent;
  background: transparent;
  color: var(--ds-violet);
  font-weight: 600;
}

body.salon-learning.ds-v4 .lr-subnav a[aria-current]::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: -1px;
  height: 2px;
  background: currentColor;
  border-radius: 2px 2px 0 0;
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lr-subnav a[aria-current] {
  color: #cbb8ff;
}

/* Night-glass route rows instead of stark white boxes */
body.salon-learning.ds-v4 .lb-route .lr-route-list a {
  grid-template-columns: 34px minmax(0, 1fr) 20px;
  gap: 12px;
  padding: 13px 14px;
  border-radius: 15px;
  background: rgba(255, 255, 255, 0.065);
  border: 1px solid rgba(255, 255, 255, 0.14);
  color: #ffffff;
  box-shadow: none;
  transition: background-color 0.16s ease, border-color 0.16s ease, transform 0.16s ease;
}

body.salon-learning.ds-v4 .lb-route .lr-route-list a:hover {
  transform: translateX(2px);
  background: rgba(255, 255, 255, 0.115);
  border-color: rgba(214, 246, 166, 0.48);
  box-shadow: none;
}

body.salon-learning.ds-v4 .lb-route .lr-route-number {
  width: 34px;
  height: 34px;
  font-size: 13px;
  font-variant-numeric: tabular-nums;
}

body.salon-learning.ds-v4 .lb-route .lr-route-list strong {
  color: #ffffff;
  font-size: 15px;
}

body.salon-learning.ds-v4 .lb-route .lr-route-list small {
  color: rgba(228, 222, 249, 0.84);
  font-size: 13px;
}

body.salon-learning.ds-v4 .lb-route .lr-route-arrow {
  display: grid;
  place-items: center;
  font-size: 15px;
  color: var(--ds-lime);
  opacity: 0.78;
  transition: transform 0.16s ease, opacity 0.16s ease;
}

body.salon-learning.ds-v4 .lb-route .lr-route-list a:hover .lr-route-arrow {
  opacity: 1;
  transform: translate(2px, -2px);
}

body.salon-learning.ds-v4 .lb-hero-links {
  align-items: center;
  gap: 6px 10px;
}

body.salon-learning.ds-v4 .lb-hero-sep {
  color: rgba(255, 255, 255, 0.42);
  user-select: none;
}

@media (max-width: 640px) {
  body.salon-learning.ds-v4 .lb-hero-sep {
    display: none;
  }
  body.salon-learning.ds-v4 .lb-hero-links {
    gap: 8px 16px;
  }
  body.salon-learning.ds-v4 .lb-quick {
    padding-right: 28px;
    -webkit-mask-image: linear-gradient(90deg, #000 86%, transparent);
    mask-image: linear-gradient(90deg, #000 86%, transparent);
  }
}

/* Guide cards: plain editorial kicker (zero pill) + quiet bottom-right arrow */
body.salon-learning.ds-v4 .lb-card .lb-card-meta {
  gap: 8px;
  min-height: 30px;
  margin: 0;
}

body.salon-learning.ds-v4 .lb-card-meta b {
  padding: 0;
  border-radius: 0;
  background: transparent;
  font: 650 11px/1.2 var(--sans);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--ds-violet);
}

body.salon-learning.ds-v4 .lb-card-meta span {
  font-size: 12.5px;
  color: var(--ds-muted);
  font-variant-numeric: tabular-nums;
}

body.salon-learning.ds-v4 .lb-card-meta span::before {
  content: "·";
  margin-right: 8px;
  opacity: 0.55;
}

body.salon-learning.ds-v4 .lb-card .lb-card-read {
  display: block;
  margin-top: auto;
  padding-top: 14px;
  align-self: flex-end;
  font: 500 17px/1 var(--sans);
  color: var(--ds-muted);
  opacity: 0.6;
  text-decoration: none;
  transition: transform 0.16s ease, opacity 0.16s ease, color 0.16s ease;
}

body.salon-learning.ds-v4 .lb-card:hover .lb-card-read {
  text-decoration: none;
  opacity: 1;
  color: var(--ds-violet);
  transform: translateX(3px);
}

:root[data-theme="dark"] body.salon-learning.ds-v4 .lb-card-meta b,
:root[data-theme="dark"] body.salon-learning.ds-v4 .lb-card:hover .lb-card-read {
  color: #cbb8ff;
}

/* --------------------------------------------------------------------------
   6. REVIEWS: Calm H1 + Seamless Chat Band + Zero Orphan ↗ + Custom Select
   -------------------------------------------------------------------------- */
.rv-main .rw-intro h1 em {
  color: var(--ink);
}

#rc-kind-note {
  display: none;
}

.rv-main .rc-card {
  overflow: hidden;
}

.rv-main .rc-chat {
  margin-inline: -16px;
  padding: 14px 16px;
  border-radius: 0;
  border-top: 1px solid var(--rc-line);
  border-bottom: 1px solid var(--rc-line);
}

.rv-main .rc-foot {
  border-top: 0;
  padding-top: 4px;
  gap: 6px 10px;
}

.rv-main .rc-proof {
  min-width: 0;
  font-size: 12.5px;
}

.rv-main .rc-proof > span {
  white-space: nowrap;
}

.rv-main .rc-foot .rc-copy,
.rv-main .rc-permalink {
  font-size: 12.5px;
  white-space: nowrap;
}

.rv-main .rc-work-filter select {
  appearance: none;
  -webkit-appearance: none;
  padding: 10px 40px 10px 14px;
  border-radius: 12px;
  font-size: 14.5px;
  font-weight: 500;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%234f4668' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 13px center;
  background-size: 16px 16px;
  transition: border-color 0.15s ease;
}

.rv-main .rc-work-filter select:hover {
  border-color: var(--accent, #5435b4);
}

:root[data-theme="dark"] .rv-main .rc-work-filter select {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24' fill='none' stroke='%23cdc6e6' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
}

/* --------------------------------------------------------------------------
   7. SALON-ENTRY (16 pages): Calm Sapphire .sen-guide-1 + Clean .sen-related
   -------------------------------------------------------------------------- */
body .sen-guide.sen-guide-1 {
  background: #ebf2fc;
  border-color: #d0dff5;
}

body .sen-guide.sen-guide-1 .sen-guide-mark {
  color: #284d91;
  box-shadow: 3px 3px 0 rgba(40, 77, 145, 0.09);
}

body .sen-guide.sen-guide-1 .sen-guide-kind {
  color: #284d91;
}

[data-theme="dark"] body .sen-guide.sen-guide-1 {
  background: #192438;
  border-color: #304569;
}

[data-theme="dark"] body .sen-guide.sen-guide-1 .sen-guide-mark,
[data-theme="dark"] body .sen-guide.sen-guide-1 .sen-guide-kind {
  color: #9fc2fb;
}

body .sen-reading .sen-related {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 4px 16px;
  margin-top: 22px;
  padding-top: 16px;
  border-top: 1px solid var(--line);
}

body .sen-reading .sen-related > span {
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
  padding-right: 6px;
  white-space: nowrap;
}

body .sen-reading .sen-related a {
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  padding: 4px 0;
  border: 0;
  border-bottom: 1px solid transparent;
  border-radius: 0;
  background: transparent;
  font-size: 13.5px;
  font-weight: 450;
  color: var(--ink);
  text-decoration: none;
  white-space: nowrap;
  transition: color 0.15s ease, border-color 0.15s ease;
}

body .sen-reading .sen-related a:hover {
  border-bottom-color: var(--sen-deep);
  color: var(--sen-deep);
}

@media (max-width: 640px) {
  body .sen-reading .sen-related {
    flex-wrap: nowrap;
    overflow-x: auto;
    scrollbar-width: none;
    gap: 14px;
    padding-right: 28px;
    padding-bottom: 4px;
    -webkit-mask-image: linear-gradient(90deg, #000 86%, transparent);
    mask-image: linear-gradient(90deg, #000 86%, transparent);
  }
  body .sen-reading .sen-related::-webkit-scrollbar {
    display: none;
  }
  body .sen-reading .sen-related > span {
    flex-basis: auto;
    flex-shrink: 0;
    margin: 0;
  }
  body .sen-reading .sen-related a {
    flex-shrink: 0;
    min-height: 44px;
    padding: 6px 0;
    font-size: 14px;
  }
}

/* --------------------------------------------------------------------------
   8. SAMPLES: Single-Row Desktop .sm-facts (Zero Orphan 2nd Line)
   -------------------------------------------------------------------------- */
@media (min-width: 1040px) {
  body.salon-portfolio.ds-v4 .sm-facts {
    flex-wrap: nowrap;
    gap: 8px;
  }
  body.salon-portfolio.ds-v4 .sm-facts li {
    padding: 5px 14px 5px 5px;
    font-size: 14.5px;
    white-space: nowrap;
  }
}

@media (prefers-reduced-motion: reduce) {
  body.ds-v4 .hv-dir-arrow,
  body.salon-learning .lt-directory > a,
  body.salon-learning .lt-directory b,
  body.salon-learning.ds-v4 .lb-route .lr-route-list a,
  body.salon-learning.ds-v4 .lb-route .lr-route-arrow,
  body.salon-learning.ds-v4 .lb-card .lb-card-read {
    transition: none;
  }
}
"""

INDEX_CATALOG_HTML = """<nav class="hv-catalog" aria-labelledby="hv-catalog-title">
  <div class="hv-catalog-head">
    <div>
      <span class="hv-catalog-eyebrow">Навигация по разделам</span>
      <h2 id="hv-catalog-title">Все форматы, направления и&nbsp;инструменты</h2>
    </div>
    <a class="hv-catalog-all" href="services.html">Открыть расчёт стоимости <span aria-hidden="true">→</span></a>
  </div>
  <div class="hv-catalog-grid">
    <details class="hv-dir-group" open>
      <summary><span class="hv-dir-num">01</span> Виды работ</summary>
      <ul class="hv-dir-list">
        <li><a href="kursovaya-rabota.html"><span>Курсовая работа</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="diplomnaya-rabota.html"><span>Дипломная работа и&nbsp;ВКР</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="otchet-po-praktike.html"><span>Отчёт по&nbsp;практике</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="magisterskaya-dissertaciya.html"><span>Магистерская диссертация</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="kandidatskaya-dissertaciya.html"><span>Кандидатская диссертация</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="nauchnaya-statya.html"><span>Научная статья</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="referat.html"><span>Реферат</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="kontrolnaya-rabota.html"><span>Контрольная работа</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="esse-na-zakaz.html"><span>Эссе</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
      </ul>
    </details>

    <details class="hv-dir-group" open>
      <summary><span class="hv-dir-num">02</span> Правки, этапы и&nbsp;защита</summary>
      <ul class="hv-dir-list">
        <li><a href="razbor-zamechaniy-nauchruka.html"><span>Разбор замечаний научрука</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="redaktura-posle-ii.html"><span>Редактура после ИИ</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="normokontrol-vkr.html"><span>Нормоконтроль ВКР</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="dorabotka-vkr.html"><span>Доработка ВКР и&nbsp;диплома</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="dorabotka-kursovoy.html"><span>Доработка курсовой</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="dorabotka-otcheta-po-praktike.html"><span>Доработка отчёта по&nbsp;практике</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="preddiplomnaya-praktika.html"><span>Преддипломная практика под&nbsp;ВКР</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        <li><a href="podgotovka-k-zashchite-vkr.html"><span>Подготовка к&nbsp;защите ВКР</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
      </ul>
    </details>

    <details class="hv-dir-group" open>
      <summary><span class="hv-dir-num">03</span> По&nbsp;дисциплинам</summary>
      <div>
        <div class="hv-dir-sub">
          <span class="hv-dir-sub-label">Курсовые</span>
          <ul class="hv-dir-inline">
            <li><a href="kursovaya-po-psihologii.html" title="Курсовая по психологии">Психология</a></li>
            <li><a href="kursovaya-po-pedagogike.html" title="Курсовая по педагогике">Педагогика</a></li>
            <li><a href="kursovaya-po-ekonomike.html" title="Курсовая по экономике">Экономика</a></li>
            <li><a href="kursovaya-po-yurisprudencii.html" title="Курсовая по юриспруденции">Юриспруденция</a></li>
            <li><a href="kursovaya-po-menedzhmentu.html" title="Курсовая по менеджменту">Менеджмент</a></li>
            <li><a href="kursovaya-po-informatike.html" title="Курсовая по информатике">Информатика</a></li>
            <li><a href="kursovaya-po-marketingu.html" title="Курсовая по маркетингу">Маркетинг</a></li>
            <li><a href="kursovaya-po-finansam.html" title="Курсовая по финансам и бухучёту">Финансы и&nbsp;бухучёт</a></li>
            <li><a href="kursovaya-po-gmu.html" title="Курсовая и ВКР по ГМУ">ГМУ</a></li>
          </ul>
        </div>
        <div class="hv-dir-sub">
          <span class="hv-dir-sub-label">Дипломы и&nbsp;ВКР</span>
          <ul class="hv-dir-inline">
            <li><a href="diplomnaya-po-psihologii.html" title="Диплом по психологии">Психология</a></li>
            <li><a href="diplomnaya-po-ekonomike.html" title="Диплом по экономике">Экономика</a></li>
            <li><a href="diplomnaya-po-yurisprudencii.html" title="Диплом по юриспруденции">Юриспруденция</a></li>
            <li><a href="diplomnaya-po-menedzhmentu.html" title="ВКР по менеджменту">Менеджмент</a></li>
            <li><a href="diplomnaya-po-pedagogike.html" title="ВКР по педагогике">Педагогика</a></li>
            <li><a href="diplomnaya-po-informatike.html" title="ВКР по информатике и ИТ">Информатика и&nbsp;ИТ</a></li>
            <li><a href="diplomnaya-po-marketingu.html" title="ВКР по маркетингу">Маркетинг</a></li>
            <li><a href="diplomnaya-po-finansam.html" title="ВКР по финансам и бухучёту">Финансы и&nbsp;бухучёт</a></li>
            <li><a href="diplomnaya-po-logopedii.html" title="ВКР по логопедии и дефектологии">Логопедия</a></li>
          </ul>
        </div>
        <div class="hv-dir-sub">
          <span class="hv-dir-sub-label">Магистерские диссертации</span>
          <ul class="hv-dir-inline">
            <li><a href="magisterskaya-po-psihologii.html" title="Магистерская по психологии">Психология</a></li>
            <li><a href="magisterskaya-po-ekonomike.html" title="Магистерская по экономике">Экономика</a></li>
            <li><a href="magisterskaya-po-yurisprudencii.html" title="Магистерская по юриспруденции">Юриспруденция</a></li>
          </ul>
        </div>
      </div>
    </details>

    <details class="hv-dir-group" open>
      <summary><span class="hv-dir-num">04</span> Инструменты и&nbsp;города</summary>
      <div>
        <ul class="hv-dir-list">
          <li><a href="generator-spiska-literatury-gost.html"><span>Генератор литературы по&nbsp;ГОСТ</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
          <li><a href="kalkulyator-rechi-zashchity-vkr.html"><span>Калькулятор речи к&nbsp;защите ВКР</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
          <li><a href="komissiya-0.html#rehearsal"><span>Тренажёр вопросов комиссии</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>
        </ul>
        <div class="hv-dir-divider">
          <span class="hv-dir-sub-label">Онлайн по&nbsp;городам</span>
          <ul class="hv-dir-inline">
            <li><a href="zakazat-vkr-moskva.html" title="Заказать курсовую и ВКР в Москве">Москва</a></li>
            <li><a href="zakazat-vkr-spb.html" title="Заказать курсовую и ВКР в Санкт-Петербурге">Санкт-Петербург</a></li>
            <li><a href="zakazat-vkr-kazan.html" title="Заказать курсовую и ВКР в Казани">Казань</a></li>
            <li><a href="zakazat-vkr-ekaterinburg.html" title="Заказать курсовую и ВКР в Екатеринбурге">Екатеринбург</a></li>
            <li><a href="zakazat-vkr-novosibirsk.html" title="Заказать курсовую и ВКР в Новосибирске">Новосибирск</a></li>
          </ul>
        </div>
      </div>
    </details>
  </div>
</nav>"""

SERVICES_DETAILS_HTML = """<nav class="sv-details-links" aria-label="Подробнее о видах работ">
  <div class="sv-details-head">
    <p class="sv-details-eyebrow">Подробнее о&nbsp;форматах, доработке и&nbsp;направлениях</p>
  </div>
  <div class="sv-details-grid">
    <div class="sv-details-col">
      <h3><span>01</span> Основные форматы</h3>
      <ul>
        <li><a href="kursovaya-rabota.html">Курсовая работа</a></li>
        <li><a href="diplomnaya-rabota.html">Дипломная и&nbsp;ВКР</a></li>
        <li><a href="otchet-po-praktike.html">Отчёт по&nbsp;практике</a></li>
        <li><a href="referat.html">Реферат</a></li>
        <li><a href="magisterskaya-dissertaciya.html">Магистерская</a></li>
        <li><a href="nauchnaya-statya.html">Научная статья</a></li>
        <li><a href="kandidatskaya-dissertaciya.html">Кандидатская</a></li>
        <li><a href="kontrolnaya-rabota.html">Контрольная работа</a></li>
        <li><a href="esse-na-zakaz.html">Эссе</a></li>
      </ul>
    </div>
    <div class="sv-details-col">
      <h3><span>02</span> Доработка и&nbsp;защита</h3>
      <ul>
        <li><a href="redaktura-posle-ii.html">Редактура после ИИ</a></li>
        <li><a href="razbor-zamechaniy-nauchruka.html">Разбор замечаний</a></li>
        <li><a href="normokontrol-vkr.html">Нормоконтроль по&nbsp;ГОСТ</a></li>
        <li><a href="dorabotka-vkr.html">Доработка ВКР</a></li>
        <li><a href="dorabotka-kursovoy.html">Доработка курсовой</a></li>
        <li><a href="dorabotka-otcheta-po-praktike.html">Доработка практики</a></li>
        <li><a href="preddiplomnaya-praktika.html">Преддипломная практика</a></li>
        <li><a href="podgotovka-k-zashchite-vkr.html">Подготовка к&nbsp;защите</a></li>
        <li><a href="komissiya-0.html">Репетиция защиты</a></li>
      </ul>
    </div>
    <div class="sv-details-col">
      <h3><span>03</span> Предметы и&nbsp;города</h3>
      <ul>
        <li><a href="kursovaya-po-gmu.html">Курсовая и&nbsp;ВКР по&nbsp;ГМУ</a></li>
        <li><a href="diplomnaya-po-logopedii.html">ВКР по&nbsp;логопедии</a></li>
        <li><a href="magisterskaya-po-psihologii.html">Магистерская по&nbsp;психологии</a></li>
        <li><a href="zakazat-vkr-moskva.html" title="Заказать курсовую и ВКР в Москве">Москва</a></li>
        <li><a href="zakazat-vkr-spb.html" title="Заказать курсовую и ВКР в Санкт-Петербурге">Санкт-Петербург</a></li>
        <li><a href="zakazat-vkr-kazan.html" title="Заказать курсовую и ВКР в Казани">Казань</a></li>
        <li><a href="zakazat-vkr-ekaterinburg.html" title="Заказать курсовую и ВКР в Екатеринбурге">Екатеринбург</a></li>
        <li><a href="zakazat-vkr-novosibirsk.html" title="Заказать курсовую и ВКР в Новосибирске">Новосибирск</a></li>
      </ul>
    </div>
  </div>
</nav>"""

TOOLS_DIRECTORY_HTML = """<div class="lt-directory"><a href="check.html"><span class="lt-symbol lt-sym--blue" aria-hidden="true">Аа</span><div><h2>Текст</h2><p>Найди длинные фразы, тяжёлые обороты и&nbsp;повторяющиеся слова.</p><small>Фрагмент до&nbsp;8&nbsp;000&nbsp;знаков</small></div><b aria-hidden="true">↗</b></a><a href="audit-temy-vkr.html"><span class="lt-symbol lt-sym--sage" aria-hidden="true">?</span><div><h2>Тема</h2><p>Уточни границы, исследовательский вопрос и&nbsp;доступные данные.</p><small>Тема и&nbsp;направление</small></div><b aria-hidden="true">↗</b></a><a href="proverka-istochnikov-vkr.html"><span class="lt-symbol lt-sym--violet" aria-hidden="true">[1]</span><div><h2>Источники</h2><p>Проверь поля списка. При&nbsp;желании сверь DOI с&nbsp;Crossref.</p><small>До&nbsp;100&nbsp;записей</small></div><b aria-hidden="true">↗</b></a><a href="dosie-nauchruka.html"><span class="lt-symbol lt-sym--blue" aria-hidden="true">✓</span><div><h2>Замечания</h2><p>Получи план действий, сохрани лист и&nbsp;сравни новую версию.</p><small>До&nbsp;трёх замечаний · без&nbsp;регистрации</small></div><b aria-hidden="true">↗</b></a><a href="generator-spiska-literatury-gost.html"><span class="lt-symbol lt-sym--violet" aria-hidden="true">§</span><div><h2>Список литературы по&nbsp;ГОСТ</h2><p>Собери библиографию по&nbsp;ГОСТ&nbsp;Р&nbsp;7.0.5-2008: книги, статьи, сайты, законы и&nbsp;сортировка.</p><small>Бесплатно · сноски и&nbsp;копирование</small></div><b aria-hidden="true">↗</b></a><a href="kalkulyator-rechi-zashchity-vkr.html"><span class="lt-symbol lt-sym--sage" aria-hidden="true">5′</span><div><h2>Тайминг речи ВКР</h2><p>Посчитай точное время доклада, число слайдов и&nbsp;отрепетируй с&nbsp;секундомером.</p><small>Регламент 5&nbsp;/&nbsp;7&nbsp;/&nbsp;10&nbsp;мин · без&nbsp;регистрации</small></div><b aria-hidden="true">↗</b></a></div>"""


def inject_css(html: str, css_href: str) -> str:
    tag = f'<link rel="stylesheet" href="{css_href}">'
    if "salon-sections-v2.css" in html:
        return re.sub(r'<link rel="stylesheet" href="/assets/css/salon-sections-v2\.css[^"]*">', tag, html)
    assert "</head>" in html, "Missing </head>"
    return html.replace("</head>", f"  {tag}\n</head>", 1)


def inject_js(html: str, js_src: str) -> str:
    tag = f'<script defer src="{js_src}"></script>'
    if "salon-sections-v2.js" in html:
        return re.sub(r'<script defer src="/assets/js/salon-sections-v2\.js[^"]*"></script>', tag, html)
    assert "</body>" in html, "Missing </body>"
    return html.replace("</body>", f"{tag}</body>", 1)


def extract_hrefs(fragment: str):
    return set(re.findall(r'href="([^"]+)"', fragment))


def main():
    assert "!important" not in SECTIONS_CSS, "FORBIDDEN: !important found in SECTIONS_CSS!"

    src_release = os.path.realpath(BASE_RELEASE)
    assert os.path.isdir(src_release), f"Missing base release: {src_release}"

    css_hash = hashlib.sha256(SECTIONS_CSS.encode("utf-8")).hexdigest()[:8]
    css_href = f"/assets/css/salon-sections-v2.css?v=r307-{css_hash}"
    js_hash = hashlib.sha256(SECTIONS_JS.encode("utf-8")).hexdigest()[:8]
    js_src = f"/assets/js/salon-sections-v2.js?v=r307-{js_hash}"

    # Compute deterministic release hash
    h = hashlib.sha256()
    h.update(os.path.basename(src_release).encode("utf-8"))
    h.update(SECTIONS_CSS.encode("utf-8"))
    h.update(SECTIONS_JS.encode("utf-8"))
    h.update(INDEX_CATALOG_HTML.encode("utf-8"))
    h.update(SERVICES_DETAILS_HTML.encode("utf-8"))
    h.update(TOOLS_DIRECTORY_HTML.encode("utf-8"))
    tag8 = h.hexdigest()[:8]

    dst_release = os.path.join(RELEASES_DIR, f"release307-sections-redesign-{tag8}")
    if os.path.exists(dst_release):
        shutil.rmtree(dst_release)

    print(f"Cloning {src_release} -> {dst_release}")
    shutil.copytree(src_release, dst_release, symlinks=True)

    # 0. Write new CSS + JS
    css_path = os.path.join(dst_release, CSS_REL)
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(SECTIONS_CSS)
    js_path = os.path.join(dst_release, JS_REL)
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(SECTIONS_JS)
    print(f"Wrote {css_path} (v=r307-{css_hash}) and {js_path} (v=r307-{js_hash})")

    # 0b. Fix U+FF0B fullwidth plus tofu glyph in assets/js/salon-catalogue.js -> ASCII '+'
    cat_js_path = os.path.join(dst_release, "assets/js/salon-catalogue.js")
    cat_js = open(cat_js_path, encoding="utf-8").read()
    assert "\uff0b" in cat_js, "Expected fullwidth plus U+FF0B in salon-catalogue.js"
    cat_js = cat_js.replace("\uff0b", "+")
    open(cat_js_path, "w", encoding="utf-8").write(cat_js)
    print("Fixed fullwidth plus (U+FF0B -> '+') in assets/js/salon-catalogue.js")

    touched = []

    # 1. index.html
    p = os.path.join(dst_release, "index.html")
    s = open(p, encoding="utf-8").read()
    m = re.search(r'<nav class="hv-catalog"[^>]*>.*?</nav>', s, re.S)
    assert m, "index.html: .hv-catalog not found"
    old_hrefs = extract_hrefs(m.group(0))
    new_hrefs = extract_hrefs(INDEX_CATALOG_HTML) - {"services.html"}
    assert old_hrefs == new_hrefs, f"index.html href mismatch! missing={old_hrefs - new_hrefs}, extra={new_hrefs - old_hrefs}"
    assert len(old_hrefs) == 46, f"Expected 46 catalog links, got {len(old_hrefs)}"
    s = s[:m.start()] + INDEX_CATALOG_HTML + s[m.end():]
    s = inject_css(s, css_href)
    s = inject_js(s, js_src)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("index.html")
    print("Updated index.html (46/46 catalog links preserved + terms ledger CSS + mobile accordion JS)")

    # 2. services.html
    p = os.path.join(dst_release, "services.html")
    s = open(p, encoding="utf-8").read()
    m = re.search(r'<nav class="sv-details-links"[^>]*>.*?</nav>', s, re.S)
    assert m, "services.html: .sv-details-links not found"
    old_hrefs = extract_hrefs(m.group(0))
    new_hrefs = extract_hrefs(SERVICES_DETAILS_HTML)
    assert old_hrefs == new_hrefs, f"services.html href mismatch! missing={old_hrefs - new_hrefs}, extra={new_hrefs - old_hrefs}"
    assert len(old_hrefs) == 26, f"Expected 26 services detail links, got {len(old_hrefs)}"
    s = s[:m.start()] + SERVICES_DETAILS_HTML + s[m.end():]

    # Move #sv-helper-slot into left .sv-help column right after "Обсудить задачу"
    helper_old = '<div id="sv-helper-slot"></div></div></section>'
    anchor_left = '<a href="priyomnaya.html">Обсудить задачу</a></div>'
    assert helper_old in s, "services.html: #sv-helper-slot not found in .sv-faq"
    assert anchor_left in s, "services.html: left .sv-help anchor not found"
    s = s.replace(helper_old, '</div></section>', 1)
    s = s.replace(anchor_left, '<a href="priyomnaya.html">Обсудить задачу</a><div id="sv-helper-slot"></div></div>', 1)
    # Cache-bust salon-catalogue.js for ASCII '+' fix
    s, n_js = re.subn(r'assets/js/salon-catalogue\.js[^"]*', f'assets/js/salon-catalogue.js?v=r307-{tag8}', s)
    assert n_js >= 1, "services.html: salon-catalogue.js script tag not found"
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("services.html")
    print("Updated services.html (26/26 links + balanced #sv-helper-slot + ASCII '+' cache-bust)")

    # 3. tools.html
    p = os.path.join(dst_release, "tools.html")
    s = open(p, encoding="utf-8").read()
    m = re.search(r'<div class="lt-directory">.*?</div>(?=<aside class="lr-help")', s, re.S)
    assert m, "tools.html: .lt-directory not found"
    old_hrefs = extract_hrefs(m.group(0))
    new_hrefs = extract_hrefs(TOOLS_DIRECTORY_HTML)
    assert old_hrefs == new_hrefs and len(old_hrefs) == 6, f"tools.html href mismatch: {old_hrefs} vs {new_hrefs}"
    s = s[:m.start()] + TOOLS_DIRECTORY_HTML + s[m.end():]
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("tools.html")
    print("Updated tools.html (6/6 tool cards unified, ГОСТ overflow fixed)")

    # 4. knowledge.html
    p = os.path.join(dst_release, "knowledge.html")
    s = open(p, encoding="utf-8").read()
    # Add clean middot separator between hero links
    old_links = '<a href="tools.html">проверки и паспорт темы</a><a href="samples.html">примеры работ целиком</a>'
    new_links = '<a href="tools.html">проверки и&nbsp;паспорт темы</a><span class="lb-hero-sep" aria-hidden="true">·</span><a href="samples.html">примеры работ целиком</a>'
    assert old_links in s, "knowledge.html: .lb-hero-links pair not found"
    s = s.replace(old_links, new_links, 1)
    # Replace 25x repetitive "Читать разбор" with quiet right-aligned arrow
    read_count = s.count('<span class="lb-card-read">Читать разбор</span>')
    assert read_count >= 20, f"knowledge.html: unexpected .lb-card-read count={read_count}"
    s = s.replace('<span class="lb-card-read">Читать разбор</span>', '<span class="lb-card-read" aria-hidden="true">→</span>')
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("knowledge.html")
    print(f"Updated knowledge.html (unified subnav, night-glass route, {read_count} cards decluttered)")

    # 5. reviews.html
    p = os.path.join(dst_release, "reviews.html")
    s = open(p, encoding="utf-8").read()
    old_rv_title = '<h2 class="rc-title" id="rc-title-73">«Получилось бомбическое 💣эссе»</h2>'
    new_rv_title = '<h2 class="rc-title" id="rc-title-73">«Получилось бомбическое эссе»</h2>'
    assert old_rv_title in s, "reviews.html: rc-title-73 not found"
    s = s.replace(old_rv_title, new_rv_title, 1)
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("reviews.html")
    print("Updated reviews.html (calm H1, seamless chat band, zero orphan ↗, custom select, clean rc-title-73)")

    # 6. All 16 salon-entry pages
    for fn in SALON_ENTRY_PAGES:
        p = os.path.join(dst_release, fn)
        s = open(p, encoding="utf-8").read()
        assert "sen-guide-1" in s and "sen-related" in s, f"{fn} missing sen-guide-1/sen-related"
        s = inject_css(s, css_href)
        open(p, "w", encoding="utf-8").write(s)
        touched.append(fn)
    print(f"Updated {len(SALON_ENTRY_PAGES)} salon-entry pages (sapphire .sen-guide-1 + clean .sen-related)")

    # 7. guarantees.html (↗ -> → on 4 in-page case buttons)
    p = os.path.join(dst_release, "guarantees.html")
    s = open(p, encoding="utf-8").read()
    replaced = 0
    for case in ["fix", "new", "date", "stop"]:
        pat = rf'(data-guarantee-case="{case}"[^>]*>[^<]+<span>)↗(</span>)'
        s, n = re.subn(pat, r'\1→\2', s, count=1)
        assert n == 1, f"guarantees.html: case button {case} not matched"
        replaced += n
    open(p, "w", encoding="utf-8").write(s)
    touched.append("guarantees.html")
    print(f"Updated guarantees.html ({replaced} in-page arrows ↗ -> →)")

    # 8. samples.html (single-row desktop .sm-facts)
    p = os.path.join(dst_release, "samples.html")
    s = open(p, encoding="utf-8").read()
    old_f1 = '<li><b>7</b> работ: от эссе до магистерской</li><li><b>274</b> страницы можно листать</li>'
    new_f1 = '<li><b>7</b> работ в&nbsp;архиве</li><li><b>274</b> стр. можно листать</li>'
    assert old_f1 in s, "samples.html: .sm-facts items not found"
    s = s.replace(old_f1, new_f1, 1)
    s = inject_css(s, css_href)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("samples.html")
    print("Updated samples.html (single-row .sm-facts)")

    # 9. magisterskaya-po-psihologii.html (trim 1 line of hero lead so CTA <= 880px)
    p = os.path.join(dst_release, "magisterskaya-po-psihologii.html")
    s = open(p, encoding="utf-8").read()
    old_lead = (
        '<p class="svx-lead">Помогаем заказать и&nbsp;поэтапно собрать магистерскую диссертацию '
        'по&nbsp;психологии с&nbsp;ясной ценой и&nbsp;сроком до&nbsp;оплаты: выверяем научную новизну, '
        'подбираем валидную психодиагностическую батарею, обрабатываем твою выборку в&nbsp;SPSS '
        'или Jamovi и&nbsp;готовим статью РИНЦ для&nbsp;апробации.</p>'
    )
    new_lead = (
        '<p class="svx-lead">Собираем магистерскую по&nbsp;психологии с&nbsp;ясной ценой и&nbsp;сроком до&nbsp;оплаты: '
        'выверяем новизну, подбираем методики, считаем выборку в&nbsp;SPSS или Jamovi и&nbsp;готовим статью РИНЦ.</p>'
    )
    assert old_lead in s, "magisterskaya-po-psihologii.html: svx-lead not found"
    s = s.replace(old_lead, new_lead, 1)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("magisterskaya-po-psihologii.html")
    print("Updated magisterskaya-po-psihologii.html (concise hero lead)")

    # 10. kursovaya-po-finansam.html (anti-slop adjective polish)
    p = os.path.join(dst_release, "kursovaya-po-finansam.html")
    s = open(p, encoding="utf-8").read()
    assert "Безупречная исходная база" in s, "kursovaya-po-finansam.html: phrase not found"
    s = s.replace("Безупречная исходная база", "Проверенная исходная база", 1)
    open(p, "w", encoding="utf-8").write(s)
    touched.append("kursovaya-po-finansam.html")
    print("Updated kursovaya-po-finansam.html (Безупречная -> Проверенная)")

    print(f"\nBUILD_OK {dst_release} touched={len(touched)} css={css_href}")


if __name__ == "__main__":
    main()
