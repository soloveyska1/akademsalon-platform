#!/usr/bin/env node
/**
 * Release 310 — Automated Chrome CDP Visual & Interactive Verification Suite
 * Verifies 100% authentic home-v4 soul + live UX ergonomics across Light, Dark, and 390px Mobile.
 */

import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const SITE = "https://akademsalon.ru/";
const OUT_DIR = "/tmp/r310_after";
const PORT = 9240;
const PROFILE = "/tmp/chrome-r310-profile";

fs.rmSync(OUT_DIR, { recursive: true, force: true });
fs.mkdirSync(OUT_DIR, { recursive: true });
try { fs.rmSync(PROFILE, { recursive: true, force: true }); } catch {}

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

async function waitForDevTools(port, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      if (res.ok) {
        const list = await res.json();
        const page = list.find((t) => t.type === "page" && t.webSocketDebuggerUrl);
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {}
    await sleep(250);
  }
  throw new Error("Timed out waiting for Chrome DevTools");
}

class CDP {
  constructor(ws) {
    this.ws = ws;
    this.id = 0;
    this.pending = new Map();
    this.events = [];
    this.consoleErrors = [];
    this.pageErrors = [];
    ws.addEventListener("message", (ev) => {
      const msg = JSON.parse(ev.data.toString());
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message || JSON.stringify(msg.error)));
        else resolve(msg.result);
      } else if (msg.method) {
        if (msg.method === "Runtime.exceptionThrown") {
          this.pageErrors.push(msg.params?.exceptionDetails?.text || "Runtime exception");
        }
        if (msg.method === "Log.entryAdded" && msg.params?.entry?.level === "error") {
          this.consoleErrors.push(msg.params.entry.text);
        }
        for (const fn of this.events) fn(msg);
      }
    });
  }

  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }

  async eval(expression) {
    const res = await this.send("Runtime.evaluate", {
      expression,
      awaitPromise: true,
      returnByValue: true,
    });
    if (res.exceptionDetails) {
      throw new Error("Eval exception: " + JSON.stringify(res.exceptionDetails));
    }
    return res.result?.value;
  }

  async waitForLoad(timeoutMs = 15000) {
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        cleanup();
        reject(new Error("Page.loadEventFired timeout"));
      }, timeoutMs);
      const handler = (msg) => {
        if (msg.method === "Page.loadEventFired") {
          cleanup();
          resolve();
        }
      };
      const cleanup = () => {
        clearTimeout(timer);
        const idx = this.events.indexOf(handler);
        if (idx >= 0) this.events.splice(idx, 1);
      };
      this.events.push(handler);
    });
  }

  async screenshot(fileName) {
    const { data } = await this.send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(OUT_DIR, fileName), Buffer.from(data, "base64"));
  }
}

async function ensureImagesLoaded(cdp) {
  await cdp.eval(`(async () => {
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    const imgs = Array.from(document.querySelectorAll('img')).filter(img => {
      const r = img.getBoundingClientRect();
      return r.width > 0 || r.height > 0 || img.getAttribute('loading') !== 'lazy';
    });
    await Promise.all(imgs.map(img => {
      if (img.complete && img.naturalWidth > 0) return Promise.resolve();
      return new Promise(res => {
        img.addEventListener('load', res, { once: true });
        img.addEventListener('error', res, { once: true });
        setTimeout(res, 2500);
      });
    }));
  })()`);
  return await cdp.eval(`(() => {
    return Array.from(document.querySelectorAll('img'))
      .filter(i => {
        const st = getComputedStyle(i);
        return st.display !== 'none' && st.visibility !== 'hidden' && i.complete && i.naturalWidth === 0;
      })
      .map(i => i.getAttribute('src'));
  })()`);
}

async function scrollAndSnap(cdp, selector, fileName, offset = 78) {
  await cdp.eval(`(() => {
    const el = ${selector ? `document.querySelector(${JSON.stringify(selector)})` : "null"};
    if (!el) { window.scrollTo({ top: 0, left: 0, behavior: "instant" }); return; }
    const y = Math.max(0, Math.round(el.getBoundingClientRect().top + window.scrollY - ${offset}));
    window.scrollTo({ top: y, left: 0, behavior: "instant" });
  })()`);
  await sleep(220);
  await cdp.eval(`(async () => {
    const imgs = Array.from(document.querySelectorAll('img')).filter(i => {
      const r = i.getBoundingClientRect();
      return r.top < window.innerHeight + 200 && r.bottom > -200;
    });
    await Promise.all(imgs.map(i => (i.complete && i.naturalWidth > 0) ? Promise.resolve() : new Promise(res => {
      i.addEventListener('load', res, { once: true });
      i.addEventListener('error', res, { once: true });
      setTimeout(res, 2000);
    })));
  })()`);
  await sleep(160);
  await cdp.screenshot(fileName);
}

async function main() {
  const chrome = spawn(
    "/usr/bin/google-chrome",
    [
      "--headless=new",
      "--no-sandbox",
      "--disable-gpu",
      "--disable-dev-shm-usage",
      "--hide-scrollbars",
      `--remote-debugging-port=${PORT}`,
      `--user-data-dir=${PROFILE}`,
      "about:blank",
    ],
    { stdio: "ignore" }
  );

  try {
    const wsUrl = await waitForDevTools(PORT);
    const ws = new WebSocket(wsUrl);
    await new Promise((res, rej) => {
      ws.addEventListener("open", res, { once: true });
      ws.addEventListener("error", rej, { once: true });
    });

    const cdp = new CDP(ws);
    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Log.enable");
    await cdp.send("Network.enable");
    await cdp.send("Network.setCacheDisabled", { cacheDisabled: true });

    // ==================== 1. DESKTOP 1440x900 LIGHT ====================
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width: 1440,
      height: 900,
      deviceScaleFactor: 1,
      mobile: false,
    });

    let loadP = cdp.waitForLoad();
    await cdp.send("Page.navigate", { url: SITE + "?r310=" + Date.now() });
    await loadP;
    await sleep(550);

    let brokenLight = await ensureImagesLoaded(cdp);
    if (brokenLight.length > 0) {
      loadP = cdp.waitForLoad();
      await cdp.send("Page.reload", { ignoreCache: true });
      await loadP;
      await sleep(550);
      brokenLight = await ensureImagesLoaded(cdp);
    }

    await cdp.eval(`(() => {
      document.documentElement.removeAttribute('data-theme');
      localStorage.setItem('salon-theme', 'light');
    })()`);
    await sleep(200);

    const lightShots = [
      [null, "r310_00_hero_1440_light.png", 0],
      [".hv-trust", "r310_01_trust_stage_1440_light.png", 86],
      ["#reviews", "r310_02_voices_1440_light.png", 86],
      [".hv-steps", "r310_03_steps_1440_light.png", 86],
      ["#calc", "r310_04_calc_1440_light.png", 76],
      [".hv-terms", "r310_05_terms_1440_light.png", 86],
      [".hv-samples", "r310_06_samples_1440_light.png", 86],
      [".hv-faq", "r310_07_faq_1440_light.png", 86],
      [".hv-final", "r310_08_final_1440_light.png", 86],
      [".hv-catalog", "r310_09_catalog_footer_1440_light.png", 86],
    ];
    for (const [sel, name, off] of lightShots) {
      await scrollAndSnap(cdp, sel, name, off);
    }

    // Also test expanding 'Другие работы' in #calc to prove sticky dock stays visible!
    await cdp.eval(`(() => {
      const more = document.querySelector('#calc-form .calc-more');
      if (more) more.open = true;
      const el = document.querySelector('#calc');
      const y = Math.max(0, Math.round(el.getBoundingClientRect().top + window.scrollY - 76));
      window.scrollTo({ top: y, left: 0, behavior: "instant" });
    })()`);
    await sleep(220);
    await cdp.screenshot("r310_04b_calc_expanded_1440_light.png");
    const expandedCalcDockCheck = await cdp.eval(`(() => {
      const p = document.querySelector('[data-calc-price]')?.getBoundingClientRect();
      const tg = document.querySelector('[data-calc-tg]')?.getBoundingClientRect();
      const ord = document.querySelector('[data-calc-order]')?.getBoundingClientRect();
      return {
        priceBottom: p ? Math.round(p.bottom) : null,
        tgBottom: tg ? Math.round(tg.bottom) : null,
        orderBottom: ord ? Math.round(ord.bottom) : null,
        dockVisibleIn900WhenExpanded: Boolean(p && tg && ord && p.bottom <= 900 && tg.bottom <= 900 && ord.bottom <= 900),
      };
    })()`);
    await cdp.eval(`(() => {
      const more = document.querySelector('#calc-form .calc-more');
      if (more) more.open = false;
    })()`);

    await cdp.eval(`window.scrollTo({ top: 0, left: 0, behavior: "instant" })`);
    await sleep(200);

    const desktopMetrics = await cdp.eval(`(() => {
      const rect = (s) => {
        const el = document.querySelector(s);
        if (!el) return null;
        const r = el.getBoundingClientRect();
        return {
          top: Math.round(r.top + window.scrollY),
          bottom: Math.round(r.bottom + window.scrollY),
          height: Math.round(r.height),
          width: Math.round(r.width),
        };
      };
      const listik = document.querySelector('.hv-listik');
      const listikRect = listik ? listik.getBoundingClientRect() : null;
      const legendRect = document.querySelector('.hv-legend')?.getBoundingClientRect() || null;
      const catSummary = document.querySelector('.hv-catalog details.hv-dir-group > summary');
      const catAfter = catSummary ? getComputedStyle(catSummary, '::after').content : null;
      const voices = Array.from(document.querySelectorAll('#reviews .hv-voice'));
      const voicesText = voices.map(v => v.innerText).join(' ');
      const emojiRe = /[\\u{1F300}-\\u{1FAFF}]/u;
      const footerText = document.querySelector('footer.site-footer')?.innerText || '';
      const brokenAll = Array.from(document.querySelectorAll('img'))
        .filter(i => {
          const st = getComputedStyle(i);
          return st.display !== 'none' && st.visibility !== 'hidden' && i.naturalWidth === 0;
        })
        .map(i => i.getAttribute('src'));

      return {
        docHeight: document.documentElement.scrollHeight,
        overflowX: document.documentElement.scrollWidth - window.innerWidth,
        cssLoaded: Array.from(document.styleSheets).some(s => (s.href || '').includes('salon-home-v5.css')),
        heroListik: {
          present: Boolean(listik),
          naturalWidth: listik ? listik.naturalWidth : 0,
          bottom: listikRect ? Math.round(listikRect.bottom) : null,
          legendTop: legendRect ? Math.round(legendRect.top) : null,
          gapToLegendPx: (listikRect && legendRect) ? Math.round(legendRect.top - listikRect.bottom) : null,
        },
        sections: {
          hero: rect('.hv-hero'),
          trust: rect('.hv-trust'),
          stage: rect('.dg-strip'),
          reviews: rect('#reviews'),
          steps: rect('.hv-steps'),
          calc: rect('#calc'),
          terms: rect('.hv-terms'),
          samples: rect('.hv-samples'),
          faq: rect('.hv-faq'),
          final: rect('.hv-final'),
          catalog: rect('.hv-catalog'),
          footer: rect('footer.site-footer'),
        },
        catalogDesktopSummaryAfter: catAfter,
        reviewCount: voices.length,
        reviewsHasEmoji: emojiRe.test(voicesText),
        footerHasTy: footerText.includes('Ты участвуешь'),
        footerHasVyLeak: footerText.includes('Вы участвуете'),
        guideLinkPreserved: Boolean(document.querySelector('.hv-catalog a[href*="guide-kursovaya-za-nedelyu.html"]')),
        brokenImagesAfterFullScroll: brokenAll,
      };
    })()`);

    // Check #calc asymmetric split + live-price dock in 1440x900 viewport
    await cdp.eval(`(() => {
      const el = document.querySelector('#calc');
      const y = Math.max(0, Math.round(el.getBoundingClientRect().top + window.scrollY - 76));
      window.scrollTo({ top: y, left: 0, behavior: "instant" });
    })()`);
    await sleep(220);
    const calcViewportCheck = await cdp.eval(`(() => {
      const vr = (s) => {
        const el = document.querySelector(s);
        if (!el) return null;
        const r = el.getBoundingClientRect();
        return { top: Math.round(r.top), bottom: Math.round(r.bottom), left: Math.round(r.left), right: Math.round(r.right) };
      };
      const copy = vr('.hv-calc-copy');
      const form = vr('#calc-form');
      const term = vr('.calc-term');
      const price = vr('[data-calc-price]');
      const orderBtn = vr('[data-calc-order]');
      const tgBtn = vr('[data-calc-tg]');
      return {
        copy,
        form,
        term,
        price,
        orderBtn,
        tgBtn,
        asymmetricLeftRightSplit: Boolean(copy && form && form.left > copy.right),
        allInViewport900: Boolean(
          term && price && orderBtn && tgBtn &&
          term.bottom <= 900 &&
          price.top >= 0 && price.bottom <= 900 &&
          orderBtn.top >= 0 && orderBtn.bottom <= 900 &&
          tgBtn.top >= 0 && tgBtn.bottom <= 900
        ),
      };
    })()`);

    // Interactive Hero 1-click price pick test
    const heroPickCheck = await cdp.eval(`(async () => {
      window.scrollTo({ top: 0, left: 0, behavior: "instant" });
      const priceEl = document.querySelector('[data-calc-price]');
      const beforePrice = priceEl ? priceEl.textContent.trim() : null;
      const pick = document.querySelector('[data-hero-pick="diplom"]');
      if (!pick) return { ok: false, reason: 'missing [data-hero-pick="diplom"]' };
      pick.click();
      await new Promise(r => setTimeout(r, 450));
      const checked = Boolean(document.querySelector('#calc-form input[name="work"][value="diplom"]')?.checked);
      const afterPrice = priceEl ? priceEl.textContent.trim() : null;
      const course = document.querySelector('#calc-form input[name="work"][value="course"]');
      if (course) {
        course.checked = true;
        course.dispatchEvent(new Event('change', { bubbles: true }));
      }
      return { ok: checked && beforePrice !== afterPrice, beforePrice, afterPrice, checked };
    })()`);

    // ==================== 2. DESKTOP 1440x900 DARK ====================
    await cdp.eval(`(() => {
      document.documentElement.setAttribute('data-theme', 'dark');
      localStorage.setItem('salon-theme', 'dark');
      window.scrollTo({ top: 0, left: 0, behavior: "instant" });
    })()`);
    await sleep(300);

    const darkShots = [
      [null, "r310_00_hero_1440_dark.png", 0],
      [".hv-trust", "r310_01_trust_stage_1440_dark.png", 86],
      ["#reviews", "r310_02_voices_1440_dark.png", 86],
      [".hv-steps", "r310_03_steps_1440_dark.png", 86],
      ["#calc", "r310_04_calc_1440_dark.png", 76],
      [".hv-samples", "r310_06_samples_1440_dark.png", 86],
      [".hv-catalog", "r310_09_catalog_footer_1440_dark.png", 86],
    ];
    for (const [sel, name, off] of darkShots) {
      await scrollAndSnap(cdp, sel, name, off);
    }

    // ==================== 3. MOBILE 390x844 LIGHT ====================
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width: 390,
      height: 844,
      deviceScaleFactor: 2,
      mobile: true,
    });
    await cdp.eval(`(() => {
      if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
      document.documentElement.removeAttribute('data-theme');
      localStorage.setItem('salon-theme', 'light');
    })()`);
    loadP = cdp.waitForLoad();
    await cdp.send("Page.reload", { ignoreCache: true });
    await loadP;
    await sleep(500);
    await ensureImagesLoaded(cdp);
    await cdp.eval(`window.scrollTo({ top: 0, left: 0, behavior: "instant" })`);
    await sleep(200);

    const mobileShots = [
      [null, "r310_00_hero_390.png", 0],
      [".hv-hero-prices", "r310_00b_hero_prices_390.png", 72],
      [".hv-scene", "r310_00c_hero_scene_390.png", 72],
      [".hv-trust", "r310_01_trust_390.png", 68],
      ["#reviews", "r310_02_voices_390.png", 68],
      [".hv-steps", "r310_03_steps_390.png", 68],
      ["#calc", "r310_04_calc_390.png", 68],
      [".hv-final", "r310_08_final_390.png", 68],
      [".hv-catalog", "r310_09_catalog_390.png", 68],
    ];
    for (const [sel, name, off] of mobileShots) {
      await scrollAndSnap(cdp, sel, name, off);
    }

    const mobileMetrics = await cdp.eval(`(() => {
      window.scrollTo({ top: 0, left: 0, behavior: "instant" });
      const r = (s) => {
        const el = document.querySelector(s);
        if (!el) return null;
        const b = el.getBoundingClientRect();
        return { top: Math.round(b.top + window.scrollY), bottom: Math.round(b.bottom + window.scrollY), left: Math.round(b.left), right: Math.round(b.right), height: Math.round(b.height), width: Math.round(b.width) };
      };
      const prices = r('.hv-prices');
      const scene = r('.hv-scene');
      const hvCalc = r('#calc');
      const calcForm = r('#calc-form');
      const calcCopy = r('.hv-calc-copy');
      const maxChipRight = Math.max(0, ...Array.from(document.querySelectorAll('#calc-form .ds-chip')).map(el => Math.round(el.getBoundingClientRect().right)));
      const catSummary = document.querySelector('.hv-catalog details.hv-dir-group > summary');
      const openGroups = document.querySelectorAll('.hv-catalog details.hv-dir-group[open]').length;
      return {
        docHeight: document.documentElement.scrollHeight,
        overflowX: document.documentElement.scrollWidth - window.innerWidth,
        heroPricesRect: prices,
        heroSceneRect: scene,
        pricesAboveScene: Boolean(prices && scene && prices.top < scene.top),
        calcClipCheck: {
          hvCalcRight: hvCalc?.right,
          calcFormRight: calcForm?.right,
          calcCopyRight: calcCopy?.right,
          maxChipRight,
          zeroClipped: Boolean(hvCalc && calcForm && calcCopy && calcForm.right <= hvCalc.right + 1 && calcCopy.right <= hvCalc.right + 1 && maxChipRight <= calcForm.right + 1),
        },
        catalogMobileSummaryAfter: catSummary ? getComputedStyle(catSummary, '::after').content : null,
        catalogMobileOpenGroups: openGroups,
        sections: {
          hero: r('.hv-hero'),
          trust: r('.hv-trust'),
          reviews: r('#reviews'),
          steps: r('.hv-steps'),
          calc: r('#calc'),
          catalog: r('.hv-catalog'),
        },
      };
    })()`);

    const report = {
      url: SITE,
      checkedAt: new Date().toISOString(),
      consoleErrors: cdp.consoleErrors,
      pageErrors: cdp.pageErrors,
      desktop: desktopMetrics,
      calcViewportCheck,
      expandedCalcDockCheck,
      heroPickCheck,
      mobile: mobileMetrics,
    };

    fs.writeFileSync(path.join(OUT_DIR, "report.json"), JSON.stringify(report, null, 2));
    console.log(JSON.stringify(report, null, 2));
    ws.close();
  } finally {
    try { chrome.kill("SIGKILL"); } catch {}
    await sleep(150);
    try { fs.rmSync(PROFILE, { recursive: true, force: true }); } catch {}
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
