"""Build release292 native design-system polish overlay over release291."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import tarfile
from pathlib import Path

PREVIOUS = "release291-december-wave2-0b36d7cd"

CONSENT_CSS = """\
.dg-consent[hidden] { display: none !important; }
.dg-consent {
  position: fixed;
  left: 20px;
  bottom: 20px;
  z-index: 950;
  box-sizing: border-box;
  width: min(calc(100vw - 32px), 346px);
  padding: 12px 15px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  color: #3a3350;
  background: rgba(255, 255, 255, 0.94);
  -webkit-backdrop-filter: blur(14px);
  backdrop-filter: blur(14px);
  border: 1px solid rgba(75, 48, 200, 0.15);
  border-radius: 20px;
  box-shadow: 0 14px 36px -14px rgba(27, 21, 49, 0.26), 0 2px 6px rgba(27, 21, 49, 0.06);
  font: 400 13px/1.42 "Onest", "Golos Text", system-ui, -apple-system, sans-serif;
  text-align: left;
}
[data-theme="dark"] .dg-consent {
  color: #d8d2e8;
  background: rgba(25, 20, 44, 0.94);
  border-color: rgba(182, 164, 255, 0.22);
  box-shadow: 0 18px 42px -12px rgba(0, 0, 0, 0.65);
}
.dg-consent p {
  margin: 0;
  color: inherit;
  font: inherit;
}
.dg-consent a {
  color: #4b30c8;
  font-weight: 500;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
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
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
.dg-consent-btn {
  min-height: 36px;
  padding: 7px 16px;
  border-radius: 999px;
  font: 600 13px/1.15 "Onest", "Golos Text", system-ui, -apple-system, sans-serif;
  letter-spacing: -0.005em;
  cursor: pointer;
  text-align: center;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease, transform 0.15s ease;
}
.dg-consent-btn--allow {
  flex: 0 1 auto;
  color: #ffffff;
  background: #4b30c8;
  border: 1px solid #4b30c8;
  box-shadow: 0 8px 18px -10px rgba(75, 48, 200, 0.8);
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
  box-shadow: 0 8px 20px -10px rgba(160, 220, 90, 0.55);
}
[data-theme="dark"] .dg-consent-btn--allow:hover {
  background: #c8f08c;
  border-color: #c8f08c;
}
.dg-consent-btn--deny {
  flex: 1 1 auto;
  font-weight: 500;
  color: #3a3350;
  background: transparent;
  border: 1px solid #d6cff0;
}
.dg-consent-btn--deny:hover {
  background: #f3efff;
  border-color: #4b30c8;
  color: #4b30c8;
}
[data-theme="dark"] .dg-consent-btn--deny {
  color: #d8d2e8;
  border-color: rgba(182, 164, 255, 0.28);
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
@media (max-width: 640px) {
  .dg-consent {
    left: 12px;
    right: 12px;
    width: auto;
    bottom: max(12px, env(safe-area-inset-bottom));
    padding: 12px 14px;
    border-radius: 18px;
  }
  .dg-consent-btn {
    min-height: 44px;
    flex: 1 1 0;
  }
  .dg-consent.dg-consent--lifted {
    bottom: calc(74px + env(safe-area-inset-bottom));
  }
}
@media (prefers-reduced-motion: reduce) {
  .dg-consent-btn { transition: none; }
  .dg-consent-btn:hover { transform: none; }
}
@media print {
  .dg-consent { display: none !important; }
}
"""

GROWTH_CSS = """\
/* Native Academic Salon v4 / Entry / Material-Store styling for growth blocks */
.dg-section,
.dg-strip,
.dg-cta-box {
  box-sizing: border-box;
  font-family: var(--sans, "Onest", "Golos Text", system-ui, -apple-system, sans-serif);
  color: var(--ds-ink, var(--ink, #1b1531));
}
[data-theme="dark"] .dg-section,
[data-theme="dark"] .dg-strip,
[data-theme="dark"] .dg-cta-box {
  color: var(--ds-ink, var(--ink, #f1eef8));
}

/* Home low-barrier entry band (ds-panel sibling right after .hv-trust) */
.dg-strip {
  margin: clamp(8px, 2vw, 20px) 0 0;
  padding: clamp(28px, 4.2vw, 48px) clamp(20px, 4.2vw, 48px);
  background: var(--ds-mist, #f3efff);
  border: 0;
  border-radius: 32px;
}
[data-theme="dark"] .dg-strip {
  background: var(--ds-mist, #1c1730);
}
.dg-strip-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 10px 32px;
  margin-bottom: clamp(20px, 2.8vw, 32px);
}
.dg-strip-title,
body.ds-v4 .dg-strip-title {
  margin: 0;
  font-family: var(--display, "Literata Display", "Literata", Georgia, serif) !important;
  font-size: clamp(24px, 1.1rem + 1.35vw, 36px) !important;
  line-height: 1.12 !important;
  letter-spacing: -0.02em !important;
  font-weight: 500 !important;
  color: var(--ds-ink, #1b1531) !important;
  text-wrap: balance;
}
[data-theme="dark"] .dg-strip-title,
[data-theme="dark"] body.ds-v4 .dg-strip-title {
  color: #f1eef8 !important;
}
.dg-strip-sub {
  margin: 0;
  max-width: 44ch;
  font: 400 15.5px/1.5 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-muted, #5c5670);
}
[data-theme="dark"] .dg-strip-sub {
  color: var(--ds-muted, #b8b0c9);
}
.dg-strip-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 1080px) {
  .dg-strip-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 600px) {
  .dg-strip {
    border-radius: 24px;
    padding: 24px 16px;
  }
  .dg-strip-grid {
    grid-template-columns: 1fr;
    gap: 10px;
  }
}
.dg-strip-card {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 20px 20px 18px;
  background: var(--ds-paper, #ffffff);
  border: 1px solid var(--ds-line, #e6e1f3);
  border-radius: 20px;
  text-decoration: none;
  color: var(--ds-ink, #1b1531);
  min-height: 44px;
  box-shadow: var(--ds-shadow-1, 0 1px 2px rgba(27, 21, 49, 0.06), 0 10px 24px -16px rgba(48, 24, 140, 0.28));
  transition: transform 0.16s ease, border-color 0.16s ease, box-shadow 0.16s ease;
}
.dg-strip-card::after {
  content: "↗";
  position: absolute;
  top: 18px;
  right: 18px;
  font-size: 15px;
  line-height: 1;
  color: var(--ds-muted, #5c5670);
  opacity: 0.55;
  transition: transform 0.16s ease, color 0.16s ease, opacity 0.16s ease;
}
.dg-strip-card:hover {
  transform: translateY(-2px);
  border-color: var(--ds-violet, #4b30c8);
  box-shadow: var(--ds-shadow-2, 0 2px 4px rgba(27, 21, 49, 0.06), 0 24px 50px -26px rgba(48, 24, 140, 0.42));
}
.dg-strip-card:hover::after {
  transform: translate(2px, -2px);
  color: var(--ds-violet, #4b30c8);
  opacity: 1;
}
[data-theme="dark"] .dg-strip-card {
  background: var(--ds-card, #1d1830);
  border-color: var(--ds-line, #352e4a);
  color: #f1eef8;
}
[data-theme="dark"] .dg-strip-card:hover {
  border-color: #b6a4ff;
}
[data-theme="dark"] .dg-strip-card:hover::after {
  color: #d6f6a6;
}
.dg-strip-card strong {
  padding-right: 22px;
  font: 600 16px/1.3 var(--sans, "Onest", "Golos Text", sans-serif);
  letter-spacing: -0.01em;
  color: inherit;
}
.dg-strip-card span {
  font: 400 13.5px/1.48 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-muted, #5c5670);
}
[data-theme="dark"] .dg-strip-card span {
  color: #b8b0c9;
}
.dg-strip-price {
  display: inline-flex;
  align-items: center;
  width: fit-content;
  padding: 4px 10px;
  border-radius: 999px;
  background: var(--ds-violet-soft, #ece6ff);
  color: var(--ds-violet, #4b30c8) !important;
  font-size: 13px !important;
  font-weight: 600 !important;
  line-height: 1.2 !important;
  font-variant-numeric: tabular-nums;
}
[data-theme="dark"] .dg-strip-price {
  background: rgba(182, 164, 255, 0.14);
  color: #cfc4ff !important;
}

/* Deep subject/service & shop enrichment section */
.dg-section {
  width: 100%;
  max-width: 1240px;
  margin: 36px auto 0;
  padding: clamp(24px, 3.6vw, 44px);
  background: var(--sen-sheet, var(--ds-paper, var(--sheet, #ffffff)));
  border: 1px solid var(--ds-line, var(--line, #e6e1f3));
  border-radius: 28px;
  box-shadow: 0 1px 2px rgba(27, 21, 49, 0.04), 0 18px 40px -28px rgba(48, 24, 140, 0.22);
  overflow-wrap: anywhere;
}
body.material-store main > .dg-section {
  max-width: none;
  margin: 32px 0 16px;
}
.sen-main > .dg-section {
  max-width: none;
  margin: 36px 0 0;
}
[data-theme="dark"] .dg-section {
  background: var(--sen-sheet, var(--ds-card, #1d1830));
  border-color: var(--ds-line, var(--line, #352e4a));
  box-shadow: 0 18px 40px -24px rgba(0, 0, 0, 0.55);
}
.dg-section .dg-eyebrow {
  display: inline-flex;
  align-items: center;
  margin: 0 0 14px;
  padding: 5px 12px;
  border-radius: 999px;
  background: var(--ds-violet-soft, #ece6ff);
  color: var(--ds-violet, var(--sen-deep, #4b30c8));
  font: 600 11.5px/1.2 var(--sans, "Onest", "Golos Text", sans-serif);
  letter-spacing: 0.06em;
  text-transform: uppercase;
}
[data-theme="dark"] .dg-section .dg-eyebrow {
  background: rgba(182, 164, 255, 0.14);
  color: #cfc4ff;
}
.dg-section h2,
body .dg-section h2 {
  margin: 0 0 14px;
  font-family: var(--display, "Literata Display", "Literata", Georgia, serif);
  font-size: clamp(24px, 2.3vw, 36px);
  line-height: 1.14;
  letter-spacing: -0.02em;
  font-weight: 500;
  color: var(--ds-ink, var(--ink, #1b1531));
  text-wrap: balance;
  max-width: 28ch;
}
[data-theme="dark"] .dg-section h2,
[data-theme="dark"] body .dg-section h2 {
  color: #f1eef8;
}
.dg-section h3,
body .dg-section h3,
body.material-store main .dg-section h3 {
  margin: 30px 0 14px !important;
  font-family: var(--sans, "Onest", "Golos Text", sans-serif);
  font-size: clamp(18px, 1.5vw, 22px);
  line-height: 1.28;
  letter-spacing: -0.015em;
  font-weight: 600;
  color: var(--ds-ink, var(--ink, #1b1531));
}
[data-theme="dark"] .dg-section h3,
[data-theme="dark"] body .dg-section h3,
[data-theme="dark"] body.material-store main .dg-section h3 {
  color: #f1eef8;
}
.dg-section > p,
body .dg-section > p,
body.material-store main .dg-section > p {
  margin: 0 0 22px !important;
  max-width: 68ch;
  font: 400 15.5px/1.65 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-muted, var(--muted, #5c5670));
}
[data-theme="dark"] .dg-section > p,
[data-theme="dark"] body .dg-section > p {
  color: #c8c1d8;
}
.dg-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 14px;
  margin: 20px 0 24px;
}
.dg-card {
  padding: 20px 22px;
  background: var(--ds-mist, #f5f2fc);
  border: 1px solid var(--ds-line, #e6e1f3);
  border-radius: 18px;
}
article.doc .dg-card {
  margin: 20px 0;
}
[data-theme="dark"] .dg-card {
  background: rgba(182, 164, 255, 0.06);
  border-color: var(--ds-line, #352e4a);
}
.dg-card strong {
  display: block;
  margin-bottom: 8px;
  font: 600 15.5px/1.32 var(--sans, "Onest", "Golos Text", sans-serif);
  letter-spacing: -0.01em;
  color: var(--ds-ink, var(--ink, #1b1531));
}
[data-theme="dark"] .dg-card strong {
  color: #f1eef8;
}
.dg-card p {
  margin: 0;
  font: 400 14px/1.56 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-muted, var(--muted, #5c5670));
}
[data-theme="dark"] .dg-card p {
  color: #c8c1d8;
}

/* Tables */
.dg-table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 20px 0 24px;
  border: 1px solid var(--ds-line, #e6e1f3);
  border-radius: 18px;
  background: var(--ds-paper, #ffffff);
}
[data-theme="dark"] .dg-table-wrap {
  border-color: var(--ds-line, #352e4a);
  background: rgba(255, 255, 255, 0.02);
}
.dg-table {
  width: 100%;
  border-collapse: collapse;
  font: 400 14.5px/1.48 var(--sans, "Onest", "Golos Text", sans-serif);
  text-align: left;
}
.dg-table th,
.dg-table td {
  padding: 13px 16px;
  border-bottom: 1px solid var(--ds-line, #ece8f6);
  vertical-align: top;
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
  color: #d8d2e8;
}
.dg-table td:last-child {
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  color: var(--ds-violet, #4b30c8);
}
[data-theme="dark"] .dg-table td:last-child {
  color: #cfc4ff;
}

/* Lists inside guides */
.dg-list {
  margin: 14px 0 20px;
  padding-left: 20px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  font: 400 15.5px/1.6 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-ink-2, var(--ink, #2d2642));
}
[data-theme="dark"] .dg-list {
  color: #d8d2e8;
}

/* FAQ accordions matching Salon v4 (.hv-faq) */
.dg-faq {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin: 14px 0 26px;
}
.dg-faq details {
  padding: 0;
  background: var(--ds-paper, #ffffff);
  border: 1px solid var(--ds-line, #e6e1f3);
  border-radius: 16px;
  overflow: hidden;
  transition: border-color 0.15s ease;
}
.dg-faq details[open] {
  border-color: var(--ds-line-2, #c7bbf0);
}
[data-theme="dark"] .dg-faq details {
  background: rgba(255, 255, 255, 0.03);
  border-color: #352e4a;
}
[data-theme="dark"] .dg-faq details[open] {
  border-color: rgba(182, 164, 255, 0.45);
}
.dg-faq summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 16px 20px;
  cursor: pointer;
  list-style: none;
  font: 600 15.5px/1.38 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-ink, var(--ink, #1b1531));
  min-height: 28px;
}
.dg-faq summary::-webkit-details-marker {
  display: none;
}
.dg-faq summary::after {
  content: "+";
  flex: none;
  display: grid;
  place-items: center;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  background: var(--ds-violet-soft, #ece6ff);
  color: var(--ds-violet, #4b30c8);
  font: 500 20px/1 var(--sans, "Onest", sans-serif);
  transition: transform 0.18s ease, background-color 0.18s ease;
}
.dg-faq details[open] summary::after {
  transform: rotate(45deg);
}
[data-theme="dark"] .dg-faq summary {
  color: #f1eef8;
}
[data-theme="dark"] .dg-faq summary::after {
  background: rgba(182, 164, 255, 0.15);
  color: #cfc4ff;
}
.dg-faq details p {
  margin: 0;
  padding: 0 20px 18px;
  max-width: 68ch;
  font: 400 14.5px/1.62 var(--sans, "Onest", "Golos Text", sans-serif);
  color: var(--ds-muted, var(--muted, #5c5670));
}
[data-theme="dark"] .dg-faq details p {
  color: #c8c1d8;
}

/* Signature ds-night CTA banner (replaces border-left box) */
.dg-cta-box {
  position: relative;
  isolation: isolate;
  overflow: hidden;
  margin: 28px 0 22px;
  padding: clamp(22px, 3vw, 32px);
  border-radius: 24px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: #ffffff;
  background:
    radial-gradient(58% 95% at 92% 18%, rgba(124, 90, 255, 0.44), transparent 68%),
    radial-gradient(42% 80% at 6% 100%, rgba(168, 96, 255, 0.24), transparent 72%),
    linear-gradient(156deg, #1d1250 0%, #140c35 58%, #0e0926 100%);
  box-shadow: 0 18px 42px -24px rgba(20, 12, 53, 0.6);
}
.dg-cta-box::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  background-image:
    linear-gradient(rgba(255, 255, 255, 0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.045) 1px, transparent 1px);
  background-size: 28px 28px;
  -webkit-mask-image: radial-gradient(ellipse 75% 80% at 80% 35%, #000 20%, transparent 78%);
  mask-image: radial-gradient(ellipse 75% 80% at 80% 35%, #000 20%, transparent 78%);
}
.dg-cta-box h3,
body .dg-cta-box h3,
article.doc .dg-cta-box h3,
body.ds-v4 article.doc .dg-cta-box h3 {
  margin: 0 0 10px !important;
  padding: 0 !important;
  border: 0 !important;
  font-family: var(--display, "Literata Display", "Literata", Georgia, serif) !important;
  font-size: clamp(20px, 1.8vw, 26px) !important;
  line-height: 1.18 !important;
  letter-spacing: -0.015em !important;
  font-weight: 500 !important;
  color: #ffffff !important;
}
.dg-cta-box p,
body .dg-cta-box p,
article.doc .dg-cta-box p,
body.ds-v4 article.doc .dg-cta-box p {
  margin: 0 0 18px !important;
  max-width: 58ch;
  font: 400 15px/1.58 var(--sans, "Onest", "Golos Text", sans-serif) !important;
  color: rgba(218, 210, 246, 0.94) !important;
}
.dg-cta-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}
.dg-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 48px;
  padding: 0 22px;
  border-radius: 14px;
  font: 600 14.5px/1.2 var(--sans, "Onest", "Golos Text", sans-serif);
  letter-spacing: -0.005em;
  text-decoration: none !important;
  transition: transform 0.15s ease, background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}
.dg-btn--primary {
  background: #d6f6a6;
  color: #1b2a0e !important;
  border: 0;
  box-shadow: 0 12px 26px -12px rgba(160, 220, 90, 0.72), inset 0 -2px 0 rgba(27, 42, 14, 0.12);
}
.dg-btn--primary:hover {
  background: #c8f08c;
  transform: translateY(-1px);
}
.dg-btn--secondary {
  background: rgba(255, 255, 255, 0.08);
  color: #ffffff !important;
  border: 1.5px solid rgba(255, 255, 255, 0.28);
}
.dg-btn--secondary:hover {
  background: rgba(255, 255, 255, 0.15);
  border-color: #ffffff;
  transform: translateY(-1px);
}

/* Related links as clean Salon pill chips */
.dg-links {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 18px 0 0;
  padding: 0;
  list-style: none;
}
.dg-links a {
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  padding: 6px 14px;
  border-radius: 999px;
  background: var(--ds-mist, #f3efff);
  border: 1px solid var(--ds-line, #e6e1f3);
  color: var(--ds-ink, #1b1531);
  text-decoration: none;
  font: 500 13.5px/1.25 var(--sans, "Onest", "Golos Text", sans-serif);
  transition: border-color 0.15s ease, color 0.15s ease, background-color 0.15s ease;
}
.dg-links a:hover {
  border-color: var(--ds-violet, #4b30c8);
  color: var(--ds-violet, #4b30c8);
  background: var(--ds-violet-soft, #ece6ff);
}
[data-theme="dark"] .dg-links a {
  background: rgba(182, 164, 255, 0.1);
  border-color: rgba(182, 164, 255, 0.22);
  color: #e9e4f8;
}
[data-theme="dark"] .dg-links a:hover {
  border-color: #b6a4ff;
  color: #ffffff;
  background: rgba(182, 164, 255, 0.18);
}

@media (max-width: 640px) {
  .dg-section {
    margin: 24px auto 0;
    padding: 20px 16px;
    border-radius: 22px;
  }
  .dg-cta-box {
    padding: 20px 16px;
    border-radius: 20px;
  }
  .dg-cta-actions .dg-btn {
    width: 100%;
  }
  .dg-faq summary {
    padding: 14px 16px;
    font-size: 14.5px;
  }
  .dg-faq details p {
    padding: 0 16px 16px;
  }
  .dg-table td:last-child {
    white-space: normal;
  }
}
@media (prefers-reduced-motion: reduce) {
  .dg-strip-card,
  .dg-strip-card::after,
  .dg-faq details,
  .dg-faq summary::after,
  .dg-btn,
  .dg-links a {
    transition: none;
  }
  .dg-strip-card:hover,
  .dg-btn:hover {
    transform: none;
  }
}
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def relocate_home_strip(page: str, fn: str) -> str:
    """Move .dg-strip out of dark .hv-hero-prices to a clean ds-panel section after .hv-trust."""
    m = re.search(
        r'\s*<div class="dg-strip"[^>]*>[\s\S]*?</div>\s*</div>',
        page,
    )
    if not m:
        raise ValueError(f"Could not find .dg-strip inside {fn}")
    old_block = m.group(0).strip()
    if not old_block.startswith('<div class="dg-strip"') or "dg-strip-grid" not in old_block:
        raise ValueError(f"Unexpected .dg-strip match in {fn}")
    # Convert outer <div class="dg-strip"...>...</div> to <section class="dg-strip ds-panel"...>...</section>
    new_section = re.sub(
        r'^<div class="dg-strip"',
        '<section class="dg-strip ds-panel"',
        old_block,
        count=1,
    )
    if not new_section.endswith("</div>"):
        raise ValueError(f"Unexpected .dg-strip tail in {fn}")
    new_section = new_section[:-6] + "</section>"

    # Remove old block from inside .hv-hero-prices
    page_without = page[: m.start()] + page[m.end() :]
    if "dg-strip" in page_without:
        raise ValueError(f"Duplicate dg-strip remaining in {fn}")

    # Insert right after </section> of .hv-trust
    trust_m = re.search(r'<section class="hv-trust"[\s\S]*?</section>', page_without)
    if not trust_m:
        raise ValueError(f"Could not find .hv-trust in {fn}")
    insert_pos = trust_m.end()
    return page_without[:insert_pos] + "\n\n" + new_section + page_without[insert_pos:]


def build(src: Path, dst: Path) -> dict:
    dst.mkdir(parents=True, exist_ok=True)
    old_hashes: dict[str, str] = {}
    new_hashes: dict[str, str] = {}

    consent_rel = "assets/css/december-consent.css"
    growth_rel = "assets/css/december-growth.css"

    consent_bytes = CONSENT_CSS.encode("utf-8")
    growth_bytes = GROWTH_CSS.encode("utf-8")

    old_hashes[consent_rel] = sha((src / consent_rel).read_bytes())
    old_hashes[growth_rel] = sha((src / growth_rel).read_bytes())

    (dst / consent_rel).parent.mkdir(parents=True, exist_ok=True)
    (dst / consent_rel).write_bytes(consent_bytes)
    (dst / growth_rel).write_bytes(growth_bytes)
    new_hashes[consent_rel] = sha(consent_bytes)
    new_hashes[growth_rel] = sha(growth_bytes)

    consent_ver = new_hashes[consent_rel][:12]
    growth_ver = new_hashes[growth_rel][:12]

    relocated_pages = []
    updated_html = []

    for p in sorted(src.glob("*.html")):
        fn = p.name
        raw = p.read_bytes()
        text = raw.decode("utf-8")
        orig = text

        if fn in {"index.html", "home-v4.html"}:
            text = relocate_home_strip(text, fn)
            relocated_pages.append(fn)

        text = re.sub(
            r'(/assets/css/december-consent\.css\?v=)[a-f0-9]+',
            rf'\g<1>{consent_ver}',
            text,
        )
        text = re.sub(
            r'(/assets/css/december-growth\.css\?v=)[a-f0-9]+',
            rf'\g<1>{growth_ver}',
            text,
        )

        if text != orig:
            if text.count("</body>") != 1:
                raise ValueError(f"Expected single </body> in {fn}")
            out_bytes = text.encode("utf-8")
            (dst / fn).write_bytes(out_bytes)
            old_hashes[fn] = sha(raw)
            new_hashes[fn] = sha(out_bytes)
            updated_html.append(fn)

    tag = sha(json.dumps(new_hashes, sort_keys=True).encode("utf-8"))[:16]
    return {
        "previous": PREVIOUS,
        "tag": tag,
        "old": old_hashes,
        "new": new_hashes,
        "changed": sorted(new_hashes),
        "relocated_home_strip": relocated_pages,
        "updated_html_count": len(updated_html),
        "css_versions": {"consent": consent_ver, "growth": growth_ver},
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
        "relocated": plan["relocated_home_strip"],
        "css_versions": plan["css_versions"],
    }))
