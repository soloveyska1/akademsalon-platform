#!/usr/bin/env python3
"""
Release 310 — Homepage Authentic Editorial Craft & Ergonomics Upgrade (akademsalon.ru/)
Built cleanly over release308-deep-sections-craft-37eac22a (replaces over-compressed release309).

Core Design Principle:
Preserve 100% of home-v4's warmth, scale, tactile charm, custom 3D Listik mascot,
Literata italic callout pills, soft lavender .ds-ico squircles, organic Polaroid
masonry review board, asymmetric Left-Dark / Right-Paper #calc split with natural
flex-wrap chips, and gently tilted sample sheets — while fixing every real UX,
viewport-fold, Dark Mode, mobile, and typographic issue with surgical delicacy.

Key Upgrades over release308:
1. Hero (.hv-hero — ~850px, zero fold chop on 1440x900, 100% soul intact):
   - Keep listik-write.webp (eager + high priority so it never flickers) & generous 444px 3D paper stack!
   - Keep original Literata italic numbered callout pills (.hv-legend), balanced spacing so all 3 pills + caption fit cleanly inside 900px!
   - Clean, zero-noise interactive 4-row price table: NO ugly dashed underlines or ALL-CAPS shouting; work names link to SEO pages, prices ([data-hero-pick]) pre-select work in #calc with subtle hover pill feedback + quiet trailing '→'.
   - Remove only the redundant 3-line second .hv-price-note paragraph that caused 1017px overflow.
   - Mobile <= 900px: "copy" "prices" "scene" so prices appear immediately under CTAs, followed by full 3D stack + Listik.
2. Trust Strip (.hv-trust) & Stage Strip (.dg-strip):
   - Keep warm 44x44px lavender .ds-ico squircles on desktop + velvety Dark Mode polish + clean 2x2 grid on 390px mobile.
   - Keep .dg-strip clean and calm (no extra nagging link), with id="stage-help" & clean Russian nbsp typography.
3. Reviews (#reviews — Organic 3-Column Polaroid Masonry Wall, 9 Curated Real Chats):
   - Restore 3-column masonry (columns: 3 280px) + gentle Polaroid micro-tilts (-0.9deg / +0.7deg / -0.35deg) where each card hugs its bubbles naturally (zero empty lavender stretching!).
   - Curate 9 strongest, height-balanced real reviews (3 per column -> ~1020px balanced bottom edge instead of 1601px sprawl), 0 broken tofu □ emojis, 0 double spaces, crisp Dark Mode card borders (#211c34), and 0 blank void on 390px mobile!
4. Steps (.hv-steps):
   - Keep friendly lavender .ds-ico squircles + dashed connector on desktop (with refined Dark Mode violet connector).
   - Compact connected vertical timeline on 390px mobile (44px icon + vertical dashed thread on left, text on right).
5. Calculator (#calc — Asymmetric Left-Dark / Right-Paper Split + Sticky Live-Price Dock):
   - Preserve home-v4's signature asymmetric split (sticky left dark editorial pitch | right floating white sheet) AND natural flex-wrap pill chips!
   - Inside #calc-form, group result + actions into a sleek horizontal sticky checkout dock (position: sticky; bottom: 12px) so live price + Telegram CTA + Order CTA are ALWAYS visible on 1440x900 alongside all 4 controls (even when 'Другие работы' or 'Добавить к работе' is opened!), with 0px clipping on 390px mobile.
6. Samples (.hv-samples), Terms, Sticky FAQ, Final CTA, Fixed Catalog, Footer:
   - Restore tactile paper micro-tilts (-1.2deg / +1deg) & rich shadows in .hv-samples + subtle <small> specimen tags (no nagging extra bottom bar).
   - Remove filler 'честно' in .hv-terms-not; sticky left heading in .hv-faq; calm 1-line note in .hv-final.
   - Fix desktop .hv-catalog summary ('−' & stretched space-between bug), preserve guide-kursovaya-za-nedelyu.html, fix footer 'Вы участвуете' -> 'Ты участвуешь', and smart Listik FAB yield over bottom sections.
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
    var targets = document.querySelectorAll(".hv-hero, .hv-final, .hv-catalog, footer.site-footer");
    if (!targets.length) return;
    var visible = new Set();
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          var ratio = entry.intersectionRatio || 0;
          var isHero = entry.target.classList.contains("hv-hero");
          var active = isHero ? (entry.isIntersecting && ratio >= 0.35) : entry.isIntersecting;
          if (active) visible.add(entry.target);
          else visible.delete(entry.target);
        });
        document.body.classList.toggle("hv-bottom-focus", visible.size > 0);
      },
      { threshold: [0, 0.12, 0.35, 0.6] }
    );
    targets.forEach(function (el) { io.observe(el); });
  }

  function initConsentBarSync() {
    if (!document.body || !document.body.classList.contains("salon-home")) return;
    function sync() {
      var banner = document.getElementById("dg-consent") || document.querySelector(".dg-consent");
      var open = false;
      if (banner && !banner.hidden) {
        var st = window.getComputedStyle(banner);
        open = st.display !== "none" && st.visibility !== "hidden" && banner.offsetHeight > 0;
      }
      document.body.classList.toggle("hv-consent-open", open);
    }
    sync();
    setTimeout(sync, 300);
    setTimeout(sync, 1000);
    document.addEventListener("click", function () { setTimeout(sync, 80); });
    if (typeof MutationObserver === "function") {
      var mo = new MutationObserver(sync);
      mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["hidden", "class", "style"] });
    }
  }

  function init() {
    initHeroPricePicks();
    initBottomFabYield();
    initConsentBarSync();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
"""

HOME_V5_CSS = """/* ==========================================================================
   Academic Salon — Homepage Authentic Craft v5.2 (release310)
   Preserves 100% of home-v4 visual soul · Pure cascade specificity
   ========================================================================== */

body.salon-home.ds-v4 .hv .hv-nw {
  white-space: nowrap;
}

/* --------------------------------------------------------------------------
   1. HERO (.hv-hero: full grandeur + Listik + 440px stack, <= 892px on 1440x900)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-hero {
  column-gap: clamp(32px, 4.2vw, 60px);
  row-gap: 16px;
  padding: clamp(24px, 2.7vw, 34px) clamp(26px, 4.4vw, 62px);
}

body.salon-home.ds-v4 .hv .hv-actions {
  margin-top: 20px;
}

/* Refined, zero-clutter interactive price card */
body.salon-home.ds-v4 .hv .hv-hero-prices {
  max-width: 560px;
  padding: 14px 20px 12px;
  border-radius: 22px;
}

body.salon-home.ds-v4 .hv .hv-prices-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--ds-night-line);
}

body.salon-home.ds-v4 .hv .hv-prices-head strong {
  font: 600 14px/1.3 var(--sans);
  color: var(--ds-on-night-2);
}

body.salon-home.ds-v4 .hv .hv-prices-head a {
  font: 500 13.5px/1.3 var(--sans);
  color: var(--ds-lime);
  text-decoration: none;
  white-space: nowrap;
  flex-shrink: 0;
  opacity: 0.92;
  transition: opacity 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices-head a:hover {
  opacity: 1;
  text-decoration: underline;
  text-underline-offset: 4px;
}

body.salon-home.ds-v4 .hv .hv-prices tr:first-child th,
body.salon-home.ds-v4 .hv .hv-prices tr:first-child td {
  border-top: 0;
}

body.salon-home.ds-v4 .hv .hv-prices th,
body.salon-home.ds-v4 .hv .hv-prices td {
  padding: 8px 0;
  transition: color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices th a {
  color: #ffffff;
  text-decoration: none;
  transition: color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices th a:hover {
  color: var(--ds-lime);
}

body.salon-home.ds-v4 .hv .hv-price-pick {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  margin: -3px -8px;
  padding: 3px 8px;
  border-radius: 8px;
  color: #ffffff;
  font-weight: 650;
  text-decoration: none;
  transition: background-color 0.15s ease, color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-price-pick:hover {
  background: rgba(214, 246, 166, 0.14);
  color: var(--ds-lime);
}

body.salon-home.ds-v4 .hv .hv-prices td:nth-of-type(2) a {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  color: var(--ds-on-night-3);
  text-decoration: none;
  transition: color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices tr:hover td:nth-of-type(2) a {
  color: #ffffff;
}

body.salon-home.ds-v4 .hv .hv-row-arr {
  font-size: 13px;
  opacity: 0.42;
  transition: transform 0.15s ease, opacity 0.15s ease, color 0.15s ease;
}

body.salon-home.ds-v4 .hv .hv-prices tr:hover .hv-row-arr {
  opacity: 1;
  color: var(--ds-lime);
  transform: translateX(2px);
}

/* Generous, readable 3D stack + Listik + original Literata italic pills */
body.salon-home.ds-v4 .hv .hv-stack {
  width: min(100%, 440px);
  aspect-ratio: 480 / 585;
}

body.salon-home.ds-v4 .hv .hv-listik {
  left: -11%;
  bottom: -5%;
  width: min(39%, 178px);
}

body.salon-home.ds-v4 .hv .hv-scene figcaption {
  margin-top: 34px;
}

body.salon-home.ds-v4 .hv .hv-legend {
  gap: 6px;
}

body.salon-home.ds-v4 .hv .hv-legend li {
  gap: 8px;
  padding: 6px 11px 6px 6px;
  font-size: 13.5px;
}

body.salon-home.ds-v4 .hv .hv-legend li::before {
  width: 20px;
  height: 20px;
  font-size: 11px;
}

@media (max-width: 900px) {
  body.salon-home.ds-v4 .hv .hv-hero {
    grid-template-columns: minmax(0, 1fr);
    grid-template-areas:
      "copy"
      "prices"
      "scene";
    row-gap: 28px;
  }
  body.salon-home.ds-v4 .hv .hv-hero-prices {
    max-width: none;
  }
  body.salon-home.ds-v4 .hv .hv-stack {
    width: min(100%, 380px);
  }
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-hero {
    padding: 28px 18px 24px;
    row-gap: 26px;
  }
  body.salon-home.ds-v4 .hv .hv-stack {
    width: min(100%, 312px);
  }
  body.salon-home.ds-v4 .hv .hv-listik {
    width: 116px;
    left: -7%;
    bottom: -6%;
  }
  body.salon-home.ds-v4 .hv .hv-scene figcaption {
    margin-top: 32px;
  }
  body.salon-home.ds-v4 .hv .hv-prices th,
  body.salon-home.ds-v4 .hv .hv-prices td {
    padding: 0;
  }
  body.salon-home.ds-v4 .hv .hv-row-arr {
    display: none;
  }
}

/* --------------------------------------------------------------------------
   2. TRUST STRIP (.hv-trust: keep soft lavender squircles + Dark/Mobile craft)
   -------------------------------------------------------------------------- */
:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-trust .ds-ico,
:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-steps-list .ds-ico {
  background: rgba(148, 122, 255, 0.14);
  border: 1px solid rgba(196, 182, 255, 0.18);
  color: #d4c6ff;
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-trust ul {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px 14px;
  }
  body.salon-home.ds-v4 .hv .hv-trust li {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  body.salon-home.ds-v4 .hv .hv-trust p {
    font-size: 13.5px;
    line-height: 1.4;
  }
}

/* --------------------------------------------------------------------------
   3. VOICES WALL (#reviews: Organic 3-Column Polaroid Masonry, 0 Tofu, Dark AAA)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-voices-wall {
  columns: 3 280px;
  column-gap: 22px;
}

body.salon-home.ds-v4 .hv .hv-voice {
  break-inside: avoid;
  margin: 0 0 22px;
  padding: 10px 10px 15px;
  border-radius: 18px;
  border: 1px solid rgba(27, 21, 49, 0.06);
  background: var(--ds-paper);
  box-shadow: var(--ds-shadow-2);
  transform: rotate(var(--r, 0deg));
  transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}

body.salon-home.ds-v4 .hv .hv-voice:nth-child(3n+1) { --r: -0.85deg; }
body.salon-home.ds-v4 .hv .hv-voice:nth-child(3n+2) { --r: 0.65deg; }
body.salon-home.ds-v4 .hv .hv-voice:nth-child(3n)   { --r: -0.35deg; }

body.salon-home.ds-v4 .hv .hv-voice:hover {
  transform: rotate(0deg) translateY(-4px);
  border-color: var(--ds-line-2);
}

body.salon-home.ds-v4 .hv .hv-voice .rc-text {
  font-family: var(--sans), "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji", sans-serif;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-voice {
  background: #201b32;
  border-color: rgba(196, 182, 255, 0.16);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-voice:hover {
  border-color: rgba(196, 182, 255, 0.38);
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-voices-wall {
    columns: auto;
    display: flex;
    align-items: flex-start;
    gap: 14px;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    margin-inline: -16px;
    padding: 6px 24px 12px 16px;
    scrollbar-width: none;
  }
  body.salon-home.ds-v4 .hv .hv-voices-wall::-webkit-scrollbar {
    display: none;
  }
  body.salon-home.ds-v4 .hv .hv-voice {
    flex: 0 0 82%;
    margin: 0;
    transform: none;
    scroll-snap-align: start;
  }
  /* Smooth mobile carousel height progression (zero 250px void under short stub) */
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(1) { order: 1; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(4) { order: 2; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(9) { order: 3; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(5) { order: 4; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(7) { order: 5; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(2) { order: 6; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(8) { order: 7; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(6) { order: 8; }
  body.salon-home.ds-v4 .hv .hv-voice:nth-child(3) { order: 9; }
}

/* --------------------------------------------------------------------------
   4. STEPS (.hv-steps: lavender squircles + dashed trail, connected mobile)
   -------------------------------------------------------------------------- */
:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-steps-list li:not(:last-child)::after {
  background: repeating-linear-gradient(90deg, rgba(186, 168, 255, 0.32) 0 7px, transparent 7px 13px);
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-steps-list {
    grid-template-columns: minmax(0, 1fr);
    row-gap: 22px;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list li {
    display: grid;
    grid-template-columns: 48px minmax(0, 1fr);
    column-gap: 14px;
    align-items: start;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list li:not(:last-child)::before {
    content: "";
    position: absolute;
    left: 23px;
    top: 52px;
    bottom: -18px;
    width: 2px;
    background: repeating-linear-gradient(180deg, rgba(124, 90, 255, 0.32) 0 5px, transparent 5px 10px);
  }
  body.salon-home.ds-v4 .hv .hv-steps-list .ds-ico {
    grid-column: 1;
    grid-row: 1 / span 2;
    justify-self: center;
    position: relative;
    z-index: 1;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list .ds-title {
    grid-column: 2;
    margin-top: 2px;
  }
  body.salon-home.ds-v4 .hv .hv-steps-list .ds-text {
    grid-column: 2;
    margin-top: 5px;
  }
}

/* --------------------------------------------------------------------------
   5. CALCULATOR (#calc: Signature Asymmetric Left-Dark / Right-Paper Split
      + Natural Flex-Wrap Chips + Live-Price Dock <= 885px + Sticky When Open!)
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-calc {
  overflow: clip;
  display: grid;
  grid-template-columns: minmax(0, 0.78fr) minmax(0, 1.22fr);
  gap: clamp(28px, 4vw, 56px);
  align-items: start;
  padding: clamp(24px, 2.8vw, 32px) clamp(28px, 3.8vw, 48px);
}

body.salon-home.ds-v4 .hv .hv-calc-copy,
body.salon-home.ds-v4 .hv .calc,
body.salon-home.ds-v4 .hv .calc-controls,
body.salon-home.ds-v4 .hv .calc-summary,
body.salon-home.ds-v4 .hv .calc-row,
body.salon-home.ds-v4 .hv .calc .ds-seg,
body.salon-home.ds-v4 .hv .calc .ds-seg .ds-choice,
body.salon-home.ds-v4 .hv .calc .calc-chips {
  min-width: 0;
  max-width: 100%;
}

body.salon-home.ds-v4 .hv .calc {
  gap: 12px;
  padding: clamp(18px, 2vw, 22px);
}

body.salon-home.ds-v4 .hv .calc-controls {
  display: grid;
  gap: 11px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-title {
  margin: 0;
  font-size: clamp(21px, 1.1rem + 0.5vw, 25px);
}

body.salon-home.ds-v4 .hv .calc-controls .calc-row legend {
  margin-bottom: 6px;
}

body.salon-home.ds-v4 .hv .calc-controls .ds-chip {
  min-height: 44px;
  padding: 7px 13px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-chips--compact .ds-chip {
  min-height: 36px;
  padding: 6px 12px;
  font-size: 13.5px;
}

body.salon-home.ds-v4 .hv .calc-controls .ds-seg .ds-chip {
  min-height: 40px;
  padding: 5px 10px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-more {
  margin-top: 5px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-more summary {
  min-height: 30px;
}

body.salon-home.ds-v4 .hv .calc-controls .calc-extras summary {
  min-height: 42px;
}

/* Integrated Horizontal Checkout Dock inside the white .calc sheet */
body.salon-home.ds-v4 .hv .calc-summary {
  position: static;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(248px, auto);
  align-items: center;
  gap: 8px 18px;
  padding: 12px 16px 10px;
  border-radius: 18px;
  background: linear-gradient(135deg, #f3efff 0%, #eae3ff 100%);
  border: 1px solid rgba(92, 62, 208, 0.16);
}

@media (min-width: 681px) {
  body.salon-home.ds-v4 .hv #calc-form:has(details[open]) .calc-summary {
    position: sticky;
    bottom: 12px;
    z-index: 4;
    box-shadow: 0 14px 32px -12px rgba(27, 21, 49, 0.34);
  }
}

body.salon-home.ds-v4 .hv .calc-summary .calc-result {
  padding: 0;
  border-radius: 0;
  background: transparent;
  gap: 2px;
}

body.salon-home.ds-v4 .hv .calc-summary .calc-price {
  font-size: clamp(29px, 2.2vw, 36px);
}

body.salon-home.ds-v4 .hv .calc-summary .calc-meta {
  font-size: 13px;
  line-height: 1.4;
}

body.salon-home.ds-v4 .hv .calc-summary .calc-actions {
  display: grid;
  gap: 7px;
}

body.salon-home.ds-v4 .hv .calc-summary .calc-actions .ds-btn {
  min-height: 44px;
  padding: 0 16px;
  font-size: 14.5px;
}

body.salon-home.ds-v4 .hv .calc-summary .calc-actions .ds-btn--line {
  min-height: 40px;
  font-size: 13.5px;
  background: rgba(255, 255, 255, 0.75);
}

body.salon-home.ds-v4 .hv .calc-summary .calc-foot {
  grid-column: 1 / -1;
  margin: 0;
  padding-top: 8px;
  border-top: 1px solid rgba(92, 62, 208, 0.12);
  font-size: 12.5px;
  text-align: left;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .calc-summary {
  background: linear-gradient(135deg, #251e3d 0%, #1e1833 100%);
  border-color: rgba(196, 182, 255, 0.22);
  box-shadow: 0 14px 32px -12px rgba(6, 3, 22, 0.72);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .calc-summary .calc-actions .ds-btn--line {
  background: rgba(255, 255, 255, 0.05);
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .calc-summary .calc-foot {
  border-top-color: rgba(196, 182, 255, 0.14);
}

@media (max-width: 1100px) {
  body.salon-home.ds-v4 .hv .hv-calc {
    grid-template-columns: minmax(0, 1fr);
    gap: 24px;
  }
  body.salon-home.ds-v4 .hv .hv-calc-copy {
    position: static;
  }
}

@media (max-width: 680px) {
  body.salon-home.ds-v4 .hv .calc-summary {
    position: static;
    grid-template-columns: minmax(0, 1fr);
    gap: 12px;
    padding: 16px;
  }
  body.salon-home.ds-v4 .hv .calc-summary .calc-actions .ds-btn {
    min-height: 48px;
  }
}

@media (max-width: 640px) {
  body.salon-home.ds-v4 .hv .hv-calc {
    padding: 26px 14px 16px;
  }
  body.salon-home.ds-v4 .hv .hv-calc-copy {
    padding-inline: 6px;
  }
  body.salon-home.ds-v4 .hv .calc {
    padding: 18px 14px;
  }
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
    overflow-wrap: break-word;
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
}

/* --------------------------------------------------------------------------
   6. SAMPLES (keep tactile paper tilts + subtle metadata), FAQ, FINAL, CATALOG
   -------------------------------------------------------------------------- */
body.salon-home.ds-v4 .hv .hv-samples .ds-lead a {
  color: var(--ds-violet);
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-samples .ds-lead a {
  color: #cbb8ff;
}

:root[data-theme="dark"] body.salon-home.ds-v4 .hv .hv-samples-row img {
  filter: brightness(0.94);
}

body.salon-home.ds-v4 .hv .hv-samples-row small {
  display: block;
  margin-top: 3px;
  font: 400 13px/1.4 var(--sans);
  color: var(--ds-muted);
}

@media (min-width: 901px) {
  body.salon-home.ds-v4 .hv .hv-faq > div:first-child {
    position: sticky;
    top: 112px;
    align-self: start;
  }
}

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
body.salon-home.hv-bottom-focus .assistant-launcher,
body.salon-home.hv-consent-open .sa-launch,
body.salon-home.hv-consent-open .assistant-launcher {
  opacity: 0;
  pointer-events: none;
  transform: translateY(10px) scale(0.95);
  transition: opacity 0.2s ease, transform 0.2s ease;
}

body.salon-home.ds-v4.hv-consent-open .hv-bar.is-on {
  transform: translateY(110%);
  visibility: hidden;
  pointer-events: none;
}

@media (prefers-reduced-motion: reduce) {
  body.salon-home.ds-v4 .hv .hv-voice,
  body.salon-home.ds-v4 .hv .hv-row-arr,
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
      <img class="hv-listik" src="assets/img/home-v4/listik-write.webp" width="432" height="440" fetchpriority="high" alt="">
    </div>
    <figcaption>
      <ol class="hv-legend">
        <li>Ссылки на&nbsp;источники прямо в&nbsp;тексте</li>
        <li>Рисунок подписан по&nbsp;ГОСТ</li>
        <li>Указано, откуда взяты данные</li>
      </ol>
      <p class="ds-small hv-doc-note">Страница из&nbsp;реального заказа, данные скрыты. <a href="samples.html">Больше&nbsp;примеров</a></p>
    </figcaption>
  </figure>
  <div class="hv-hero-prices">
    <div class="hv-prices-head">
      <strong>Цены и&nbsp;сроки</strong>
      <a href="services.html">Все работы и&nbsp;цены&nbsp;→</a>
    </div>
    <table class="hv-prices">
      <caption class="ds-sr">Цены и обычные сроки</caption>
      <tbody>
        <tr><th scope="row"><a href="kursovaya-rabota.html">Курсовая работа</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="course">от&nbsp;14&nbsp;000&nbsp;₽</a></td><td><a href="#calc" data-hero-pick="course">14–30&nbsp;дней<span class="hv-row-arr" aria-hidden="true">→</span></a></td></tr>
        <tr><th scope="row"><a href="diplomnaya-rabota.html">Диплом, ВКР</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="diplom">от&nbsp;40&nbsp;000&nbsp;₽</a></td><td><a href="#calc" data-hero-pick="diplom">30–60&nbsp;дней<span class="hv-row-arr" aria-hidden="true">→</span></a></td></tr>
        <tr><th scope="row"><a href="otchet-po-praktike.html">Отчёт по&nbsp;практике</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="practice">от&nbsp;14&nbsp;000&nbsp;₽</a></td><td><a href="#calc" data-hero-pick="practice">7–14&nbsp;дней<span class="hv-row-arr" aria-hidden="true">→</span></a></td></tr>
        <tr><th scope="row"><a href="referat.html">Реферат, эссе</a></th><td><a class="hv-price-pick" href="#calc" data-hero-pick="referat">от&nbsp;2&nbsp;500&nbsp;₽</a></td><td><a href="#calc" data-hero-pick="referat">2–7&nbsp;дней<span class="hv-row-arr" aria-hidden="true">→</span></a></td></tr>
      </tbody>
    </table>
    <p class="hv-price-note">В&nbsp;цену уже входят оформление по&nbsp;методичке и&nbsp;исправления по&nbsp;заданию.</p>
  </div>
</section>"""

NEW_VOICES_HTML = """<section class="hv-panel ds-panel hv-voices" id="reviews" aria-labelledby="hv-voices-title">
  <div class="hv-head">
    <div>
      <h2 id="hv-voices-title" class="ds-display-2">Что пишут после сдачи</h2>
      <p class="ds-lead">72&nbsp;сообщения из&nbsp;переписки с&nbsp;клиентами. Нажми на&nbsp;любое&nbsp;— откроется вся переписка и&nbsp;скриншот оригинала.</p>
    </div>
    <a class="ds-link" href="reviews.html">Все отзывы</a>
  </div>
  <div class="hv-voices-wall">
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-05" aria-label="Открыть отзыв: Диплом приняли без единой правки"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-att"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="16" class="rc-ico-bg"/><g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"><path d="M10 11.5h12v9H10z"/><path d="m10.5 12 5.5 4.3 5.5-4.3"/></g></svg><span><b>Письмо научного руководителя</b></span></span><span class="rc-doc">…работа сражает своим избыточным великолепием. Еще чуть-чуть — и готовая дипломная.</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">10:06</span></p><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">А, это мы даже с 1 раза сдали?</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:50</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Да) представляешь)))</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:55</span></p></div><span class="rc-pin-cap">Диплом приняли без единой правки</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-45" aria-label="Открыть отзыв: «5 с отличием!» Позвали в магистратуру"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">5 с отличием <span class="rc-hide" title="Скрыто ради приватности">скрыто</span></span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">11:53</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">В магистратуру позвали</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">11:53</span></p><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">Поздравляю тебя!)</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">12:34</span></p></div><span class="rc-pin-cap">«5 с отличием!» Позвали в магистратуру</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-74" aria-label="Открыть отзыв: «Ура! Все получилось!!!»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Ура! Все получилось!!! 96% оригинальность!!! ИИ-0%</span></p></div><span class="rc-pin-cap">«96% оригинальность, ИИ-0%»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-71" aria-label="Открыть отзыв: «Работа отличная»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><strong>Комментарий научного руководителя клиента</strong><br><span class="rc-text">Здравствуйте! Работа отличная. Даже готов вам предложить совместную статью написать, если хотите. Только вот признайтесь, мат анализ на аутсорс отдавали?) Уж очень он у вас мудрёный. Члены комиссии могут не понять.</span></p></div><span class="rc-pin-cap">«Работа отличная»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-02" aria-label="Открыть отзыв: «У меня 5 без защиты, работа очень хорошая»"><div class="rc-chat rc-compact"><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">Как у тебя сегодня все прошло?</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">00:56</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Супер! У меня 5 без защиты) без защиты, потому что времени не хватило) работа сказал очень хорошая. Спасибо тебе еще раз!</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">08:35</span></p></div><span class="rc-pin-cap">«У меня 5 без защиты, работа очень хорошая»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-12" aria-label="Открыть отзыв: «ВКР — 5!»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">ВКР, 5ка!</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">13:12</span></p><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">Привет, Влад. Поздравляю!</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:17</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Спасибо!</span></p></div><span class="rc-pin-cap">«ВКР&nbsp;— 5!»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-13" aria-label="Открыть отзыв: Диплом на 5, госэкзамены на 5"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Семен, спасибо тебе за твой труд, за помощь и поддержку во всем. Без тебя бы я не справилась. Спасибо!<br>Я защитила диплом на «5»<br>Госы сдала на «5»</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:16</span></p><p class="rc-msg rc-out"><span class="rc-sr">Мастерская: </span><span class="rc-text">Поздравляю!</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">14:16</span></p></div><span class="rc-pin-cap">Диплом на 5, госэкзамены на 5</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-15" aria-label="Открыть отзыв: «Спасибо, особенно за нормоконтроль»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">спасибо большое за проделанную работу<br>особенно за норм контроль<br>удачи тебе по жизни, счастья в отношениях и безупречного здоровья</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">10:36</span></p></div><span class="rc-pin-cap">«Спасибо, особенно за нормоконтроль»</span></a>
    <a class="hv-voice rc-pin rc-scope" href="reviews.html?from=home#review-33" aria-label="Открыть отзыв: «Похвалили — сказали, очень уверенно выступаю»"><div class="rc-chat rc-compact"><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Спасибо<br>Но тут больше молодец ты</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">15:38</span></p><p class="rc-msg rc-in"><span class="rc-sr">Клиент: </span><span class="rc-text">Да, защитить получилось, <span class="rc-hide" title="Скрыто ради приватности">скрыто</span> похвалила, сказала, что очень уверенно выступаю, а меня в душе трясло как стиральную машину</span><span class="rc-gap" aria-hidden="true"></span><span class="rc-time">15:41</span></p></div><span class="rc-pin-cap">«Похвалили&nbsp;— сказали, очень уверенно выступаю»</span></a>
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
    css_href = f"/assets/css/salon-home-v5.css?v=r310-{css_hash}"
    js_hash = hashlib.sha256(HOME_V5_JS.encode("utf-8")).hexdigest()[:8]
    js_src = f"/assets/js/salon-home-v5.js?v=r310-{js_hash}"

    h = hashlib.sha256()
    h.update(os.path.basename(src_release).encode("utf-8"))
    h.update(HOME_V5_CSS.encode("utf-8"))
    h.update(HOME_V5_JS.encode("utf-8"))
    h.update(NEW_HERO_HTML.encode("utf-8"))
    h.update(NEW_VOICES_HTML.encode("utf-8"))
    h.update(NEW_SAMPLES_HTML.encode("utf-8"))
    tag8 = h.hexdigest()[:8]

    dst_release = os.path.join(RELEASES_DIR, f"release310-homepage-authentic-{tag8}")
    if os.path.exists(dst_release):
        shutil.rmtree(dst_release)

    print(f"Cloning {src_release} -> {dst_release}")
    shutil.copytree(src_release, dst_release, symlinks=True)

    with open(os.path.join(dst_release, CSS_REL), "w", encoding="utf-8") as f:
        f.write(HOME_V5_CSS)
    with open(os.path.join(dst_release, JS_REL), "w", encoding="utf-8") as f:
        f.write(HOME_V5_JS)
    print(f"Wrote {CSS_REL} (v=r310-{css_hash}) and {JS_REL} (v=r310-{js_hash})")

    idx_path = os.path.join(dst_release, "index.html")
    s = open(idx_path, encoding="utf-8").read()

    # 1. Replace .hv-hero (restoring Listik + 440px stack + Literata italic pills + clean interactive rows)
    m = re.search(r'<section class="hv-hero ds-night"[^>]*>.*?</section>', s, re.S)
    assert m, "index.html: .hv-hero not found"
    s = s[:m.start()] + NEW_HERO_HTML + s[m.end():]
    print("Updated .hv-hero (Listik + 440px stack + Literata pills + zero-noise interactive rows)")

    # 2. Add id="stage-help" + nbsp polish inside .dg-strip (NO extra nagging link)
    old_dg_open = '<section class="dg-strip" aria-labelledby="dg-strip-title">'
    new_dg_open = '<section class="dg-strip" id="stage-help" aria-labelledby="dg-strip-title">'
    assert old_dg_open in s, "index.html: .dg-strip opener not found"
    s = s.replace(old_dg_open, new_dg_open, 1)

    old_dg_sub = '<p class="dg-strip-sub">Не обязательно отдавать работу целиком: можно проверить главу, ссылки или оформление.</p></div>'
    new_dg_sub = '<p class="dg-strip-sub">Не&nbsp;обязательно отдавать работу целиком: можно проверить главу, ссылки или оформление.</p></div>'
    assert old_dg_sub in s, "index.html: .dg-strip-sub not found"
    s = s.replace(old_dg_sub, new_dg_sub, 1)
    print("Updated .dg-strip (clean #stage-help + nbsp)")

    # 3. Replace #reviews (.hv-voices: 9 curated organic masonry cards, 0 tofu)
    m = re.search(r'<section class="hv-panel ds-panel hv-voices" id="reviews"[^>]*>.*?</section>', s, re.S)
    assert m, "index.html: .hv-voices not found"
    s = s[:m.start()] + NEW_VOICES_HTML + s[m.end():]
    print("Updated #reviews (organic 3-col Polaroid masonry, 9 curated chats, 0 tofu)")

    # 4. Keep #calc asymmetric Left-Dark / Right-Paper split, wrapping controls + sticky bottom dock INSIDE #calc-form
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
    print("Updated #calc (preserved asymmetric Left-Dark / Right-Paper split + sticky live-price dock)")

    # 5. Polish .hv-terms-not copy (remove filler 'честно')
    old_not = 'поэтому честно ручаться за них не можем.'
    new_not = 'поэтому ручаться за&nbsp;них не&nbsp;можем.'
    assert old_not in s, "index.html: hv-terms-not phrase not found"
    s = s.replace(old_not, new_not, 1)

    # 6. Replace .hv-samples (tactile tilted sheets + quiet metadata, no nagging footer)
    m = re.search(r'<section class="hv-panel ds-panel hv-samples"[^>]*>.*?</section>', s, re.S)
    assert m, "index.html: .hv-samples not found"
    s = s[:m.start()] + NEW_SAMPLES_HTML + s[m.end():]
    print("Updated .hv-samples (preserved tactile tilted sheets + quiet specimen tags)")

    # 7. Add calm reassurance micro-note in .hv-final
    old_final_act = '<a class="ds-btn ds-btn--ghost" href="configurator.html">Оставить заявку</a>\n    </div>\n  </div>'
    new_final_act = (
        '<a class="ds-btn ds-btn--ghost" href="configurator.html">Оставить заявку</a>\n    </div>\n'
        '    <p class="hv-final-note">В&nbsp;рабочее время ответим за&nbsp;<span class="hv-nw">15–30&nbsp;минут</span>. Оплата только после согласования сметы.</p>\n  </div>'
    )
    assert old_final_act in s, "index.html: .hv-final actions not found"
    s = s.replace(old_final_act, new_final_act, 1)
    print("Updated .hv-final (calm reassurance micro-note)")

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

    # 10. Inject versioned CSS & JS
    s = inject_css(s, css_href)
    s = inject_js(s, js_src)

    for bad in ["Вы участвуете", "💣", "🙈", "🙏"]:
        assert bad not in s, f"Residual unwanted token in index.html: {bad}"

    open(idx_path, "w", encoding="utf-8").write(s)
    print(f"\nBUILD_OK {dst_release} css={css_href} js={js_src}")


if __name__ == "__main__":
    main()
