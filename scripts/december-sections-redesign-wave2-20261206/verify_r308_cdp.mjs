import { spawn } from "child_process";
import fs from "fs";
import path from "path";

const OUT = "/tmp/r308_after";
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
    "--remote-debugging-port=9233",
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
  async setTheme(theme) {
    await this.evalJS(`(() => {
      document.documentElement.setAttribute("data-theme", ${JSON.stringify(theme)});
      document.documentElement.style.colorScheme = ${JSON.stringify(theme)};
      const cb = document.getElementById("dg-consent");
      if (cb) cb.style.display = "none";
      return true;
    })()`);
    await new Promise((r) => setTimeout(r, 240));
  }
  async goto(url, width = 1440, height = 900, theme = "light") {
    await this.setViewport(width, height);
    await this.send("Page.navigate", { url: `${ORIGIN}${url}` });
    for (let i = 0; i < 60; i++) {
      const state = await this.evalJS("document.readyState").catch(() => "");
      if (state === "complete") break;
      await new Promise((r) => setTimeout(r, 150));
    }
    await new Promise((r) => setTimeout(r, 600));
    await this.setTheme(theme);
  }
  async shot(file, scrollY = null, selector = null) {
    if (selector) {
      await this.evalJS(`(() => {
        const el = document.querySelector(${JSON.stringify(selector)});
        if (el) el.scrollIntoView({ behavior: "instant", block: "start" });
        return !!el;
      })()`);
    } else if (scrollY !== null) {
      await this.evalJS(`window.scrollTo(0, ${scrollY})`);
    }
    await new Promise((r) => setTimeout(r, 240));
    const { data } = await this.send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(OUT, file), Buffer.from(data, "base64"));
  }
  close() {
    this.ws.close();
  }
}

const report = { checks: [] };

try {
  const targets = await waitForPort("http://127.0.0.1:9233/json");
  const pageTarget = targets.find((t) => t.type === "page") || targets[0];
  const cdp = new CDP(pageTarget.webSocketDebuggerUrl);
  await cdp.ready;
  await cdp.send("Page.enable");
  await cdp.send("Runtime.enable");

  // 1. guide-vvedenie-kursovoy.html & guide-rinc-statya.html
  await cdp.goto("/guide-vvedenie-kursovoy.html", 1440, 900, "light");
  await cdp.shot("guide_vvedenie_top_1440_light.png", 0);
  await cdp.shot("guide_vvedenie_mid_1440_light.png", 950);
  const gH = await cdp.evalJS("document.documentElement.scrollHeight");
  await cdp.shot("guide_vvedenie_bot_1440_light.png", Math.max(0, gH - 1150));
  await cdp.setTheme("dark");
  await cdp.shot("guide_vvedenie_top_1440_dark.png", 0);
  await cdp.shot("guide_vvedenie_bot_1440_dark.png", Math.max(0, gH - 1150));
  await cdp.goto("/guide-vvedenie-kursovoy.html", 390, 844, "light");
  await cdp.shot("guide_vvedenie_top_390_light.png", 0);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "guide_vvedenie_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    h1Top: Math.round(document.querySelector("article.doc h1").getBoundingClientRect().top),
    fabOpacityAtTop: document.querySelector(".sx-contents") ? getComputedStyle(document.querySelector(".sx-contents")).opacity : "none",
  }))()`));

  await cdp.goto("/guide-rinc-statya.html", 1440, 900, "light");
  await cdp.shot("guide_rinc_mid_1440_light.png", null, ".read-cta");
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "guide_rinc_1440_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    readCtaText: document.querySelector(".read-cta")?.innerText?.replace(/\\s+/g, " ")?.trim(),
  }))()`));

  // 2. priyomnaya.html
  await cdp.goto("/priyomnaya.html", 1440, 900, "light");
  await cdp.shot("priyomnaya_top_1440_light.png", 0);
  await cdp.shot("priyomnaya_mid_1440_light.png", 520);
  report.checks.push(await cdp.evalJS(`(() => {
    const btn = document.querySelector(".sp-question-desk form button[type='submit'], #sp-question-form button[type='submit']");
    return {
      page: "priyomnaya_1440_light",
      overflowX: document.documentElement.scrollWidth - window.innerWidth,
      submitBottom: btn ? Math.round(btn.getBoundingClientRect().bottom) : null,
      privateText: document.querySelector(".sp-private")?.textContent?.trim(),
    };
  })()`));
  await cdp.setTheme("dark");
  await cdp.shot("priyomnaya_top_1440_dark.png", 0);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "priyomnaya_1440_dark",
    bodyBg: getComputedStyle(document.body).backgroundColor,
    listikBg: getComputedStyle(document.querySelector(".sp-listik-card")).backgroundColor,
  }))()`));
  await cdp.goto("/priyomnaya.html", 390, 844, "light");
  await cdp.shot("priyomnaya_top_390_light.png", 0);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "priyomnaya_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
  }))()`));

  // 3. oplata.html (1440 dark + 390 light)
  await cdp.goto("/oplata.html", 1440, 900, "dark");
  await cdp.shot("oplata_top_1440_dark.png", 0);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "oplata_1440_dark",
    bodyBg: getComputedStyle(document.body).backgroundColor,
  }))()`));
  await cdp.goto("/oplata.html", 390, 844, "light");
  await cdp.shot("oplata_top_390_light.png", 260);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "oplata_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    paymentTitle: document.getElementById("sp-payment-title")?.innerText,
  }))()`));

  // 4. dashboard.html (1440 light/dark + 390 light)
  await cdp.goto("/dashboard.html", 1440, 900, "light");
  await cdp.shot("dashboard_top_1440_light.png", 0);
  await cdp.setTheme("dark");
  await cdp.shot("dashboard_top_1440_dark.png", 0);
  await cdp.goto("/dashboard.html", 390, 844, "light");
  await cdp.shot("dashboard_top_390_light.png", 0);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "dashboard_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    h1Text: document.querySelector(".ws-login-story h1")?.innerText,
    fabDisplay: document.querySelector(".sa-launch, .assistant-launcher") ? getComputedStyle(document.querySelector(".sa-launch, .assistant-launcher")).display : "none",
  }))()`));

  // 5. komissiya-0.html (1440 light/dark + mid)
  await cdp.goto("/komissiya-0.html", 1440, 900, "light");
  await cdp.shot("komissiya_top_1440_light.png", 0);
  await cdp.shot("komissiya_mid_1440_light.png", 950);
  await cdp.setTheme("dark");
  await cdp.shot("komissiya_top_1440_dark.png", 0);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "komissiya_1440_dark",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    sheetBg: getComputedStyle(document.querySelector(".gz-question-sheet")).backgroundColor,
    stickyBg: getComputedStyle(document.querySelector(".gz-sticky")).backgroundColor,
    ctaText: document.querySelector(".gz-hero .gz-button")?.innerText?.trim(),
  }))()`));

  // 6. benefits.html (390 light), services.html (1440 dark + 390 light), index.html (#calc dark hovered)
  await cdp.goto("/benefits.html", 390, 844, "light");
  await cdp.shot("benefits_top_390_light.png", 260);
  report.checks.push(await cdp.evalJS(`(() => {
    const chips = [...document.querySelectorAll(".bn-hero .bn-chip")];
    const clipped = chips.filter((el) => el.getBoundingClientRect().right > window.innerWidth + 1).length;
    return { page: "benefits_390_light", overflowX: document.documentElement.scrollWidth - window.innerWidth, clippedChips: clipped };
  })()`));

  await cdp.goto("/services.html", 1440, 900, "dark");
  await cdp.shot("services_calc_1440_dark.png", 520);
  await cdp.goto("/services.html", 390, 844, "light");
  await cdp.shot("services_calc_390_light.png", 680);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "services_390_light",
    overflowX: document.documentElement.scrollWidth - window.innerWidth,
    descClamp: getComputedStyle(document.querySelector(".sv-row-copy > small")).webkitLineClamp,
  }))()`));

  await cdp.goto("/", 1440, 900, "dark");
  await cdp.evalJS(`(() => {
    const c = document.getElementById("calc");
    if (c) { c.scrollIntoView({ behavior: "instant", block: "start" }); c.dispatchEvent(new MouseEvent("mouseenter")); }
    return document.body.classList.contains("hv-calc-focus");
  })()`);
  await new Promise((r) => setTimeout(r, 260));
  await cdp.shot("index_calc_1440_dark.png", null, null);
  report.checks.push(await cdp.evalJS(`(() => ({
    page: "index_calc_1440_dark",
    hasCalcFocus: document.body.classList.contains("hv-calc-focus"),
    fabOpacity: document.querySelector(".sa-launch, .assistant-launcher") ? getComputedStyle(document.querySelector(".sa-launch, .assistant-launcher")).opacity : "none",
  }))()`));

  fs.writeFileSync(path.join(OUT, "report.json"), JSON.stringify(report, null, 2));
  console.log(JSON.stringify(report, null, 2));
  cdp.close();
} finally {
  chrome.kill("SIGKILL");
}
process.exit(0);
