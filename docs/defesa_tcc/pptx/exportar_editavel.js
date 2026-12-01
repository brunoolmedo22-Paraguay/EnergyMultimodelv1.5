// PPTX EDITÁVEL a partir de um deck JSON (deck.py ou gerar_humano3.py):
//  • todo texto HTML de cada slide vira caixa de texto nativa do PowerPoint (posição, fonte, tamanho, cor, negrito,
//    itálico, sub/sobrescrito e entrelinha medidos no navegador);
//  • o resto (gráficos, equações, ícones, linhas, figuras do SEEDS) vai como imagem de fundo 3840 × 2160 SEM o texto.
// Uso: DECK=deck_humano_M.json SAIDA=SEEDS_Defesa_humano_M.pptx NODE_PATH=<playwright>:<pptxgenjs> node exportar_editavel.js
const { chromium } = require("playwright");
const pptxgen = require("pptxgenjs");
const path = require("path"); const fs = require("fs");
const R = path.join(__dirname, "..");
const DECK = process.env.DECK || "deck.json", SAIDA = process.env.SAIDA || "SEEDS_Defesa_editavel.pptx";
const deck = JSON.parse(fs.readFileSync(path.join(__dirname, DECK), "utf8"));
const SEC = ["Contexto e objetivos", "Fundamentação teórica", "Desenvolvimento do SEEDS", "Estudos de caso",
             "Demonstração do SEEDS", "Resultados", "Conclusões e trabalhos futuros"];
const SEC_EXTRA = { 8: "Apêndice" };
// Gelasio é métrico-compatível com Georgia (instalada no Windows e no macOS)
const FONTE = { Gelasio: "Georgia" };
const P = (px) => px / 144;            // 1920 px = 13,333 pol.

function extrair() {
  const fora = (el) => el.closest("svg, mjx-container, script, style, .MathJax");
  const inline = (el) => getComputedStyle(el).display === "inline";
  const hex = (c) => { const m = c.match(/[\d.]+/g); if (!m) return null; if (m.length > 3 && +m[3] === 0) return null;
    return m.slice(0, 3).map((v) => (+v).toString(16).padStart(2, "0")).join("").toUpperCase(); };
  const caixas = [], ocultar = [];
  for (const el of document.body.querySelectorAll("*")) {
    if (fora(el) || el.tagName === "BR" || inline(el)) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === "hidden" || +cs.opacity === 0) continue;
    if (cs.transform !== "none") { const m = cs.transform.match(/[-\d.e]+/g); if (m && Math.abs(+m[1]) > 1e-3) continue; }
    const runs = [], nos = [];
    const percorrer = (pai) => {
      for (const n of pai.childNodes) {
        if (n.nodeType === 3) {
          const p = n.parentElement, s = getComputedStyle(p);
          if (/text/.test(s.webkitBackgroundClip || "") || s.webkitTextFillColor === "rgba(0, 0, 0, 0)") continue;
          let t = n.textContent.replace(/[ \t\n\r]+/g, " ");
          if (!t) continue;
          if (s.textTransform === "uppercase") t = t.toUpperCase();
          let va = null; for (let q = p; q && q !== el.parentElement; q = q.parentElement) {
            const v = getComputedStyle(q).verticalAlign; if (v === "sub" || v === "super") { va = v; break; } }
          runs.push({ t, f: s.fontFamily.split(",")[0].replace(/["']/g, "").trim(), px: parseFloat(s.fontSize),
                      b: +s.fontWeight >= 600, i: s.fontStyle === "italic", c: hex(s.color), va,
                      ls: s.letterSpacing === "normal" ? 0 : parseFloat(s.letterSpacing) });
          nos.push(n);
        } else if (n.nodeType === 1) {
          if (n.tagName === "BR") runs.push({ br: true });
          else if (!n.matches("svg, mjx-container, script, style") && inline(n)) percorrer(n);
        }
      }
    };
    percorrer(el);
    // apara espaços nas pontas e junta espaços repetidos entre runs
    let prevEsp = true;
    for (const r of runs) { if (r.br) { prevEsp = true; continue; }
      if (prevEsp) r.t = r.t.replace(/^ /, ""); prevEsp = / $/.test(r.t) || (prevEsp && !r.t); }
    for (let k = runs.length - 1; k >= 0; k--) { if (runs[k].br) break; runs[k].t = runs[k].t.replace(/ $/, ""); if (runs[k].t) break; }
    const uteis = runs.filter((r) => r.br || (r.t && r.c));
    if (!uteis.some((r) => !r.br && r.t.trim())) continue;
    // geometria: x e largura = caixa de conteúdo; y e altura = união dos retângulos do texto
    const rc = el.getBoundingClientRect();
    const pl = parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), pr = parseFloat(cs.paddingRight) + parseFloat(cs.borderRightWidth);
    let top = 1e9, bot = -1e9, lef = 1e9, rig = -1e9;
    for (const n of nos) { const rg = document.createRange(); rg.selectNodeContents(n);
      for (const q of rg.getClientRects()) { if (!q.width) continue; top = Math.min(top, q.top); bot = Math.max(bot, q.bottom);
        lef = Math.min(lef, q.left); rig = Math.max(rig, q.right); } }
    if (top > bot) continue;
    const lh = cs.lineHeight === "normal" ? null : parseFloat(cs.lineHeight);
    const al = { center: "center", right: "right", end: "right", justify: "left" }[cs.textAlign] || "left";
    caixas.push({ x: rc.left + pl, w: rc.width - pl - pr, y: top, h: bot - top, tx0: lef, tx1: rig, al, lh,
                  px: parseFloat(cs.fontSize), runs: uteis, nome: (el.className && typeof el.className === "string" ? el.className : el.tagName).slice(0, 40) });
    ocultar.push(...nos);
  }
  for (const n of ocultar) { const s = document.createElement("span");
    s.style.cssText = "color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important";
    n.parentNode.insertBefore(s, n); s.appendChild(n); }
  return caixas;
}

(async () => {
  const IMG = path.join(__dirname, ".img_editavel"); fs.rmSync(IMG, { recursive: true, force: true }); fs.mkdirSync(IMG);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.title = "SEEDS — Defesa de TCC"; pres.author = "Bruno Manuel Olmedo Chávez";
  pres.theme = { headFontFace: "Georgia", bodyFontFace: "Manrope" };
  pres.defineSlideMaster({ title: "SLIDE", background: { color: "FFFFFF" }, objects: [] });
  const fontes = new Set();
  let secAtual = -1;
  for (const d of deck) {
    const n = +d.n, sec = +d.secao;
    await pg.goto("file://" + path.join(R, d.html)); await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate((k) => { const e = document.querySelector(".pn"); if (e) e.textContent = String(k); }, n);
    await pg.waitForTimeout(150);
    const caixas = await pg.evaluate(extrair);
    await pg.waitForTimeout(50);
    const fundo = path.join(IMG, `s${String(n).padStart(2, "0")}.png`);
    await pg.screenshot({ path: fundo });
    const titSec = SEC_EXTRA[sec] || (sec ? `${String(sec).padStart(2, "0")} · ${SEC[sec - 1]}` : "Abertura");
    if (sec !== secAtual) { pres.addSection({ title: titSec }); secAtual = sec; }
    const s = pres.addSlide({ masterName: "SLIDE", sectionTitle: titSec });
    s.addImage({ path: fundo, x: 0, y: 0, w: 13.333, h: 7.5, objectName: `Fundo ${n}`, altText: `Slide ${n}: ${d.titulo}` });
    caixas.forEach((c, k) => {
      const textos = [];
      for (const r of c.runs) {
        if (r.br) { if (textos.length) textos[textos.length - 1].options.breakLine = true; continue; }
        const f = FONTE[r.f] || r.f; fontes.add(f);
        const o = { fontFace: f, fontSize: Math.round(r.px / 2 * 10) / 10, bold: r.b, italic: r.i, color: r.c };
        if (r.va === "sub") o.subscript = true; if (r.va === "super") o.superscript = true;
        if (r.ls) o.charSpacing = r.ls / 2;
        textos.push({ text: r.t, options: o });
      }
      // folga de largura (as fontes do PowerPoint podem medir um pouco mais) sem deslocar o alinhamento
      const extra = Math.max(6, c.w * 0.03);
      let x = c.x, w = c.w + extra;
      if (c.al === "left" && c.tx0 > c.x + 1) { w -= c.tx0 - c.x; x = c.tx0; }   // marcadores/amostras antes do texto
      if (c.al === "right") x -= extra; else if (c.al === "center") x -= extra / 2;
      const linhas = c.lh ? Math.max(1, Math.round(c.h / c.lh)) : 1;
      const o = { x: P(x), y: P(c.y), w: P(w), h: P(Math.max(c.h, c.px * 1.2)), margin: 0, align: c.al, valign: "top",
                  fit: "none", wrap: true, isTextBox: true, objectName: `Texto ${k + 1}` };
      if (c.lh) { o.lineSpacing = c.lh / 2; o.y = P(c.y - Math.max(0, (c.lh - c.px * 1.2) / 2)); o.h = P(Math.max(c.h, linhas * c.lh)); }
      // uma linha só: sem quebra automática (negrito 700 no PowerPoint × 600 no navegador pode alargar um pouco)
      const umaLinha = !c.runs.some((r) => r.br) && c.h < (c.lh || c.px * 1.2) * 1.5;
      if (umaLinha) o.wrap = false;
      s.addText(textos, o);
    });
    s.addNotes(d.notas || d.titulo);
    console.log(n, caixas.length, "caixas");
  }
  await b.close();
  await pres.writeFile({ fileName: path.join(__dirname, SAIDA) });
  fs.rmSync(IMG, { recursive: true, force: true });
  console.log("ok", SAIDA, "fontes:", [...fontes].join(", "));
})();
