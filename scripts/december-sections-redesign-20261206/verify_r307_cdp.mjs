import { spawn } from "child_process";
import fs from "fs";
import path from "path";

const OUT = "/tmp/r307_after";
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });
const ORIGIN = "https://akademsalon.ru";

const chrome = spawn(
  "/usr/bin/google-chrome",
  [
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    "--disable-dev-shm-usage",
    "--remote-debugging-port=9229",
    "--window-size=1440,900",
    "about:blank",
  ],
  { stdio: ["ignore", "pipe", "pipe"] }
);

async function waitForPort(url, retries = 40) {
  for (let i = 0; i < retries; i++) {
    try {
      const r = await fetch(url);
      if (r.ok) return await r.json();
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error("Chrome CDP failed to start");
}

class CDP {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.events = [];
    this.ready = new Promise((res, rej) => {
      this.ws.onopen = res;
      this.ws.onerror = rej;
    });
    this.ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { res, rej } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) rej(new Error(msg.error.message));
        else res(msg.result);
      } else if (msg.method) {
        this.events.push(msg);
      }
    };
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((res, rej) => {
      this.pending.set(id, { res, rej });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  async evalJS(expr) {
    const r = await this.send("Runtime.evaluate", {
      expression: `(${expr})`,
      returnByValue: true,
      awaitPromise: true,
    });
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails));
    return r.result.value;
  }
  async setViewport(width, height) {
    await this.send("Emulation.setDeviceMetricsOverride", {
      width,
      height,
      deviceScaleFactor: 1,
      mobile: width <= 480,
    });
  }
  async goto(url, width = 1440, height = 900, theme = "light") {
    await this.setViewport(width, height);
    this.events = [];
    await this.send("Page.navigate", { url: `${ORIGIN}${url}` });
    for (let i = 0; i < 60; i++) {
      const state = await this.evalJS("document.readyState").catch(() => "");
      if (state === "complete") break;
      await new Promise((r) => setTimeout(r, 150));
    }
    await new Promise((r) => setTimeout(r, 550));
    await this.setTheme(theme);
  }
  async setTheme(theme) {
    await this.evalJS(`(() => {
      document.documentElement.setAttribute("data-theme", ${JSON.stringify(theme)});
      document.documentElement.style.colorScheme = ${JSON.stringify(theme)};
      const cb = document.getElementById("dg-consent");
      if (cb) cb.style.display = "none";
      return true;
    })()`);
    await new Promise((r) => setTimeout(r, 220));
  }
  async scrollShot(selector, file, block = "start") {
    if (selector) {
      await this.evalJS(`(() => {
        const el = document.querySelector(${JSON.stringify(selector)});
        if (el) el.scrollIntoView({ behavior: "instant", block: ${JSON.stringify(block)} });
        return !!el;
      })()`);
    } else {
      await this.evalJS("window.scrollTo(0, 0)");
    }
    await new Promise((r) => setTimeout(r, 220));
    const { data } = await this.send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(OUT, file), Buffer.from(data, "base64"));
  }
  close() {
    this.ws.close();
  }
}

const report = { checks: [], errors: [] };

try {
  const targets = await waitForPort("http://127.0.0.1:9229/json");
  const pageTarget = targets.find((t) => t.type === "page") || targets[0];
  const cdp = new CDP(pageTarget.webSocketDebuggerUrl);
  await cdp.ready;
  await cdp.send("Page.enable");
  await cdp.send("Runtime.enable");
  await cdp.send("Log.enable");

  const collectErrors = (label) => {
    for (const ev of cdp.events) {
      if (ev.method === "Runtime.exceptionThrown") {
        report.errors.push({ label, err: ev.params.exceptionDetails?.text });
      }
      if (ev.method === "Log.entryAdded" && ev.params.entry?.level === "error") {
        report.errors.push({ label, err: ev.params.entry.text });
      }
    }
  };

  // 1. index.html
  await cdp.goto("/", 1440, 900, "light");
  collectErrors("index");
  await cdp.scrollShot(".hv-terms", "index_hv_terms_1440_light.png");
  await cdp.scrollShot(".hv-catalog", "index_hv_catalog_1440_light.png");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "index_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    catalogH: Math.round(document.querySelector(".hv-catalog").getBoundingClientRect().height),
    catalogLinks: document.querySelectorAll(".hv-catalog a").length,
    termsH: Math.round(document.querySelector(".hv-terms").getBoundingClientRect().height),
  }))()`));
  await cdp.setTheme("dark");
  await cdp.scrollShot(".hv-terms", "index_hv_terms_1440_dark.png");
  await cdp.scrollShot(".hv-catalog", "index_hv_catalog_1440_dark.png");
  await cdp.goto("/", 390, 844, "light");
  await cdp.scrollShot(".hv-terms", "index_hv_terms_390_light.png");
  await cdp.scrollShot(".hv-catalog", "index_hv_catalog_390_light.png");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "index_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    catalogH: Math.round(document.querySelector(".hv-catalog").getBoundingClientRect().height),
    openGroups: document.querySelectorAll(".hv-catalog details[open]").length,
  }))()`));

  // 2. services.html
  await cdp.goto("/services.html", 1440, 900, "light");
  collectErrors("services");
  await cdp.scrollShot(null, "services_top_1440_light.png");
  await cdp.scrollShot(".sv-help", "services_bottom_1440_light.png", "start");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "services_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    detailsH: Math.round(document.querySelector(".sv-details-links").getBoundingClientRect().height),
    detailsLinks: document.querySelectorAll(".sv-details-links a").length,
    catCountBg: getComputedStyle(document.querySelector("#cat-count")).backgroundColor,
  }))()`));
  await cdp.setTheme("dark");
  await cdp.scrollShot(".sv-help", "services_bottom_1440_dark.png", "start");
  await cdp.setViewport(390, 844);
  await cdp.setTheme("light");
  await cdp.scrollShot(".sv-details-links", "services_bottom_390_light.png", "start");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "services_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
  }))()`));

  // 3. tools.html
  await cdp.goto("/tools.html", 1440, 900, "light");
  collectErrors("tools");
  await cdp.scrollShot(null, "tools_top_1440_light.png");
  await cdp.scrollShot(".lt-directory > a:nth-child(5)", "tools_mid_1440_light.png", "center");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "tools_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    symbols: [...document.querySelectorAll(".lt-symbol")].map((el) => ({
      text: el.textContent.trim(),
      w: Math.round(el.getBoundingClientRect().width),
      scrollW: el.scrollWidth,
      overflow: el.scrollWidth > el.clientWidth,
    })),
  }))()`));
  await cdp.setTheme("dark");
  await cdp.scrollShot(".lt-directory > a:nth-child(5)", "tools_mid_1440_dark.png", "center");
  await cdp.setViewport(390, 844);
  await cdp.setTheme("light");
  await cdp.scrollShot(".lt-directory > a:nth-child(5)", "tools_mid_390_light.png", "center");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "tools_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
  }))()`));

  // 4. knowledge.html
  await cdp.goto("/knowledge.html", 1440, 900, "light");
  collectErrors("knowledge");
  await cdp.scrollShot(null, "knowledge_top_1440_light.png");
  await cdp.scrollShot(".lb-card", "knowledge_mid_1440_light.png", "center");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "knowledge_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    routeBg: getComputedStyle(document.querySelector(".lb-route .lr-route-list a")).backgroundColor,
    readTextSample: document.querySelector(".lb-card .lb-card-read")?.textContent?.trim(),
  }))()`));
  await cdp.setTheme("dark");
  await cdp.scrollShot(null, "knowledge_top_1440_dark.png");
  await cdp.scrollShot(".lb-card", "knowledge_mid_1440_dark.png", "center");
  await cdp.setViewport(390, 844);
  await cdp.setTheme("light");
  await cdp.scrollShot(null, "knowledge_top_390_light.png");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "knowledge_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
  }))()`));

  // 5. reviews.html
  await cdp.goto("/reviews.html", 1440, 900, "light");
  collectErrors("reviews");
  await cdp.scrollShot(null, "reviews_top_1440_light.png");
  report.checks.push(await cdp.evalJS(`(() => {
    const proofs = [...document.querySelectorAll(".rc-proof > span")].slice(0, 6);
    const wrapped = proofs.filter((el) => el.getBoundingClientRect().height > 26).length;
    return {
      page: "reviews_1440_light",
      overflowX: document.documentElement.scrollWidth - window.innerWidth,
      wrappedProofLinks: wrapped,
      kindNoteDisplay: getComputedStyle(document.querySelector("#rc-kind-note")).display,
    };
  })()`));
  await cdp.setTheme("dark");
  await cdp.scrollShot(null, "reviews_top_1440_dark.png");
  await cdp.setViewport(390, 844);
  await cdp.setTheme("light");
  await cdp.scrollShot(null, "reviews_top_390_light.png");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "reviews_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
  }))()`));

  // 6. diplomnaya-rabota.html
  await cdp.goto("/diplomnaya-rabota.html", 1440, 900, "light");
  collectErrors("diplomnaya");
  await cdp.scrollShot(".sen-reading", "diplomnaya_related_1440_light.png", "center");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "diplomnaya_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    guide1Bg: getComputedStyle(document.querySelector(".sen-guide-1")).backgroundColor,
    relatedH: Math.round(document.querySelector(".sen-related").getBoundingClientRect().height),
  }))()`));
  await cdp.setTheme("dark");
  await cdp.scrollShot(".sen-reading", "diplomnaya_related_1440_dark.png", "center");
  await cdp.setViewport(390, 844);
  await cdp.setTheme("light");
  await cdp.scrollShot(".sen-reading", "diplomnaya_related_390_light.png", "start");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "diplomnaya_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    relatedH: Math.round(document.querySelector(".sen-related").getBoundingClientRect().height),
  }))()`));

  // 7. guarantees.html, samples.html, magisterskaya-po-psihologii.html
  await cdp.goto("/guarantees.html", 1440, 900, "light");
  collectErrors("guarantees");
  await cdp.scrollShot(null, "guarantees_top_1440_light.png");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "guarantees_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    caseArrows: [...document.querySelectorAll("[data-guarantee-case] span")].map((s) => s.textContent.trim()),
  }))()`));

  await cdp.goto("/samples.html", 1440, 900, "light");
  collectErrors("samples");
  await cdp.scrollShot(null, "samples_top_1440_light.png");
  report.checks.push(await cdp.evalJS(`(() => {
    const tops = new Set([...document.querySelectorAll(".sm-facts li")].map((li) => Math.round(li.getBoundingClientRect().top)));
    return {
      page: "samples_1440_light",
      overflowX: document.documentElement.scrollWidth - window.innerWidth,
      factRows: tops.size,
    };
  })()`));

  await cdp.goto("/magisterskaya-po-psihologii.html", 1440, 900, "light");
  collectErrors("magisterskaya");
  await cdp.scrollShot(null, "magisterskaya_psih_1440_light.png");
  report.checks.push(await cdp.evalJS(`(() => {
    const cta = document.querySelector(".svx-hero a[href*='services'], .svx-btn-primary, .svx-actions a");
    return {
      page: "magisterskaya_psih_1440_light",
      overflowX: document.documentElement.scrollWidth - window.innerWidth,
      ctaBottom: cta ? Math.round(cta.getBoundingClientRect().bottom) : null,
    };
  })()`));

  fs.writeFileSync(path.join(OUT, "report.json"), JSON.stringify(report, null, 2));
  console.log(JSON.stringify(report, null, 2));
  cdp.close();
} finally {
  chrome.kill("SIGKILL");
}
process.exit(0);
