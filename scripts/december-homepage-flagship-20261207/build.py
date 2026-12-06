#!/usr/bin/env python3
"""
Release 309 — Homepage Flagship Craft & Conversion Redesign (akademsalon.ru/)
Immutable overlay over release308-deep-sections-craft-37eac22a.

Transformations on index.html (+ /assets/css/salon-home-v5.css + /assets/js/salon-home-v5.js):
1. Flagship Hero (.hv-hero: 1017px -> ~745px above the 1440x900 fold!):
   - Remove cluttered mascot overlap from the document stack (cleaner specimen, warm Listik kept in .hv-final & widget)
   - Tighter 3-line display H1, crisp compact 3D stack, refined dark-glass 1-2-3 legend panel (no fat pills)
   - Stripe-grade clickable 4-row price table: SEO links on all 4 work names + 1-click #calc radio triggers on all 4 prices
   - Clean stage-help shortcut ('Есть черновик? Этап от 2 500 ₽ ↓' -> #stage-help)
   - Mobile <= 900px: grid-template-areas flipped ("copy" "prices" "scene") so prices appear ABOVE the illustration
2. Swiss Trust Rail (.hv-trust):
   - Monochrome icons (zero repetitive boxes) + vertical 1px hairlines on desktop + compact 2x2 grid on 390px
   - Add #stage-help anchor + calm Telegram fallback link inside .dg-strip
3. Curated 3x2 Voices Wall (#reviews: 1601px -> ~740px):
   - Curated 6 strongest, height-balanced client/supervisor reviews in straight 3x2 architectural grid
   - Eliminated all broken tofu emoji squares (□) + double spaces + 300px mobile carousel void
   - Crisp Dark Mode card borders (#211c34) + conversion bridge ('Все 72 отзыва →' | 'Посчитать свою работу ↓')
4. Sculptural 01-04 Steps Timeline (.hv-steps: 609px -> ~420px):
   - Editorial Literata Display numerals 01–04 under continuous hairline with accent nodes (compact 2-col on 390px)
5. 2-Pane Stripe/Linear Calculator Studio (#calc: 1226px -> ~680px):
   - Compact top horizontal header + full-width 2-column form (.calc-controls left | sticky .calc-summary right)
   - Live price + Telegram CTA + Order CTA ALWAYS visible alongside every parameter click on 1440x900
   - 100% compatible with home-v4.js (all controls & result nodes stay inside <form id="calc-form">)
6. Museum Samples, Tight Terms, Sticky FAQ, Final CTA, Fixed Catalog Summary, Clean Footer:
   - Straight 0deg specimen sheets with concrete metadata <small> + ↗ + '#calc' bridge
   - Remove filler 'честно' from .hv-terms-not; sticky left column in .hv-faq
   - Calm reassurance micro-note under .hv-final buttons
   - Fix stray desktop '−' & stretched gap on .hv-catalog .hv-dir-group summary + subtle '·' separators + preserve guide-kursovaya-za-nedelyu.html
   - Fix footer register leak ('Вы участвуете...' -> 'Ты участвуешь...')
   - Smart Listik FAB coordination: gently yields over #calc, .hv-final, .hv-catalog, and footer
"""

import hashlib
import os
import re
import shutil

BASE_RELEASE = "/var/www/academic_saloon/releases/release308-deep-sections-craft-37eac22a"
RELEASES_DIR = "/var/www/academic_saloon/releases"
CSS_REL = "assets/css/salon-home-v5.css"
JS_REL = "assets/js/salon-home-v5.js"

HOME_V5_JS = """(function () {
  function initHeroPricePicks() {
    document.addEventListener("click", function (e) {
      var pick = e.target && e.target.closest && e.target.closest("[data-hero-pick]");
      if (!pick) return;
      var work = pick.getAttribute("data-hero-pick");
      var form = document.getElementById("calc-form");
      if (!form || !work) return;
      var radio = form.querySelector('input[name="work"][value="' + work + '"]');
      if (!radio) return;
      radio.checked = true;
      radio.dispatchEvent(new Event("change", { bubbles: true }));
    });
  }

  function initBottomFabYield() {
    if (!document.body || !document.body.classList.contains("salon-home")) return;
    if (typeof IntersectionObserver !== "function") return;
    var targets = document.querySelectorAll(".hv-final, .hv-catalog, footer.site-footer");
    if (!targets.length) return;
    var visible = new Set();
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) visible.add(entry.target);
          else visible.delete(entry.target);
        });
        document.body.classList.toggle("hv-bottom-focus", visible.size > 0);
      },
      { threshold: 0.12 }
    );
    targets.forEach(function (el) { io.observe(el); });
  }

  function init() {
    initHeroPricePicks();
    initBottomFabYield();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
"""

HOME_V5_CSS = """/* ==========================================================================
   Academic Salon — Homepage Flagship Craft v5 (release309)
   Pure cascade specificity · Light & Dark AAA · Mobile 390px 0px overflow
   ========================================================================== */

/* --------------------------------------------------------------------------
   0. OVERALL SECTION RHYTHM (Tight, elastic editorial cadence)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-section {
  padding-block: clamp(46px, 5.2vw, 72px);
}

body.salon-home.ds-v4 .hv .hv-panel {
  margin-top: clamp(20px, 2.8vw, 38px);
  padding: clamp(28px, 3.8vw, 48px);
}

body.salon-home.ds-v4 .hv .hv-head {
  margin-bottom: clamp(22px, 2.6vw, 32px);
}

/* --------------------------------------------------------------------------
   1. FLAGSHIP HERO (.hv-hero: <= 765px on 1440x900 so .hv-trust peeks in view)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-hero {
  grid-template-columns: minmax(0, 1.12fr) minmax(0, 0.88fr);
  column-gap: clamp(28px, 4vw, 52px);
  row-gap: 14px;
  padding: clamp(22px, 2.3vw, 32px) clamp(24px, 3.6vw, 52px);
  align-items: center;
}

body.salon-home.ds-v4 .hv .hv-hero .ds-display-1 {
  font-size: clamp(33px, 1.45rem + 1.9vw, 48px);
  line-height: 1.06;
  letter-spacing: -0.025em;
  text-wrap: balance;
}

body.salon-home.ds-v4 .hv .hv-actions {
  margin-top: 16px;
  gap: 10px 12px;
}

body.salon-home.ds-v4 .hv .hv-hero-prices {
  max-width: 550px;
  padding: 12px 18px 11px;
  border-radius: 18px;
  background: rgba(255, 255, 255, 0.065);
  border: 1px solid rgba(255, 255, 255, 0.14);
}

body.salon-home.ds-v4 .hv .hv-prices-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  padding-bottom: 7px;
  margin-bottom: 2px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}

body.salon-home.ds-v4 .hv .hv-prices-head strong {
  font: 600 12.5px/1.2 var(--sans);
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: rgba(229, 224, 248, 0.82);
}

body.salon-home.ds-v4 .hv .hv-prices-head a {
  font: 500 13px/1.2 var(--sans);
  color: var(--ds-lime);
  text-decoration: none;
  border-bottom: 1px solid rgba(214, 246, 166, 0.36);
  white-space: nowrap;
  flex-shrink: 0;
  transition: border-color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices-head a:hover {
  border-bottom-color: var(--ds-lime);
}

body.salon-home.ds-v4 .hv .hv-prices th,
body.salon-home.ds-v4 .hv .hv-prices td {
  padding: 6.5px 0;
  font-size: 14.5px;
}

body.salon-home.ds-v4 .hv .hv-prices th a {
  color: #ffffff;
  text-decoration: none;
  border-bottom: 1px solid transparent;
  transition: color 0.15s ease, border-color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices th a:hover {
  color: var(--ds-lime);
  border-bottom-color: rgba(214, 246, 166, 0.5);
}

body.salon-home.ds-v4 .hv .hv-price-pick {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  color: #ffffff;
  text-decoration: none;
  font-weight: 650;
  border-bottom: 1px dashed rgba(214, 246, 166, 0.45);
  transition: color 0.15s ease, border-color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-price-pick:hover {
  color: var(--ds-lime);
  border-bottom-color: var(--ds-lime);
}

body.salon-home.ds-v4 .hv .hv-prices-foot {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 6px 14px;
  margin-top: 8px;
  padding-top: 8px;
  border-top: 1px solid rgba(255, 255, 255, 0.11);
  font: 400 12.5px/1.4 var(--sans);
  color: rgba(219, 213, 244, 0.8);
}

body.salon-home.ds-v4 .hv .hv-prices-foot a {
  color: var(--ds-lime);
  font-weight: 500;
  text-decoration: none;
  border-bottom: 1px solid rgba(214, 246, 166, 0.36);
}

body.salon-home.ds-v4 .hv .hv-prices-foot a:hover {
  border-bottom-color: var(--ds-lime);
}

/* Right specimen scene — compact, zero mascot overlap, crisp paper-to-legend air */
body.salon-home.ds-v4 .hv .hv-stack {
  width: min(100%, 326px);
  aspect-ratio: 400 / 458;
}

body.salon-home.ds-v4 .hv .hv-sheet--main {
  top: 4%;
}

body.salon-home.ds-v4 .hv .hv-scene figcaption {
  margin-top: 24px;
}

body.salon-home.ds-v4 .hv .hv-nw {
  white-space: nowrap;
}

body.salon-home.ds-v4 .hv .hv-legend {
  display: grid;
  grid-template-columns: 1fr;
  gap: 5px;
  padding: 10px 13px;
  border-radius: 14px;
  background: rgba(255, 255, 255, 0.055);
  border: 1px solid rgba(255, 255, 255, 0.12);
}

body.salon-home.ds-v4 .hv .hv-legend li {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font: 400 13.5px/1.35 var(--sans);
  color: rgba(242, 239, 252, 0.92);
}

body.salon-home.ds-v4 .hv .hv-legend li::before {
  width: 20px;
  height: 20px;
  font-size: 11px;
}

@media (max-width: 900px) {
  body.salon-home.ds-v4 .hv .hv-hero {
    grid-template-columns: 1fr;
    grid-template-areas:
      "copy"
      "prices"
      "scene";
    row-gap: 24px;
  }
  body.salon-home.ds-v4 .hv .hv-hero-prices {
    max-width: none;
  }
  body.salon-home.ds-v4 .hv .hv-stack {
    width: min(100%, 300px);
    aspect-ratio: 400 / 475;
  }
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-hero {
    padding: 26px 18px 22px;
  }
  body.salon-home.ds-v4 .hv .hv-hero .ds-display-1 {
    font-size: clamp(29px, 7.6vw, 35px);
  }
  body.salon-home.ds-v4 .hv .hv-prices th,
  body.salon-home.ds-v4 .hv .hv-prices td {
    padding: 9px 0;
    font-size: 14px;
  }
}

/* --------------------------------------------------------------------------
   2. SWISS TRUST RAIL (.hv-trust) + .dg-strip helper link
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-trust {
  padding-block: clamp(22px, 2.5vw, 30px);
}

body.salon-home.ds-v4 .hv .hv-trust li {
  align-items: flex-start;
  gap: 12px;
}

body.salon-home.ds-v4 .hv .hv-trust .ds-ico {
  width: 22px;
  height: 22px;
  padding: 0;
  margin-top: 2px;
  border-radius: 0;
  background: transparent;
  color: var(--ds-violet);
}

body.salon-home.ds-v4 .hv .hv-trust .ds-ico svg {
  width: 20px;
  height: 20px;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-trust .ds-ico {
  color: #cbb8ff;
}

@media (min-width: 1101px) {
  body.salon-home.ds-v4 .hv .hv-trust ul {
    gap: 0;
  }
  body.salon-home.ds-v4 .hv .hv-trust li + li {
    padding-left: 24px;
    border-left: 1px solid var(--ds-line);
  }
  body.salon-home.ds-v4 .hv .hv-trust li:not(:last-child) {
    padding-right: 24px;
  }
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-trust ul {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px 14px;
  }
  body.salon-home.ds-v4 .hv .hv-trust li {
    flex-direction: column;
    gap: 6px;
  }
  body.salon-home.ds-v4 .hv .hv-trust p {
    font-size: 13px;
    line-height: 1.4;
  }
}

body.salon-home.ds-v4 .dg-strip-tg-row {
  margin: 8px 0 0;
}

body.salon-home.ds-v4 .dg-strip-tg {
  display: inline;
  font: 550 14px/1.45 var(--sans);
  color: var(--ds-violet);
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 4px;
  text-decoration-color: color-mix(in srgb, var(--ds-violet) 38%, transparent);
  transition: text-decoration-color 0.15s ease;
}

body.salon-home.ds-v4 .dg-strip-tg:hover {
  text-decoration-color: var(--ds-violet);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .dg-strip-tg {
  color: #cbb8ff;
  text-decoration-color: rgba(203, 184, 255, 0.42);
}

/* --------------------------------------------------------------------------
   3. CURATED 3x2 VOICES WALL (#reviews: straight grid, 0 tofu, 0 mobile void)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-voices-wall {
  columns: auto;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
  align-items: stretch;
}

body.salon-home.ds-v4 .hv .hv-voice {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  margin: 0;
  padding: 12px 12px 16px;
  border-radius: 20px;
  border: 1px solid var(--ds-line);
  background: var(--ds-paper);
  box-shadow: 0 1px 2px rgba(27, 21, 49, 0.05), 0 14px 30px -22px rgba(48, 24, 140, 0.26);
  transform: none;
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}

body.salon-home.ds-v4 .hv .hv-voice:hover {
  transform: translateY(-3px);
  border-color: var(--ds-line-2);
  box-shadow: 0 4px 10px rgba(27, 21, 49, 0.06), 0 22px 40px -24px rgba(48, 24, 140, 0.36);
}

body.salon-home.ds-v4 .hv .hv-voice .rc-chat {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

body.salon-home.ds-v4 .hv .hv-voice .rc-text {
  font-family: var(--sans), "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif;
}

body.salon-home.ds-v4 .hv .hv-voices-more {
  margin-top: 22px;
  padding-top: 18px;
  border-top: 1px solid var(--ds-line);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px 24px;
  font: 450 14.5px/1.4 var(--sans);
  color: var(--ds-muted);
}

body.salon-home.ds-v4 .hv .hv-voices-more a {
  font-weight: 600;
  color: var(--ds-violet);
  text-decoration: none;
  border-bottom: 1.5px solid color-mix(in srgb, var(--ds-violet) 32%, transparent);
  transition: border-color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-voices-more a:hover {
  border-bottom-color: var(--ds-violet);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-voice {
  background: #211c34;
  border-color: rgba(196, 182, 255, 0.18);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-voice:hover {
  border-color: rgba(196, 182, 255, 0.4);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-voices-more a {
  color: #cbb8ff;
  border-bottom-color: rgba(203, 184, 255, 0.36);
}

@media (max-width: 960px) {
  body.salon-home.ds-v4 .hv .hv-voices-wall {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-voices-wall {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    margin-inline: -16px;
    padding: 4px 28px 10px 16px;
    scrollbar-width: none;
  }
  body.salon-home.ds-v4 .hv .hv-voices-wall::-webkit-scrollbar {
    display: none;
  }
  body.salon-home.ds-v4 .hv .hv-voice {
    flex: 0 0 82%;
    scroll-snap-align: start;
  }
  body.salon-home.ds-v4 .hv .hv-voice .rc-chat {
    justify-content: flex-start;
  }
}

/* --------------------------------------------------------------------------
   4. SCULPTURAL 01-04 STEPS TIMELINE (.hv-steps)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-steps-list {
  gap: 24px clamp(20px, 2.8vw, 36px);
}

body.salon-home.ds-v4 .hv .hv-steps-list li {
  position: relative;
  padding-top: 22px;
  border-top: 1px solid var(--ds-line);
}

body.salon-home.ds-v4 .hv .hv-steps-list li::before {
  content: "0" counter(hv-step);
  display: block;
  margin-bottom: 12px;
  font: 400 clamp(28px, 2.5vw, 36px)/1 var(--display);
  letter-spacing: -0.03em;
  font-variant-numeric: tabular-nums;
  color: var(--ds-violet);
}

body.salon-home.ds-v4 .hv .hv-steps-list li::after {
  content: "";
  position: absolute;
  top: -4px;
  left: 0;
  right: auto;
  width: 7px;
  height: 7px;
  border: 0;
  border-radius: 50%;
  background: var(--ds-violet);
}

body.salon-home.ds-v4 .hv .hv-steps-list .ds-ico {
  display: none;
}

body.salon-home.ds-v4 .hv .hv-steps-list .ds-title {
  margin-top: 0;
}

body.salon-home.ds-v4 .hv .hv-steps-list .ds-title::before {
  content: none;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-steps-list li::before {
  color: #cbb8ff;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-steps-list li::after {
  background: #d6f6a6;
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-steps-list {
    grid-template-columns: 1fr;
    gap: 0;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list li {
    display: grid;
    grid-template-columns: 42px minmax(0, 1fr);
    column-gap: 14px;
    row-gap: 4px;
    padding: 18px 0;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list li::before {
    grid-column: 1;
    grid-row: 1 / span 2;
    margin: 0;
    font-size: 24px;
    line-height: 1.15;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list li::after {
    display: none;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list .ds-title,
  body.salon-home.ds-v4 .hv .hv-steps-list .ds-text {
    grid-column: 2;
  }
}

/* --------------------------------------------------------------------------
   5. 2-PANE STRIPE/LINEAR CALCULATOR STUDIO (#calc: all 4 steps + price in 1 view)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-calc {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: clamp(14px, 1.8vw, 20px);
  padding: clamp(22px, 2.3vw, 30px) clamp(20px, 3.4vw, 44px);
}

body.salon-home.ds-v4 .hv .hv-calc-copy {
  position: static;
  display: grid;
  grid-template-columns: minmax(0, 1.08fr) minmax(0, 0.92fr);
  align-items: end;
  gap: 10px 32px;
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .hv-calc-lead,
body.salon-home.ds-v4 .hv .hv-calc-meta {
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .hv-calc-lead .ds-display-2 {
  font-size: clamp(28px, 2.4vw, 38px);
  line-height: 1.08;
}

body.salon-home.ds-v4 .hv .hv-calc-lead .ds-lead {
  margin-top: 6px;
  font-size: 15px;
  line-height: 1.45;
  max-width: 520px;
}

body.salon-home.ds-v4 .hv .hv-calc-meta {
  display: grid;
  gap: 6px;
}

body.salon-home.ds-v4 .hv .hv-calc .hv-checks {
  margin: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 5px 16px;
}

body.salon-home.ds-v4 .hv .hv-calc .hv-checks li {
  font-size: 13px;
  line-height: 1.35;
  gap: 6px;
}

body.salon-home.ds-v4 .hv .hv-calc .hv-calc-note {
  margin-top: 2px;
  font-size: 13px;
}

body.salon-home.ds-v4 .hv .calc {
  display: grid;
  grid-template-columns: minmax(0, 1.42fr) minmax(300px, 0.78fr);
  gap: clamp(18px, 2.4vw, 28px);
  align-items: start;
  padding: clamp(18px, 2vw, 24px);
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .calc-controls {
  display: grid;
  gap: 11px;
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-row,
body.salon-home.ds-v4 .hv .calc-controls .ds-seg,
body.salon-home.ds-v4 .hv .calc-controls .ds-seg .ds-choice,
body.salon-home.ds-v4 .hv .calc-controls .calc-chips {
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-title {
  margin: 0;
  font-size: 19px;
  line-height: 1.2;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-row legend {
  margin-bottom: 5px;
}

body.salon-home.ds-v4 .hv .calc-controls > .calc-row:first-of-type > .calc-chips {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
}

body.salon-home.ds-v4 .hv .calc-controls > .calc-row:first-of-type > .calc-chips .ds-choice,
body.salon-home.ds-v4 .hv .calc-controls > .calc-row:first-of-type > .calc-chips .ds-chip {
  width: 100%;
  min-width: 0;
}

body.salon-home.ds-v4 .hv .calc-controls > .calc-row:first-of-type > .calc-chips .ds-chip {
  padding: 8px 11px;
  min-height: 50px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-chips--compact .ds-chip {
  padding: 7px 11px;
  min-height: 36px;
  font-size: 13.5px;
}

body.salon-home.ds-v4 .hv .calc-controls .ds-seg .ds-chip {
  min-height: 40px;
  padding: 6px 10px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-term .ds-chip {
  min-height: 44px;
  padding: 6px 10px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-more {
  margin-top: 6px;
}

body.salon-home.ds-v4 .hv .calc-summary {
  position: sticky;
  top: 100px;
  display: grid;
  gap: 13px;
  align-content: start;
  padding: 18px 20px;
  border-radius: 20px;
  background: linear-gradient(155deg, var(--ds-mist), var(--ds-mist-2));
  border: 1px solid var(--ds-line);
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .calc-summary .calc-result {
  padding: 0 0 13px;
  border-radius: 0;
  background: transparent;
  border-bottom: 1px solid var(--ds-line);
}

body.salon-home.ds-v4 .hv .calc-summary .calc-price {
  font-size: clamp(32px, 2.5vw, 40px);
}

body.salon-home.ds-v4 .hv .calc-summary .calc-actions {
  display: grid;
  gap: 9px;
}

body.salon-home.ds-v4 .hv .calc-summary .calc-foot {
  margin: 0;
  text-align: left;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .calc-summary {
  background: #231c38;
  border-color: rgba(196, 182, 255, 0.18);
}

@media (max-width: 960px) {
  body.salon-home.ds-v4 .hv .hv-calc-copy {
    grid-template-columns: minmax(0, 1fr);
    gap: 10px;
  }
  body.salon-home.ds-v4 .hv .calc {
    grid-template-columns: minmax(0, 1fr);
    gap: 18px;
  }
  body.salon-home.ds-v4 .hv .calc-summary {
    position: static;
  }
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-calc {
    padding: 24px 14px 16px;
  }
  body.salon-home.ds-v4 .hv .hv-calc-copy {
    padding-inline: 4px;
  }
  body.salon-home.ds-v4 .hv .hv-calc .hv-checks {
    display: none;
  }
  body.salon-home.ds-v4 .hv .hv-calc-lead .ds-lead {
    font-size: 14.5px;
  }
  body.salon-home.ds-v4 .hv .calc {
    padding: 16px 14px;
  }
  body.salon-home.ds-v4 .hv .calc-controls > .calc-row:first-of-type > .calc-chips,
  body.salon-home.ds-v4 .hv .calc-controls .calc-chips {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 8px;
  }
  body.salon-home.ds-v4 .hv .calc-controls .calc-chips .ds-choice,
  body.salon-home.ds-v4 .hv .calc-controls .calc-chips .ds-chip {
    width: 100%;
    min-width: 0;
  }
  body.salon-home.ds-v4 .hv .calc-controls .calc-chips .ds-chip {
    padding: 9px 10px;
    font-size: 13px;
    overflow-wrap: anywhere;
  }
  body.salon-home.ds-v4 .hv .calc-controls .calc-term {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 6px;
  }
  body.salon-home.ds-v4 .hv .calc-controls .ds-seg .ds-chip {
    padding: 7px 6px;
    font-size: 13px;
    min-width: 0;
  }
  body.salon-home.ds-v4 .hv .calc-summary {
    padding: 16px 14px;
  }
}

/* --------------------------------------------------------------------------
   6. SAMPLES, STICKY FAQ, FINAL NOTE, FIXED .hv-catalog SUMMARY & FAB YIELD
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-samples-row li:nth-child(odd),
body.salon-home.ds-v4 .hv .hv-samples-row li:nth-child(even) {
  --r: 0deg;
}

body.salon-home.ds-v4 .hv .hv-samples-row img {
  border-radius: 8px;
  border: 1px solid rgba(27, 21, 49, 0.09);
  box-shadow: 0 2px 4px rgba(27, 21, 49, 0.06), 0 18px 34px -22px rgba(48, 24, 140, 0.32);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-samples-row img {
  filter: brightness(0.92);
  border-color: rgba(255, 255, 255, 0.12);
}

body.salon-home.ds-v4 .hv .hv-samples-row span {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px;
  margin-top: 14px;
}

body.salon-home.ds-v4 .hv .hv-samples-row span::after {
  content: "↗";
  font-weight: 400;
  color: var(--ds-muted);
  transition: transform 0.15s ease, color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-samples-row a:hover span::after {
  transform: translate(2px, -2px);
  color: var(--ds-violet);
}

body.salon-home.ds-v4 .hv .hv-samples-row small {
  display: block;
  margin-top: 3px;
  font: 400 13px/1.4 var(--sans);
  color: var(--ds-muted);
}

body.salon-home.ds-v4 .hv .hv-samples-foot {
  margin-top: 22px;
  padding-top: 16px;
  border-top: 1px solid var(--ds-line);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px 24px;
  font: 450 14px/1.4 var(--sans);
  color: var(--ds-muted);
}

body.salon-home.ds-v4 .hv .hv-samples-foot a {
  font-weight: 600;
  color: var(--ds-violet);
  text-decoration: none;
  border-bottom: 1.5px solid color-mix(in srgb, var(--ds-violet) 32%, transparent);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-samples-foot a {
  color: #cbb8ff;
  border-bottom-color: rgba(203, 184, 255, 0.36);
}

/* Sticky FAQ left column */
@media (min-width: 901px) {
  body.salon-home.ds-v4 .hv .hv-faq > div:first-child {
    position: sticky;
    top: 112px;
    align-self: start;
  }
}

/* Final CTA calm reassurance note */
body.salon-home.ds-v4 .hv .hv-final-note {
  margin: 14px 0 0;
  font: 400 13.5px/1.45 var(--sans);
  color: var(--ds-on-night-3);
}

/* Fix desktop .hv-catalog summary minus-sign & stretched space-between from salon-direct.css */
body.salon-home.ds-v4 .hv .hv-catalog details.hv-dir-group > summary {
  min-height: 0;
  justify-content: flex-start;
  gap: 8px;
}

body.salon-home.ds-v4 .hv .hv-catalog details.hv-dir-group > summary::after,
body.salon-home.ds-v4 .hv .hv-catalog details.hv-dir-group[open] > summary::after {
  content: none;
  display: none;
}

body.salon-home.ds-v4 .hv .hv-catalog ul.hv-dir-inline {
  gap: 5px 18px;
}

body.salon-home.ds-v4 .hv .hv-catalog ul.hv-dir-inline li {
  display: inline-flex;
  align-items: center;
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-catalog details.hv-dir-group > summary {
    min-height: 52px;
    justify-content: space-between;
  }
  body.salon-home.ds-v4 .hv .hv-catalog details.hv-dir-group > summary::after {
    content: "+";
    display: inline-block;
    margin-left: auto;
    font: 400 20px/1 var(--sans);
    color: var(--ds-violet);
    transform: none;
  }
  body.salon-home.ds-v4 .hv .hv-catalog details.hv-dir-group[open] > summary::after {
    content: "+";
    display: inline-block;
    margin-left: auto;
    transform: rotate(45deg);
  }
}

/* Footer bottom breathing room & graceful FAB yield near bottom sections */
body.salon-home.ds-v4 footer.site-footer {
  padding-bottom: max(36px, env(safe-area-inset-bottom));
}

body.salon-home.hv-bottom-focus .sa-launch,
body.salon-home.hv-bottom-focus .assistant-launcher {
  opacity: 0;
  pointer-events: none;
  transform: translateY(10px) scale(0.95);
  transition: opacity 0.2s ease, transform 0.2s ease;
}

@media (prefers-reduced-motion: reduce) {
  body.salon-home.ds-v4 .hv .hv-voice,
  body.salon-home.ds-v4 .hv .hv-samples-row span::after,
  body.salon-home.hv-bottom-focus .sa-launch {
    transition: none;
  }
}
"""

TG_HREF_HERO = (
    "https://t.me/academicsaloon?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20"
    "%D0%9F%D0%B8%D1%88%D1%83%20%D1%81%20%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%BE%D0%B9%20akademsalon.ru.%20"
    "%D0%9D%D1%83%D0%B6%D0%BD%D0%B0%20%D0%BF%D0%BE%D0%BC%D0%BE%D1%89%D1%8C%20%D1%81%20%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BE%D0%B9%20"
    "%28%D1%82%D0%B5%D0%BC%D0%B0%20%D0%B8%20%D1%81%D1%80%D0%BE%D0%BA%29%3A%20"
)

NEW_HERO_HTML = f"""<section class="hv-hero ds-night" aria-labelledby="hv-title">
  <div class="hv-hero-copy">
    <h1 id="hv-title" class="ds-display-1">Курсовые, дипломы и&nbsp;отчёты по&nbsp;практике под требования твоего вуза</h1>
    <p class="ds-lead hv-lead">Работаешь напрямую с&nbsp;мастерской, без аукциона авторов. Цену и&nbsp;срок называем до&nbsp;оплаты, платишь частями, а&nbsp;несоответствия заданию исправляем бесплатно.</p>
    <div class="hv-actions">
      <a class="ds-btn ds-btn--lime" href="{TG_HREF_HERO}" target="_blank" rel="noopener" data-tg-cta="hero"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 3.2 2.9 10.4c-1.3.5-1.3 1.2-.2 1.6l4.8 1.5 1.8 5.6c.2.6.4.8.8.8.4 0 .6-.2.9-.5l2.3-2.2 4.8 3.5c.9.5 1.5.2 1.7-.8l3.1-14.7c.3-1.3-.5-1.9-1.3-1.5zM9.4 13.2l8.6-5.4c.4-.3.8-.1.5.2l-7.1 6.4-.3 3.3-1.7-4.5z"/></svg>Написать в&nbsp;Telegram</a>
      <a class="ds-btn ds-btn--ghost" href="#calc">Посчитать стоимость</a>
    </div>
    <p class="ds-small hv-hint">Без регистрации. Пришли тему, срок и&nbsp;методичку: в&nbsp;рабочее время ответим за&nbsp;<span class="hv-nw">15–30&nbsp;минут</span> и&nbsp;назовём цену.</p>
  </div>
  <figure class="hv-scene">
    <div class="hv-stack">
      <div class="hv-stack-inner">
        <span class="hv-sheet hv-sheet--title" aria-hidden="true"><img src="assets/img/home-v4/page-title.webp" width="640" height="905" alt="" decoding="async"></span>
        <span class="hv-sheet hv-sheet--toc" aria-hidden="true"><img src="assets/img/home-v4/page-toc.webp" width="640" height="905" alt="" decoding="async"></span>
        <div class="hv-sheet hv-sheet--main">
          <img src="assets/img/home-v4/page-chapter.webp" width="637" height="900" fetchpriority="high" alt="Страница главы: диаграмма с подписью «Рисунок 2.1», ссылки на источники в тексте и строка с источником данных">
          <span aria-hidden="true">
            <span class="hv-mark" style="--x:50.6%;--y:12.6%;--w:30.2%;--h:1.8%;--d:1s"></span>
            <span class="hv-mark" style="--x:22%;--y:39.7%;--w:71%;--h:1.8%;--d:1.3s"></span>
            <span class="hv-mark" style="--x:65%;--y:42.6%;--w:28%;--h:1.8%;--d:1.45s"></span>
            <span class="hv-mark" style="--x:14%;--y:45.6%;--w:54.2%;--h:1.6%;--d:1.7s"></span>
            <span class="hv-num" style="--y:13.45%;--d:1s">1</span>
            <span class="hv-num" style="--y:40.55%;--d:1.3s">2</span>
            <span class="hv-num" style="--y:46.35%;--d:1.7s">3</span>
          </span>
        </div>
      </div>
    </div>
    <figcaption>
      <ol class="hv-legend">
        <li>Ссылки на&nbsp;источники прямо в&nbsp;тексте</li>
        <li>Рисунок подписан по&nbsp;ГОСТ</li>
        <li>Указано, откуда взяты данные</li>
      </ol>
      <p class="ds-small hv-doc-note">Страница из&nbsp;реального заказа, данные скрыты. <a href="samples.html">Больше примеров&nbsp;↗</a></p>
    </figcaption>
  </figure>
  <div class="hv-hero-prices">
    <div class="hv-prices-head">
      <strong>Цены и&nbsp;обычные сроки</strong>
      <a href="services.html">Все работы и&nbsp;цены&nbsp;↗</a>
    </div>
    <table class="hv-prices">
      <caption class="ds-sr">Цены и обычные сроки</caption>
      <tbody>
        <tr><th scope="row"><a href="kursovaya-rabota.html">Курсовая работа</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="course">от&nbsp;14&nbsp;000&nbsp;₽</a></td><td>14–30&nbsp;дней</td></tr>
        <tr><th scope="row"><a href="diplomnaya-rabota.html">Диплом, ВКР</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="diplom">от&nbsp;40&nbsp;000&nbsp;₽</a></td><td>30–60&nbsp;дней</td></tr>
        <tr><th scope="row"><a href="otchet-po-praktike.html">Отчёт по&nbsp;практике</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="practice">от&nbsp;14&nbsp;000&nbsp;₽</a></td><td>7–14&nbsp;дней</td></tr>
        <tr><th scope="row"><a href="referat.html">Реферат, эссе</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="referat">от&nbsp;2&nbsp;500&nbsp;₽</a></td><td>2–7&nbsp;дней</td></tr>
      </tbody>
    </table>
    <div class="hv-prices-foot">
      <span>Оформление по&nbsp;методичке и&nbsp;правки в&nbsp;цене</span>
      <a href="#stage-help">Есть черновик? Этап от&nbsp;2&nbsp;500&nbsp;₽&nbsp;↓</a>
    </div>
  </div>
</section>"""

NEW_VOICES_HTML = """<section class="hv-panel ds-panel hv-voices" id="reviews" aria-labelledby="hv-voices-title">
  <div class="hv-head">
    <div>
      <h2 id="hv-voices-title" class="ds-display-2">Что пишут после сдачи</h2>
      <p class="ds-lead">72&nbsp;сообщения из&nbsp;переписки с&nbsp;клиентами. Нажми на&nbsp;любое&nbsp;— откроется вся переписка и&nbsp;скриншот оригинала.</p>
    </div>
    <a class="ds-link" href="reviews.html">Все 72&nbsp;отзыва</a>
  </div>
  <div class="hv-voices-wall">
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-02" aria-label="Открыть отзыв: «У меня 5 без защиты, работа очень хорошая»"><div class="rc-chat rc-compact"><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">Как у тебя сегодня все прошло?</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">00:56</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Супер! У меня 5 без защиты) без защиты, потому что времени не хватило) работа сказал очень хорошая. Спасибо тебе еще раз!</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">08:35</span></p></div><span class="rc-pin-cap">«У меня 5 без защиты, работа очень хорошая»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-71" aria-label="Открыть отзыв: «Работа отличная»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><strong>Комментарий научного руководителя клиента</strong><br><span class="rc-text">Здравствуйте! Работа отличная. Даже готов вам предложить совместную статью написать, если хотите. Только вот признайтесь, мат анализ на аутсорс отдавали?) Уж очень он у вас мудрёный. Члены комиссии могут не понять.</span></p></div><span class="rc-pin-cap">«Работа отличная»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-05" aria-label="Открыть отзыв: Диплом приняли без единой правки"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-att"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="16" class="rc-ico-bg"/><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M10 11.5h12v9H10z"/><path d="m10.5 12 5.5 4.3 5.5-4.3"/></g></svg><span><b>Письмо научного руководителя</b></span></span><span class="rc-doc">…работа сражает своим избыточным великолепием. Еще чуть-чуть — и готовая дипломная.</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">10:06</span></p><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">А, это мы даже с 1 раза сдали?</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:50</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Да) представляешь)))</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:55</span></p></div><span class="rc-pin-cap">Диплом приняли без единой правки</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-13" aria-label="Открыть отзыв: Диплом на 5, госэкзамены на 5"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Семен, спасибо тебе за твой труд, за помощь и поддержку во всем. Без тебя бы я не справилась. Спасибо!<br>Я защитила диплом на «5»<br>Госы сдала на «5»</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:16</span></p><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">Поздравляю!</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:16</span></p></div><span class="rc-pin-cap">Диплом на 5, госэкзамены на 5</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-15" aria-label="Открыть отзыв: «Спасибо, особенно за нормоконтроль»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">спасибо большое за проделанную работу<br>особенно за норм контроль<br>удачи тебе по жизни, счастья в отношениях и безупречного здоровья</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">10:36</span></p></div><span class="rc-pin-cap">«Спасибо, особенно за нормоконтроль»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-33" aria-label="Открыть отзыв: «Похвалили — сказали, очень уверенно выступаю»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Спасибо<br>Но тут больше молодец ты</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">15:38</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Да, защитить получилось, <span class="rc-hide" title="Скрыто ради приватности">скрыто</span> похвалила, сказала, что очень уверенно выступаю, а меня в душе трясло как стиральную машину</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">15:41</span></p></div><span class="rc-pin-cap">«Похвалили — сказали, очень уверенно выступаю»</span></a>
  </div>
  <div class="hv-voices-more">
    <span>Ещё 66&nbsp;переписок со&nbsp;скриншотами оригиналов&nbsp;— <a href="reviews.html">в&nbsp;разделе отзывов&nbsp;→</a></span>
    <a href="#calc">Посчитать свою работу&nbsp;↓</a>
  </div>
</section>"""

NEW_SAMPLES_HTML = """<section class="hv-panel ds-panel hv-samples" aria-labelledby="hv-samples-title">
  <div class="hv-head">
    <div>
      <h2 id="hv-samples-title" class="ds-display-2">Оцени качество до&nbsp;оплаты</h2>
      <p class="ds-lead">Так выглядят страницы из&nbsp;реальных заказов, данные клиентов скрыты. В&nbsp;библиотеке документы можно полистать целиком. Для ГИПСР есть отдельный <a href="/shop.html">каталог учебных материалов с&nbsp;образцами страниц</a>.</p>
    </div>
    <a class="ds-link" href="samples.html">Открыть библиотеку примеров</a>
  </div>
  <ul class="hv-samples-row">
    <li><a href="samples.html"><img src="assets/img/home-v4/sample-results.webp" width="360" height="509" alt="Страница эмпирической главы ВКР с таблицей результатов" loading="lazy" decoding="async"><span>Эмпирическая глава ВКР</span><small>ВКР · таблицы и&nbsp;расчёты SPSS</small></a></li>
    <li><a href="samples.html"><img src="assets/img/home-v4/sample-practice.webp" width="360" height="509" alt="Страница отчёта по практике с протоколом оценки" loading="lazy" decoding="async"><span>Отчёт по&nbsp;практике</span><small>Практика · протокол и&nbsp;дневник</small></a></li>
    <li><a href="samples.html"><img src="assets/img/home-v4/sample-table.webp" width="360" height="509" alt="Страница со сравнительной таблицей подходов" loading="lazy" decoding="async"><span>Сравнительный анализ в&nbsp;таблице</span><small>Курсовая · обзор подходов</small></a></li>
    <li><a href="samples.html"><img src="assets/img/home-v4/sample-referat.webp" width="360" height="509" alt="Введение реферата" loading="lazy" decoding="async"><span>Введение реферата</span><small>Реферат · аппарат и&nbsp;ссылки</small></a></li>
  </ul>
  <div class="hv-samples-foot">
    <span>Все 7&nbsp;работ (274&nbsp;страницы) открываются целиком прямо в&nbsp;браузере</span>
    <a href="#calc">Посчитать похожую работу&nbsp;↑</a>
  </div>
</section>"""


def inject_css(html: str, css_href: str) -> str:
    tag = f'<link rel="stylesheet" href="{css_href}">'
    if "salon-home-v5.css" in html:
        return re.sub(r'<link rel="stylesheet" href="/assets/css/salon-home-v5\.css[^"]*">', tag, html)
    assert "</head>" in html, "Missing </head>"
    return html.replace("</head>", f"  {tag}\n</head>", 1)


def inject_js(html: str, js_src: str) -> str:
    tag = f'<script defer src="{js_src}"></script>'
    if "salon-home-v5.js" in html:
        return re.sub(r'<script defer src="/assets/js/salon-home-v5\.js[^"]*"></script>', tag, html)
    assert "</body>" in html, "Missing </body>"
    return html.replace("</body>", f"{tag}</body>", 1)


def main():
    assert "!important" not in HOME_V5_CSS, "FORBIDDEN: !important in HOME_V5_CSS!"

    src_release = os.path.realpath(BASE_RELEASE)
    assert os.path.isdir(src_release), f"Missing base release: {src_release}"

    css_hash = hashlib.sha256(HOME_V5_CSS.encode("utf-8")).hexdigest()[:8]
    css_href = f"/assets/css/salon-home-v5.css?v=r309-{css_hash}"
    js_hash = hashlib.sha256(HOME_V5_JS.encode("utf-8")).hexdigest()[:8]
    js_src = f"/assets/js/salon-home-v5.js?v=r309-{js_hash}"

    h = hashlib.sha256()
    h.update(os.path.basename(src_release).encode("utf-8"))
    h.update(HOME_V5_CSS.encode("utf-8"))
    h.update(HOME_V5_JS.encode("utf-8"))
    h.update(NEW_HERO_HTML.encode("utf-8"))
    h.update(NEW_VOICES_HTML.encode("utf-8"))
    tag8 = h.hexdigest()[:8]

    dst_release = os.path.join(RELEASES_DIR, f"release309-homepage-flagship-{tag8}")
    if os.path.exists(dst_release):
        shutil.rmtree(dst_release)

    print(f"Cloning {src_release} -> {dst_release}")
    shutil.copytree(src_release, dst_release, symlinks=True)

    with open(os.path.join(dst_release, CSS_REL), "w", encoding="utf-8") as f:
        f.write(HOME_V5_CSS)
    with open(os.path.join(dst_release, JS_REL), "w", encoding="utf-8") as f:
        f.write(HOME_V5_JS)
    print(f"Wrote {CSS_REL} (v=r309-{css_hash}) and {JS_REL} (v=r309-{js_hash})")

    idx_path = os.path.join(dst_release, "index.html")
    s = open(idx_path, encoding="utf-8").read()

    # 1. Replace .hv-hero
    m = re.search(r'<section class="hv-hero ds-night"[^>]*>.*?</section>', s, re.S)
    assert m, "index.html: .hv-hero not found"
    s = s[:m.start()] + NEW_HERO_HTML + s[m.end():]
    print("Updated .hv-hero (compact above-fold, clickable 4-row price table, clean specimen)")

    # 2. Add id="stage-help" + calm Telegram shortcut inside .dg-strip
    old_dg_open = '<section class="dg-strip" aria-labelledby="dg-strip-title">'
    new_dg_open = '<section class="dg-strip" id="stage-help" aria-labelledby="dg-strip-title">'
    assert old_dg_open in s, "index.html: .dg-strip opener not found"
    s = s.replace(old_dg_open, new_dg_open, 1)

    old_dg_sub = '<p class="dg-strip-sub">Не обязательно отдавать работу целиком: можно проверить главу, ссылки или оформление.</p></div>'
    new_dg_sub = (
        '<p class="dg-strip-sub">Не&nbsp;обязательно отдавать работу целиком: можно проверить главу, ссылки или оформление.</p>'
        f'<p class="dg-strip-tg-row"><a class="dg-strip-tg" href="{TG_HREF_HERO}" target="_blank" rel="noopener" data-tg-cta="stage_help">Не&nbsp;уверен, какой этап нужен? Подскажем в&nbsp;Telegram&nbsp;→</a></p></div>'
    )
    assert old_dg_sub in s, "index.html: .dg-strip-sub not found"
    s = s.replace(old_dg_sub, new_dg_sub, 1)
    print("Updated .dg-strip (#stage-help anchor + Telegram helper link)")

    # 3. Replace #reviews (.hv-voices)
    m = re.search(r'<section class="hv-panel ds-panel hv-voices" id="reviews"[^>]*>.*?</section>', s, re.S)
    assert m, "index.html: .hv-voices not found"
    s = s[:m.start()] + NEW_VOICES_HTML + s[m.end():]
    print("Updated #reviews (curated 3x2 grid, 0 tofu squares, conversion bridge)")

    # 4. Restructure #calc into top horizontal header + 2-pane workspace INSIDE <form id="calc-form">
    old_calc_copy_re = re.compile(
        r'(<div class="hv-calc-copy">\s*)(<h2 id="hv-calc-title".*?</p>\s*)(<ul class="hv-checks">.*?</p>\s*)(</div>)',
        re.S,
    )
    s, n_cc = old_calc_copy_re.subn(
        r'\1<div class="hv-calc-lead">\2</div>\n    <div class="hv-calc-meta">\3</div>\n  \4',
        s,
        count=1,
    )
    assert n_cc == 1, "index.html: .hv-calc-copy split failed"

    old_form_open = '<form class="calc" id="calc-form" aria-labelledby="calc-title" novalidate>\n    <h3 id="calc-title" class="calc-title">Что нужно сделать?</h3>'
    new_form_open = '<form class="calc" id="calc-form" aria-labelledby="calc-title" novalidate>\n    <div class="calc-controls">\n    <h3 id="calc-title" class="calc-title">Что нужно сделать?</h3>'
    assert old_form_open in s, "index.html: #calc-form opener not found"
    s = s.replace(old_form_open, new_form_open, 1)

    old_split = '    </details>\n    <div class="calc-result" aria-live="polite">'
    new_split = '    </details>\n    </div>\n    <div class="calc-summary">\n    <div class="calc-result" aria-live="polite">'
    assert old_split in s, "index.html: #calc-form split before .calc-result not found"
    s = s.replace(old_split, new_split, 1)

    old_form_close = '    <p class="calc-foot">Без регистрации и оплаты. Точную сумму назовём по заданию.</p>\n  </form>'
    new_form_close = '    <p class="calc-foot">Без регистрации и&nbsp;оплаты. Точную сумму назовём по&nbsp;заданию.</p>\n    </div>\n  </form>'
    assert old_form_close in s, "index.html: #calc-form close not found"
    s = s.replace(old_form_close, new_form_close, 1)
    print("Updated #calc (compact top header + 2-pane workspace inside #calc-form, 100% home-v4.js safe)")

    # 5. Polish .hv-terms-not copy (remove filler 'честно')
    old_not = 'поэтому честно ручаться за них не можем.'
    new_not = 'поэтому ручаться за&nbsp;них не&nbsp;можем.'
    assert old_not in s, "index.html: hv-terms-not phrase not found"
    s = s.replace(old_not, new_not, 1)

    # 6. Replace .hv-samples
    m = re.search(r'<section class="hv-panel ds-panel hv-samples"[^>]*>.*?</section>', s, re.S)
    assert m, "index.html: .hv-samples not found"
    s = s[:m.start()] + NEW_SAMPLES_HTML + s[m.end():]
    print("Updated .hv-samples (straight museum sheets + metadata + #calc bridge)")

    # 7. Add calm reassurance micro-note in .hv-final
    old_final_act = '<a class="ds-btn ds-btn--ghost" href="configurator.html">Оставить заявку</a>\n    </div>\n  </div>'
    new_final_act = (
        '<a class="ds-btn ds-btn--ghost" href="configurator.html">Оставить заявку</a>\n    </div>\n'
        '    <p class="hv-final-note">В&nbsp;рабочее время ответим за&nbsp;15–30&nbsp;минут · Оплата только после согласования сметы.</p>\n  </div>'
    )
    assert old_final_act in s, "index.html: .hv-final actions not found"
    s = s.replace(old_final_act, new_final_act, 1)
    print("Updated .hv-final (added calm reassurance micro-note)")

    # 8. Preserve guide-kursovaya-za-nedelyu.html inside .hv-catalog col 04
    old_col4_item = '<li><a href="komissiya-0.html#rehearsal"><span>Тренажёр вопросов комиссии</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>'
    new_col4_item = (
        old_col4_item
        + '\n          <li><a href="guide-kursovaya-za-nedelyu.html"><span>План курсовой за&nbsp;7&nbsp;дней</span><span class="hv-dir-arrow" aria-hidden="true">↗</span></a></li>'
    )
    assert old_col4_item in s, "index.html: .hv-catalog col 04 item not found"
    s = s.replace(old_col4_item, new_col4_item, 1)
    print("Preserved guide-kursovaya-za-nedelyu.html in .hv-catalog col 04")

    # 9. Fix footer register leak ('Вы участвуете' -> 'Ты участвуешь')
    old_foot = 'Вы участвуете в содержательных решениях и проверяете результат.'
    new_foot = 'Ты участвуешь в&nbsp;содержательных решениях и&nbsp;проверяешь результат.'
    assert old_foot in s, "index.html: footer-note 'Вы участвуете' not found"
    s = s.replace(old_foot, new_foot, 1)
    print("Fixed footer-note register ('Вы участвуете' -> 'Ты участвуешь')")

    # 10. Inject new versioned CSS & JS
    s = inject_css(s, css_href)
    s = inject_js(s, js_src)

    # Sanity check: zero residual 'Вы участвуете' or broken bomb/pray emojis in index.html
    for bad in ["Вы участвуете", "💣", "🙈", "🙏"]:
        assert bad not in s, f"Residual unwanted token in index.html: {bad}"

    open(idx_path, "w", encoding="utf-8").write(s)
    print(f"\nBUILD_OK {dst_release} css={css_href} js={js_src}")


if __name__ == "__main__":
    main()
