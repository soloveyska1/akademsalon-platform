"""Build release293 redesign of salon-special pages + site-wide table & consent fixes over release292."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import tarfile
from pathlib import Path

PREVIOUS = "release292-december-polish-76e8f6ae"

TG_ICON = (
    '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">'
    '<path d="M20.7 4.4a1.2 1.2 0 0 0-1.26-.18L3.46 10.6a1.15 1.15 0 0 0 .08 2.15l3.94 1.25 '
    '1.5 4.74a1.05 1.05 0 0 0 1.75.42l2.18-2.16 4.02 2.95a1.2 1.2 0 0 0 1.88-.72l2.58-13.6a1.2 '
    '1.2 0 0 0-.69-1.23Zm-3.16 3.55-6.9 6.23-.35 2.75-.98-3.11 8.23-5.87Z"/></svg>'
)

SALON_SPECIAL_V2_CSS = """\
/* Academic Salon — native redesign for body.salon-special (rose / lilac / mint)
   Additive tokens + WCAG AAA dark-mode contrast + Editorial Diff Cards + Single Unified Final CTA */

/* === 1. Semantic Palette Tokens (Light) === */
body.salon-special .svx-main,
body.salon-special .svx-main.svx-lilac {
  --svx-sheet: #fffdf9;
  --svx-accent: #e8dfff;
  --svx-accent-border: #d5c8f6;
  --svx-accent-shadow: #e8dfff;
  --svx-accent-ink: #221c33;
  --svx-accent-muted: #423a57;
  --svx-deep: #5435b4;
  --svx-tint: #e8dfff;
  --svx-tint-soft: #f5f1ff;
  --svx-tint-border: #d5c8f6;
  --svx-tint-ink: #221c33;
  --svx-tint-muted: #423a57;
  --svx-before-bar: #b8add6;
}
body.salon-special .svx-main.svx-rose {
  --svx-accent: #e1ecfb;
  --svx-accent-border: #c5d9f4;
  --svx-accent-shadow: #dce8fa;
  --svx-accent-ink: #1a2438;
  --svx-accent-muted: #3b4a66;
  --svx-deep: #2b5096;
  --svx-tint: #e1ecfb;
  --svx-tint-soft: #f3f7fe;
  --svx-tint-border: #c8daf4;
  --svx-tint-ink: #1a2438;
  --svx-tint-muted: #3b4a66;
  --svx-before-bar: #9fb2cc;
}
body.salon-special .svx-main.svx-mint {
  --svx-accent: #dcebcf;
  --svx-accent-border: #c5dcb4;
  --svx-accent-shadow: #dcebcf;
  --svx-accent-ink: #1f2b22;
  --svx-accent-muted: #394b3e;
  --svx-deep: #3f684a;
  --svx-tint: #dcebcf;
  --svx-tint-soft: #f2f7ec;
  --svx-tint-border: #c5dcb4;
  --svx-tint-ink: #1f2b22;
  --svx-tint-muted: #394b3e;
  --svx-before-bar: #95b199;
}

/* === 2. Native Dark Theme Tokens (WCAG AAA >= 8:1 across all 3 palettes) === */
html[data-theme="dark"] body.salon-special .svx-main,
html[data-theme="dark"] body.salon-special .svx-main.svx-lilac {
  --svx-sheet: #23222b;
  --svx-accent: #2c2440;
  --svx-accent-border: #4d3f70;
  --svx-accent-shadow: #3d315c;
  --svx-accent-ink: #f5f2fc;
  --svx-accent-muted: #d6ccef;
  --svx-deep: #c9b6ff;
  --svx-tint: #2c2440;
  --svx-tint-soft: #231d35;
  --svx-tint-border: #4d3f70;
  --svx-tint-ink: #f5f2fc;
  --svx-tint-muted: #d6ccef;
  --svx-before-bar: #7968a8;
}
html[data-theme="dark"] body.salon-special .svx-main.svx-rose {
  --svx-accent: #1d293e;
  --svx-accent-border: #384e73;
  --svx-accent-shadow: #283854;
  --svx-accent-ink: #eef4fc;
  --svx-accent-muted: #c2d2ea;
  --svx-deep: #9fc2fb;
  --svx-tint: #1d293e;
  --svx-tint-soft: #172133;
  --svx-tint-border: #384e73;
  --svx-tint-ink: #eef4fc;
  --svx-tint-muted: #c2d2ea;
  --svx-before-bar: #60789e;
}
html[data-theme="dark"] body.salon-special .svx-main.svx-mint {
  --svx-accent: #1f2e24;
  --svx-accent-border: #3a5642;
  --svx-accent-shadow: #2e4535;
  --svx-accent-ink: #f1f8f2;
  --svx-accent-muted: #cce0ce;
  --svx-deep: #b2dca9;
  --svx-tint: #1f2e24;
  --svx-tint-soft: #19251d;
  --svx-tint-border: #3a5642;
  --svx-tint-ink: #f1f8f2;
  --svx-tint-muted: #cce0ce;
  --svx-before-bar: #6b8f74;
}

/* === 3. Fix native svx components contrast & rose bar leak === */
body.salon-special .svx-main .svx-before {
  border-left-color: var(--svx-before-bar);
}
body.salon-special .svx-main .svx-folio {
  box-shadow: 8px 8px 0 var(--svx-accent-shadow), 0 20px 55px rgba(40, 32, 53, 0.04);
}
body.salon-special .svx-main .svx-nav a:hover {
  background: var(--svx-accent);
  color: var(--svx-accent-ink);
}
body.salon-special .svx-main .svx-tabs button[aria-selected="true"] {
  background: var(--svx-accent);
  border: 1px solid var(--svx-accent-border);
  color: var(--svx-accent-ink);
}
body.salon-special .svx-main .svx-number {
  background: var(--svx-accent);
  border: 1px solid var(--svx-accent-border);
  color: var(--svx-accent-ink);
}
body.salon-special .svx-main .svx-after {
  background: var(--svx-accent);
  border: 1px solid var(--svx-accent-border);
  color: var(--svx-accent-ink);
}
body.salon-special .svx-main .svx-after h3 {
  color: var(--svx-accent-ink);
}
body.salon-special .svx-main .svx-after p,
body.salon-special .svx-main .svx-after .svx-micro {
  color: var(--svx-accent-muted);
}
body.salon-special .svx-main .svx-boundary {
  background: var(--svx-tint);
  border: 1px solid var(--svx-tint-border);
  color: var(--svx-tint-ink);
}
body.salon-special .svx-main .svx-boundary > span {
  color: var(--svx-deep);
  border-color: var(--svx-deep);
}
body.salon-special .svx-main .svx-boundary p {
  color: var(--svx-tint-ink);
}

html[data-theme="dark"] body.salon-special .svx-main .svx-primary {
  background: #5939c2;
  border-color: #a690f7;
  color: #ffffff;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.38);
}
html[data-theme="dark"] body.salon-special .svx-main .svx-primary:hover {
  background: #6747d4;
  border-color: #c9b6ff;
}

/* === 4. Native Deep Editorial Section (.svx-deep) === */
body.salon-special .svx-deep-intro {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.12fr);
  gap: clamp(24px, 4vw, 56px);
  align-items: start;
}
body.salon-special .svx-deep .svx-eyebrow {
  color: var(--svx-deep);
  margin: 0 0 12px;
}
body.salon-special .svx-deep-intro h2 {
  margin: 0;
  color: var(--ink);
}
body.salon-special .svx-deep-prose {
  display: grid;
  gap: 14px;
  max-width: 58ch;
}
body.salon-special .svx-deep-prose p {
  margin: 0;
  font-size: 15px;
  line-height: 1.68;
  color: var(--muted);
}

body.salon-special .svx-subhead {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 20px;
  margin: clamp(32px, 4vw, 44px) 0 16px;
}
body.salon-special .svx-subhead h3 {
  margin: 0;
  font-size: clamp(19px, 1.8vw, 23px);
  font-weight: 600;
  letter-spacing: -0.025em;
  line-height: 1.28;
  color: var(--ink);
}
body.salon-special .svx-subhead span {
  font-size: 12.5px;
  color: var(--muted);
}

/* === 5. Editorial Diff Cards (.svx-diff-*) === */
body.salon-special .svx-diff-list {
  display: grid;
  gap: 14px;
}
body.salon-special .svx-diff-card {
  background: var(--svx-sheet);
  border: 1px solid var(--line);
  border-radius: 22px;
  overflow: hidden;
}
body.salon-special .svx-diff-head {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 11px 23px;
  border-bottom: 1px solid var(--line);
  font-size: 10.5px;
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted);
}
body.salon-special .svx-diff-num {
  color: var(--svx-deep);
  font-weight: 650;
  font-variant-numeric: tabular-nums;
}
body.salon-special .svx-diff-body {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.04fr);
}
body.salon-special .svx-diff-source {
  padding: 20px 28px 20px 23px;
  display: flex;
  flex-direction: column;
  gap: 15px;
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
}
body.salon-special .svx-diff-quote--plain {
  font-family: inherit;
  font-size: 14.5px;
  line-height: 1.58;
}
body.salon-special .svx-diff-why {
  padding-top: 13px;
  border-top: 1px dashed var(--line);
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
  justify-content: space-between;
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
  padding: 11px 14px;
  border-radius: 13px;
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

/* === 6. Checks Grid, Editorial List & Price Strip === */
body.salon-special .svx-checks-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
}
body.salon-special .svx-checks-grid article {
  padding: 20px 22px;
  background: var(--svx-sheet);
  border: 1px solid var(--line);
  border-radius: 20px;
}
body.salon-special .svx-checks-grid h4 {
  margin: 0 0 8px;
  font-size: 16px;
  line-height: 1.32;
  font-weight: 600;
  color: var(--ink);
}
body.salon-special .svx-checks-grid p {
  margin: 0;
  font-size: 13.5px;
  line-height: 1.6;
  color: var(--muted);
}

body.salon-special .svx-checks-list {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px 28px;
  list-style: none;
  padding: 0;
  margin: 0;
}
body.salon-special .svx-checks-list li {
  display: grid;
  grid-template-columns: 26px 1fr;
  gap: 10px;
  align-items: baseline;
  padding-top: 13px;
  border-top: 1px solid var(--line);
  font-size: 14px;
  line-height: 1.58;
  color: var(--ink);
}
body.salon-special .svx-checks-list li > span {
  font-size: 12px;
  font-weight: 650;
  font-variant-numeric: tabular-nums;
  color: var(--svx-deep);
}
body.salon-special .svx-checks-note {
  margin: 18px 0 0;
  max-width: 66ch;
  font-size: 13.5px;
  line-height: 1.6;
  color: var(--muted);
}

body.salon-special .svx-price-strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  margin-top: 14px;
  padding: 16px 6px;
  background: var(--svx-tint-soft);
  border: 1px solid var(--svx-tint-border);
  border-radius: 18px;
}
body.salon-special .svx-price-strip > div {
  padding: 4px 18px;
}
body.salon-special .svx-price-strip > div + div {
  border-left: 1px solid var(--svx-tint-border);
}
body.salon-special .svx-price-strip span {
  display: block;
  font-size: 12.5px;
  color: var(--svx-tint-muted);
  margin-bottom: 4px;
}
body.salon-special .svx-price-strip strong {
  font-size: 18px;
  font-weight: 650;
  font-variant-numeric: tabular-nums;
  color: var(--svx-deep);
}

/* === 7. Quiet Related Strip (mirrors .sen-related) === */
body.salon-special .svx-related {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  padding-top: 24px;
  margin-top: 8px;
  border-top: 1px solid var(--line);
}
body.salon-special .svx-related > span {
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.11em;
  text-transform: uppercase;
  color: var(--muted);
  padding-right: 8px;
}
body.salon-special .svx-related a {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 8px 15px;
  border: 1px solid var(--line);
  border-radius: 999px;
  background: var(--svx-sheet);
  font-size: 13px;
  font-weight: 500;
  color: var(--ink);
  text-decoration: none;
  transition: border-color 0.15s ease, background-color 0.15s ease, color 0.15s ease;
}
body.salon-special .svx-related a:hover {
  border-color: var(--svx-deep);
  background: var(--svx-tint-soft);
  color: var(--svx-deep);
}

/* === 8. Single Unified Final CTA (.svx-final) + Footer CTA Dedup === */
body.salon-special .svx-main .svx-final {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(290px, 340px);
  gap: 24px 42px;
  align-items: center;
  margin-top: 34px;
  padding: clamp(28px, 3.6vw, 42px) clamp(26px, 3.8vw, 44px);
  background: var(--svx-tint);
  border: 1px solid var(--svx-tint-border);
  border-radius: 26px;
  box-shadow: 7px 7px 0 var(--svx-tint-border);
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

/* Remove duplicate CTA banner inside footer (matches salon-support.css precedent) */
body.salon-special:has(.svx-final) .salon-bottom .bottom-heading {
  display: none;
}

/* === 9. Responsive === */
@media (max-width: 900px) {
  body.salon-special .svx-deep-intro,
  body.salon-special .svx-main .svx-final {
    grid-template-columns: 1fr;
  }
  body.salon-special .svx-checks-grid {
    grid-template-columns: 1fr;
  }
  body.salon-special .svx-price-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px;
    padding: 14px;
  }
  body.salon-special .svx-price-strip > div {
    padding: 4px 8px;
    border-left: 0 !important;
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
    gap: 12px;
  }
}
@media (max-width: 760px) {
  body.salon-special .svx-main .svx-folio {
    box-shadow: 5px 5px 0 var(--svx-accent-shadow);
  }
  body.salon-special .svx-main .svx-final {
    padding: 24px 18px;
    border-radius: 22px;
    box-shadow: none;
    margin-top: 24px;
  }
  body.salon-special .svx-related > span {
    flex-basis: 100%;
    padding: 0;
    margin-bottom: 2px;
  }
  body.salon-special .svx-related a {
    font-size: 12.5px;
    padding: 8px 12px;
  }
}
@media (prefers-reduced-motion: reduce) {
  body.salon-special .svx-final-secondary,
  body.salon-special .svx-related a {
    transition: none;
  }
  body.salon-special .svx-final-secondary:hover {
    transform: none;
  }
}
"""

CONSENT_CSS = """\
.dg-consent[hidden] { display: none !important; }

/* Desktop >= 1180px: ultra-slim centered single-line pill (~50px) — clears left hero CTA & right Listik */
.dg-consent {
  position: fixed;
  left: 50%;
  bottom: 14px;
  transform: translateX(-50%);
  z-index: 950;
  box-sizing: border-box;
  width: max-content;
  max-width: min(760px, calc(100vw - 520px));
  padding: 8px 10px 8px 18px;
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 14px;
  color: #3a3350;
  background: rgba(255, 255, 255, 0.94);
  -webkit-backdrop-filter: blur(14px);
  backdrop-filter: blur(14px);
  border: 1px solid rgba(75, 48, 200, 0.16);
  border-radius: 999px;
  box-shadow: 0 12px 32px -14px rgba(27, 21, 49, 0.24), 0 2px 6px rgba(27, 21, 49, 0.06);
  font: 400 12.5px/1.35 "Onest", "Golos Text", system-ui, -apple-system, sans-serif;
  text-align: left;
}
[data-theme="dark"] .dg-consent {
  color: #d8d2e8;
  background: rgba(25, 20, 44, 0.94);
  border-color: rgba(182, 164, 255, 0.24);
  box-shadow: 0 16px 38px -12px rgba(0, 0, 0, 0.65);
}
.dg-consent p {
  margin: 0;
  flex: 1 1 auto;
  min-width: 0;
  color: inherit;
  font: inherit;
}
.dg-consent a {
  color: #4b30c8;
  font-weight: 500;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
  white-space: nowrap;
}
.dg-consent a:hover {
  color: #3b23a8;
}
[data-theme="dark"] .dg-consent a {
  color: #c2b2ff;
}
[data-theme="dark"] .dg-consent a:hover {
  color: #ffffff;
}
.dg-consent-actions {
  display: flex;
  flex: 0 0 auto;
  flex-wrap: nowrap;
  gap: 6px;
  align-items: center;
}
.dg-consent-btn {
  min-height: 36px;
  padding: 6px 14px;
  border-radius: 999px;
  font: 600 12.5px/1.15 "Onest", "Golos Text", system-ui, -apple-system, sans-serif;
  letter-spacing: -0.005em;
  white-space: nowrap;
  cursor: pointer;
  text-align: center;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease, transform 0.15s ease;
}
.dg-consent-btn--allow {
  flex: 0 0 auto;
  color: #ffffff;
  background: #4b30c8;
  border: 1px solid #4b30c8;
  box-shadow: 0 6px 16px -8px rgba(75, 48, 200, 0.75);
}
.dg-consent-btn--allow:hover {
  background: #3b23a8;
  border-color: #3b23a8;
  transform: translateY(-1px);
}
[data-theme="dark"] .dg-consent-btn--allow {
  color: #1b2a0e;
  background: #d6f6a6;
  border-color: #d6f6a6;
  box-shadow: 0 6px 18px -8px rgba(160, 220, 90, 0.55);
}
[data-theme="dark"] .dg-consent-btn--allow:hover {
  background: #c8f08c;
  border-color: #c8f08c;
}
.dg-consent-btn--deny {
  flex: 0 0 auto;
  font-weight: 500;
  color: #3a3350;
  background: transparent;
  border: 1px solid #bfb3e8;
}
.dg-consent-btn--deny:hover {
  background: #f3efff;
  border-color: #4b30c8;
  color: #4b30c8;
}
[data-theme="dark"] .dg-consent-btn--deny {
  color: #d8d2e8;
  border-color: rgba(182, 164, 255, 0.34);
}
[data-theme="dark"] .dg-consent-btn--deny:hover {
  background: rgba(182, 164, 255, 0.12);
  border-color: #b6a4ff;
  color: #ffffff;
}
.dg-consent :focus-visible,
.dg-cookie-settings:focus-visible {
  outline: 3px solid #4b30c8;
  outline-offset: 2px;
}
[data-theme="dark"] .dg-consent :focus-visible,
[data-theme="dark"] .dg-cookie-settings:focus-visible {
  outline-color: #d6f6a6;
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

/* Narrow desktop / landscape tablet 801–1179px: clear .sa-launch on right */
@media (max-width: 1179px) and (min-width: 801px) {
  .dg-consent {
    left: 16px;
    right: 264px;
    transform: none;
    width: auto;
    max-width: 680px;
    border-radius: 20px;
    padding: 10px 14px;
  }
}

/* Tablet 768px & mobile 390px (matches .hv-bar <= 800px breakpoint) */
@media (max-width: 800px) {
  .dg-consent {
    left: 12px;
    right: 12px;
    transform: none;
    width: auto;
    max-width: none;
    bottom: max(12px, env(safe-area-inset-bottom));
    flex-direction: column;
    align-items: stretch;
    gap: 8px;
    padding: 10px 12px;
    border-radius: 16px;
    font-size: 12px;
    line-height: 1.38;
  }
  .dg-consent a {
    white-space: normal;
  }
  .dg-consent-actions {
    width: 100%;
    gap: 8px;
  }
  .dg-consent-btn {
    min-height: 44px;
    flex: 1 1 0;
    padding: 8px 10px;
  }
  .dg-consent.dg-consent--lifted {
    bottom: calc(var(--dg-dock-offset, 82px) + env(safe-area-inset-bottom));
  }
  body:has(#dg-consent:not([hidden])) .sa-launch {
    bottom: calc(var(--dg-consent-h, 108px) + 18px + env(safe-area-inset-bottom)) !important;
    transition: bottom 0.2s ease;
  }
  body:has(#dg-consent.dg-consent--lifted:not([hidden])) .sa-launch {
    bottom: calc(var(--dg-dock-offset, 82px) + var(--dg-consent-h, 108px) + 14px + env(safe-area-inset-bottom)) !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  .dg-consent-btn,
  body:has(#dg-consent:not([hidden])) .sa-launch { transition: none; }
  .dg-consent-btn:hover { transform: none; }
}
@media print {
  .dg-consent { display: none !important; }
}
"""

CONSENT_JS = """\
(() => {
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

  function mountConsent() {
    const consent = window.Salon?.consent;
    if (!consent || excluded()) return;
    if (document.querySelector('#dg-consent, #metrics-choice')) return;

    const panel = document.createElement('section');
    panel.id = 'dg-consent';
    panel.className = 'dg-consent';
    panel.setAttribute('role', 'region');
    panel.setAttribute('aria-label', 'Аналитика посещений');
    panel.setAttribute('data-nosnippet', '');
    panel.innerHTML =
      '<p>Используем статистику и Яндекс Метрику для улучшения сайта. ' +
      '<a href="/consent-analytics.html">Подробнее</a></p>' +
      '<div class="dg-consent-actions">' +
      '<button type="button" class="dg-consent-btn dg-consent-btn--allow" data-choice="yes">Разрешить</button>' +
      '<button type="button" class="dg-consent-btn dg-consent-btn--deny" data-choice="no">Только необходимые</button>' +
      '</div>';

    document.body.append(panel);

    function syncPosition() {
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

NEW_TABLE_CSS = """\
/* Tables: safe layout for both prose & pricing tables (no word-shredding on mobile) */
.dg-table-wrap {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  overscroll-behavior-x: contain;
  scrollbar-width: thin;
  margin: 20px 0 24px;
  border: 1px solid var(--ds-line, #e6e1f3);
  border-radius: 18px;
  background:
    linear-gradient(90deg, var(--ds-paper, #ffffff) 30%, rgba(255, 255, 255, 0)) left center / 36px 100% no-repeat local,
    linear-gradient(270deg, var(--ds-paper, #ffffff) 30%, rgba(255, 255, 255, 0)) right center / 36px 100% no-repeat local,
    radial-gradient(farthest-side at 0 50%, rgba(27, 21, 49, 0.14), rgba(27, 21, 49, 0)) left center / 14px 100% no-repeat scroll,
    radial-gradient(farthest-side at 100% 50%, rgba(27, 21, 49, 0.14), rgba(27, 21, 49, 0)) right center / 14px 100% no-repeat scroll,
    var(--ds-paper, #ffffff);
}
[data-theme="dark"] .dg-table-wrap {
  border-color: var(--ds-line, #352e4a);
  background:
    linear-gradient(90deg, #1f1a33 30%, rgba(31, 26, 51, 0)) left center / 36px 100% no-repeat local,
    linear-gradient(270deg, #1f1a33 30%, rgba(31, 26, 51, 0)) right center / 36px 100% no-repeat local,
    radial-gradient(farthest-side at 0 50%, rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0)) left center / 14px 100% no-repeat scroll,
    radial-gradient(farthest-side at 100% 50%, rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0)) right center / 14px 100% no-repeat scroll,
    #1f1a33;
}
body .dg-table-wrap .dg-table,
.dg-table {
  width: 100%;
  table-layout: auto;
  border-collapse: collapse;
  font: 400 14.5px/1.52 var(--sans, "Onest", "Golos Text", sans-serif);
  text-align: left;
  overflow-wrap: break-word;
  word-break: normal;
  hyphens: none;
}
.dg-table th,
.dg-table td {
  padding: 13px 16px;
  border-bottom: 1px solid var(--ds-line, #ece8f6);
  vertical-align: top;
  white-space: normal;
}
[data-theme="dark"] .dg-table th,
[data-theme="dark"] .dg-table td {
  border-bottom-color: #352e4a;
}
.dg-table tr:last-child td {
  border-bottom: 0;
}
.dg-table th {
  font-weight: 600;
  font-size: 13.5px;
  line-height: 1.35;
  background: var(--ds-mist, #f3efff);
  color: var(--ds-ink, #1b1531);
}
[data-theme="dark"] .dg-table th {
  background: rgba(182, 164, 255, 0.09);
  color: #f1eef8;
}
.dg-table td {
  color: var(--ds-ink-2, var(--ink, #2d2642));
}
[data-theme="dark"] .dg-table td {
  color: #e3def0;
}
.dg-table--pricing td:last-child,
.dg-table .dg-cell-price {
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  color: var(--ds-violet, #4b30c8);
}
[data-theme="dark"] .dg-table--pricing td:last-child,
[data-theme="dark"] .dg-table .dg-cell-price {
  color: #cfc4ff;
}
.dg-table:has(thead th:nth-child(4)) {
  min-width: 700px;
}
@media (max-width: 640px) {
  .dg-table {
    font-size: 13.5px;
    line-height: 1.48;
    min-width: 560px;
  }
  .dg-table:has(thead th:first-child:nth-last-child(2)) {
    min-width: 440px;
  }
  .dg-table:has(thead th:first-child:nth-last-child(3)) {
    min-width: 600px;
  }
  .dg-table:has(thead th:nth-child(4)) {
    min-width: 740px;
  }
  .dg-table th,
  .dg-table td {
    padding: 11px 12px;
  }
  .dg-table--pricing td:last-child,
  .dg-table .dg-cell-price {
    white-space: normal;
  }
}"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replace_one(src: str, old: str, new: str, label: str) -> str:
    cnt = src.count(old)
    if cnt != 1:
        raise ValueError(f"Expected 1 occurrence of {label}, found {cnt}")
    return src.replace(old, new, 1)


def patch_growth_css(raw_css: str) -> str:
    m = re.search(r"/\* Tables \*/[\s\S]*?(?=/\* Lists inside guides \*/)", raw_css)
    if not m:
        raise ValueError("Could not locate /* Tables */ block in december-growth.css")
    out = raw_css[: m.start()] + NEW_TABLE_CSS + "\n\n" + raw_css[m.end() :]
    # Remove redundant old td:last-child mobile rule if present
    out = re.sub(
        r"\s*\.dg-table td:last-child \{\s*white-space: normal;\s*\}",
        "",
        out,
    )
    return out


def redesign_redaktura(page: str, special_css_href: str) -> str:
    # 1. Remove old dg-section after svx-final
    page, c_dg = re.subn(r'\s*<section class="dg-section"[\s\S]*?</section>', "", page, count=1)
    if c_dg != 1:
        raise ValueError("Expected 1 dg-section in redaktura-posle-ii.html")

    # 2. Add anchor in svx-nav
    page = replace_one(
        page,
        '<a href="#service-deliverables">Что получишь</a><a href="#service-process">Что подготовить</a>',
        '<a href="#service-deliverables">Что получишь</a><a href="#service-method">Как правим</a><a href="#service-process">Что подготовить</a>',
        "redaktura nav",
    )

    # 3. Insert native .svx-deep right before #service-process
    deep = (
        '<section class="svx-section svx-deep" id="service-method">'
        '<div class="svx-deep-intro">'
        '<div>'
        '<p class="svx-eyebrow">Антиплагиат ВУЗ 2026 · Живая редактура</p>'
        '<h2>Почему Антиплагиат ВУЗ помечает текст как ИИ <em>и как мы это исправляем.</em></h2>'
        '</div>'
        '<div class="svx-deep-prose">'
        '<p>Вузовские детекторы в 2026 году реагируют не на отдельные слова, а на сочетание признаков: шаблонную «гладкость» синтаксиса, отсутствие опоры на конкретные исследования, вымышленные библиографические ссылки и повторяющиеся обороты-связки. Автоматические синонимайзеры и «скрытые символы» только ухудшают ситуацию — система помечает такой документ как подозрительный.</p>'
        '<p>Мы не прогоняем файл через перефразировщики. Редактор перерабатывает структуру абзацев вручную: проверяет факты и источники, заменяет общие рассуждения на предметные формулировки, связывает выводы с твоими таблицами и приводит стиль к нормам конкретной кафедры.</p>'
        '</div>'
        '</div>'
        '<div class="svx-subhead"><h3>Примеры доработки фрагментов</h3><span>Обезличенные кейсы из практики</span></div>'
        '<div class="svx-diff-list">'
        # Card 1
        '<article class="svx-diff-card">'
        '<div class="svx-diff-head"><span class="svx-diff-num">01</span><span>Зачин и плотность смысла</span></div>'
        '<div class="svx-diff-body">'
        '<div class="svx-diff-source">'
        '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · признак ИИ</span>'
        '<p class="svx-diff-quote">«В современном динамично развивающемся мире цифровая трансформация играет ключевую роль в повышении эффективности…»</p></div>'
        '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что пошло не так</span>'
        '<p>Пустой зачин-клише, нулевая информационная плотность, нет привязки к объекту исследования.</p></div></div>'
        '</div>'
        '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
        '<div class="svx-diff-result">'
        '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало после редактуры</span>'
        '<p>Конкретный тезис с опорой на отчётность и статистику за 2023–2025 гг. и прямой переход к проблеме исследования.</p></div>'
        '</div></div></article>'
        # Card 2
        '<article class="svx-diff-card">'
        '<div class="svx-diff-head"><span class="svx-diff-num">02</span><span>Библиографическая ссылка</span></div>'
        '<div class="svx-diff-body">'
        '<div class="svx-diff-source">'
        '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · признак ИИ</span>'
        '<p class="svx-diff-quote">Ссылка на «Иванов А.А., 2022» без номера страницы и несуществующий DOI.</p></div>'
        '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что пошло не так</span>'
        '<p>Галлюцинация модели — преподаватель проверяет такой источник за 10 секунд.</p></div></div>'
        '</div>'
        '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
        '<div class="svx-diff-result">'
        '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало после редактуры</span>'
        '<p>Выверенная ссылка на реальную публикацию из eLIBRARY / CyberLeninka с корректным описанием по ГОСТ.</p></div>'
        '</div></div></article>'
        # Card 3
        '<article class="svx-diff-card">'
        '<div class="svx-diff-head"><span class="svx-diff-num">03</span><span>Выводы и эмпирика</span></div>'
        '<div class="svx-diff-body">'
        '<div class="svx-diff-source">'
        '<div><span class="svx-diff-tag svx-diff-tag--issue">Было · признак ИИ</span>'
        '<p class="svx-diff-quote">Выводы параграфа дословно повторяют абзац выше, не используя цифры из таблицы.</p></div>'
        '<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Что пошло не так</span>'
        '<p>Разрыв между текстом и эмпирикой — частая причина возврата главы на доработку.</p></div></div>'
        '</div>'
        '<span class="svx-diff-arrow" aria-hidden="true">→</span>'
        '<div class="svx-diff-result">'
        '<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Стало после редактуры</span>'
        '<p>Короткий вывод с точными показателями из твоей таблицы и логическим мостом к следующему разделу.</p></div>'
        '</div></div></article>'
        '</div>'
        # Checks grid + price strip
        '<div class="svx-subhead"><h3>Что проверяем в каждой главе</h3><span>3 опоры живой редактуры</span></div>'
        '<div class="svx-checks-grid">'
        '<article><h4>Источники и цитирование</h4><p>Выверяем реальность авторов, годов издания и соответствие внутритекстовых ссылок списку литературы.</p></article>'
        '<article><h4>Логика и терминология</h4><p>Убираем противоречия между целью, задачами, названием параграфов и итоговыми выводами.</p></article>'
        '<article><h4>Стиль и естественность речи</h4><p>Пересобираем шаблонные конструкции, сохраняя строгий академический регистр без канцелярита.</p></article>'
        '</div>'
        '<div class="svx-subhead"><h3>Ориентир стоимости</h3><span>Точную цену и срок назовём после просмотра файла, до оплаты</span></div>'
        '<div class="svx-price-strip" aria-label="Ориентир стоимости редактуры">'
        '<div><span>Фрагмент до 5 страниц</span><strong>от 2 500 ₽</strong></div>'
        '<div><span>Отчёт по практике</span><strong>от 8 000 ₽</strong></div>'
        '<div><span>Этап курсовой</span><strong>от 9 000 ₽</strong></div>'
        '<div><span>ВКР целиком</span><strong>от 24 000 ₽</strong></div>'
        '</div>'
        '</section>'
    )
    page = replace_one(
        page,
        '<section class="svx-prep svx-section" id="service-process">',
        deep + '<section class="svx-prep svx-section" id="service-process">',
        "redaktura insert deep",
    )

    # 4. Replace svx-final with quiet svx-related + single unified svx-final
    tg_href = (
        "https://t.me/academicsaloon?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20"
        "%D0%9F%D0%B8%D1%88%D1%83%20%D1%81%D0%BE%20%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B%20%C2%AB%D0%A0%D0%B5"
        "%D0%B4%D0%B0%D0%BA%D1%82%D1%83%D1%80%D0%B0%20%D0%BF%D0%BE%D1%81%D0%BB%D0%B5%20%D0%98%D0%98%C2%BB.%20%D0%9E%D0%B1"
        "%D1%8A%D1%91%D0%BC%20%D1%82%D0%B5%D0%BA%D1%81%D1%82%D0%B0%20%D0%B8%20%D1%81%D1%80%D0%BE%D0%BA%3A%20"
    )
    related_and_final = (
        '<nav class="svx-related" aria-label="Полезные материалы и смежные услуги">'
        '<span>По теме</span>'
        '<a href="/guide-antiplagiat-ai.html">Гайд: Антиплагиат ВУЗ и детектор ИИ</a>'
        '<a href="/proverka-istochnikov-vkr.html">Проверка источников и ссылок в ВКР</a>'
        '<a href="/razbor-zamechaniy-nauchruka.html">Разбор замечаний научрука от 2 500 ₽</a>'
        '<a href="/normokontrol-vkr.html">Нормоконтроль по ГОСТ</a>'
        '</nav>'
        '<aside class="svx-final">'
        '<div>'
        '<p class="svx-eyebrow">Редактура после ИИ · от 2 500 ₽</p>'
        '<h2>Пришли черновик — скажем, <em>что реально нужно править.</em></h2>'
        '<p>Посмотрим текст и отчёт проверки до оплаты: честно скажем, хватит ли точечной редактуры или нужны новые источники и пересборка разделов.</p>'
        '</div>'
        '<div class="svx-final-actions">'
        f'<a class="svx-primary" href="{tg_href}" target="_blank" rel="noopener" data-tg-cta="final">{TG_ICON}<span>Отправить фрагмент в Telegram</span></a>'
        '<a class="svx-final-secondary" href="configurator.html?service=ai">Оценить редактуру на сайте ↗</a>'
        '<p class="svx-final-note">Ответим за 15–30 мин в рабочее время · Оценка до оплаты</p>'
        '</div>'
        '</aside>'
    )
    page, c_fin = re.subn(r'<aside class="svx-final"[\s\S]*?</aside>', lambda _: related_and_final, page, count=1)
    if c_fin != 1:
        raise ValueError("Expected 1 svx-final in redaktura-posle-ii.html")

    # 5. Replace december-growth.css with salon-special-v2.css (right before </head>)
    page = re.sub(r'<link rel="stylesheet" href="/assets/css/december-growth\.css\?v=[a-f0-9]+">', "", page)
    page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{special_css_href}"></head>', "redaktura css")
    return page


def redesign_razbor(page: str, special_css_href: str) -> str:
    # 1. Remove old gd-related and dg-section after svx-final
    page, c_gdr = re.subn(r'\s*<section class="gd-related"[\s\S]*?</section>', "", page, count=1)
    if c_gdr != 1:
        raise ValueError("Expected 1 gd-related in razbor-zamechaniy-nauchruka.html")
    page, c_dg = re.subn(r'\s*<section class="dg-section"[\s\S]*?</section>', "", page, count=1)
    if c_dg != 1:
        raise ValueError("Expected 1 dg-section in razbor-zamechaniy-nauchruka.html")

    # 2. Add anchor in svx-nav
    page = replace_one(
        page,
        '<a href="#service-deliverables">Что получишь</a><a href="#service-process">Что подготовить</a>',
        '<a href="#service-deliverables">Что получишь</a><a href="#service-method">Как разбираем</a><a href="#service-process">Что подготовить</a>',
        "razbor nav",
    )

    # 3. Insert native .svx-deep right before #service-process
    cases = [
        (
            "01", "Теория и практика",
            "«Нет связи между теорией и практикой»",
            "Методики во 2-й главе не проверяют понятия из 1-й главы.",
            "Добавить 2–3 связующих абзаца и соотнести шкалы методик с задачами исследования.",
            "Каждая задача во введении закрыта конкретной таблицей и выводом.",
        ),
        (
            "02", "Источники",
            "«Устаревшая литература»",
            "Более 40% источников старше 5 лет, отсутствуют свежие статьи.",
            "Заменить 8–12 базовых ссылок на публикации 2021–2026 гг. из eLIBRARY.",
            "Доля свежих источников ≥ 70%, все ссылки есть в основном тексте.",
        ),
        (
            "03", "Аналитика в главе",
            "«Описательный стиль, нет анализа»",
            "В главе пересказаны цифры из таблиц без интерпретации причин.",
            "Свернуть повтор цифр и сформулировать причины динамики и сравнение групп.",
            "После каждой таблицы дан предметный вывод на 3–5 строк.",
        ),
        (
            "04", "Оформление",
            "«Поправить оформление по методичке»",
            "Сбита нумерация таблиц, разные отступы и формат списка литературы.",
            "Пройти по чек-листу ГОСТ: поля, шрифт, сквозная нумерация и заголовки.",
            "Автооглавление собирается без ошибок, ссылки совпадают с номерами.",
        ),
        (
            "05", "Аппарат введения",
            "«Уточнить задачи»",
            "Задачи во введении расходятся со структурой глав и итоговыми выводами.",
            "Сопоставить каждую задачу с параграфом работы и сформулировать конкретный итог.",
            "У каждой задачи есть проверяемый результат в выводах по главам.",
        ),
    ]
    cards_html = []
    for num, label, quote, why, action, check in cases:
        cards_html.append(
            f'<article class="svx-diff-card">'
            f'<div class="svx-diff-head"><span class="svx-diff-num">{num}</span><span>{label}</span></div>'
            f'<div class="svx-diff-body">'
            f'<div class="svx-diff-source">'
            f'<div><span class="svx-diff-tag svx-diff-tag--issue">Замечание научрука</span>'
            f'<p class="svx-diff-quote">{quote}</p></div>'
            f'<div class="svx-diff-why"><span aria-hidden="true">↳</span><div><span class="svx-diff-tag">Реальная причина в тексте</span>'
            f'<p>{why}</p></div></div>'
            f'</div>'
            f'<span class="svx-diff-arrow" aria-hidden="true">→</span>'
            f'<div class="svx-diff-result">'
            f'<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">→ Конкретное действие</span>'
            f'<p>{action}</p></div>'
            f'<div class="svx-diff-check"><strong>Критерий проверки</strong><p>{check}</p></div>'
            f'</div></div></article>'
        )

    situations = [
        ("01", "Научрук написал 3–4 общие фразы, и непонятно, с какой главы начать исправления."),
        ("02", "До предзащиты осталась неделя, а переделывать весь текст с нуля нет ни времени, ни смысла."),
        ("03", "Хочешь доправить работу сам, но нужна чёткая дорожная карта от специалиста."),
        ("04", "Нужно понять, достаточно ли косметических правок или придётся менять методику и выборку."),
        ("05", "Хочешь заранее знать точную стоимость доработки, если решишь делегировать сложные пункты нам."),
    ]
    sit_html = "".join(f'<li><span>{n}</span><div>{t}</div></li>' for n, t in situations)

    deep = (
        '<section class="svx-section svx-deep" id="service-method">'
        '<div class="svx-deep-intro">'
        '<div>'
        '<p class="svx-eyebrow">Пример результата · от 2 500 ₽</p>'
        '<h2>Как выглядит письменный разбор <em>замечаний руководителя.</em></h2>'
        '</div>'
        '<div class="svx-deep-prose">'
        '<p>Чаще всего преподаватель оставляет короткие и расплывчатые пометки: «слабая аналитика», «переработать 2 главу», «не раскрыта цель». В письменном разборе мы переводим каждое замечание на язык конкретных правок, чтобы не переделывать лишние страницы.</p>'
        '<p>Разбор нужен, когда непонятно, что именно просит руководитель. Если план правок уже ясен и нужно сразу внести изменения в текст — можно заказать доработку готовой работы без предварительного разбора.</p>'
        '</div>'
        '</div>'
        '<div class="svx-subhead"><h3>Как переводим замечания в план действий</h3><span>5 типовых ситуаций из практики</span></div>'
        '<div class="svx-diff-list">' + "".join(cards_html) + '</div>'
        '<p class="svx-diff-footnote">Учебные примеры. Точный смысл замечания определяем по тексту твоей работы и требованиям руководителя.</p>'
        '<div class="svx-subhead"><h3>5 ситуаций, когда лучше начать с разбора от 2 500 ₽</h3><span>Быстрый вход без переплат</span></div>'
        f'<ol class="svx-checks-list">{sit_html}</ol>'
        '</section>'
    )
    page = replace_one(
        page,
        '<section class="svx-prep svx-section" id="service-process">',
        deep + '<section class="svx-prep svx-section" id="service-process">',
        "razbor insert deep",
    )

    # 4. Replace svx-final with quiet svx-related + single unified svx-final
    tg_href = (
        "https://t.me/academicsaloon?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20"
        "%D0%9F%D0%B8%D1%88%D1%83%20%D1%81%D0%BE%20%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B%20%C2%AB%D0%A0%D0%B0"
        "%D0%B7%D0%B1%D0%BE%D1%80%20%D0%B7%D0%B0%D0%BC%D0%B5%D1%87%D0%B0%D0%BD%D0%B8%D0%B9%20%D0%BD%D0%B0%D1%83%D1%87%D1%80"
        "%D1%83%D0%BA%D0%B0%C2%BB%20%28%D0%BE%D1%82%202%20500%20%E2%82%BD%29.%20%D0%9F%D1%80%D0%B8%D0%BA%D1%80%D0%B5%D0%BF"
        "%D0%BB%D1%8E%20%D0%B3%D0%BB%D0%B0%D0%B2%D1%83%20%D0%B8%20%D0%BA%D0%BE%D0%BC%D0%BC%D0%B5%D0%BD%D1%82%D0%B0%D1%80%D0%B8%D0%B8%3A%20"
    )
    related_and_final = (
        '<nav class="svx-related" aria-label="Полезные материалы и смежные услуги">'
        '<span>По теме</span>'
        '<a href="/configurator.html?product=course&amp;result=editing">Доработка курсовой</a>'
        '<a href="/configurator.html?product=diplom&amp;result=editing">Доработка ВКР</a>'
        '<a href="/guide-obekt-predmet-cel-zadachi.html">Гайд: цель и задачи</a>'
        '<a href="/redaktura-posle-ii.html">Редактура после ИИ</a>'
        '<a href="/normokontrol-vkr.html">Нормоконтроль по ГОСТ</a>'
        '</nav>'
        '<aside class="svx-final">'
        '<div>'
        '<p class="svx-eyebrow">Разбор замечаний · от 2 500 ₽</p>'
        '<h2>Скинь главу и замечания — <em>соберём план правок.</em></h2>'
        '<p>В рабочее время ответим за 15–30 минут, уточним срок и честно скажем до оплаты, достаточно ли разбора от 2 500 ₽ или сразу нужна точечная доработка текста.</p>'
        '</div>'
        '<div class="svx-final-actions">'
        f'<a class="svx-primary" href="{tg_href}" target="_blank" rel="noopener" data-tg-cta="final">{TG_ICON}<span>Прислать замечания в Telegram</span></a>'
        '<a class="svx-final-secondary" href="configurator.html?service=rv">Заказать разбор на сайте ↗</a>'
        '<p class="svx-final-note">Ответим за 15–30 мин в рабочее время · Оценка до оплаты</p>'
        '</div>'
        '</aside>'
    )
    page, c_fin = re.subn(r'<aside class="svx-final"[\s\S]*?</aside>', lambda _: related_and_final, page, count=1)
    if c_fin != 1:
        raise ValueError("Expected 1 svx-final in razbor-zamechaniy-nauchruka.html")

    # 5. Clean up obsolete stylesheets & link salon-special-v2.css
    page = re.sub(r'<link rel="stylesheet" href="/assets/css/growth-20260920/discovery\.css[^"]*">', "", page)
    page = re.sub(r'<link rel="stylesheet" href="/assets/css/december-growth\.css\?v=[a-f0-9]+">', "", page)
    page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{special_css_href}"></head>', "razbor css")
    return page


def redesign_normokontrol(page: str, special_css_href: str) -> str:
    # 1. Remove old gd-related and dg-section after svx-final
    page, c_gdr = re.subn(r'\s*<section class="gd-related"[\s\S]*?</section>', "", page, count=1)
    if c_gdr != 1:
        raise ValueError("Expected 1 gd-related in normokontrol-vkr.html")
    page, c_dg = re.subn(r'\s*<section class="dg-section"[\s\S]*?</section>', "", page, count=1)
    if c_dg != 1:
        raise ValueError("Expected 1 dg-section in normokontrol-vkr.html")

    # 2. Add anchor in svx-nav
    page = replace_one(
        page,
        '<a href="#service-deliverables">Что получишь</a><a href="#service-process">Что подготовить</a>',
        '<a href="#service-deliverables">Что получишь</a><a href="#service-method">Что проверяем</a><a href="#service-process">Что подготовить</a>',
        "normokontrol nav",
    )

    # 3. Insert native .svx-deep right before #service-process
    gost_rows = [
        (
            "01", "Поля и шрифт",
            "Поля 30/15/20/20 мм, Times New Roman 14 пт, интервал 1,5, абзацный отступ 1,25 см.",
            "Выравниваем стили по всему документу, убираем «прыгающие» интервалы и лишние пробелы.",
        ),
        (
            "02", "Оглавление и заголовки",
            "Единая иерархия разделов, перенос новой главы на новую страницу, автособираемое содержание.",
            "Настраиваем стили Word (Заголовок 1–3) и живое автооглавление с верными страницами.",
        ),
        (
            "03", "Таблицы и рисунки",
            "Сквозная нумерация, подписи в нужном месте, «Продолжение таблицы», ссылки в основном тексте.",
            "Переоформляем все таблицы и графики, сверяем каждую ссылку «как показано на рис. …».",
        ),
        (
            "04", "Ссылки и литература",
            "ГОСТ Р 7.0.5-2008 / 7.0.100-2018, алфавитный порядок, НПА по юридической силе, тире и кавычки.",
            "Выверяем библиографию, квадратные скобки, электронные адреса и дату обращения.",
        ),
    ]
    cards_html = []
    for num, label, std, fix in gost_rows:
        cards_html.append(
            f'<article class="svx-diff-card">'
            f'<div class="svx-diff-head"><span class="svx-diff-num">{num}</span><span>{label}</span></div>'
            f'<div class="svx-diff-body">'
            f'<div class="svx-diff-source">'
            f'<div><span class="svx-diff-tag svx-diff-tag--issue">Типовой стандарт ГОСТ</span>'
            f'<p class="svx-diff-quote svx-diff-quote--plain">{std}</p></div>'
            f'</div>'
            f'<span class="svx-diff-arrow" aria-hidden="true">→</span>'
            f'<div class="svx-diff-result">'
            f'<div class="svx-diff-after"><span class="svx-diff-tag svx-diff-tag--after">✓ Что исправляем</span>'
            f'<p>{fix}</p></div>'
            f'</div></div></article>'
        )

    pitfalls = [
        ("01", "Точка в конце заголовков глав, параграфов или подписей рисунков."),
        ("02", "Разорванная таблица без повтора шапки или строки «Продолжение таблицы N»."),
        ("03", "В тексте есть ссылка [14], а в списке литературы источник №14 — другая книга."),
        ("04", "Разный кегль (12 и 14 пт) и шрифты (Calibri / Arial), скопированные из интернета."),
        ("05", "Нумерация стоит на титульном листе или отсутствует в приложениях."),
        ("06", "Дефис «-» вместо тире «—» и прямые кавычки вместо «ёлочек»."),
        ("07", "Оглавление набрано вручную и не совпадает с реальными номерами страниц."),
    ]
    pit_html = "".join(f'<li><span>{n}</span><div>{t}</div></li>' for n, t in pitfalls)

    deep = (
        '<section class="svx-section svx-deep" id="service-method">'
        '<div class="svx-deep-intro">'
        '<div>'
        '<p class="svx-eyebrow">ГОСТ 7.32-2017 · Методичка твоей кафедры</p>'
        '<h2>Что проверяем и приводим в порядок <em>на нормоконтроле.</em></h2>'
        '</div>'
        '<div class="svx-deep-prose">'
        '<p>Даже сильную по содержанию ВКР заворачивают на нормоконтроле из-за сбитой нумерации, «висячих» заголовков, старых ГОСТов списка литературы и разорванных таблиц.</p>'
        '<p>Мы приводим документ в порядок строго по переданной методичке вуза (или базовому ГОСТ 7.32-2017 и ГОСТ Р 7.0.5-2008 / 7.0.100-2018), настраивая живые стили Word так, чтобы вёрстка не разваливалась при финальных правках.</p>'
        '</div>'
        '</div>'
        '<div class="svx-subhead"><h3>4 блока проверки по ГОСТ и методичке</h3><span>Сквозная выверка файла Word</span></div>'
        '<div class="svx-diff-list">' + "".join(cards_html) + '</div>'
        '<div class="svx-subhead"><h3>7 мелочей, из-за которых заворачивают в последний день</h3><span>Ловим и правим до сдачи</span></div>'
        f'<ol class="svx-checks-list">{pit_html}</ol>'
        '</section>'
    )
    page = replace_one(
        page,
        '<section class="svx-prep svx-section" id="service-process">',
        deep + '<section class="svx-prep svx-section" id="service-process">',
        "normokontrol insert deep",
    )

    # 4. Replace svx-final with quiet svx-related + single unified svx-final
    tg_href = (
        "https://t.me/academicsaloon?text=%D0%97%D0%B4%D1%80%D0%B0%D0%B2%D1%81%D1%82%D0%B2%D1%83%D0%B9%D1%82%D0%B5%21%20"
        "%D0%9F%D0%B8%D1%88%D1%83%20%D1%81%D0%BE%20%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D1%8B%20%C2%AB%D0%9D%D0%BE"
        "%D1%80%D0%BC%D0%BE%D0%BA%D0%BE%D0%BD%D1%82%D1%80%D0%BE%D0%BB%D1%8C%20%D0%B8%20%D0%BE%D1%84%D0%BE%D1%80%D0%BC%D0%BB"
        "%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D0%BE%20%D0%93%D0%9E%D0%A1%D0%A2%C2%BB%20%28%D0%BE%D1%82%205%20000%20%E2%82%BD"
        "%29.%20%D0%9E%D0%B1%D1%8A%D1%91%D0%BC%20%D0%B8%20%D1%81%D1%80%D0%BE%D0%BA%3A%20"
    )
    related_and_final = (
        '<nav class="svx-related" aria-label="Полезные материалы и смежные услуги">'
        '<span>По теме</span>'
        '<a href="/guide-normocontrol.html">Чек-лист нормоконтроля 2026</a>'
        '<a href="/guide-spisok-literatury.html">Список литературы по ГОСТ</a>'
        '<a href="/guide-prilozheniya-po-gost.html">Оформление приложений</a>'
        '<a href="/razbor-zamechaniy-nauchruka.html">Разбор замечаний от 2 500 ₽</a>'
        '<a href="/redaktura-posle-ii.html">Редактура после ИИ</a>'
        '</nav>'
        '<aside class="svx-final">'
        '<div>'
        '<p class="svx-eyebrow">Нормоконтроль · от 5 000 ₽</p>'
        '<h2>Пришли Word и методичку — <em>оценим объём до оплаты.</em></h2>'
        '<p>Проверим файл и назовём точную цену и срок за 15–30 минут. Если нужна ещё презентация с речью к защите, соберём комплект за 9 500 ₽.</p>'
        '</div>'
        '<div class="svx-final-actions">'
        f'<a class="svx-primary" href="{tg_href}" target="_blank" rel="noopener" data-tg-cta="final">{TG_ICON}<span>Отправить файл в Telegram</span></a>'
        '<a class="svx-final-secondary" href="configurator.html?service=nm">Заказать нормоконтроль на сайте ↗</a>'
        '<p class="svx-final-note">Ответим за 15–30 мин в рабочее время · Оценка до оплаты</p>'
        '</div>'
        '</aside>'
    )
    page, c_fin = re.subn(r'<aside class="svx-final"[\s\S]*?</aside>', lambda _: related_and_final, page, count=1)
    if c_fin != 1:
        raise ValueError("Expected 1 svx-final in normokontrol-vkr.html")

    # 5. Clean up obsolete stylesheets & link salon-special-v2.css
    page = re.sub(r'<link rel="stylesheet" href="/assets/css/growth-20260920/discovery\.css[^"]*">', "", page)
    page = re.sub(r'<link rel="stylesheet" href="/assets/css/december-growth\.css\?v=[a-f0-9]+">', "", page)
    page = replace_one(page, "</head>", f'<link rel="stylesheet" href="{special_css_href}"></head>', "normokontrol css")
    return page


def build(src: Path, dst: Path) -> dict:
    dst.mkdir(parents=True, exist_ok=True)
    old_hashes: dict[str, str] = {}
    new_hashes: dict[str, str] = {}

    # 1. New dedicated CSS for salon-special pages
    special_rel = "assets/css/salon-special-v2.css"
    special_bytes = SALON_SPECIAL_V2_CSS.encode("utf-8")
    (dst / special_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / special_rel).write_bytes(special_bytes)
    new_hashes[special_rel] = sha(special_bytes)
    special_href = f"/{special_rel}?v={new_hashes[special_rel][:12]}"

    # 2. Updated december-consent.css & december-consent.js
    consent_css_rel = "assets/css/december-consent.css"
    consent_js_rel = "assets/js/december-consent.js"
    growth_css_rel = "assets/css/december-growth.css"

    old_hashes[consent_css_rel] = sha((src / consent_css_rel).read_bytes())
    old_hashes[consent_js_rel] = sha((src / consent_js_rel).read_bytes())
    old_hashes[growth_css_rel] = sha((src / growth_css_rel).read_bytes())

    consent_css_bytes = CONSENT_CSS.encode("utf-8")
    consent_js_bytes = CONSENT_JS.encode("utf-8")
    growth_css_bytes = patch_growth_css((src / growth_css_rel).read_text(encoding="utf-8")).encode("utf-8")

    (dst / consent_css_rel).write_bytes(consent_css_bytes)
    (dst / consent_js_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / consent_js_rel).write_bytes(consent_js_bytes)
    (dst / growth_css_rel).write_bytes(growth_css_bytes)

    new_hashes[consent_css_rel] = sha(consent_css_bytes)
    new_hashes[consent_js_rel] = sha(consent_js_bytes)
    new_hashes[growth_css_rel] = sha(growth_css_bytes)

    consent_css_v = new_hashes[consent_css_rel][:12]
    consent_js_v = new_hashes[consent_js_rel][:12]
    growth_css_v = new_hashes[growth_css_rel][:12]

    pricing_table_pages = {
        "diplomnaya-po-psihologii.html",
        "diplomnaya-rabota.html",
        "kursovaya-rabota.html",
        "otchet-po-praktike.html",
    }

    for p in sorted(src.glob("*.html")):
        fn = p.name
        raw = p.read_bytes()
        text = raw.decode("utf-8")
        orig = text

        if fn == "redaktura-posle-ii.html":
            text = redesign_redaktura(text, special_href)
        elif fn == "razbor-zamechaniy-nauchruka.html":
            text = redesign_razbor(text, special_href)
        elif fn == "normokontrol-vkr.html":
            text = redesign_normokontrol(text, special_href)
        elif fn in pricing_table_pages:
            text = text.replace('<table class="dg-table">', '<table class="dg-table dg-table--pricing">')

        # Update cache-busted asset versions across all HTML files
        text = re.sub(r'(/assets/css/december-consent\.css\?v=)[a-f0-9]+', rf'\g<1>{consent_css_v}', text)
        text = re.sub(r'(/assets/js/december-consent\.js\?v=)[a-f0-9]+', rf'\g<1>{consent_js_v}', text)
        text = re.sub(r'(/assets/css/december-growth\.css\?v=)[a-f0-9]+', rf'\g<1>{growth_css_v}', text)

        if text != orig:
            if text.count("</body>") != 1:
                raise ValueError(f"Expected single </body> in {fn}")
            # Verify all JSON-LD blocks remain valid JSON
            for ld in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', text):
                json.loads(ld)
            out_bytes = text.encode("utf-8")
            (dst / fn).write_bytes(out_bytes)
            old_hashes[fn] = sha(raw)
            new_hashes[fn] = sha(out_bytes)

    tag = sha(json.dumps(new_hashes, sort_keys=True).encode("utf-8"))[:16]
    return {
        "previous": PREVIOUS,
        "tag": tag,
        "old": old_hashes,
        "new": new_hashes,
        "added": [special_rel],
        "changed": sorted(new_hashes),
        "versions": {
            "special_css": new_hashes[special_rel][:12],
            "consent_css": consent_css_v,
            "consent_js": consent_js_v,
            "growth_css": growth_css_v,
        },
    }


def make_tar(out_dir: Path, tar_path: Path, files: list[str]) -> None:
    with tarfile.open(tar_path, "w") as tf:
        for rel in files:
            tf.add(out_dir / rel, arcname=rel)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("plan", type=Path)
    cli.add_argument("--tar", type=Path, default=None)
    args = cli.parse_args()
    plan = build(args.source, args.output)
    args.plan.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.tar:
        make_tar(args.output, args.tar, plan["changed"])
    print(json.dumps({
        "tag": plan["tag"],
        "changed_total": len(plan["changed"]),
        "added": plan["added"],
        "versions": plan["versions"],
    }))
