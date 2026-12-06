"""Build release296-editorial-craft over release295-trust-tools-36a75d07.

Zero-AI-slop editorial redesign across all 7 page families on akademsalon.ru:
  1. Homepage (index.html, home-v4.html): open-paper asymmetric hairline route-row band + honest prices
  2. 16 Commercial Service Entry pages (body.salon-entry): asymmetric 0.86fr/1.14fr split, plain eyebrow,
     Onest + Literata italic <em> H2, numbered 01-04 hairline rows, borderless editorial ledger, quiet ↗ links,
     calm light-editorial closing bar (.sab-final DNA)
  3. Material Store (shop.html): open hairline .fit-note/.demand-section band + calm closing bar + footer dedup
  4. 3 Special Service pages (body.salon-special): 3-col hairline pillars replacing 3-card grid on redaktura,
     quiet ↗ related links, soft shadow on .svx-final, 0 !important, copy polish
  5. 10 Guides (guide-*.html): whisper-clean 2px left-rule editorial margin callout, 100% «ты» register
  6. 3 Free Tools (proverka-istochnikov-vkr, audit-temy-vkr, tools): open 0.88fr/1.12fr split, numbered 01-03
     hairline rows, borderless hairline FAQ + 1-to-1 FAQPage JSON-LD sync, quiet ↗ links
  7. Floating #dg-consent across all pages: ~470px × 40px unbroken 1-line architectural bar tucked left of Listik,
     calm AAA violet in Light & Dark, 0 !important in layout CSS, zero button overlap
"""
from __future__ import annotations

import hashlib
import json
import re
import tarfile
from pathlib import Path
from urllib.parse import quote

ROOT = Path("/var/www/academic_saloon")
PREVIOUS = "release295-trust-tools-36a75d07"
PARENT = ROOT / "releases" / PREVIOUS
OUT_DIR = Path(__file__).resolve().parent


# =============================================================================
# 1. ASSETS (0 !important in layout CSS!)
# =============================================================================

DECEMBER_GROWTH_CSS = """/* Academic Salon — Editorial Craft Stylesheet (release296)
   Zero AI slop · Zero pill eyebrows · Zero 3/4-card SaaS boxes · Pure cascade
   Native visual DNA across 5 page families (Light & Dark, 1440 / 768 / 390) */

/* ==========================================================================
   FAMILY 1: Homepage (body.ds-v4 — open-paper editorial route band .dg-strip)
   Rhythm: hv-hero (dark) -> hv-trust (paper) -> .dg-strip (open paper) -> hv-voices (lavender)
   ========================================================================== */

body.ds-v4 .dg-strip {
  display: grid;
  grid-template-columns: minmax(0, 0.78fr) minmax(0, 1.22fr);
  column-gap: clamp(32px, 5vw, 76px);
  row-gap: 24px;
  align-items: start;
  margin: 0;
  padding: clamp(44px, 5.5vw, 72px) 0 clamp(18px, 2.8vw, 34px);
  background: transparent;
  border: 0;
  border-top: 1px solid var(--ds-line);
  border-radius: 0;
  box-shadow: none;
  color: var(--ds-ink);
}

body.ds-v4 .dg-strip .dg-strip-head {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 12px;
  margin: 0;
}

body.ds-v4 .dg-strip .dg-eyebrow {
  display: block;
  margin: 0;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font: 600 10.5px/1.4 var(--sans);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--ds-muted);
}

body.ds-v4 .dg-strip .dg-strip-title {
  margin: 0;
  max-width: 16.5ch;
  font-family: var(--display);
  font-size: clamp(28px, 1.2rem + 1.45vw, 40px);
  line-height: 1.09;
  letter-spacing: -0.02em;
  font-weight: 500;
  font-optical-sizing: auto;
  color: var(--ds-ink);
  text-wrap: balance;
}

body.ds-v4 .dg-strip .dg-strip-sub {
  margin: 2px 0 0;
  max-width: 34ch;
  font: 400 15.5px/1.55 var(--sans);
  color: var(--ds-muted);
}

body.ds-v4 .dg-strip .dg-strip-grid {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin: 0;
  padding: 0;
  list-style: none;
}

body.ds-v4 .dg-strip .dg-strip-card {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto 20px;
  column-gap: 20px;
  row-gap: 4px;
  align-items: center;
  min-height: 68px;
  padding: 20px 12px;
  margin-inline: -12px;
  background: transparent;
  border: 0;
  border-bottom: 1px solid var(--ds-line);
  border-radius: 0;
  box-shadow: none;
  text-decoration: none;
  color: var(--ds-ink);
  transition: background-color 0.16s ease, border-color 0.16s ease, color 0.16s ease;
}

body.ds-v4 .dg-strip .dg-strip-card:first-child {
  border-top: 1px solid var(--ds-line);
}

body.ds-v4 .dg-strip .dg-strip-card::after {
  content: "↗";
  position: static;
  grid-column: 3;
  grid-row: 1 / span 2;
  align-self: center;
  justify-self: end;
  font: 500 16px/1 var(--sans);
  color: var(--ds-muted);
  opacity: 0.72;
  transition: transform 0.18s ease, color 0.16s ease, opacity 0.16s ease;
}

body.ds-v4 .dg-strip .dg-strip-card strong {
  grid-column: 1;
  grid-row: 1;
  padding: 0;
  font: 600 17px/1.3 var(--sans);
  letter-spacing: -0.014em;
  color: var(--ds-ink);
  transition: color 0.16s ease;
}

body.ds-v4 .dg-strip .dg-strip-card span:not(.dg-strip-price) {
  grid-column: 1;
  grid-row: 2;
  max-width: 48ch;
  font: 400 14.5px/1.5 var(--sans);
  color: var(--ds-muted);
}

body.ds-v4 .dg-strip .dg-strip-card .dg-strip-price {
  grid-column: 2;
  grid-row: 1 / span 2;
  align-self: center;
  justify-self: end;
  display: inline;
  width: auto;
  padding: 0;
  border-radius: 0;
  background: transparent;
  font: 600 14.5px/1.25 var(--sans);
  font-variant-numeric: tabular-nums lining-nums;
  letter-spacing: -0.01em;
  color: var(--ds-ink-2);
  white-space: nowrap;
  text-align: right;
  transition: color 0.16s ease;
}

body.ds-v4 .dg-strip .dg-strip-card:hover {
  background: color-mix(in srgb, var(--ds-mist) 58%, transparent);
  border-bottom-color: var(--ds-line-2);
}

body.ds-v4 .dg-strip .dg-strip-card:hover strong,
body.ds-v4 .dg-strip .dg-strip-card:hover .dg-strip-price {
  color: var(--ds-violet);
}

body.ds-v4 .dg-strip .dg-strip-card:hover::after {
  transform: translate(3px, -3px);
  color: var(--ds-violet);
  opacity: 1;
}

body.ds-v4 .dg-strip .dg-strip-card:focus-visible {
  outline: 3px solid var(--ds-violet);
  outline-offset: -3px;
  border-radius: 8px;
}

html[data-theme="dark"] body.ds-v4 .dg-strip {
  background: transparent;
  border-top-color: var(--ds-line);
  color: var(--ds-ink);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-title {
  color: var(--ds-ink);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-eyebrow,
html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-sub,
html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card span:not(.dg-strip-price) {
  color: var(--ds-muted);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card {
  background: transparent;
  border-color: var(--ds-line);
  color: var(--ds-ink);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card .dg-strip-price {
  background: transparent;
  color: var(--ds-ink-2);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card:hover {
  background: rgba(182, 164, 255, 0.06);
  border-bottom-color: var(--ds-line-2);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card:hover strong,
html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card:hover .dg-strip-price {
  color: var(--ds-violet);
}

html[data-theme="dark"] body.ds-v4 .dg-strip .dg-strip-card:hover::after {
  color: var(--ds-lime);
}

@media (max-width: 960px) {
  body.ds-v4 .dg-strip {
    grid-template-columns: 1fr;
    row-gap: 24px;
    padding: 40px 0 20px;
  }

  body.ds-v4 .dg-strip .dg-strip-title {
    max-width: 24ch;
  }

  body.ds-v4 .dg-strip .dg-strip-sub {
    max-width: 54ch;
  }
}

@media (max-width: 600px) {
  body.ds-v4 .dg-strip {
    padding: 34px 0 16px;
    row-gap: 20px;
  }

  body.ds-v4 .dg-strip .dg-strip-card {
    grid-template-columns: minmax(0, 1fr) auto;
    column-gap: 12px;
    row-gap: 6px;
    padding: 16px 0;
    margin-inline: 0;
  }

  body.ds-v4 .dg-strip .dg-strip-card strong {
    font-size: 16px;
  }

  body.ds-v4 .dg-strip .dg-strip-card::after {
    grid-column: 2;
    grid-row: 1;
    align-self: start;
    padding-top: 2px;
  }

  body.ds-v4 .dg-strip .dg-strip-card span:not(.dg-strip-price) {
    grid-column: 1 / -1;
    grid-row: 2;
    font-size: 14px;
  }

  body.ds-v4 .dg-strip .dg-strip-card .dg-strip-price {
    grid-column: 1 / -1;
    grid-row: 3;
    justify-self: start;
    text-align: left;
    margin-top: 2px;
    font-size: 13.5px;
    color: var(--ds-violet);
  }
}


/* ==========================================================================
   FAMILY 2: All 16 Commercial Service Entry Pages (body.salon-entry .sen-main)
   Native language of .sen-delivery / .sen-ready / .sab-final
   ========================================================================== */

body.salon-entry .sen-main > .dg-section.dg-section--entry {
  width: 100%;
  max-width: none;
  margin: 0;
  padding: clamp(36px, 4.4vw, 52px) 0 clamp(32px, 4vw, 44px);
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line);
  border-radius: 0;
  box-shadow: none;
  color: var(--ink);
  overflow-wrap: break-word;
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-split {
  display: grid;
  grid-template-columns: minmax(0, 0.86fr) minmax(0, 1.14fr);
  column-gap: clamp(28px, 5.5vw, 88px);
  row-gap: 24px;
  align-items: start;
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-lead {
  min-width: 0;
}

body.salon-entry .sen-main .dg-section--entry .dg-eyebrow {
  display: block;
  margin: 0 0 12px;
  padding: 0;
  border-radius: 0;
  background: transparent;
  font: 500 10.5px/1.4 var(--sans);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}

body.salon-entry .sen-main .dg-section--entry h2 {
  margin: 0 0 18px;
  max-width: 22ch;
  font-family: var(--sans);
  font-size: clamp(26px, 2.6vw, 37px);
  line-height: 1.16;
  letter-spacing: -0.035em;
  font-weight: 600;
  color: var(--ink);
  text-wrap: balance;
}

body.salon-entry .sen-main .dg-section--entry h2 em {
  font-family: var(--serif);
  font-style: italic;
  font-weight: 400;
  letter-spacing: -0.04em;
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-lead > p:not(.dg-eyebrow),
body.salon-entry .sen-main .dg-section--entry > p:not(.dg-eyebrow) {
  margin: 0;
  max-width: 44ch;
  font: 400 14.5px/1.65 var(--sans);
  color: var(--muted);
}

/* Numbered editorial hairline list 01 / 02 / 03 / 04 — ZERO SaaS cards */
body.salon-entry .sen-main .dg-section--entry .dg-entry-points {
  counter-reset: dg-entry-item;
  display: grid;
  grid-template-columns: 1fr;
  gap: 0;
  margin: 0;
  padding: 0;
  list-style: none;
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-point {
  counter-increment: dg-entry-item;
  display: grid;
  grid-template-columns: 36px minmax(0, 1fr);
  column-gap: 16px;
  row-gap: 5px;
  align-items: start;
  padding: 18px 0;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line);
  border-radius: 0;
  box-shadow: none;
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-point:last-child {
  border-bottom: 1px solid var(--line);
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-point::before {
  content: counter(dg-entry-item, decimal-leading-zero);
  grid-column: 1;
  grid-row: 1 / span 2;
  padding-top: 2px;
  font: 500 12px/1.5 var(--sans);
  font-variant-numeric: tabular-nums;
  letter-spacing: 0.04em;
  color: var(--sen-deep);
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-point strong {
  grid-column: 2;
  display: block;
  margin: 0;
  font: 600 15.5px/1.35 var(--sans);
  letter-spacing: -0.015em;
  color: var(--ink);
}

body.salon-entry .sen-main .dg-section--entry .dg-entry-point p {
  grid-column: 2;
  margin: 0;
  max-width: 56ch;
  font: 400 14px/1.58 var(--sans);
  color: var(--muted);
}

/* Open borderless editorial price ledger (no Excel box, no lavender thead block) */
body.salon-entry .sen-main .dg-section--entry .dg-table-wrap {
  width: 100%;
  margin: clamp(32px, 4vw, 48px) 0 0;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  box-shadow: none;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
}

body.salon-entry .sen-main .dg-section--entry .dg-table {
  width: 100%;
  border-collapse: collapse;
  font: 400 14.5px/1.5 var(--sans);
  text-align: left;
  overflow-wrap: break-word;
}

body.salon-entry .sen-main .dg-section--entry .dg-table thead th {
  padding: 12px 18px 12px 0;
  background: transparent;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line-strong);
  font: 500 10.5px/1.35 var(--sans);
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted);
}

body.salon-entry .sen-main .dg-section--entry .dg-table thead th:last-child {
  padding-right: 0;
  text-align: right;
}

body.salon-entry .sen-main .dg-section--entry .dg-table tbody td {
  padding: 15px 18px 15px 0;
  border-bottom: 1px solid var(--line);
  vertical-align: baseline;
  color: var(--muted);
  transition: background-color 0.14s ease;
}

body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:first-child {
  font-weight: 550;
  color: var(--ink);
}

body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:last-child {
  padding-right: 0;
  text-align: right;
  font: 600 15px/1.35 var(--sans);
  font-variant-numeric: tabular-nums lining-nums;
  white-space: nowrap;
  color: var(--sen-deep);
}

/* 4-column table on nauchnaya-statya.html: price sits in col 3, col 4 is left-aligned notes */
body.salon-entry .sen-main .dg-section--entry .dg-table.dg-table--4col thead th:last-child {
  text-align: left;
}
body.salon-entry .sen-main .dg-section--entry .dg-table.dg-table--4col tbody td:nth-child(3) {
  font: 600 15px/1.35 var(--sans);
  font-variant-numeric: tabular-nums lining-nums;
  white-space: nowrap;
  color: var(--sen-deep);
}
body.salon-entry .sen-main .dg-section--entry .dg-table.dg-table--4col tbody td:last-child {
  text-align: left;
  font: 400 14px/1.5 var(--sans);
  white-space: normal;
  color: var(--muted);
}

body.salon-entry .sen-main .dg-section--entry .dg-table tbody tr:hover td {
  background: color-mix(in srgb, var(--sen-tint) 24%, transparent);
}

/* Quiet editorial related row (clean ↗ links, zero pill soup) */
body.salon-entry .sen-main .dg-entry-related {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 6px 24px;
  margin: 34px 0 0;
  padding: 22px 0 0;
  border-top: 1px solid var(--line);
}

body.salon-entry .sen-main .dg-entry-related > p,
body.salon-entry .sen-main .dg-entry-related > span,
body.salon-entry .sen-main .dg-entry-related .dg-entry-related-label {
  flex: none;
  margin: 0;
  font: 600 10.5px/1.4 var(--sans);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}

body.salon-entry .sen-main .dg-entry-related .dg-links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 2px 22px;
  margin: 0;
  padding: 0;
  list-style: none;
}

body.salon-entry .sen-main .dg-entry-related .dg-links a {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  min-height: 44px;
  padding: 6px 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font: 450 13.5px/1.35 var(--sans);
  color: var(--ink);
  text-decoration: none;
  transition: color 0.15s ease;
}

body.salon-entry .sen-main .dg-entry-related .dg-links a::after {
  content: "↗";
  font-size: 0.85em;
  line-height: 1;
  color: var(--muted);
  opacity: 0.65;
  transition: transform 0.15s ease, color 0.15s ease, opacity 0.15s ease;
}

body.salon-entry .sen-main .dg-entry-related .dg-links a:hover {
  color: var(--sen-deep);
  text-decoration: underline;
  text-decoration-color: currentColor;
  text-underline-offset: 4px;
}

body.salon-entry .sen-main .dg-entry-related .dg-links a:hover::after {
  transform: translate(2px, -2px);
  color: var(--sen-deep);
  opacity: 1;
}

body.salon-entry .sen-main .dg-entry-related .dg-links a:focus-visible {
  outline: 2px solid var(--sen-deep);
  outline-offset: 3px;
}

/* Calm editorial closing bar (.dg-cta-box mirroring .sab-final on about.html) */
body.salon-entry .sen-main .dg-cta-box {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  column-gap: clamp(28px, 4.5vw, 60px);
  row-gap: 10px;
  align-items: center;
  margin: 34px 0 0;
  padding: 40px 0 12px;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line);
  border-radius: 0;
  box-shadow: none;
  color: var(--ink);
  overflow: visible;
}

body.salon-entry .sen-main .dg-cta-box::before {
  content: none;
}

body.salon-entry .sen-main .dg-cta-box h3 {
  grid-column: 1;
  grid-row: 1;
  margin: 0;
  padding: 0;
  border: 0;
  max-width: 26ch;
  font-family: var(--sans);
  font-size: clamp(23px, 2.3vw, 31px);
  line-height: 1.18;
  letter-spacing: -0.035em;
  font-weight: 600;
  color: var(--ink);
  text-wrap: balance;
}

body.salon-entry .sen-main .dg-cta-box h3 em {
  font-family: var(--serif);
  font-style: italic;
  font-weight: 400;
  letter-spacing: -0.04em;
}

body.salon-entry .sen-main .dg-cta-box p {
  grid-column: 1;
  grid-row: 2;
  margin: 0;
  max-width: 52ch;
  font: 400 14.5px/1.65 var(--sans);
  color: var(--muted);
}

body.salon-entry .sen-main .dg-cta-box .dg-cta-actions {
  grid-column: 2;
  grid-row: 1 / span 2;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 4px;
  min-width: 244px;
}

body.salon-entry .sen-main .dg-cta-box .dg-btn {
  display: inline-flex;
  align-items: center;
  width: auto;
  min-height: 44px;
  border-radius: 14px;
  font-family: var(--sans);
  box-shadow: none;
  transition: background-color 0.15s ease, color 0.15s ease, transform 0.15s ease;
}

body.salon-entry .sen-main .dg-cta-box .dg-btn--primary {
  width: 100%;
  justify-content: space-between;
  gap: 18px;
  min-height: 52px;
  padding: 14px 21px;
  background: #5435b4;
  color: #ffffff;
  border: 1px solid transparent;
  font: 600 14.5px/1.25 var(--sans);
  letter-spacing: -0.005em;
  text-decoration: none;
}

body.salon-entry .sen-main .dg-cta-box .dg-btn--primary:hover {
  background: #432991;
  color: #ffffff;
  transform: translateY(-1px);
}

body.salon-entry .sen-main .dg-cta-box .dg-btn--secondary {
  justify-content: flex-start;
  gap: 6px;
  min-height: 44px;
  padding: 8px 2px;
  background: transparent;
  border: 0;
  border-radius: 8px;
  color: var(--ink);
  font: 500 13.5px/1.35 var(--sans);
  text-decoration: underline;
  text-decoration-color: var(--line-strong);
  text-underline-offset: 5px;
}

body.salon-entry .sen-main .dg-cta-box .dg-btn--secondary:hover {
  background: transparent;
  color: var(--sen-deep);
  text-decoration-color: currentColor;
  transform: none;
}

body.salon-entry .sen-main .dg-cta-box .dg-btn:focus-visible {
  outline: 3px solid var(--sen-deep);
  outline-offset: 3px;
}

/* Single CTA discipline: suppress footer duplicate CTA when entry closing bar is present */
body.salon-entry:has(.dg-cta-box) .salon-bottom .bottom-heading {
  display: none;
}

html[data-theme="dark"] body.salon-entry .sen-main > .dg-section.dg-section--entry {
  background: transparent;
  border-top-color: var(--line);
  box-shadow: none;
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-eyebrow {
  background: transparent;
  color: var(--muted);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry h2,
html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-entry-point strong,
html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:first-child,
html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box h3 {
  color: var(--ink);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-entry-point {
  background: transparent;
  border-color: var(--line);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-entry-point p,
html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table tbody td,
html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box p {
  color: var(--muted);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table-wrap,
html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table thead th {
  background: transparent;
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table thead th {
  border-top-color: var(--line);
  border-bottom-color: var(--line-strong);
  color: var(--muted);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table tbody td {
  border-bottom-color: var(--line);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:last-child,
html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table.dg-table--4col tbody td:nth-child(3) {
  color: var(--sen-deep);
}
html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table.dg-table--4col tbody td:last-child {
  color: var(--muted);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-section--entry .dg-table tbody tr:hover td {
  background: rgba(195, 173, 255, 0.06);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-entry-related .dg-links a {
  color: var(--ink);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-entry-related .dg-links a:hover {
  color: var(--sen-deep);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box {
  background: transparent;
  border-top-color: var(--line);
  box-shadow: none;
  color: var(--ink);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box .dg-btn--primary {
  background: #6545cc;
  color: #ffffff;
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box .dg-btn--primary:hover {
  background: #7353dc;
  color: #ffffff;
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box .dg-btn--secondary {
  color: var(--ink);
  text-decoration-color: var(--line-strong);
}

html[data-theme="dark"] body.salon-entry .sen-main .dg-cta-box .dg-btn--secondary:hover {
  color: var(--sen-deep);
  text-decoration-color: currentColor;
}

@media (max-width: 900px) {
  body.salon-entry .sen-main .dg-section--entry .dg-entry-split {
    column-gap: 32px;
  }

  body.salon-entry .sen-main .dg-cta-box {
    grid-template-columns: 1fr;
    row-gap: 12px;
  }

  body.salon-entry .sen-main .dg-cta-box .dg-cta-actions {
    grid-column: 1;
    grid-row: 3;
    flex-direction: row;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px 22px;
    min-width: 0;
    margin-top: 8px;
  }

  body.salon-entry .sen-main .dg-cta-box .dg-btn--primary {
    width: auto;
  }
}

@media (max-width: 760px) {
  body.salon-entry .sen-main > .dg-section.dg-section--entry {
    padding: 28px 0 24px;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-entry-split {
    grid-template-columns: 1fr;
    row-gap: 20px;
  }

  body.salon-entry .sen-main .dg-section--entry h2 {
    font-size: 27px;
    margin-bottom: 12px;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-entry-point {
    grid-template-columns: 30px minmax(0, 1fr);
    column-gap: 12px;
    padding: 15px 0;
  }

  body.salon-entry .sen-main .dg-entry-related {
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
    margin-top: 26px;
    padding-top: 20px;
  }

  body.salon-entry .sen-main .dg-cta-box {
    margin-top: 26px;
    padding: 28px 0 8px;
  }

  body.salon-entry .sen-main .dg-cta-box h3 {
    font-size: 24px;
  }

  body.salon-entry .sen-main .dg-cta-box .dg-cta-actions {
    flex-direction: column;
    align-items: stretch;
    gap: 6px;
  }

  body.salon-entry .sen-main .dg-cta-box .dg-btn--primary {
    width: 100%;
  }

  body.salon-entry .sen-main .dg-cta-box .dg-btn--secondary {
    width: fit-content;
  }
}

/* Mobile 390px price ledgers: clean stacked hairline items with ZERO horizontal scroll */
@media (max-width: 640px) {
  body.salon-entry .sen-main .dg-section--entry .dg-table-wrap {
    margin-top: 26px;
    overflow-x: visible;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table thead {
    position: absolute;
    width: 1px;
    height: 1px;
    margin: -1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody {
    display: block;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody tr {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    column-gap: 12px;
    row-gap: 4px;
    padding: 14px 0;
    border-bottom: 1px solid var(--line);
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody tr:first-child {
    border-top: 1px solid var(--line);
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody td {
    padding: 0;
    border: 0;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:nth-child(1) {
    grid-column: 1;
    grid-row: 1;
    font-size: 14.5px;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:nth-child(3) {
    grid-column: 2;
    grid-row: 1;
    font-size: 14.5px;
    white-space: nowrap;
    text-align: right;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table tbody td:nth-child(2) {
    grid-column: 1 / -1;
    grid-row: 2;
    font-size: 13.5px;
    line-height: 1.5;
  }

  body.salon-entry .sen-main .dg-section--entry .dg-table.dg-table--4col tbody td:nth-child(4) {
    grid-column: 1 / -1;
    grid-row: 3;
    margin-top: 4px;
    padding-top: 6px;
    border-top: 1px solid var(--line);
    font-size: 13px;
    line-height: 1.48;
  }
}


/* ==========================================================================
   FAMILY 3: Material Store (shop.html — body.material-store)
   Native language of .fit-note (1fr / 1.55fr hairline) and .demand-section
   ========================================================================== */

body.material-store main > .dg-section {
  width: 100%;
  max-width: none;
  margin: clamp(40px, 5vw, 68px) 0 0;
  padding: clamp(36px, 4.5vw, 56px) 0 clamp(28px, 3.6vw, 48px);
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line);
  border-radius: 0;
  box-shadow: none;
  color: var(--ink);
  overflow-wrap: break-word;
}

body.material-store main .dg-section .dg-shop-band {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.55fr);
  column-gap: clamp(28px, 5vw, 76px);
  row-gap: 24px;
  align-items: start;
}

body.material-store main .dg-section .dg-shop-intro,
body.material-store main .dg-section .dg-shop-faq {
  min-width: 0;
}

body.material-store main .dg-section .dg-eyebrow {
  display: block;
  margin: 0 0 12px;
  padding: 0;
  border-radius: 0;
  background: transparent;
  font: 500 10.5px/1.4 var(--sans);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}

body.material-store main .dg-section h2 {
  margin: 0 0 16px;
  max-width: 20ch;
  font-family: var(--sans);
  font-size: clamp(28px, 2.9vw, 40px);
  line-height: 1.08;
  letter-spacing: -0.045em;
  font-weight: 650;
  color: var(--ink);
  text-wrap: balance;
}

body.material-store main .dg-section h2 em {
  font-family: var(--serif);
  font-style: italic;
  font-weight: 400;
  letter-spacing: -0.04em;
}

body.material-store main .dg-section .dg-shop-intro > p:not(.dg-eyebrow),
body.material-store main .dg-section > p:not(.dg-eyebrow) {
  margin: 0;
  max-width: 42ch;
  font: 400 15px/1.64 var(--sans);
  color: var(--muted);
}

body.material-store main .dg-section .dg-shop-faq > h3 {
  margin: 0 0 12px;
  font: 500 10.5px/1.4 var(--sans);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}

body.material-store main .dg-section .dg-faq {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin: 0;
}

body.material-store main .dg-section .dg-faq details {
  padding: 0;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line);
  border-radius: 0;
  overflow: visible;
}

body.material-store main .dg-section .dg-faq details:last-child {
  border-bottom: 1px solid var(--line);
}

body.material-store main .dg-section .dg-faq summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  min-height: 60px;
  padding: 16px 0;
  cursor: pointer;
  list-style: none;
  font: 550 15.5px/1.4 var(--sans);
  letter-spacing: -0.015em;
  color: var(--ink);
}

body.material-store main .dg-section .dg-faq summary::-webkit-details-marker {
  display: none;
}

body.material-store main .dg-section .dg-faq summary::after {
  content: "+";
  flex: none;
  display: grid;
  place-items: center;
  width: 24px;
  height: 24px;
  border: 0;
  border-radius: 0;
  background: transparent;
  color: var(--accent);
  font: 350 22px/1 var(--sans);
  transition: transform 0.18s ease, color 0.15s ease;
}

body.material-store main .dg-section .dg-faq details[open] summary::after {
  transform: rotate(45deg);
}

body.material-store main .dg-section .dg-faq summary:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
  border-radius: 8px;
}

body.material-store main .dg-section .dg-faq details p {
  margin: 0;
  padding: 0 40px 20px 0;
  max-width: 60ch;
  font: 400 14.5px/1.65 var(--sans);
  color: var(--muted);
}

body.material-store main .dg-cta-box {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  column-gap: clamp(28px, 4.5vw, 60px);
  row-gap: 10px;
  align-items: center;
  margin: clamp(32px, 4vw, 48px) 0 0;
  padding: clamp(28px, 3.6vw, 40px) 0 8px;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line);
  border-radius: 0;
  box-shadow: none;
  color: var(--ink);
  overflow: visible;
}

body.material-store main .dg-cta-box::before {
  content: none;
}

body.material-store main .dg-cta-box h3 {
  grid-column: 1;
  grid-row: 1;
  margin: 0;
  padding: 0;
  border: 0;
  max-width: 26ch;
  font-family: var(--sans);
  font-size: clamp(22px, 2.2vw, 30px);
  line-height: 1.16;
  letter-spacing: -0.035em;
  font-weight: 600;
  color: var(--ink);
  text-wrap: balance;
}

body.material-store main .dg-cta-box h3 em {
  font-family: var(--serif);
  font-style: italic;
  font-weight: 400;
  letter-spacing: -0.04em;
}

body.material-store main .dg-cta-box p {
  grid-column: 1;
  grid-row: 2;
  margin: 0;
  max-width: 52ch;
  font: 400 14.5px/1.64 var(--sans);
  color: var(--muted);
}

body.material-store main .dg-cta-box .dg-cta-actions {
  grid-column: 2;
  grid-row: 1 / span 2;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 4px;
  min-width: 244px;
}

body.material-store main .dg-cta-box .dg-btn {
  display: inline-flex;
  align-items: center;
  width: auto;
  min-height: 44px;
  border-radius: 14px;
  font-family: var(--sans);
  box-shadow: none;
  transition: background-color 0.15s ease, color 0.15s ease, transform 0.15s ease;
}

body.material-store main .dg-cta-box .dg-btn--primary {
  width: 100%;
  justify-content: space-between;
  gap: 18px;
  min-height: 52px;
  padding: 14px 21px;
  background: #5435b4;
  color: #ffffff;
  border: 1px solid transparent;
  font: 600 14.5px/1.25 var(--sans);
  letter-spacing: -0.005em;
  text-decoration: none;
}

body.material-store main .dg-cta-box .dg-btn--primary:hover {
  background: #432991;
  color: #ffffff;
  transform: translateY(-1px);
}

body.material-store main .dg-cta-box .dg-btn--secondary {
  justify-content: flex-start;
  gap: 6px;
  min-height: 44px;
  padding: 8px 2px;
  background: transparent;
  border: 0;
  border-radius: 8px;
  color: var(--ink);
  font: 500 13.5px/1.35 var(--sans);
  text-decoration: underline;
  text-decoration-color: var(--line-strong);
  text-underline-offset: 5px;
}

body.material-store main .dg-cta-box .dg-btn--secondary:hover {
  background: transparent;
  color: var(--accent);
  text-decoration-color: currentColor;
  transform: none;
}

body.material-store main .dg-cta-box .dg-btn:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
}

body.material-store:has(.dg-cta-box) .salon-bottom .bottom-heading {
  display: none;
}

html[data-theme="dark"] body.material-store main > .dg-section {
  background: transparent;
  border-top-color: var(--line);
  box-shadow: none;
}

html[data-theme="dark"] body.material-store main .dg-section .dg-eyebrow,
html[data-theme="dark"] body.material-store main .dg-section .dg-shop-faq > h3,
html[data-theme="dark"] body.material-store main .dg-section .dg-shop-intro > p:not(.dg-eyebrow),
html[data-theme="dark"] body.material-store main .dg-section .dg-faq details p,
html[data-theme="dark"] body.material-store main .dg-cta-box p {
  background: transparent;
  color: var(--muted);
}

html[data-theme="dark"] body.material-store main .dg-section h2,
html[data-theme="dark"] body.material-store main .dg-section .dg-faq summary,
html[data-theme="dark"] body.material-store main .dg-cta-box h3 {
  color: var(--ink);
}

html[data-theme="dark"] body.material-store main .dg-section .dg-faq details {
  background: transparent;
  border-color: var(--line);
}

html[data-theme="dark"] body.material-store main .dg-section .dg-faq summary::after {
  background: transparent;
  color: var(--accent);
}

html[data-theme="dark"] body.material-store main .dg-cta-box {
  background: transparent;
  border-top-color: var(--line);
  box-shadow: none;
  color: var(--ink);
}

html[data-theme="dark"] body.material-store main .dg-cta-box .dg-btn--primary {
  background: #6545cc;
  color: #ffffff;
}

html[data-theme="dark"] body.material-store main .dg-cta-box .dg-btn--primary:hover {
  background: #7353dc;
  color: #ffffff;
}

html[data-theme="dark"] body.material-store main .dg-cta-box .dg-btn--secondary {
  color: var(--ink);
  text-decoration-color: var(--line-strong);
}

html[data-theme="dark"] body.material-store main .dg-cta-box .dg-btn--secondary:hover {
  color: var(--accent);
  text-decoration-color: currentColor;
}

@media (max-width: 900px) {
  body.material-store main .dg-section .dg-shop-band {
    grid-template-columns: 1fr;
    row-gap: 24px;
  }

  body.material-store main .dg-section h2 {
    max-width: 24ch;
  }

  body.material-store main .dg-section .dg-shop-intro > p:not(.dg-eyebrow) {
    max-width: 56ch;
  }

  body.material-store main .dg-cta-box {
    grid-template-columns: 1fr;
    row-gap: 12px;
  }

  body.material-store main .dg-cta-box .dg-cta-actions {
    grid-column: 1;
    grid-row: 3;
    flex-direction: row;
    flex-wrap: wrap;
    align-items: center;
    gap: 10px 22px;
    min-width: 0;
    margin-top: 8px;
  }

  body.material-store main .dg-cta-box .dg-btn--primary {
    width: auto;
  }
}

@media (max-width: 640px) {
  body.material-store main > .dg-section {
    margin-top: 32px;
    padding: 28px 0 24px;
  }

  body.material-store main .dg-section h2 {
    font-size: 27px;
  }

  body.material-store main .dg-section .dg-faq summary {
    min-height: 56px;
    padding: 14px 0;
    font-size: 14.5px;
    gap: 14px;
  }

  body.material-store main .dg-section .dg-faq details p {
    padding: 0 0 16px;
    font-size: 14px;
  }

  body.material-store main .dg-cta-box {
    margin-top: 26px;
    padding: 26px 0 8px;
  }

  body.material-store main .dg-cta-box h3 {
    font-size: 23px;
  }

  body.material-store main .dg-cta-box .dg-cta-actions {
    flex-direction: column;
    align-items: stretch;
    gap: 6px;
  }

  body.material-store main .dg-cta-box .dg-btn--primary {
    width: 100%;
  }

  body.material-store main .dg-cta-box .dg-btn--secondary {
    width: fit-content;
  }
}


/* ==========================================================================
   FAMILY 4: Guides (article.doc aside.dg-cta-box — quiet 2px left-rule margin callout)
   Specificity beats library-v4.css (.lr-reader article.doc a/h3/p) via pure cascade
   ========================================================================== */

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box,
body article.doc aside.dg-cta-box {
  position: relative;
  isolation: auto;
  overflow: visible;
  margin: clamp(28px, 3.6vw, 40px) 0 clamp(24px, 3vw, 32px);
  padding: 4px 0 6px 22px;
  border: 0;
  border-left: 2px solid var(--ds-violet, #4b30c8);
  border-radius: 0;
  background: transparent;
  box-shadow: none;
  color: var(--ds-ink, var(--ink, #1b1531));
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box::before,
body article.doc aside.dg-cta-box::before {
  content: none;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box,
html[data-theme="dark"] body article.doc aside.dg-cta-box {
  border-left-color: #b6a4ff;
  background: transparent;
  color: var(--ds-ink, #f1eef8);
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box h3,
body article.doc aside.dg-cta-box h3 {
  margin: 0 0 8px;
  padding: 0;
  border: 0;
  max-width: 44ch;
  font-family: var(--display, "Literata Display", "Literata", Georgia, serif);
  font-size: clamp(19px, 1.45vw, 22px);
  line-height: 1.24;
  letter-spacing: -0.015em;
  font-weight: 500;
  color: var(--ds-ink, var(--ink, #1b1531));
  text-wrap: balance;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box h3,
html[data-theme="dark"] body article.doc aside.dg-cta-box h3 {
  color: #f1eef8;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box p,
body article.doc aside.dg-cta-box p {
  margin: 0 0 16px;
  padding: 0;
  max-width: 56ch;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 14.5px;
  line-height: 1.58;
  font-weight: 400;
  color: var(--ds-muted, var(--muted, #5c5670));
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box p,
html[data-theme="dark"] body article.doc aside.dg-cta-box p {
  color: #c4bdd6;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box .dg-cta-actions,
body article.doc aside.dg-cta-box .dg-cta-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px 20px;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn,
body article.doc aside.dg-cta-box a.dg-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  min-height: 44px;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 14px;
  line-height: 1.2;
  letter-spacing: -0.005em;
  text-decoration: none;
  box-shadow: none;
  overflow-wrap: normal;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--primary,
body article.doc aside.dg-cta-box a.dg-btn--primary {
  padding: 0 18px;
  border-radius: 12px;
  border: 1px solid var(--ds-violet, #4b30c8);
  background: var(--ds-violet, #4b30c8);
  color: #ffffff;
  font-weight: 550;
  text-decoration: none;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--primary:hover,
body article.doc aside.dg-cta-box a.dg-btn--primary:hover {
  background: #3b23a8;
  border-color: #3b23a8;
  color: #ffffff;
  text-decoration: none;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--primary,
html[data-theme="dark"] body article.doc aside.dg-cta-box a.dg-btn--primary {
  background: #5939c2;
  border-color: #9b84f5;
  color: #ffffff;
  text-decoration: none;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--primary:hover,
html[data-theme="dark"] body article.doc aside.dg-cta-box a.dg-btn--primary:hover {
  background: #6747d4;
  border-color: #c9b6ff;
  color: #ffffff;
  text-decoration: none;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary,
body article.doc aside.dg-cta-box a.dg-btn--secondary {
  padding: 8px 2px;
  border: 0;
  border-radius: 0;
  background: transparent;
  color: var(--ds-violet, #4b30c8);
  font-weight: 500;
  text-decoration: underline;
  text-decoration-color: rgba(75, 48, 200, 0.32);
  text-decoration-thickness: 1px;
  text-underline-offset: 4px;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary::after,
body article.doc aside.dg-cta-box a.dg-btn--secondary::after {
  content: "→";
  display: inline-block;
  font-size: 0.95em;
  text-decoration: none;
  transition: transform 0.15s ease;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary:hover,
body article.doc aside.dg-cta-box a.dg-btn--secondary:hover {
  background: transparent;
  color: #3b23a8;
  text-decoration-color: #3b23a8;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary:hover::after,
body article.doc aside.dg-cta-box a.dg-btn--secondary:hover::after {
  transform: translateX(3px);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary,
html[data-theme="dark"] body article.doc aside.dg-cta-box a.dg-btn--secondary {
  color: #cfc4ff;
  text-decoration-color: rgba(207, 196, 255, 0.36);
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary:hover,
html[data-theme="dark"] body article.doc aside.dg-cta-box a.dg-btn--secondary:hover {
  color: #ffffff;
  text-decoration-color: #ffffff;
}

body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn:focus-visible,
body article.doc aside.dg-cta-box a.dg-btn:focus-visible {
  outline: 2px solid var(--ds-violet, #4b30c8);
  outline-offset: 3px;
}

html[data-theme="dark"] body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn:focus-visible,
html[data-theme="dark"] body article.doc aside.dg-cta-box a.dg-btn:focus-visible {
  outline-color: #c9b6ff;
}

@media (max-width: 640px) {
  body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box,
  body article.doc aside.dg-cta-box {
    margin: 24px 0 22px;
    padding: 2px 0 4px 16px;
  }
  body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box .dg-cta-actions,
  body article.doc aside.dg-cta-box .dg-cta-actions {
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
  }
  body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--primary,
  body article.doc aside.dg-cta-box a.dg-btn--primary {
    width: auto;
    max-width: 100%;
  }
  body.salon-learning.ds-v4 .lr-reader article.doc aside.dg-cta-box a.dg-btn--secondary,
  body article.doc aside.dg-cta-box a.dg-btn--secondary {
    width: auto;
    justify-content: flex-start;
  }
}


/* ==========================================================================
   FAMILY 5: Free Tools (.lr-main > section.dg-section.dg-section--tool)
   Open 0.88fr/1.12fr hairline split + numbered 01-03 + borderless FAQ + quiet ↗ links
   ========================================================================== */

body .lr-main > section.dg-section.dg-section--tool {
  max-width: none;
  margin: clamp(40px, 5vw, 64px) 0 0;
  padding: clamp(40px, 5vw, 64px) 0 clamp(20px, 3vw, 36px);
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line, var(--ds-line, rgba(27, 21, 49, 0.12)));
  border-radius: 0;
  box-shadow: none;
  overflow-wrap: break-word;
}

html[data-theme="dark"] body .lr-main > section.dg-section.dg-section--tool {
  background: transparent;
  border-top-color: var(--line, var(--ds-line, rgba(255, 255, 255, 0.12)));
  box-shadow: none;
}

body .lr-main > section.dg-section--tool .dg-tool-split {
  display: grid;
  grid-template-columns: minmax(0, 0.88fr) minmax(0, 1.12fr);
  gap: clamp(24px, 4.8vw, 72px);
  align-items: start;
}

body .lr-main > section.dg-section--tool .dg-eyebrow {
  display: block;
  margin: 0 0 12px;
  padding: 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 10.5px;
  line-height: 1.4;
  font-weight: 600;
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--ds-violet, #4b30c8);
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-eyebrow {
  background: transparent;
  color: #b8a6ff;
}

body .lr-main > section.dg-section--tool .dg-tool-lead h2 {
  margin: 0;
  max-width: 24ch;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: clamp(24px, 2.35vw, 34px);
  line-height: 1.14;
  letter-spacing: -0.032em;
  font-weight: 600;
  color: var(--ink, var(--ds-ink, #1b1531));
  text-wrap: balance;
}

body .lr-main > section.dg-section--tool .dg-tool-lead h2 em {
  font-family: var(--serif, "Literata", Georgia, serif);
  font-style: italic;
  font-weight: 400;
  letter-spacing: -0.02em;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-lead h2 {
  color: #f1eef8;
}

body .lr-main > section.dg-section--tool .dg-tool-intro {
  margin: 14px 0 0;
  max-width: 44ch;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 15px;
  line-height: 1.64;
  color: var(--muted, var(--ds-muted, #5c5670));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-intro {
  color: #b8b0c9;
}

body .lr-main > section.dg-section--tool .dg-tool-points {
  list-style: none;
  margin: 0;
  padding: 0;
}

body .lr-main > section.dg-section--tool .dg-tool-points > li {
  display: grid;
  grid-template-columns: 32px minmax(0, 1fr);
  gap: 4px 16px;
  align-items: baseline;
  padding: 18px 0;
  border-top: 1px solid var(--line, var(--ds-line, rgba(27, 21, 49, 0.12)));
}

body .lr-main > section.dg-section--tool .dg-tool-points > li:last-child {
  border-bottom: 1px solid var(--line, var(--ds-line, rgba(27, 21, 49, 0.12)));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-points > li {
  border-color: var(--line, var(--ds-line, rgba(255, 255, 255, 0.12)));
}

body .lr-main > section.dg-section--tool .dg-pt-num {
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 12px;
  line-height: 1.4;
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  letter-spacing: 0.04em;
  color: var(--ds-violet, #4b30c8);
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-pt-num {
  color: #b8a6ff;
}

body .lr-main > section.dg-section--tool .dg-tool-points strong {
  display: block;
  margin: 0;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 15.5px;
  line-height: 1.35;
  font-weight: 600;
  letter-spacing: -0.012em;
  color: var(--ink, var(--ds-ink, #1b1531));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-points strong {
  color: #f1eef8;
}

body .lr-main > section.dg-section--tool .dg-tool-points p {
  margin: 6px 0 0;
  max-width: 54ch;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 14px;
  line-height: 1.58;
  color: var(--muted, var(--ds-muted, #5c5670));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-points p {
  color: #bdb6ce;
}

body .lr-main > section.dg-section--tool .dg-tool-faq {
  display: grid;
  grid-template-columns: minmax(0, 0.88fr) minmax(0, 1.12fr);
  gap: clamp(20px, 4.8vw, 72px);
  align-items: start;
  margin-top: clamp(44px, 5.5vw, 68px);
}

body .lr-main > section.dg-section--tool .dg-tool-faq h3 {
  margin: 14px 0 0;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: clamp(20px, 1.8vw, 25px);
  line-height: 1.2;
  letter-spacing: -0.025em;
  font-weight: 600;
  color: var(--ink, var(--ds-ink, #1b1531));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-faq h3 {
  color: #f1eef8;
}

body .lr-main > section.dg-section--tool .dg-faq {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin: 0;
}

body .lr-main > section.dg-section--tool .dg-faq details {
  padding: 0;
  background: transparent;
  border: 0;
  border-top: 1px solid var(--line, var(--ds-line, rgba(27, 21, 49, 0.12)));
  border-radius: 0;
  overflow: visible;
}

body .lr-main > section.dg-section--tool .dg-faq details:last-child {
  border-bottom: 1px solid var(--line, var(--ds-line, rgba(27, 21, 49, 0.12)));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-faq details {
  background: transparent;
  border-color: var(--line, var(--ds-line, rgba(255, 255, 255, 0.12)));
}

body .lr-main > section.dg-section--tool .dg-faq summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 18px;
  min-height: 44px;
  padding: 17px 0;
  cursor: pointer;
  list-style: none;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 15.5px;
  line-height: 1.4;
  font-weight: 500;
  letter-spacing: -0.01em;
  color: var(--ink, var(--ds-ink, #1b1531));
}

body .lr-main > section.dg-section--tool .dg-faq summary::-webkit-details-marker {
  display: none;
}

body .lr-main > section.dg-section--tool .dg-faq summary::after {
  content: "+";
  flex: none;
  display: grid;
  place-items: center;
  width: 24px;
  height: 24px;
  border-radius: 0;
  background: transparent;
  color: var(--ds-violet, #4b30c8);
  font-size: 20px;
  line-height: 1;
  font-weight: 350;
  transition: transform 0.18s ease, color 0.15s ease;
}

body .lr-main > section.dg-section--tool .dg-faq details[open] summary::after {
  transform: rotate(45deg);
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-faq summary {
  color: #f1eef8;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-faq summary::after {
  background: transparent;
  color: #b8a6ff;
}

body .lr-main > section.dg-section--tool .dg-faq summary:focus-visible {
  outline: 2px solid var(--ds-violet, #4b30c8);
  outline-offset: 2px;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-faq summary:focus-visible {
  outline-color: #c9b6ff;
}

body .lr-main > section.dg-section--tool .dg-faq details p {
  margin: 0;
  padding: 0 36px 18px 0;
  max-width: 60ch;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 14.5px;
  line-height: 1.64;
  color: var(--muted, var(--ds-muted, #5c5670));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-faq details p {
  color: #bdb6ce;
}

body .lr-main > section.dg-section--tool .dg-tool-related {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 6px 24px;
  margin-top: clamp(36px, 4.5vw, 52px);
  padding-top: 20px;
  border-top: 1px solid var(--line, var(--ds-line, rgba(27, 21, 49, 0.12)));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-related {
  border-top-color: var(--line, var(--ds-line, rgba(255, 255, 255, 0.12)));
}

body .lr-main > section.dg-section--tool .dg-tool-related-label {
  flex: none;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 10.5px;
  line-height: 1.4;
  font-weight: 600;
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted, var(--ds-muted, #5c5670));
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-tool-related-label {
  color: #9e96b2;
}

body .lr-main > section.dg-section--tool .dg-links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 2px 22px;
  margin: 0;
  padding: 0;
  list-style: none;
}

body .lr-main > section.dg-section--tool .dg-links a {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  min-height: 44px;
  padding: 6px 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  color: var(--ink, var(--ds-ink, #1b1531));
  font-family: var(--sans, "Onest", "Golos Text", system-ui, sans-serif);
  font-size: 14px;
  line-height: 1.35;
  font-weight: 450;
  text-decoration: none;
  transition: color 0.15s ease;
}

body .lr-main > section.dg-section--tool .dg-links a::after {
  content: "↗";
  font-size: 0.85em;
  line-height: 1;
  color: var(--muted, var(--ds-muted, #5c5670));
  opacity: 0.65;
  transition: transform 0.15s ease, color 0.15s ease, opacity 0.15s ease;
}

body .lr-main > section.dg-section--tool .dg-links a:hover {
  background: transparent;
  color: var(--ds-violet, #4b30c8);
  text-decoration: underline;
  text-decoration-color: rgba(75, 48, 200, 0.34);
  text-underline-offset: 4px;
}

body .lr-main > section.dg-section--tool .dg-links a:hover::after {
  transform: translate(2px, -2px);
  color: var(--ds-violet, #4b30c8);
  opacity: 1;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-links a {
  background: transparent;
  color: #e4dff4;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-links a::after {
  color: #9e96b2;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-links a:hover {
  background: transparent;
  color: #cfc4ff;
  text-decoration-color: rgba(207, 196, 255, 0.42);
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-links a:hover::after {
  color: #cfc4ff;
}

body .lr-main > section.dg-section--tool .dg-links a:focus-visible {
  outline: 2px solid var(--ds-violet, #4b30c8);
  outline-offset: 3px;
}

html[data-theme="dark"] body .lr-main > section.dg-section--tool .dg-links a:focus-visible {
  outline-color: #c9b6ff;
}

@media (max-width: 900px) {
  body .lr-main > section.dg-section--tool .dg-tool-split,
  body .lr-main > section.dg-section--tool .dg-tool-faq {
    grid-template-columns: 1fr;
    gap: 24px;
  }
  body .lr-main > section.dg-section--tool .dg-tool-lead h2,
  body .lr-main > section.dg-section--tool .dg-tool-intro {
    max-width: none;
  }
  body .lr-main > section.dg-section--tool .dg-tool-faq h3 {
    margin-top: 0;
  }
}

@media (max-width: 640px) {
  body .lr-main > section.dg-section.dg-section--tool {
    margin-top: 32px;
    padding: 32px 0 20px;
  }
  body .lr-main > section.dg-section--tool .dg-tool-points > li {
    grid-template-columns: 26px minmax(0, 1fr);
    gap: 4px 12px;
    padding: 15px 0;
  }
  body .lr-main > section.dg-section--tool .dg-faq summary {
    padding: 15px 0;
    font-size: 14.5px;
  }
  body .lr-main > section.dg-section--tool .dg-faq details p {
    padding: 0 0 16px;
    font-size: 14px;
  }
  body .lr-main > section.dg-section--tool .dg-tool-related {
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
    margin-top: 28px;
  }
  body .lr-main > section.dg-section--tool .dg-links {
    gap: 0 18px;
  }
}


/* ==========================================================================
   Reduced motion across all 5 families
   ========================================================================== */

@media (prefers-reduced-motion: reduce) {
  body.ds-v4 .dg-strip .dg-strip-card,
  body.ds-v4 .dg-strip .dg-strip-card::after,
  body.ds-v4 .dg-strip .dg-strip-card strong,
  body.ds-v4 .dg-strip .dg-strip-card .dg-strip-price,
  body.salon-entry .sen-main .dg-section--entry .dg-table tbody td,
  body.salon-entry .sen-main .dg-entry-related .dg-links a,
  body.salon-entry .sen-main .dg-entry-related .dg-links a::after,
  body.salon-entry .sen-main .dg-cta-box .dg-btn,
  body.material-store main .dg-section .dg-faq summary::after,
  body.material-store main .dg-cta-box .dg-btn,
  body article.doc aside.dg-cta-box a.dg-btn,
  body article.doc aside.dg-cta-box a.dg-btn--secondary::after,
  body .lr-main > section.dg-section--tool .dg-faq summary::after,
  body .lr-main > section.dg-section--tool .dg-links a,
  body .lr-main > section.dg-section--tool .dg-links a::after {
    transition: none;
  }

  body.ds-v4 .dg-strip .dg-strip-card:hover::after,
  body.salon-entry .sen-main .dg-entry-related .dg-links a:hover::after,
  body.salon-entry .sen-main .dg-cta-box .dg-btn--primary:hover,
  body.material-store main .dg-cta-box .dg-btn--primary:hover,
  body article.doc aside.dg-cta-box a.dg-btn--secondary:hover::after,
  body .lr-main > section.dg-section--tool .dg-links a:hover::after {
    transform: none;
  }
}
"""


SALON_SPECIAL_V2_TAIL_CSS = """/* === 5. Editorial Diff Cards (.svx-diff-*) === */
body.salon-special .svx-diff-list {
  display: grid;
  gap: 18px;
}
body.salon-special .svx-diff-card {
  border-radius: 22px;
  border: 1px solid var(--svx-tint-border);
  background: var(--svx-sheet);
  overflow: hidden;
  box-shadow: 0 1px 2px rgba(26, 36, 56, 0.03), 0 14px 32px -24px rgba(26, 36, 56, 0.14);
}
html[data-theme="dark"] body.salon-special .svx-diff-card {
  box-shadow: none;
}
body.salon-special .svx-diff-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 12px 22px;
  border-bottom: 1px solid var(--line);
  background: var(--svx-tint-soft);
}
body.salon-special .svx-diff-num {
  font-size: 11px;
  font-weight: 650;
  font-variant-numeric: tabular-nums;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: var(--svx-deep);
}
body.salon-special .svx-diff-kind {
  font-size: 12.5px;
  color: var(--muted);
}
body.salon-special .svx-diff-body {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.04fr);
}
body.salon-special .svx-diff-source {
  padding: 20px 26px 20px 22px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  min-width: 0;
  overflow-wrap: break-word;
}
body.salon-special .svx-diff-tag {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  font-size: 10px;
  font-weight: 650;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
}
body.salon-special .svx-diff-tag--issue::before {
  content: "";
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--svx-before-bar);
  flex: none;
}
body.salon-special .svx-diff-tag--after {
  color: var(--svx-deep);
}
body.salon-special .svx-diff-quote {
  margin: 8px 0 0;
  padding-left: 13px;
  border-left: 2px solid var(--svx-before-bar);
  font-family: Literata, Georgia, serif;
  font-size: 15.5px;
  line-height: 1.54;
  color: var(--ink);
  text-wrap: pretty;
}
body.salon-special .svx-diff-quote--plain {
  font-family: inherit;
  font-size: 14.5px;
  line-height: 1.58;
}
body.salon-special .svx-diff-why {
  padding-top: 13px;
  border-top: 1px solid var(--line);
  display: grid;
  grid-template-columns: 16px 1fr;
  gap: 9px;
  align-items: start;
}
body.salon-special .svx-diff-why > span[aria-hidden] {
  color: var(--svx-deep);
  font-size: 16px;
  line-height: 1.3;
}
body.salon-special .svx-diff-why p {
  margin: 5px 0 0;
  font-size: 13.5px;
  line-height: 1.58;
  color: var(--muted);
}
body.salon-special .svx-diff-result {
  padding: 20px 24px 20px 30px;
  background: var(--svx-tint-soft);
  border-left: 1px solid var(--svx-tint-border);
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  gap: 15px;
  min-width: 0;
  overflow-wrap: break-word;
}
body.salon-special .svx-diff-after p {
  margin: 8px 0 0;
  font-size: 15px;
  line-height: 1.6;
  font-weight: 450;
  color: var(--svx-tint-ink);
}
body.salon-special .svx-diff-check {
  margin-top: auto;
  padding: 11px 14px;
  border-radius: 12px;
  background: var(--svx-tint);
  border: 1px solid var(--svx-tint-border);
}
body.salon-special .svx-diff-check strong {
  display: block;
  font-size: 10px;
  font-weight: 650;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--svx-deep);
  margin-bottom: 4px;
}
body.salon-special .svx-diff-check p {
  margin: 0;
  font-size: 13px;
  line-height: 1.52;
  color: var(--svx-tint-ink);
}
body.salon-special .svx-diff-arrow {
  position: absolute;
  left: 49.02%;
  top: 50%;
  transform: translate(-50%, -50%);
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: var(--svx-sheet);
  border: 1px solid var(--svx-tint-border);
  color: var(--svx-deep);
  display: grid;
  place-items: center;
  font-size: 13px;
  pointer-events: none;
}
body.salon-special .svx-diff-footnote {
  margin: 12px 0 0;
  font-size: 12.5px;
  line-height: 1.55;
  color: var(--muted);
}

/* === 6. Hairline Numbered Checks (2-col list + 3-col pillars) & Clean Price Ledger === */
body.salon-special .svx-checks-list {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px 32px;
  list-style: none;
  padding: 0;
  margin: 0;
}
body.salon-special .svx-checks-list li {
  display: grid;
  grid-template-columns: 28px minmax(0, 1fr);
  gap: 10px;
  align-items: baseline;
  padding: 15px 0 4px;
  border-top: 1px solid var(--line);
  font-size: 14px;
  line-height: 1.6;
  color: var(--ink);
}
body.salon-special .svx-checks-list li > span {
  font-size: 12px;
  font-weight: 650;
  font-variant-numeric: tabular-nums;
  letter-spacing: 0.04em;
  color: var(--svx-deep);
}

/* 3-pillar hairline ledger on redaktura (replaces 3-card .svx-checks-grid) */
body.salon-special .svx-checks-list--pillars {
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 28px;
}
body.salon-special .svx-checks-list--pillars li {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 18px 0 6px;
  border-top: 1px solid var(--line);
}
body.salon-special .svx-checks-list--pillars h4 {
  margin: 0 0 6px;
  font-size: 16px;
  line-height: 1.32;
  font-weight: 600;
  letter-spacing: -0.015em;
  color: var(--ink);
}
body.salon-special .svx-checks-list--pillars p {
  margin: 0;
  font-size: 14px;
  line-height: 1.6;
  color: var(--muted);
}

body.salon-special .svx-checks-note {
  margin: 18px 0 0;
  max-width: 66ch;
  font-size: 13.5px;
  line-height: 1.6;
  color: var(--muted);
}

/* Price Strip: clean hairline ledger */
body.salon-special .svx-price-strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  margin-top: 14px;
  padding: 16px 4px;
  background: var(--svx-tint-soft);
  border: 1px solid var(--svx-tint-border);
  border-radius: 18px;
}
body.salon-special .svx-price-strip > div {
  padding: 6px 20px;
}
body.salon-special .svx-price-strip > div + div {
  border-left: 1px solid var(--svx-tint-border);
}
body.salon-special .svx-price-strip span {
  display: block;
  font-size: 12.5px;
  line-height: 1.35;
  color: var(--svx-tint-muted);
  margin-bottom: 5px;
}
body.salon-special .svx-price-strip strong {
  font-size: 18px;
  line-height: 1.2;
  font-weight: 650;
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.015em;
  color: var(--svx-deep);
}

/* === 7. Quiet Editorial Related Row (zero pill soup) === */
body.salon-special .svx-related {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 6px 22px;
  padding-top: 22px;
  margin-top: 12px;
  border-top: 1px solid var(--line);
}
body.salon-special .svx-related > span {
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted);
  padding-right: 4px;
}
body.salon-special .svx-related a {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  min-height: 44px;
  padding: 6px 0;
  border: 0;
  border-radius: 0;
  background: transparent;
  font-size: 13.5px;
  font-weight: 450;
  color: var(--ink);
  text-decoration: none;
  transition: color 0.15s ease;
}
body.salon-special .svx-related a::after {
  content: "↗";
  font-size: 0.85em;
  color: var(--muted);
  opacity: 0.65;
  transition: transform 0.15s ease, color 0.15s ease, opacity 0.15s ease;
}
body.salon-special .svx-related a:hover {
  background: transparent;
  color: var(--svx-deep);
  text-decoration: underline;
  text-decoration-color: currentColor;
  text-underline-offset: 4px;
}
body.salon-special .svx-related a:hover::after {
  transform: translate(2px, -2px);
  color: var(--svx-deep);
  opacity: 1;
}

/* === 8. Single Unified Final CTA (.svx-final) + Footer CTA Dedup === */
body.salon-special .svx-main .svx-final {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(290px, 340px);
  gap: 24px 42px;
  align-items: center;
  margin-top: 28px;
  padding: clamp(28px, 3.6vw, 42px) clamp(26px, 3.8vw, 44px);
  background: var(--svx-tint);
  border: 1px solid var(--svx-tint-border);
  border-radius: 24px;
  box-shadow: 0 1px 2px rgba(26, 36, 56, 0.03), 0 16px 34px -26px rgba(26, 36, 56, 0.16);
  color: var(--svx-tint-ink);
}
html[data-theme="dark"] body.salon-special .svx-main .svx-final {
  box-shadow: none;
}
body.salon-special .svx-main .svx-final .svx-eyebrow {
  color: var(--svx-deep);
  margin: 0 0 10px;
}
body.salon-special .svx-main .svx-final h2 {
  color: var(--svx-tint-ink);
  font-size: clamp(26px, 2.7vw, 35px);
  line-height: 1.15;
  margin: 0;
}
body.salon-special .svx-main .svx-final p:not(.svx-eyebrow) {
  color: var(--svx-tint-muted);
  font-size: 14.5px;
  line-height: 1.62;
  max-width: 48ch;
  margin: 12px 0 0;
}
body.salon-special .svx-final-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}
body.salon-special .svx-final-actions .svx-primary {
  width: 100%;
  justify-content: center;
  gap: 10px;
  margin-top: 0;
  box-sizing: border-box;
}
body.salon-special .svx-final-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  width: 100%;
  min-height: 50px;
  padding: 13px 20px;
  box-sizing: border-box;
  border-radius: 16px;
  border: 1px solid var(--svx-tint-border);
  background: var(--svx-sheet);
  color: var(--ink);
  font-size: 14.5px;
  font-weight: 550;
  text-decoration: none;
  transition: transform 0.18s ease, border-color 0.18s ease, color 0.18s ease;
}
body.salon-special .svx-final-secondary:hover {
  border-color: var(--svx-deep);
  color: var(--svx-deep);
  transform: translateY(-1px);
}
body.salon-special .svx-main .svx-final p.svx-final-note {
  margin: 2px 0 0;
  text-align: center;
  font-size: 11.5px;
  line-height: 1.4;
  color: var(--svx-tint-muted);
}

body.salon-special:has(.svx-final) .salon-bottom .bottom-heading {
  display: none;
}

/* === 9. Responsive (900px / 768px / 390px) === */
@media (max-width: 900px) {
  body.salon-special .svx-deep-intro,
  body.salon-special .svx-main .svx-final {
    grid-template-columns: 1fr;
  }
  body.salon-special .svx-checks-list--pillars {
    grid-template-columns: 1fr;
    gap: 0;
  }
  body.salon-special .svx-checks-list--pillars li {
    display: grid;
    grid-template-columns: 28px minmax(0, 1fr);
    gap: 4px 12px;
    align-items: baseline;
    padding: 16px 0;
  }
  body.salon-special .svx-checks-list--pillars li:last-child {
    border-bottom: 1px solid var(--line);
  }
  body.salon-special .svx-price-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    padding: 8px 10px;
  }
  body.salon-special .svx-price-strip > div {
    padding: 12px 10px;
  }
  body.salon-special .svx-price-strip > div + div {
    border-left: 0;
  }
  body.salon-special .svx-price-strip > div:nth-child(even) {
    border-left: 1px solid var(--svx-tint-border);
  }
  body.salon-special .svx-price-strip > div:nth-child(n + 3) {
    border-top: 1px solid var(--svx-tint-border);
  }
}
@media (max-width: 820px) {
  body.salon-special .svx-diff-head {
    padding: 11px 16px;
  }
  body.salon-special .svx-diff-body {
    grid-template-columns: 1fr;
  }
  body.salon-special .svx-diff-source {
    padding: 18px 16px;
  }
  body.salon-special .svx-diff-result {
    padding: 18px 16px;
    border-left: 0;
    border-top: 1px solid var(--svx-tint-border);
  }
  body.salon-special .svx-diff-arrow {
    display: none;
  }
  body.salon-special .svx-checks-list {
    grid-template-columns: 1fr;
    gap: 0;
  }
  body.salon-special .svx-checks-list li {
    padding: 14px 0;
  }
  body.salon-special .svx-checks-list li:last-child {
    border-bottom: 1px solid var(--line);
  }
}
@media (max-width: 760px) {
  body.salon-special .svx-main .svx-folio {
    box-shadow: 5px 5px 0 var(--svx-accent-shadow);
  }
  body.salon-special .svx-main .svx-final {
    padding: 24px 18px;
    border-radius: 20px;
    box-shadow: none;
    margin-top: 22px;
  }
  body.salon-special .svx-related {
    gap: 2px 18px;
  }
  body.salon-special .svx-related > span {
    flex-basis: 100%;
    padding: 0;
    margin-bottom: 2px;
  }
}
@media (max-width: 440px) {
  body.salon-special .svx-price-strip {
    grid-template-columns: 1fr;
    padding: 4px 14px;
  }
  body.salon-special .svx-price-strip > div {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    padding: 11px 0;
  }
  body.salon-special .svx-price-strip > div:nth-child(even) {
    border-left: 0;
  }
  body.salon-special .svx-price-strip > div + div {
    border-top: 1px solid var(--svx-tint-border);
  }
  body.salon-special .svx-price-strip span {
    margin-bottom: 0;
  }
  body.salon-special .svx-price-strip strong {
    font-size: 16px;
    white-space: nowrap;
  }
}
@media (prefers-reduced-motion: reduce) {
  body.salon-special .svx-final-secondary,
  body.salon-special .svx-related a,
  body.salon-special .svx-related a::after {
    transition: none;
  }
  body.salon-special .svx-final-secondary:hover,
  body.salon-special .svx-related a:hover::after {
    transform: none;
  }
}
"""


DECEMBER_CONSENT_CSS = """.dg-consent[hidden] { display: none !important; }

/* Desktop >= 801px: whisper-quiet 1-line architectural bar (~470px × 42px), tucked left of Listik FAB */
.dg-consent {
  position: fixed;
  right: var(--dg-fab-offset, 256px);
  bottom: 12px;
  z-index: 950;
  box-sizing: border-box;
  width: max-content;
  max-width: calc(100vw - var(--dg-fab-offset, 256px) - 16px);
  padding: 4px 5px 4px 14px;
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 12px;
  color: #463f5b;
  background: rgba(255, 253, 249, 0.94);
  -webkit-backdrop-filter: blur(14px);
  backdrop-filter: blur(14px);
  border: 1px solid rgba(27, 21, 49, 0.13);
  border-radius: 12px;
  box-shadow: 0 10px 26px -14px rgba(27, 21, 49, 0.2), 0 1px 3px rgba(27, 21, 49, 0.05);
  font: 400 12px/1.3 "Onest", "Golos Text", system-ui, -apple-system, sans-serif;
  text-align: left;
}
html[data-theme="dark"] .dg-consent {
  color: #cfc9e0;
  background: rgba(24, 21, 36, 0.94);
  border-color: rgba(182, 164, 255, 0.22);
  box-shadow: 0 14px 32px -12px rgba(0, 0, 0, 0.62);
}

.dg-consent-text {
  margin: 0;
  flex: 0 1 auto;
  min-width: 0;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  white-space: nowrap;
  color: inherit;
  font: inherit;
}
.dg-consent-sep {
  opacity: 0.45;
  user-select: none;
}
.dg-consent a {
  color: #4b30c8;
  font-weight: 500;
  text-decoration: underline;
  text-decoration-color: rgba(75, 48, 200, 0.35);
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
  white-space: nowrap;
}
.dg-consent a:hover {
  color: #3b23a8;
  text-decoration-color: #3b23a8;
}
html[data-theme="dark"] .dg-consent a {
  color: #c9b6ff;
  text-decoration-color: rgba(201, 182, 255, 0.38);
}
html[data-theme="dark"] .dg-consent a:hover {
  color: #ffffff;
  text-decoration-color: #ffffff;
}

.dg-consent-actions {
  display: flex;
  flex: 0 0 auto;
  flex-wrap: nowrap;
  gap: 4px;
  align-items: center;
}
.dg-consent-btn {
  min-height: 32px;
  padding: 0 12px;
  border-radius: 8px;
  font: 550 12px/1.15 "Onest", "Golos Text", system-ui, -apple-system, sans-serif;
  letter-spacing: -0.005em;
  white-space: nowrap;
  cursor: pointer;
  text-align: center;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

/* Primary: calm AAA violet in BOTH light (7.98:1) and dark (7.15:1) */
.dg-consent-btn--allow {
  flex: 0 0 auto;
  color: #ffffff;
  background: #4b30c8;
  border: 1px solid #4b30c8;
}
.dg-consent-btn--allow:hover {
  background: #3b23a8;
  border-color: #3b23a8;
}
html[data-theme="dark"] .dg-consent-btn--allow {
  color: #ffffff;
  background: #5939c2;
  border-color: rgba(182, 164, 255, 0.48);
}
html[data-theme="dark"] .dg-consent-btn--allow:hover {
  background: #6747d4;
  border-color: #c9b6ff;
}

/* Secondary: quiet ghost text button on desktop */
.dg-consent-btn--deny {
  flex: 0 0 auto;
  padding: 0 10px;
  font-weight: 450;
  color: #5c5670;
  background: transparent;
  border: 1px solid transparent;
}
.dg-consent-btn--deny:hover {
  background: rgba(75, 48, 200, 0.07);
  color: #1b1531;
}
html[data-theme="dark"] .dg-consent-btn--deny {
  color: #b8b0c9;
  border-color: transparent;
}
html[data-theme="dark"] .dg-consent-btn--deny:hover {
  background: rgba(182, 164, 255, 0.12);
  color: #f1eef8;
}

.dg-consent :focus-visible,
.dg-cookie-settings:focus-visible {
  outline: 2px solid #4b30c8;
  outline-offset: 2px;
}
html[data-theme="dark"] .dg-consent :focus-visible,
html[data-theme="dark"] .dg-cookie-settings:focus-visible {
  outline-color: #c9b6ff;
}

.dg-cookie-settings {
  border: 0;
  padding: 0;
  background: transparent;
  color: inherit;
  font: inherit;
  text-decoration: underline;
  text-underline-offset: 3px;
  cursor: pointer;
}

@media (max-width: 920px) and (min-width: 801px) {
  .dg-consent {
    flex-wrap: wrap;
    row-gap: 6px;
  }
}

/* Tablet 768px (561-800px): sleek centered 1-line bar with 44px touch targets */
@media (max-width: 800px) {
  .dg-consent {
    left: 12px;
    right: 12px;
    bottom: max(12px, env(safe-area-inset-bottom));
    margin-inline: auto;
    width: fit-content;
    max-width: calc(100vw - 24px);
    padding: 5px 6px 5px 14px;
    border-radius: 14px;
    gap: 12px;
  }
  .dg-consent-btn {
    min-height: 44px;
    padding: 0 14px;
    border-radius: 10px;
    font-size: 12.5px;
  }
  .dg-consent-btn--deny {
    border-color: rgba(27, 21, 49, 0.14);
  }
  html[data-theme="dark"] .dg-consent-btn--deny {
    border-color: rgba(182, 164, 255, 0.24);
  }
  .dg-consent.dg-consent--lifted {
    bottom: calc(var(--dg-dock-offset, 80px) + env(safe-area-inset-bottom));
  }

  /* Keep max one floating prompt on <= 800px: fade Listik while consent is open */
  html body:has(> #dg-consent:not([hidden])) .sa-launch.sa-launch {
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s ease;
  }
}

/* Mobile 390px (<= 560px): compact airy 2-row card (~86px total height) */
@media (max-width: 560px) {
  .dg-consent {
    width: auto;
    max-width: none;
    flex-direction: column;
    align-items: stretch;
    gap: 8px;
    padding: 10px 12px;
    border-radius: 14px;
  }
  .dg-consent-text {
    justify-content: center;
    flex-wrap: wrap;
    white-space: normal;
    text-align: center;
    font-size: 12px;
  }
  .dg-consent-actions {
    width: 100%;
    gap: 8px;
  }
  .dg-consent-btn {
    flex: 1 1 0;
    min-height: 44px;
    padding: 0 10px;
  }
}

@media (prefers-reduced-motion: reduce) {
  .dg-consent-btn,
  html body:has(> #dg-consent:not([hidden])) .sa-launch.sa-launch {
    transition: none;
  }
}
@media print {
  .dg-consent { display: none !important; }
}
"""


DECEMBER_CONSENT_JS = """(() => {
  'use strict';

  function excluded() {
    try {
      const url = new URL(location.href);
      if (url.origin !== 'https://akademsalon.ru' ||
          url.searchParams.get('desktop-preview') === '1' ||
          ['welcome', 'retention'].includes(url.searchParams.get('offer_preview'))) {
        return true;
      }
      if (/^\\/(?:zayavka|admin|admin-analytics|admin-covers)\\.html$/i.test(url.pathname)) {
        return true;
      }
      return window.Salon?.store?.get('salon_analytics_owner_device_v1', null)?.v === 1 ||
        sessionStorage.getItem('salon_analytics_qa_session_v1') === '1' ||
        sessionStorage.getItem('salon_imp') === '1';
    } catch {
      return true;
    }
  }

  function getVisibleMobileDockHeight() {
    try {
      if (!window.matchMedia || !window.matchMedia('(max-width: 800px)').matches) return 0;
      const dock = document.querySelector('.hv-bar, .hv-dock, .mobile-dock, .svc-mobile-bar, [data-mobile-dock]');
      if (!dock) return 0;
      const st = getComputedStyle(dock);
      if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0) return 0;
      const r = dock.getBoundingClientRect();
      if (r.height <= 12 || r.top >= window.innerHeight - 4 || r.bottom <= window.innerHeight - 120) return 0;
      return Math.ceil(r.height);
    } catch {
      return 0;
    }
  }

  function getRightFabOffset() {
    try {
      if (!window.matchMedia || !window.matchMedia('(min-width: 801px)').matches) return 16;
      const fab = document.querySelector('.sa-launch');
      if (!fab) return 16;
      const st = getComputedStyle(fab);
      if (st.display === 'none' || st.visibility === 'hidden' || parseFloat(st.opacity) === 0 || st.position !== 'fixed') {
        return 16;
      }
      const r = fab.getBoundingClientRect();
      if (r.width <= 0 || r.height <= 0 || r.bottom < window.innerHeight - 120 || r.left < window.innerWidth * 0.5) {
        return 16;
      }
      return Math.max(16, Math.ceil(window.innerWidth - r.left + 12));
    } catch {
      return 256;
    }
  }

  function mountConsent() {
    const consent = window.Salon?.consent;
    if (!consent || excluded()) return;
    if (document.querySelector('#dg-consent, #metrics-choice')) return;

    const panel = document.createElement('section');
    panel.id = 'dg-consent';
    panel.className = 'dg-consent';
    panel.setAttribute('role', 'region');
    panel.setAttribute('aria-label', 'Настройки аналитики');
    panel.setAttribute('data-nosnippet', '');
    panel.innerHTML =
      '<p class="dg-consent-text">' +
      '<span>Считаем визиты в&nbsp;Яндекс&nbsp;Метрике</span>' +
      '<span class="dg-consent-sep" aria-hidden="true">·</span>' +
      '<a href="/consent-analytics.html" aria-label="Подробнее об аналитике и Яндекс Метрике">Подробнее</a>' +
      '</p>' +
      '<div class="dg-consent-actions">' +
      '<button type="button" class="dg-consent-btn dg-consent-btn--allow" data-choice="yes">Разрешить</button>' +
      '<button type="button" class="dg-consent-btn dg-consent-btn--deny" data-choice="no">Только нужные</button>' +
      '</div>';

    document.body.append(panel);

    function syncPosition() {
      const fabOffset = getRightFabOffset();
      panel.style.setProperty('--dg-fab-offset', `${fabOffset}px`);

      const dockH = getVisibleMobileDockHeight();
      panel.classList.toggle('dg-consent--lifted', dockH > 0);
      if (dockH > 0) {
        panel.style.setProperty('--dg-dock-offset', `${dockH + 10}px`);
        document.documentElement.style.setProperty('--dg-dock-offset', `${dockH + 10}px`);
      } else {
        panel.style.removeProperty('--dg-dock-offset');
        document.documentElement.style.removeProperty('--dg-dock-offset');
      }
      if (!panel.hidden) {
        const h = Math.ceil(panel.getBoundingClientRect().height);
        if (h > 0) document.documentElement.style.setProperty('--dg-consent-h', `${h}px`);
      }
    }

    function syncVisibility() {
      const hide = excluded() || !!consent.read();
      panel.hidden = hide;
      if (!hide) {
        requestAnimationFrame(syncPosition);
      }
    }

    syncVisibility();
    if (document.fonts?.ready) {
      document.fonts.ready.then(() => { if (!panel.hidden) syncPosition(); });
    }
    if ('ResizeObserver' in window) {
      const ro = new ResizeObserver(() => { if (!panel.hidden) syncPosition(); });
      ro.observe(panel);
    }
    if ('MutationObserver' in window) {
      const mo = new MutationObserver(() => {
        if (!panel.hidden && document.querySelector('.sa-launch')) {
          syncPosition();
        }
      });
      mo.observe(document.body, { childList: true });
    }
    setTimeout(() => { if (!panel.hidden) syncPosition(); }, 350);
    setTimeout(() => { if (!panel.hidden) syncPosition(); }, 1200);

    window.addEventListener('scroll', () => {
      if (!panel.hidden) syncPosition();
    }, { passive: true });
    window.addEventListener('resize', () => {
      if (!panel.hidden) syncPosition();
    }, { passive: true });

    const footerLinks = document.querySelector('.site-footer .footer-links');
    let settingsBtn = footerLinks?.querySelector('button.cookie-settings, button.dg-cookie-settings, button.search-cookie-settings') || null;
    let openedFromFooter = false;

    if (footerLinks && !settingsBtn) {
      settingsBtn = document.createElement('button');
      settingsBtn.type = 'button';
      settingsBtn.className = 'dg-cookie-settings';
      settingsBtn.textContent = 'Настройки cookie';
      settingsBtn.setAttribute('aria-controls', panel.id);
      footerLinks.append(settingsBtn);
      settingsBtn.addEventListener('click', () => {
        if (excluded()) return;
        openedFromFooter = true;
        panel.hidden = false;
        requestAnimationFrame(syncPosition);
        panel.querySelector('button')?.focus();
      });
    }

    document.addEventListener('salon:consent', syncVisibility);
    window.addEventListener('salon:analytics-exclusion', syncVisibility);

    panel.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && !panel.hidden) {
        panel.hidden = true;
        if (openedFromFooter && settingsBtn) settingsBtn.focus();
        openedFromFooter = false;
      }
    });

    panel.addEventListener('click', (event) => {
      const btn = event.target.closest('button[data-choice]');
      if (!btn || excluded()) return;
      consent.save(btn.dataset.choice === 'yes', openedFromFooter ? 'settings' : 'banner');
      panel.hidden = true;
      if (openedFromFooter && settingsBtn) {
        settingsBtn.focus();
      }
      openedFromFooter = false;
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountConsent, { once: true });
  } else {
    mountConsent();
  }
})();
"""


# =============================================================================
# 2. CURATED EDITORIAL CONTENT DEFINITIONS
# =============================================================================

HOME_STRIP_HTML = (
    '<section class="dg-strip" aria-labelledby="dg-strip-title">'
    '<div class="dg-strip-head">'
    '<p class="dg-eyebrow">Точечная помощь</p>'
    '<h2 class="dg-strip-title" id="dg-strip-title">Уже есть текст или замечания? Возьмём один этап</h2>'
    '<p class="dg-strip-sub">Не обязательно отдавать работу целиком: можно проверить главу, ссылки или оформление.</p>'
    '</div>'
    '<div class="dg-strip-grid">'
    '<a class="dg-strip-card" href="/razbor-zamechaniy-nauchruka.html">'
    '<strong>Разбор замечаний научрука</strong>'
    '<span class="dg-strip-price">от 2 500 ₽</span>'
    '<span>План правок по приоритету и понятные критерии перед повторной сдачей</span>'
    '</a>'
    '<a class="dg-strip-card" href="/redaktura-posle-ii.html">'
    '<strong>Редактура текста после ИИ</strong>'
    '<span class="dg-strip-price">от 2 500 ₽</span>'
    '<span>Проверка фактов и источников, правка логики и академического стиля</span>'
    '</a>'
    '<a class="dg-strip-card" href="/normokontrol-vkr.html">'
    '<strong>Нормоконтроль и ГОСТ</strong>'
    '<span class="dg-strip-price">от 5 000 ₽</span>'
    '<span>Поля, таблицы, автооглавление, ссылки и список литературы по твоей методичке</span>'
    '</a>'
    '<a class="dg-strip-card" href="/nauchnaya-statya.html">'
    '<strong>Научная статья РИНЦ и ВАК</strong>'
    '<span class="dg-strip-price">от 9 000 ₽</span>'
    '<span>Текст по шаблону журнала, УДК, аннотация и проверка издания в eLIBRARY</span>'
    '</a>'
    '</div>'
    '</section>'
)

ENTRY_H2_MAP = {
    "diplomnaya-rabota.html": "Из чего собирается ВКР <em>и какой этап выбрать</em>",
    "diplomnaya-po-psihologii.html": "ВКР по психологии: <em>методики, выборка и статистика</em>",
    "diplomnaya-po-ekonomike.html": "ВКР по экономике: <em>отчётность, коэффициенты и эффект</em>",
    "diplomnaya-po-yurisprudencii.html": "ВКР по праву: <em>кодексы 2026 и практика судов</em>",
    "kursovaya-rabota.html": "Курсовая с нуля <em>или по твоему черновику</em>",
    "kursovaya-po-psihologii.html": "Курсовая по психологии: <em>методики и расчёты</em>",
    "kursovaya-po-ekonomike.html": "Курсовая по экономике: <em>цифры, динамика и выводы</em>",
    "kursovaya-po-yurisprudencii.html": "Курсовая по праву: <em>нормы 2026 и судебные дела</em>",
    "kursovaya-po-menedzhmentu.html": "Курсовая по менеджменту: <em>реальная компания и расчёт</em>",
    "kursovaya-po-pedagogike.html": "Курсовая по педагогике: <em>ФГОС 2026 и диагностика</em>",
    "kursovaya-po-informatike.html": "Курсовая по информатике: <em>с чем помогаем</em>",
    "otchet-po-praktike.html": "Отчёт по практике: <em>комплект и форматы помощи</em>",
    "nauchnaya-statya.html": "Статья РИНЦ, ВАК или конференция&nbsp;— <em>в чём разница</em>",
    "magisterskaya-dissertaciya.html": "Магистерская диссертация: <em>новизна и этапы</em>",
    "kandidatskaya-dissertaciya.html": "Кандидатская диссертация: <em>поэтапная редактура и ВАК</em>",
    "referat.html": "Реферат и эссе: <em>источники, логика и ГОСТ</em>",
}

ENTRY_CTA_MAP = {
    "diplomnaya-rabota.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "В рабочее время назовём точную цену и срок до оплаты — на всю работу, одну главу или редактуру твоего черновика.",
        "Оценить ВКР в Telegram",
        "Посчитать в конфигураторе",
    ),
    "diplomnaya-po-psihologii.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Подскажем, какие методики и статистические критерии подойдут к твоей теме, и назовём точную смету до оплаты.",
        "Написать по ВКР в Telegram",
        "Рассчитать в конфигураторе",
    ),
    "diplomnaya-po-ekonomike.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Подскажем, какая отчётность подойдёт, и назовём точную смету до оплаты — на всю работу, главу или расчёты.",
        "Обсудить ВКР в Telegram",
        "Рассчитать диплом на сайте",
    ),
    "diplomnaya-po-yurisprudencii.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Работаем целиком (от 40 000 ₽), по главам (от 30 000 ₽) или обновляем нормативную базу и судебную практику в твоём черновике.",
        "Написать по ВКР в Telegram",
        "Рассчитать диплом на сайте",
    ),
    "kursovaya-rabota.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "В рабочее время назовём точную цену и срок до оплаты — на всю курсовую, практическую главу или правку твоего черновика.",
        "Узнать цену в Telegram",
        "Посчитать курсовую на сайте",
    ),
    "kursovaya-po-psihologii.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Подскажем методики и расчёты под твою тему и назовём точную цену до оплаты — на всю курсовую или эмпирическую главу.",
        "Написать в Telegram",
        "Рассчитать курсовую на сайте",
    ),
    "kursovaya-po-ekonomike.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Подскажем базу для анализа и назовём точную цену и срок до оплаты — на всю работу или расчётную часть.",
        "Написать в Telegram",
        "Рассчитать курсовую на сайте",
    ),
    "kursovaya-po-yurisprudencii.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Проверим актуальные нормы права и судебные решения и назовём точную цену и срок до оплаты.",
        "Написать в Telegram",
        "Рассчитать курсовую на сайте",
    ),
    "kursovaya-po-menedzhmentu.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Посмотрим объект анализа и назовём точную цену и срок до оплаты — на всю курсовую или практическую главу.",
        "Написать в Telegram",
        "Рассчитать курсовую на сайте",
    ),
    "kursovaya-po-pedagogike.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "Подскажем диагностику и назовём точную цену и срок до оплаты — целиком или на практическую главу.",
        "Написать в Telegram",
        "Рассчитать курсовую на сайте",
    ),
    "kursovaya-po-informatike.html": (
        "Пришли задание и методичку&nbsp;— <em>проверим за 15–30 минут</em>",
        "Заранее посмотрим техническое задание и сразу скажем, берём ли задачу, и сколько она будет стоить до оплаты.",
        "Отправить ТЗ в Telegram",
        "Рассчитать курсовую на сайте",
    ),
    "otchet-po-praktike.html": (
        "Пришли методичку и дату сдачи&nbsp;— <em>проверим состав комплекта</em>",
        "Скажем, какие документы точно нужны на твоей кафедре, и назовём точную цену и срок до оплаты.",
        "Уточнить по практике в Telegram",
        "Собрать смету по практике",
    ),
    "nauchnaya-statya.html": (
        "Пришли тему и требования журнала&nbsp;— <em>оценим за 15–30 минут</em>",
        "Проверим индексацию издания и назовём точную цену и срок до оплаты — для статьи РИНЦ, ВАК или конференции.",
        "Написать по статье в Telegram",
        "Оценить статью на сайте",
    ),
    "magisterskaya-dissertaciya.html": (
        "Пришли тему и методичку&nbsp;— <em>оценим за 15–30 минут</em>",
        "В рабочее время назовём точную стоимость и сроки до оплаты — целиком, за отдельную главу или редактуру твоего черновика.",
        "Написать в Telegram",
        "Рассчитать стоимость на сайте",
    ),
    "kandidatskaya-dissertaciya.html": (
        "Пришли специальность ВАК и задачу&nbsp;— <em>обсудим этапы</em>",
        "Согласуем формат редактуры, проверку источников и структуру по твоим материалам, назовём сроки и стоимость до оплаты.",
        "Обсудить в Telegram",
        "Рассчитать стоимость на сайте",
    ),
    "referat.html": (
        "Пришли тему реферата или эссе&nbsp;— <em>оценим за 15–30 минут</em>",
        "Назовём точную цену (от 2 500 ₽) и срок до оплаты — без регистрации и предоплаты за оценку.",
        "Узнать цену в Telegram",
        "Посчитать на сайте",
    ),
}

SHOP_FAQ = [
    (
        "Как понять до оплаты, подойдёт ли материал к моему преподавателю?",
        "В карточке открыты страницы предпросмотра, оглавление и список источников. Если остались сомнения, пришли предмет и требования в Telegram — проверим за 15–30 минут до оплаты.",
    ),
    (
        "Сколько человек может купить одну работу из каталога?",
        "Число копий ограничено и указано в карточке. Материалы в одном экземпляре снимаются с витрины сразу после покупки.",
    ),
    (
        "Что делать, если нужной темы нет в каталоге?",
        "Соберём работу индивидуально по твоей методичке и сроку. Состав, этапы и точную сумму зафиксируем до оплаты.",
    ),
]

TOOL_SPECS = {
    "proverka-istochnikov-vkr.html": {
        "aria": "Как устроена проверка источников",
        "eyebrow": "ГОСТ Р 7.0.100-2018 · DOI и поля",
        "h2": "Что находит проверка списка <em>перед сдачей ВКР</em>",
        "intro": "Выдуманная ссылка после ИИ или пропущенный год всплывают на нормоконтроле сразу. Инструмент выше проверяет поля каждой записи и сверяет DOI по базе Crossref, не загружая текст работы.",
        "points": [
            ("Выдуманные ссылки после ИИ", "Нейросети часто соединяют реального автора с несуществующей статьёй и фальшивым DOI. Сверка в Crossref показывает, есть ли публикация в базе."),
            ("Устаревшие годы и пробелы", "Кафедры обычно ждут 60–70% источников за последние пять лет (2021–2026), точные страницы и дату обращения для сайтов."),
            ("Когда нужна ручная выверка", "Если нужно заменить битые ссылки свежими статьями из eLIBRARY, сверить квадратные скобки в тексте и оформить список по методичке — сделаем вручную."),
        ],
        "faq": [
            ("Достаточно ли проверки DOI для нормоконтроля?", "Инструмент находит пропущенные поля и проверяет DOI, но не сверяет ссылки с абзацами текста и правилами твоей кафедры. Ручной нормоконтроль списка и ссылок стоит от 5 000 ₽."),
            ("Что делать с несуществующими или устаревшими источниками?", "Замени их публикациями 2021–2026 годов из eLIBRARY, КиберЛенинки или действующими законами. Если нужна помощь, пришли текст на редактуру после ИИ (фрагмент от 2 500 ₽) — перепроверим каждую ссылку."),
            ("Сохраняются ли мои источники на сервере?", "Нет. Проверка полей идёт локально в браузере; при нажатии кнопки сверки в Crossref уходят только найденные DOI (до 8 за запуск) без текста работы."),
            ("По какому ГОСТу оформлять список в 2026 году?", "В большинстве вузов применяют ГОСТ Р 7.0.100-2018 для списка литературы и ГОСТ Р 7.0.5-2008 для ссылок в тексте — с уточнениями методички твоей кафедры."),
        ],
        "links": [
            ("/redaktura-posle-ii.html", "Редактура после ИИ и проверка ссылок от 2 500 ₽"),
            ("/normokontrol-vkr.html", "Нормоконтроль и ГОСТ от 5 000 ₽"),
            ("/guide-spisok-literatury.html", "Гайд: образцы списка литературы по ГОСТ"),
            ("/guide-antiplagiat-ai.html", "Как Антиплагиат ВУЗ находит ИИ"),
        ],
    },
    "audit-temy-vkr.html": {
        "aria": "Как сузить тему ВКР до утверждения",
        "eyebrow": "Выбор темы · до утверждения",
        "h2": "Как сузить тему ВКР <em>до встречи с научруком</em>",
        "intro": "Слишком широкое название вроде «Психологии стресса» приводит к переделкам второй главы. Инструмент выше помогает уточнить объект, предмет, данные и границы темы ещё до согласования на кафедре.",
        "points": [
            ("Чёткий объект и границы", "В сильном названии сразу видно, кого или что ты изучаешь (возраст, выборку, отрасль или компанию) и какой аспект берёшь в работу."),
            ("Доступные данные для второй главы", "Проверь заранее, откуда возьмёшь материал: опросники, открытую отчётность РСБУ за три года или судебную практику ВС РФ."),
            ("Связь с целью и задачами", "Из точной формулировки вытекают три-четыре задачи: теория в первой главе, диагностика или расчёт во второй, рекомендации в третьей."),
        ],
        "faq": [
            ("Что делать, если руководитель уже дал слишком широкую тему?", "Не спорь с названием — предложи сузить предмет и базу исследования во введении (например, возрастную группу или период 2023–2025 годов) и согласуй короткий план глав."),
            ("Можно ли проверить тему с редактором до заказа всей ВКР?", "Да. Если нужно уточнить формулировку, гипотезу и выборку, начни с письменного разбора от 2 500 ₽ или напиши в Telegram — без обязательства заказывать всю работу."),
            ("Сколько слов должно быть в формулировке темы ВКР?", "Обычно 7–14 слов: достаточно, чтобы назвать явление, объект и условия исследования, без тяжёлых оборотов на три строки."),
            ("Остаётся ли введённая тема приватной?", "Да. Карточка темы собирается локально в браузере и никуда не отправляется."),
        ],
        "links": [
            ("/diplomnaya-rabota.html", "Помощь с ВКР и отдельными главами"),
            ("/razbor-zamechaniy-nauchruka.html", "Письменный разбор замечаний от 2 500 ₽"),
            ("/proverka-istochnikov-vkr.html", "Проверка источников и DOI"),
            ("/guide-vkr-struktura.html", "Гайд: структура и введение ВКР"),
        ],
    },
    "tools.html": {
        "aria": "Бесплатные инструменты для студента",
        "eyebrow": "Бесплатные инструменты",
        "h2": "Когда хватит самопроверки, <em>а когда нужен редактор</em>",
        "intro": "Инструменты выше работают в браузере без регистрации. За 10–15 минут они помогают навести порядок в теме, списке литературы и замечаниях преподавателя.",
        "points": [
            ("Старт работы", "Проверь границы формулировки в «Аудите темы» и сверь структуру введения до первой встречи с научруком."),
            ("Проверка черновика и ссылок", "Проверь библиографию и DOI в «Проверке источников», чтобы заранее увидеть пропущенные поля и выдуманные статьи."),
            ("Если главу вернули или мало времени", "Подключимся на один этап: письменный разбор замечаний от 2 500 ₽, редактура после ИИ от 2 500 ₽, нормоконтроль по ГОСТ от 5 000 ₽."),
        ],
        "faq": [
            ("Нужны ли регистрация или оплата для инструментов?", "Нет. Все инструменты на странице открыты бесплатно и без регистрации."),
            ("Отправляются ли мои тексты на сервер?", "Нет, проверка идёт локально в браузере. При ручной сверке DOI в публичный реестр Crossref отправляются только сами идентификаторы без текста работы."),
            ("Можно ли после проверки передать работу на доработку или нормоконтроль?", "Да. Пришли файл и методичку в Telegram или через конфигуратор — в рабочее время за 15–30 минут назовём точную цену и срок до оплаты."),
        ],
        "links": [
            ("/proverka-istochnikov-vkr.html", "Проверка источников и DOI"),
            ("/audit-temy-vkr.html", "Аудит темы ВКР"),
            ("/razbor-zamechaniy-nauchruka.html", "Разбор замечаний научрука от 2 500 ₽"),
            ("/redaktura-posle-ii.html", "Редактура после ИИ от 2 500 ₽"),
            ("/normokontrol-vkr.html", "Нормоконтроль и ГОСТ от 5 000 ₽"),
        ],
    },
}

GUIDE_SECONDARY_SHORT = {
    "guide-antiplagiat-ai.html": "О редактуре после ИИ",
    "guide-harakteristika-s-praktiki.html": "Подробнее об отчёте",
    "guide-normocontrol.html": "О нормоконтроле",
    "guide-otchet-po-praktike.html": "Подробнее об отчёте",
    "guide-prezentaciya-k-zashchite.html": "Комплект к защите",
    "guide-recenziya-na-vkr.html": "Помощь с ВКР",
    "guide-rech-na-zashchitu.html": "Комплект к защите",
    "guide-rinc-statya.html": "О научной статье",
    "guide-spisok-literatury.html": "О нормоконтроле",
    "guide-vkr-struktura.html": "Форматы помощи с ВКР",
}


# =============================================================================
# 3. HELPERS & TRANSFORMS
# =============================================================================

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clean_vy_and_slop(text: str) -> str:
    """Normalize «вы» -> «ты» and remove banned VOICE-MARKETING clichés in editorial blocks."""
    replacements = [
        # Banned words / clichés
        ("Пакет к защите по методичке вуза (экономия 1 500 ₽)", "Комплект к защите по методичке вуза"),
        ("проект изменений нормативных норм", "проект изменений правовых норм"),
        ("Пакет к защите (презентация + речь + нормоконтроль, экономия 1 500 ₽)", "Комплект к защите (презентация, речь и нормоконтроль)"),
        ("полный пакет к защите", "полный комплект к защите"),
        ("Пакет к защите", "Комплект к защите"),
        ("пакет к защите", "комплект к защите"),
        ("Контрольная работа / кейс с пояснениями", "Контрольная работа или задача с пояснениями"),
        ("судебных кейсов", "судебных решений"),
        ("закрыть допуск", "подтвердить допуск"),
        ("закрыть только тот участок", "взять только тот участок"),
        ("закрыть один конкретный этап", "взять один конкретный этап"),
        ("Сильнее всего закрываем прикладную информатику", "Чаще всего работаем с прикладной информатикой"),
        ("берём только те темы, где гарантируем результат", "берём только те темы, по которым есть профильный редактор и проверяемый план"),
        ("честно говорим, успеем ли сделать качественно. Также можно посмотреть наш бесплатный план на 7 дней, если пишете сами.", "сразу говорим, успеем ли выполнить работу без потери точности. Если пишешь сам, посмотри наш бесплатный план на 7 дней."),
        ("честно говорим, успеем ли выполнить качественно к твоей дате.", "сразу говорим, сможем ли взять задачу к твоей дате."),
        ("честно подскажем", "подскажем"),
        ("честно скажем", "скажем"),
        ("честно говорим", "сразу говорим"),
        # «вы» -> «ты» phrases (order: longest first!)
        ("Что получаете", "Что получишь"),
        ("Вы можете подключить мастерскую на весь проект или закрыть только тот участок", "Можно подключить мастерскую на весь проект или взять только тот участок"),
        ("Вы можете подключить", "Можно подключить"),
        ("Вы выбираете ", "Ты выбираешь "),
        ("вы выбираете", "ты выбираешь"),
        ("если вы уже собрали", "если ты уже собрал"),
        ("если вы проходили", "если ты проходил"),
        ("если вы пишете", "если ты пишешь"),
        ("если хотите", "если хочешь"),
        ("если пишете", "если пишешь"),
        ("вашего готового черновика", "твоего черновика"),
        ("вашего черновика", "твоего черновика"),
        ("вашего вуза", "твоего вуза"),
        ("вашего текста", "твоего текста"),
        ("вашего отчёта", "твоего отчёта"),
        ("вашему черновику", "твоему черновику"),
        ("вашему шифру", "твоему шифру"),
        ("вашей методичкой", "твоей методичкой"),
        ("вашей методичке", "твоей методичке"),
        ("вашей кафедре", "твоей кафедре"),
        ("вашей кафедры", "твоей кафедры"),
        ("вашей ВКР", "твоей ВКР"),
        ("вашей цели", "твоей цели"),
        ("вашей работы", "твоей работы"),
        ("вашей задачи", "твоей задачи"),
        ("Скинуть файл в Telegram на оценку", "Отправить файл в Telegram на оценку"),
        ("вашем готовом черновике", "твоём черновике"),
        ("вашем черновике", "твоём черновике"),
        ("ваших данных", "твоих данных"),
        ("ваших материалов", "твоих материалов"),
        ("вашу тему", "твою тему"),
        ("вашу методичку", "твою методичку"),
        ("вашу дисциплину", "твою дисциплину"),
        ("ваш черновик", "твой черновик"),
        ("Пришлите ", "Пришли "),
        ("Напишите ", "Напиши "),
        ("Откройте ", "Открой "),
        ("Используйте ", "Используй "),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def sync_faq_jsonld(html: str, pairs: list[tuple[str, str]]) -> str:
    """Replace existing FAQPage JSON-LD block with exact 1-to-1 Question/Answer pairs."""
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in pairs
        ],
    }
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    pat = re.compile(r'<script type="application/ld\+json">[^<]*"@type"\s*:\s*"FAQPage"[\s\S]*?</script>')
    matches = pat.findall(html)
    assert len(matches) == 1, f"Expected 1 FAQPage JSON-LD block, found {len(matches)}"
    return pat.sub(lambda _: f'<script type="application/ld+json">{encoded}</script>', html, count=1)


def transform_home(html: str) -> str:
    pat = re.compile(r'<section[^>]*class="[^"]*dg-strip[^"]*"[^>]*>[\s\S]*?</section>')
    assert len(pat.findall(html)) == 1, "Expected 1 .dg-strip on home"
    return pat.sub(lambda _: HOME_STRIP_HTML, html, count=1)


def transform_entry(fn: str, html: str) -> str:
    # 1. Transform <section class="dg-section dg-section--entry">...</section>
    sec_pat = re.compile(r'<section[^>]*class="[^"]*dg-section--entry[^"]*"[^>]*>[\s\S]*?</section>')
    m_sec = sec_pat.search(html)
    assert m_sec, f"Missing .dg-section--entry in {fn}"
    sec_raw = m_sec.group(0)

    aria_m = re.search(r'aria-label="([^"]+)"', sec_raw)
    aria = aria_m.group(1) if aria_m else "Подробности формата"

    eyebrow_m = re.search(r'<p class="dg-eyebrow">([\s\S]*?)</p>', sec_raw)
    eyebrow = clean_vy_and_slop(eyebrow_m.group(1).strip()) if eyebrow_m else ""

    # Intro paragraph is inside .dg-entry-head (direct <p> after </div>)
    intro_m = re.search(r'<div class="dg-entry-head">[\s\S]*?</div>\s*<p>([\s\S]*?)</p>\s*</div>', sec_raw)
    assert intro_m, f"Missing intro <p> inside .dg-entry-head in {fn}"
    intro = clean_vy_and_slop(intro_m.group(1).strip())

    # Points: from .dg-grid .dg-card OR ul.dg-list li (nauchnaya-statya.html)
    points: list[tuple[str, str]] = []
    for cm in re.finditer(r'<div class="dg-card">\s*<strong>([\s\S]*?)</strong>\s*<p>([\s\S]*?)</p>\s*</div>', sec_raw):
        points.append((clean_vy_and_slop(cm.group(1).strip()), clean_vy_and_slop(cm.group(2).strip())))
    if not points:
        for lm in re.finditer(r'<li>\s*<strong>([\s\S]*?)</strong>\s*([\s\S]*?)</li>', sec_raw):
            title = clean_vy_and_slop(lm.group(1).strip().rstrip(":"))
            body = clean_vy_and_slop(lm.group(2).strip())
            if body:
                body = body[0].upper() + body[1:]
            points.append((title, body))
    assert points, f"No points found in {fn}"

    pts_html = "".join(
        f'<li class="dg-entry-point"><strong>{t}</strong><p>{b}</p></li>'
        for t, b in points
    )

    # Optional table
    tbl_m = re.search(r'<div class="dg-table-wrap">[\s\S]*?</div>', sec_raw)
    tbl_html = ""
    if tbl_m:
        tbl_html = clean_vy_and_slop(tbl_m.group(0))
        # Mark 4-col tables explicitly (nauchnaya-statya.html)
        if len(re.findall(r'<th>', tbl_html)) == 4:
            tbl_html = tbl_html.replace('<table class="dg-table">', '<table class="dg-table dg-table--4col">', 1)

    h2 = ENTRY_H2_MAP[fn]
    new_sec = (
        f'<section class="dg-section dg-section--entry" aria-label="{aria}">'
        f'<div class="dg-entry-split">'
        f'<div class="dg-entry-lead">'
        f'<p class="dg-eyebrow">{eyebrow}</p>'
        f'<h2>{h2}</h2>'
        f'<p>{intro}</p>'
        f'</div>'
        f'<ol class="dg-entry-points">{pts_html}</ol>'
        f'</div>'
        f'{tbl_html}'
        f'</section>'
    )
    html = sec_pat.sub(lambda _: new_sec, html, count=1)

    # 2. Clean targeted clichés & «вы» inside native .sen-faq + sync FAQPage JSON-LD
    if fn in ("kursovaya-rabota.html", "referat.html", "otchet-po-praktike.html"):
        html = clean_vy_and_slop(html)

    # 3. Transform <aside class="dg-cta-box">...</aside>
    aside_pat = re.compile(r'<aside[^>]*class="[^"]*dg-cta-box[^"]*"[^>]*>[\s\S]*?</aside>')
    m_aside = aside_pat.search(html)
    assert m_aside, f"Missing .dg-cta-box in {fn}"
    aside_raw = m_aside.group(0)
    hrefs = re.findall(r'href="([^"]+)"', aside_raw)
    assert len(hrefs) == 2, f"Expected 2 hrefs in .dg-cta-box of {fn}, found {len(hrefs)}"
    cta_h3, cta_p, btn1, btn2 = ENTRY_CTA_MAP[fn]
    new_aside = (
        f'<aside class="dg-cta-box">'
        f'<h3>{cta_h3}</h3>'
        f'<p>{cta_p}</p>'
        f'<div class="dg-cta-actions">'
        f'<a class="dg-btn dg-btn--primary" href="{hrefs[0]}" target="_blank" rel="noopener">'
        f'<span>{btn1}</span><span aria-hidden="true">↗</span></a>'
        f'<a class="dg-btn dg-btn--secondary" href="{hrefs[1]}">{btn2} ↗</a>'
        f'</div>'
        f'</aside>'
    )
    html = aside_pat.sub(lambda _: new_aside, html, count=1)
    return html


def transform_shop(html: str) -> str:
    sec_pat = re.compile(r'<section[^>]*class="[^"]*dg-section[^"]*"[^>]*>[\s\S]*?</section>')
    m_sec = sec_pat.search(html)
    assert m_sec, "Missing .dg-section on shop.html"
    hrefs = re.findall(r'href="([^"]+)"', m_sec.group(0))
    assert len(hrefs) >= 2, f"Expected >=2 hrefs in shop.html .dg-section, found {len(hrefs)}"
    tg_href, svc_href = hrefs[0], hrefs[1]

    faq_html = "".join(
        f'<details><summary>{q}</summary><p>{a}</p></details>'
        for q, a in SHOP_FAQ
    )
    new_sec = (
        '<section class="dg-section" aria-labelledby="dg-shop-title">'
        '<div class="dg-shop-band">'
        '<div class="dg-shop-intro">'
        '<p class="dg-eyebrow">Каталог ГИПСР · проверка до оплаты</p>'
        '<h2 id="dg-shop-title">Не уверен в файле&nbsp;— <em>проверим до оплаты</em></h2>'
        '<p>Если сомневаешься, подойдёт ли работа под требования кафедры, напиши в Telegram название предмета и преподавателя. В рабочее время ответим за 15–30 минут и подскажем, брать ли готовый файл или собирать текст с нуля.</p>'
        '</div>'
        '<div class="dg-shop-faq">'
        '<h3>Частые вопросы о покупке</h3>'
        f'<div class="dg-faq">{faq_html}</div>'
        '</div>'
        '</div>'
        '<aside class="dg-cta-box">'
        '<h3>Остались вопросы&nbsp;— <em>напиши в Салон</em></h3>'
        '<p>Проверим, подойдёт ли материал к твоему курсу, или рассчитаем работу по твоей теме.</p>'
        '<div class="dg-cta-actions">'
        f'<a class="dg-btn dg-btn--primary" href="{tg_href}" target="_blank" rel="noopener">'
        '<span>Уточнить в Telegram</span><span aria-hidden="true">↗</span></a>'
        f'<a class="dg-btn dg-btn--secondary" href="{svc_href}">Индивидуальная помощь и цены ↗</a>'
        '</div>'
        '</aside>'
        '</section>'
    )
    html = sec_pat.sub(lambda _: new_sec, html, count=1)
    html = sync_faq_jsonld(html, SHOP_FAQ)
    return html


def transform_special(fn: str, html: str) -> str:
    if fn == "redaktura-posle-ii.html":
        # Replace 3-card .svx-checks-grid with 3-pillar hairline <ol class="svx-checks-list svx-checks-list--pillars">
        grid_pat = re.compile(r'<div class="svx-checks-grid">[\s\S]*?</div>')
        assert len(grid_pat.findall(html)) == 1, "Expected 1 .svx-checks-grid on redaktura"
        pillars_html = (
            '<ol class="svx-checks-list svx-checks-list--pillars">'
            '<li><span aria-hidden="true">01</span><div><h4>Источники и ссылки</h4>'
            '<p>Проверяем авторов, годы издания и совпадение ссылок в тексте со списком литературы.</p></div></li>'
            '<li><span aria-hidden="true">02</span><div><h4>Логика и термины</h4>'
            '<p>Сверяем, чтобы цель, задачи, названия параграфов и выводы не противоречили друг другу.</p></div></li>'
            '<li><span aria-hidden="true">03</span><div><h4>Язык и ритм</h4>'
            '<p>Переписываем шаблонные обороты в спокойный академический стиль.</p></div></li>'
            '</ol>'
        )
        html = grid_pat.sub(lambda _: pillars_html, html, count=1)

        reps = [
            (
                "<span>3 опоры живой редактуры</span>",
                "<span>Три обязательных шага</span>",
            ),
            (
                "<h2>Почему Антиплагиат ВУЗ помечает текст как ИИ <em>и как мы это исправляем.</em></h2>",
                "<h2>Почему текст помечают как ИИ <em>и что правит редактор.</em></h2>",
            ),
            (
                "<span>Обезличенные кейсы из практики</span>",
                "<span>Обезличенные примеры из работы</span>",
            ),
            (
                "Пустой зачин-клише, нулевая информационная плотность, нет привязки к объекту исследования.",
                "Шаблонный зачин без фактов и без привязки к объекту исследования.",
            ),
            (
                "Галлюцинация модели — преподаватель проверяет такой источник за 10 секунд.",
                "Выдуманный источник — преподаватель находит ошибку за десять секунд.",
            ),
            (
                "Короткий вывод с точными показателями из твоей таблицы и логическим мостом к следующему разделу.",
                "Короткий вывод с цифрами из твоей таблицы и ясным переходом к следующему разделу.",
            ),
            (
                "Мы не прогоняем файл через перефразировщики.",
                "Мы не пропускаем файл через перефразировщики.",
            ),
            (
                "Посмотрим текст и отчёт проверки до оплаты: честно скажем, хватит ли точечной редактуры или нужны новые источники и пересборка разделов.",
                "Посмотрим текст и отчёт проверки до оплаты: покажем, хватит ли точечной редактуры или нужно менять источники и пересобирать разделы.",
            ),
        ]
        for old, new in reps:
            assert old in html, f"redaktura missing: {old[:60]}"
            html = html.replace(old, new, 1)

    elif fn == "razbor-zamechaniy-nauchruka.html":
        reps = [
            (
                "Каждая задача во введении закрыта конкретной таблицей и выводом.",
                "Каждая задача во введении подтверждена конкретной таблицей и выводом.",
            ),
            (
                "Хочешь доправить работу сам, но нужна чёткая дорожная карта от специалиста.",
                "Хочешь поправить работу сам, но нужен понятный порядок правок от редактора.",
            ),
            (
                "если решишь делегировать сложные пункты нам.",
                "если решишь передать сложные пункты редактору.",
            ),
            (
                "<span>Быстрый вход без переплат</span>",
                "<span>Когда начинать с разбора</span>",
            ),
            (
                "<h2>Скинь главу и замечания — <em>соберём план правок.</em></h2>",
                "<h2>Пришли главу и замечания — <em>соберём план правок.</em></h2>",
            ),
            (
                "уточним срок и честно скажем до оплаты,",
                "уточним срок и скажем до оплаты,",
            ),
        ]
        for old, new in reps:
            assert old in html, f"razbor missing: {old[:60]}"
            html = html.replace(old, new, 1)

    elif fn == "normokontrol-vkr.html":
        reps = [
            (
                "Даже сильную по содержанию ВКР заворачивают на нормоконтроле",
                "Даже сильную по содержанию ВКР возвращают на доработку",
            ),
            (
                "<h3>7 мелочей, из-за которых заворачивают в последний день</h3>",
                "<h3>7 мелочей, из-за которых работу возвращают на доработку</h3>",
            ),
        ]
        for old, new in reps:
            assert old in html, f"normokontrol missing: {old[:60]}"
            html = html.replace(old, new, 1)

    return html


def transform_tool(fn: str, html: str) -> str:
    spec = TOOL_SPECS[fn]
    sec_pat = re.compile(r'<section[^>]*class="[^"]*dg-section--tool[^"]*"[^>]*>[\s\S]*?</section>')
    assert len(sec_pat.findall(html)) == 1, f"Expected 1 .dg-section--tool in {fn}"

    points_html = "".join(
        f'<li><span class="dg-pt-num" aria-hidden="true">{i:02d}</span>'
        f'<div><strong>{title}</strong><p>{body}</p></div></li>'
        for i, (title, body) in enumerate(spec["points"], 1)
    )
    faq_html = "".join(
        f'<details><summary>{q}</summary><p>{a}</p></details>'
        for q, a in spec["faq"]
    )
    links_html = "".join(
        f'<li><a href="{href}">{label}</a></li>'
        for href, label in spec["links"]
    )
    new_sec = (
        f'<section class="dg-section dg-section--tool" aria-label="{spec["aria"]}">'
        f'<div class="dg-tool-split">'
        f'<div class="dg-tool-lead">'
        f'<p class="dg-eyebrow">{spec["eyebrow"]}</p>'
        f'<h2>{spec["h2"]}</h2>'
        f'<p class="dg-tool-intro">{spec["intro"]}</p>'
        f'</div>'
        f'<ol class="dg-tool-points">{points_html}</ol>'
        f'</div>'
        f'<div class="dg-tool-faq">'
        f'<h3>Частые вопросы</h3>'
        f'<div class="dg-faq">{faq_html}</div>'
        f'</div>'
        f'<nav class="dg-tool-related" aria-label="По теме">'
        f'<span class="dg-tool-related-label">По теме</span>'
        f'<ul class="dg-links">{links_html}</ul>'
        f'</nav>'
        f'</section>'
    )
    html = sec_pat.sub(lambda _: new_sec, html, count=1)
    html = sync_faq_jsonld(html, spec["faq"])
    return html


def transform_guide(fn: str, html: str) -> str:
    aside_pat = re.compile(r'<aside[^>]*class="[^"]*dg-cta-box[^"]*"[^>]*>[\s\S]*?</aside>')
    m = aside_pat.search(html)
    assert m, f"Missing .dg-cta-box in {fn}"
    aside = clean_vy_and_slop(m.group(0))
    # Shorten secondary link label cleanly so -> stays on 1 crisp line
    if fn in GUIDE_SECONDARY_SHORT:
        short_label = GUIDE_SECONDARY_SHORT[fn]
        aside = re.sub(
            r'(<a class="dg-btn dg-btn--secondary" href="[^"]+">)[\s\S]*?(</a>)',
            rf'\g<1>{short_label}\g<2>',
            aside,
            count=1,
        )
    html = aside_pat.sub(lambda _: aside, html, count=1)
    if fn == "guide-normocontrol.html":
        html = html.replace("чтобы сдать с 1 раза", "чтобы спокойно пройти нормоконтроль")
    elif fn == "guide-harakteristika-s-praktiki.html":
        for old, new in [
            ("ориентируйтесь на лаконичный деловой формат", "ориентируйся на лаконичный деловой формат"),
            ("добавьте строку «Компетенции ОПК-1", "добавь строку «Компетенции ОПК-1"),
        ]:
            html = html.replace(old, new)
    elif fn == "guide-rinc-statya.html":
        for old, new in [
            ("используйте базовую раскладку:", "используй базовую раскладку:"),
            ("ваша таблица/сравнение/эмпирический срез", "твоя таблица, сравнение или эмпирический срез"),
            ("<li>Откройте карточку издания", "<li>Открой карточку издания"),
            ("<li>Найдите строку ", "<li>Найди строку "),
            ("<li>Посмотрите даты последних", "<li>Посмотри даты последних"),
            ("<li>Сравните требования к оригинальности", "<li>Сравни требования к оригинальности"),
        ]:
            html = html.replace(old, new)
    elif fn == "guide-recenziya-na-vkr.html":
        for old, new in [
            ("оценивает вашу самостоятельность", "оценивает твою самостоятельность"),
            ("на них вы отвечаете на защите", "на них ты отвечаешь на защите"),
        ]:
            html = html.replace(old, new)
    return html


# =============================================================================
# 4. BUILD-TIME ANTI-SLOP ASSERTION GATES
# =============================================================================

VY_RE = re.compile(
    r'(?<![а-яёА-ЯЁ])(вас|вам|ваш[а-яё]*|пришлите|напишите|откройте|используйте|получаете|'
    r'можете|выбираете|сомневаетесь|хотите|пишете|найдите|посмотрите|ориентируйтесь|'
    r'добавьте|закрывайте|спросите|отправляйте)(?![а-яёА-ЯЁ])',
    re.I,
)
BAN_RE = re.compile(
    r'(?<![а-яёА-ЯЁ])(контур[а-яё]*|под ключ|комплексн[а-яё]*|уникальн[а-яё]*|пакет[а-яё]*|'
    r'кейс[а-яё]*|закрое[мт]|закрыть|закрыта|гарантиру[ею][мт]?|качественно|докрут[иа][а-яё]*|'
    r'прогон[ия][а-яё]*|скинь[а-яё]*|делегирова[а-яё]*|дорожн[а-яё]+\s+карт[а-яё]*|'
    r'честно\s+(?:скажем|подскажем|говорим)|без\s+лишн[а-яё]*|с\s+первого\s+раза|с\s+1\s+раза)(?![а-яёА-ЯЁ])',
    re.I,
)


def strip_tags(fragment: str) -> str:
    return re.sub(r'<[^>]+>', ' ', fragment)


def audit_editorial_block(fn: str, label: str, fragment: str) -> None:
    txt = strip_tags(fragment)
    vy = VY_RE.findall(txt)
    ban = BAN_RE.findall(txt)
    assert not vy, f"GATE FAIL ({fn} {label}): «вы» pronouns found: {vy}"
    assert not ban, f"GATE FAIL ({fn} {label}): banned VOICE-MARKETING words found: {ban}"


def build() -> None:
    assert PARENT.is_dir(), f"Missing baseline release {PARENT}"

    # Gate 1: Zero !important in layout CSS
    assert "!important" not in DECEMBER_GROWTH_CSS, "december-growth.css must have 0 !important"
    sp_orig = (PARENT / "assets/css/salon-special-v2.css").read_text(encoding="utf-8")
    sp_cut = sp_orig.index("/* === 5.")
    salon_special_v2_css = sp_orig[:sp_cut] + SALON_SPECIAL_V2_TAIL_CSS
    assert "!important" not in salon_special_v2_css, "salon-special-v2.css must have 0 !important"
    consent_non_allowed = re.sub(
        r'\.dg-consent\[hidden\]\s*\{[^}]*\}|@media\s+print\s*\{[\s\S]*?\}\s*$',
        '',
        DECEMBER_CONSENT_CSS.strip(),
    )
    assert "!important" not in consent_non_allowed, "december-consent.css must have 0 !important in layout rules"

    changed: dict[str, bytes] = {
        "assets/css/december-growth.css": DECEMBER_GROWTH_CSS.encode("utf-8"),
        "assets/css/salon-special-v2.css": salon_special_v2_css.encode("utf-8"),
        "assets/css/december-consent.css": DECEMBER_CONSENT_CSS.encode("utf-8"),
        "assets/js/december-consent.js": DECEMBER_CONSENT_JS.encode("utf-8"),
    }

    asset_versions = {
        "december-growth.css": "r296-" + sha(changed["assets/css/december-growth.css"])[:8],
        "salon-special-v2.css": "r296-" + sha(changed["assets/css/salon-special-v2.css"])[:8],
        "december-consent.css": "r296-" + sha(changed["assets/css/december-consent.css"])[:8],
        "december-consent.js": "r296-" + sha(changed["assets/js/december-consent.js"])[:8],
    }

    entry_pages = set(ENTRY_H2_MAP)
    special_pages = {"redaktura-posle-ii.html", "razbor-zamechaniy-nauchruka.html", "normokontrol-vkr.html"}
    tool_pages = set(TOOL_SPECS)
    guide_pages = set(GUIDE_SECONDARY_SHORT)

    stats = {"home": 0, "entry": 0, "shop": 0, "special": 0, "tool": 0, "guide": 0, "cache_busted": 0}

    for html_path in sorted(PARENT.glob("*.html")):
        fn = html_path.name
        orig = html_path.read_text(encoding="utf-8")
        html = orig

        if fn in ("index.html", "home-v4.html"):
            html = transform_home(html)
            stats["home"] += 1
        elif fn in entry_pages:
            html = transform_entry(fn, html)
            stats["entry"] += 1
        elif fn == "shop.html":
            html = transform_shop(html)
            stats["shop"] += 1
        elif fn in special_pages:
            html = transform_special(fn, html)
            stats["special"] += 1
        elif fn in tool_pages:
            html = transform_tool(fn, html)
            stats["tool"] += 1
        elif fn in guide_pages:
            html = transform_guide(fn, html)
            stats["guide"] += 1

        # Cache-bust updated CSS/JS URLs across ALL pages
        for asset_name, ver in asset_versions.items():
            html = re.sub(
                rf'(assets/(?:css|js)/{re.escape(asset_name)})(?:\?v=[A-Za-z0-9._-]+)?',
                rf'\1?v={ver}',
                html,
            )

        if html != orig:
            # Gate 2: Single </body>, no baked ribbon
            assert html.count("</body>") == 1, f"Bad </body> count in {fn}"
            assert "/6let-ribbon.js" not in html, f"Ribbon leaked into {fn}"

            # Gate 3: No leftover 3/4-card grids in transformed pages
            if fn in entry_pages | special_pages | tool_pages | {"shop.html"}:
                assert 'class="dg-grid"' not in html, f"Leftover .dg-grid in {fn}"
                assert 'class="svx-checks-grid"' not in html, f"Leftover .svx-checks-grid in {fn}"

            # Gate 4: Zero «вы» & banned clichés in all our updated editorial blocks
            for pat_lbl, pat_re in [
                ("dg-strip", r'<section[^>]*class="[^"]*dg-strip[^"]*"[^>]*>[\s\S]*?</section>'),
                ("dg-section", r'<section[^>]*class="[^"]*dg-section[^"]*"[^>]*>[\s\S]*?</section>'),
                ("dg-cta-box", r'<aside[^>]*class="[^"]*dg-cta-box[^"]*"[^>]*>[\s\S]*?</aside>'),
                ("svx-deep", r'<section[^>]*class="[^"]*svx-deep[^"]*"[^>]*>[\s\S]*?</section>'),
                ("svx-final", r'<section[^>]*class="[^"]*svx-final[^"]*"[^>]*>[\s\S]*?</section>'),
            ]:
                for m in re.finditer(pat_re, html):
                    audit_editorial_block(fn, pat_lbl, m.group(0))

            # Gate 5: Validate every JSON-LD parses cleanly
            for lm in re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', html):
                json.loads(lm.group(1))

            changed[fn] = html.encode("utf-8")
            stats["cache_busted"] += 1

    assert stats["home"] == 2
    assert stats["entry"] == 16
    assert stats["shop"] == 1
    assert stats["special"] == 3
    assert stats["tool"] == 3
    assert stats["guide"] == 10

    old_hashes: dict[str, str] = {}
    new_hashes: dict[str, str] = {}
    for rel, data in sorted(changed.items()):
        old_path = PARENT / rel
        assert old_path.is_file(), f"Expected existing file {rel} in {PARENT}"
        old_hashes[rel] = sha(old_path.read_bytes())
        new_hashes[rel] = sha(data)

    tag = sha(json.dumps(new_hashes, sort_keys=True).encode("utf-8"))[:12]
    payload_path = OUT_DIR / "payload.tar.gz"
    with tarfile.open(payload_path, "w:gz") as tar:
        for rel, data in sorted(changed.items()):
            info = tarfile.TarInfo(name=rel)
            info.size = len(data)
            info.mode = 0o644
            import io
            tar.addfile(info, io.BytesIO(data))

    plan = {
        "previous": PREVIOUS,
        "tag": tag,
        "changed_count": len(changed),
        "stats": stats,
        "asset_versions": asset_versions,
        "old": old_hashes,
        "new": new_hashes,
    }
    (OUT_DIR / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"BUILT release296-editorial-craft-{tag[:8]} ({len(changed)} files)")
    print("STATS:", json.dumps(stats, ensure_ascii=False))
    print("ASSETS:", json.dumps(asset_versions, ensure_ascii=False))


if __name__ == "__main__":
    build()
