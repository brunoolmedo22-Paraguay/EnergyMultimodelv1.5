// PPTX SECCIONADO (para animar): cada slide é decomposto em objetos independentes do PowerPoint.
//  • texto HTML e SVG simples → caixas de texto nativas (editáveis);
//  • caixas/cartões com fundo sólido, bordas, linhas, retângulos e círculos do SVG → formas nativas;
//  • cada figura, gráfico, equação, ícone, seta ou série de barras → imagem PNG própria, com fundo transparente;
//  • o que sobra (fundo do slide, marcadores de lista, sombras) → imagem de fundo.
// A ordem dos objetos segue a ordem de pintura do HTML, então «Animações → Painel de seleção» mostra as peças na ordem.
// Uso: DECK=deck_humano_M.json SAIDA=SEEDS_Defesa_seccionado.pptx NODE_PATH=<playwright>:<pptxgenjs> node exportar_nativo.js
const { chromium } = require("playwright");
const pptxgen = require("pptxgenjs");
const path = require("path"); const fs = require("fs");
const R = path.join(__dirname, "..");
const DECK = process.env.DECK || "deck_humano_M.json", SAIDA = process.env.SAIDA || "SEEDS_Defesa_seccionado.pptx";
const SO = process.env.SO ? new Set(process.env.SO.split(",").map(Number)) : null;
const deck = JSON.parse(fs.readFileSync(path.join(__dirname, DECK), "utf8"));
const SEC = ["Contexto e objetivos", "Fundamentação teórica", "Desenvolvimento do SEEDS", "Estudos de caso",
             "Demonstração do SEEDS", "Resultados", "Conclusões e trabalhos futuros"];
const SEC_EXTRA = { 8: "Apêndice" };
const FONTE = { Gelasio: "Georgia" };           // Gelasio é métrico-compatível com Georgia
const P = (px) => px / 144;                      // 1920 px = 13,333 pol.

// ───────────────────────────────────────────── decomposição (roda no navegador)
function decompor() {
  const itens = []; let uid = 0; const ocultar = [];
  const AREA = 1920 * 1080;
  const cor = (c) => {
    if (!c || c === "none" || c === "transparent") return null;
    const m = c.match(/[\d.]+/g); if (!m || c.startsWith("url")) return null;
    const a = m.length > 3 ? +m[3] : 1; if (a === 0) return null;
    return { c: m.slice(0, 3).map((v) => Math.round(+v).toString(16).padStart(2, "0")).join("").toUpperCase(), a };
  };
  const bx = (el) => { const q = el.getBoundingClientRect(); return { x: q.left, y: q.top, w: q.width, h: q.height }; };
  const marca = (el) => { const id = "u" + uid++; el.setAttribute("data-u", id); return id; };
  const visivel = (el) => { const cs = getComputedStyle(el); return cs.display !== "none" && cs.visibility !== "hidden" && +cs.opacity > 0; };
  const rodado = (el) => { const m = el.getScreenCTM && el.getScreenCTM(); return m && (Math.abs(m.b) > 1e-3 || Math.abs(m.c) > 1e-3); };
  const escala = (el) => { const m = el.getScreenCTM && el.getScreenCTM(); return m ? Math.hypot(m.a, m.b) : 1; };
  const inline = (el) => getComputedStyle(el).display === "inline";

  function imagem(els, own) {
    const qs = els.map(bx).filter((q) => q.w > 0.5 || q.h > 0.5); if (!qs.length) return;
    const x0 = Math.min(...qs.map((q) => q.x)), y0 = Math.min(...qs.map((q) => q.y));
    const x1 = Math.max(...qs.map((q) => q.x + q.w)), y1 = Math.max(...qs.map((q) => q.y + q.h));
    const id = "u" + uid++;
    for (const e of els) e.setAttribute(own ? "data-own" : "data-u", id);
    let pad = 3;
    for (const e of els) { const cs = getComputedStyle(e); pad = Math.max(pad, (parseFloat(cs.strokeWidth) || 0) * escala(e) + 3);
      if (e.querySelector && e.querySelector("[filter], [marker-end], [marker-start]") || e.hasAttribute("filter") || e.hasAttribute("marker-end")) pad = Math.max(pad, 14); }
    itens.push({ tipo: "img", id, own: !!own, x: x0, y: y0, w: x1 - x0, h: y1 - y0, pad });
  }

  // texto HTML: mesma regra do exportador editável
  function texto(el) {
    if (el.tagName === "BR" || inline(el)) return;
    const cs = getComputedStyle(el);
    if (cs.transform !== "none") { const m = cs.transform.match(/[-\d.e]+/g); if (m && Math.abs(+m[1]) > 1e-3) return; }
    const runs = [], nos = [];
    const percorrer = (pai) => {
      for (const n of pai.childNodes) {
        if (n.nodeType === 3) {
          const p = n.parentElement, s = getComputedStyle(p);
          if (/text/.test(s.webkitBackgroundClip || "") || s.webkitTextFillColor === "rgba(0, 0, 0, 0)") continue;
          let t = n.textContent.replace(/[ \t\n\r]+/g, " "); if (!t) continue;
          if (s.textTransform === "uppercase") t = t.toUpperCase();
          let va = null; for (let q = p; q && q !== el.parentElement; q = q.parentElement) {
            const v = getComputedStyle(q).verticalAlign; if (v === "sub" || v === "super") { va = v; break; } }
          const k = cor(s.color);
          runs.push({ t, f: s.fontFamily.split(",")[0].replace(/["']/g, "").trim(), px: parseFloat(s.fontSize),
                      b: +s.fontWeight >= 600, i: s.fontStyle === "italic", c: k && k.c, va,
                      ls: s.letterSpacing === "normal" ? 0 : parseFloat(s.letterSpacing) });
          nos.push(n);
        } else if (n.nodeType === 1) {
          if (n.tagName === "BR") runs.push({ br: true });
          else if (!n.matches("svg, mjx-container, script, style, img") && inline(n)) percorrer(n);
        }
      }
    };
    percorrer(el);
    let prev = true;
    for (const r of runs) { if (r.br) { prev = true; continue; } if (prev) r.t = r.t.replace(/^ /, ""); prev = / $/.test(r.t) || (prev && !r.t); }
    for (let k = runs.length - 1; k >= 0; k--) { if (runs[k].br) break; runs[k].t = runs[k].t.replace(/ $/, ""); if (runs[k].t) break; }
    const uteis = runs.filter((r) => r.br || (r.t && r.c));
    if (!uteis.some((r) => !r.br && r.t.trim())) return;
    const rc = el.getBoundingClientRect();
    const pl = parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), pr = parseFloat(cs.paddingRight) + parseFloat(cs.borderRightWidth);
    let top = 1e9, bot = -1e9, lef = 1e9;
    for (const n of nos) { const rg = document.createRange(); rg.selectNodeContents(n);
      for (const q of rg.getClientRects()) { if (!q.width) continue; top = Math.min(top, q.top); bot = Math.max(bot, q.bottom); lef = Math.min(lef, q.left); } }
    if (top > bot) return;
    const lh = cs.lineHeight === "normal" ? null : parseFloat(cs.lineHeight);
    const al = { center: "center", right: "right", end: "right", justify: "left" }[cs.textAlign] || "left";
    itens.push({ tipo: "txt", x: rc.left + pl, w: rc.width - pl - pr, y: top, h: bot - top, tx0: lef, al, lh, px: parseFloat(cs.fontSize), runs: uteis });
    ocultar.push(...nos);
  }

  // caixa HTML com fundo e/ou bordas → forma nativa
  function formaHTML(el) {
    const cs = getComputedStyle(el), q = bx(el);
    if (q.w * q.h > 0.85 * AREA || q.w < 2 || q.h < 2) return;
    const op = +cs.opacity;
    if (cs.backgroundImage !== "none") { imagem([el], true); return; }
    const bg = cor(cs.backgroundColor);
    const lados = ["Top", "Right", "Bottom", "Left"].map((s) => {
      const w = parseFloat(cs[`border${s}Width`]), k = cor(cs[`border${s}Color`]);
      return w > 0 && cs[`border${s}Style`] !== "none" && k ? { w, k, dash: /dash|dot/.test(cs[`border${s}Style`]) } : null; });
    const iguais = lados.every((l) => l && l.w === lados[0].w && l.k.c === lados[0].k.c);
    if (!bg && !lados.some(Boolean)) return;
    el.setAttribute("data-hs", "1");
    let rad = parseFloat(cs.borderTopLeftRadius) || 0; if (/%/.test(cs.borderTopLeftRadius)) rad = Math.min(q.w, q.h) * rad / 100;
    if (bg || iguais) {
      itens.push({ tipo: "forma", f: rad > 1 ? (rad >= Math.min(q.w, q.h) / 2 - 0.5 ? "oval" : "rrect") : "rect", ...q, rad,
                   fill: bg ? { c: bg.c, a: bg.a * op } : null,
                   ln: iguais ? { c: lados[0].k.c, a: lados[0].k.a * op, w: lados[0].w, dash: lados[0].dash, inset: true } : null });
    }
    if (!iguais) lados.forEach((l, i) => {
      if (!l) return;
      const h = l.w / 2, p = [[q.x, q.y + h, q.x + q.w, q.y + h], [q.x + q.w - h, q.y, q.x + q.w - h, q.y + q.h],
                              [q.x, q.y + q.h - h, q.x + q.w, q.y + q.h - h], [q.x + h, q.y, q.x + h, q.y + q.h]][i];
      itens.push({ tipo: "linha", x1: p[0], y1: p[1], x2: p[2], y2: p[3], c: l.k.c, a: l.k.a * op, w: l.w, dash: l.dash });
    });
  }

  // primitivas SVG → forma nativa (true) ou nada (false)
  function nativo(k) {
    const tag = k.tagName.toLowerCase(), cs = getComputedStyle(k);
    if (!["rect", "circle", "ellipse", "line", "text"].includes(tag) || rodado(k)) return false;
    if (cs.filter !== "none" || k.hasAttribute("filter") || k.hasAttribute("clip-path") || k.hasAttribute("mask")) return false;
    const op = +cs.opacity, sc = escala(k);
    const fill = cs.fill && !cs.fill.startsWith("url") ? cor(cs.fill) : (cs.fill === "none" ? null : undefined);
    const stroke = cs.stroke && !cs.stroke.startsWith("url") ? cor(cs.stroke) : (cs.stroke === "none" ? null : undefined);
    if (fill === undefined || stroke === undefined) return false;                 // gradiente/padrão → imagem
    const sw = (parseFloat(cs.strokeWidth) || 0) * sc;
    const da = cs.strokeDasharray && cs.strokeDasharray !== "none" ? cs.strokeDasharray.split(/[ ,]+/).map(parseFloat) : null;
    const dash = da ? (da[0] <= 2.5 ? "sysDot" : "dash") : null;
    const fo = +cs.fillOpacity, so = +cs.strokeOpacity;
    if (tag === "line") {
      if (!stroke || sw <= 0) { marca(k); return true; }
      const m = k.getScreenCTM(), sv = k.ownerSVGElement, p1 = sv.createSVGPoint(), p2 = sv.createSVGPoint();
      p1.x = +k.getAttribute("x1") || 0; p1.y = +k.getAttribute("y1") || 0; p2.x = +k.getAttribute("x2") || 0; p2.y = +k.getAttribute("y2") || 0;
      const a = p1.matrixTransform(m), b = p2.matrixTransform(m);
      marca(k);
      itens.push({ tipo: "linha", x1: a.x, y1: a.y, x2: b.x, y2: b.y, c: stroke.c, a: stroke.a * so * op, w: sw, dash,
                   ini: cs.markerStart !== "none" && !!cs.markerStart, fim: cs.markerEnd !== "none" && !!cs.markerEnd });
      return true;
    }
    if (tag === "text") {
      if (k.children.length || !fill) return false;
      const q = bx(k); const t = k.textContent.replace(/\s+/g, " ").trim(); if (!t || q.w < 1) { marca(k); return true; }
      const anc = cs.textAnchor, px = parseFloat(cs.fontSize) * sc;
      marca(k);
      itens.push({ tipo: "txt", svg: true, x: q.x, w: q.w, y: q.y, h: q.h, tx0: q.x, al: anc === "middle" ? "center" : anc === "end" ? "right" : "left",
                   lh: null, px, runs: [{ t, f: cs.fontFamily.split(",")[0].replace(/["']/g, "").trim(), px, b: +cs.fontWeight >= 600,
                   i: cs.fontStyle === "italic", c: fill.c, ls: 0, a: fill.a * fo * op }] });
      return true;
    }
    const q = bx(k);
    if (q.w * q.h > 0.85 * AREA) return true;                                     // fundo do slide: fica no resíduo
    if (!fill && (!stroke || sw <= 0)) { marca(k); return true; }
    let rad = 0, f = "rect";
    if (tag === "rect") { rad = (parseFloat(k.getAttribute("rx") || k.getAttribute("ry")) || 0) * sc; if (rad > 0.5) f = "rrect";
      if (rad >= Math.min(q.w, q.h) / 2 - 0.5 && rad > 0.5) f = "oval"; }
    else f = "oval";
    marca(k);
    itens.push({ tipo: "forma", f, ...q, rad, fill: fill ? { c: fill.c, a: fill.a * fo * op } : null,
                 ln: stroke && sw > 0 ? { c: stroke.c, a: stroke.a * so * op, w: sw, dash } : null });
    return true;
  }

  const IGNORA = new Set(["defs", "title", "desc", "style", "metadata", "clippath", "mask", "marker", "lineargradient",
                          "radialgradient", "pattern", "filter", "symbol", "script"]);
  function visSvg(k) { const cs = getComputedStyle(k); if (cs.display === "none" || cs.visibility === "hidden" || +cs.opacity === 0) return false;
    const q = k.getBoundingClientRect(); return q.width > 0 || q.height > 0; }
  function atomico(k) {
    const tag = k.tagName.toLowerCase(), cs = getComputedStyle(k);
    if (k.hasAttribute("clip-path") || k.hasAttribute("mask") || k.hasAttribute("filter") || cs.filter !== "none" || +cs.opacity < 0.999) return true;
    if (tag === "svg" && (k.getAttribute("role") === "img" || k.querySelector("[data-mml-node]"))) return true;   // equação
    if (k.querySelector("foreignObject")) return true;
    return k.querySelectorAll("*").length > 2500;
  }
  function svgEl(k) {
    const tag = k.tagName.toLowerCase();
    if (IGNORA.has(tag) || !visSvg(k)) return;
    if (tag === "g" || tag === "svg" || tag === "a") { if (atomico(k)) imagem([k]); else conteiner(k); return; }
    if (!nativo(k)) imagem([k]);
  }
  function conteiner(c) {
    const filhos = [...c.children].filter((k) => !IGNORA.has(k.tagName.toLowerCase()) && visSvg(k));
    if (filhos.length <= 40) { filhos.forEach(svgEl); return; }
    // muitas peças pequenas seguidas (barras, marcas, ticks) → uma imagem por sequência
    let seq = [], sb = null;
    const fecha = () => { if (seq.length >= 4) imagem(seq); else seq.forEach(svgEl); seq = []; sb = null; };
    for (const k of filhos) {
      const q = k.getBoundingClientRect(), tag = k.tagName.toLowerCase();
      const peq = q.width * q.height < 2500 && !(tag === "g" && k.children.length > 3);
      if (!peq) { fecha(); svgEl(k); continue; }
      const G = 70;                                    // só junta peças vizinhas (sem pontes entre colunas)
      if (sb && (q.left > sb.r + G || q.right < sb.l - G || q.top > sb.b + G || q.bottom < sb.t - G)) fecha();
      seq.push(k);
      sb = sb ? { l: Math.min(sb.l, q.left), r: Math.max(sb.r, q.right), t: Math.min(sb.t, q.top), b: Math.max(sb.b, q.bottom) }
              : { l: q.left, r: q.right, t: q.top, b: q.bottom };
    }
    fecha();
  }

  function html(el) {
    if (!(el instanceof Element)) return;
    const tag = el.tagName.toLowerCase();
    if (["script", "style", "br", "head", "link", "meta"].includes(tag)) return;
    if (!visivel(el)) return;
    if (tag === "img") { imagem([el]); return; }
    if (tag === "mjx-container") { imagem([el]); return; }
    if (el instanceof SVGSVGElement) {
      const q = bx(el);
      if (atomico(el)) imagem([el]); else conteiner(el);
      return;
    }
    if (el !== document.body) formaHTML(el);
    if (tag === "li" && getComputedStyle(el).display === "list-item" && getComputedStyle(el).listStyleType !== "none") {
      const rg = document.createRange(); rg.selectNodeContents(el);
      const r0 = [...rg.getClientRects()].find((q) => q.width > 0);
      if (r0) {
        const fs = parseFloat(getComputedStyle(el).fontSize), id = "u" + uid++;
        el.setAttribute("data-mk", id);
        itens.push({ tipo: "img", id, mk: true, x: r0.left - 1.3 * fs, y: r0.top, w: 1.3 * fs - 1, h: r0.height, pad: 1 });
      }
    }
    texto(el);
    for (const c of el.children) html(c);
  }
  html(document.body);
  for (const n of ocultar) { const s = document.createElement("span");
    s.style.cssText = "color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important";
    n.parentNode.insertBefore(s, n); s.appendChild(n); }
  // estilo de captura (desligado até ser usado)
  const st = document.createElement("style"); st.id = "cap-estilo"; st.media = "not all";
  st.textContent = `html,body{background:transparent!important}
    body *{visibility:hidden!important;animation:none!important}
    [data-cap],[data-cap] *{visibility:visible!important}
    [data-cap-own]{visibility:visible!important}
    [data-mkcap]{visibility:visible!important} [data-mkcap] *{visibility:hidden!important}
    defs,defs *,clipPath,clipPath *,mask,mask *,marker,marker *,pattern,pattern *,symbol,symbol *,
    linearGradient,linearGradient *,radialGradient,radialGradient *,filter,filter *{visibility:visible!important}`;
  document.head.appendChild(st);
  return itens;
}

// ───────────────────────────────────────────── montagem do PPTX
const hexA = (o) => (o && o.a < 0.999 ? Math.round((1 - Math.max(0, o.a)) * 100) : 0);

(async () => {
  const IMG = path.join(__dirname, ".img_nativo"); fs.rmSync(IMG, { recursive: true, force: true }); fs.mkdirSync(IMG);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.title = "SEEDS — Defesa de TCC"; pres.author = "Bruno Manuel Olmedo Chávez";
  pres.theme = { headFontFace: "Georgia", bodyFontFace: "Manrope" };
  pres.defineSlideMaster({ title: "SLIDE", background: { color: "FFFFFF" }, objects: [] });
  const fontes = new Set(); let secAtual = -1; const resumo = [];
  for (const d of deck) {
    const n = +d.n, sec = +d.secao;
    if (SO && !SO.has(n)) continue;
    await pg.goto("file://" + path.join(R, d.html)); await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate((k) => { const e = document.querySelector(".pn"); if (e) e.textContent = String(k); }, n);
    await pg.waitForTimeout(150);
    const itens = await pg.evaluate(decompor);
    const nn = String(n).padStart(2, "0");
    // capturas: cada imagem sozinha, com fundo transparente
    await pg.evaluate(() => { document.getElementById("cap-estilo").media = "all"; });
    let k = 0;
    for (const it of itens) {
      if (it.tipo !== "img") continue;
      const x = Math.max(0, it.x - it.pad), y = Math.max(0, it.y - it.pad);
      const w = Math.min(1920, it.x + it.w + it.pad) - x, h = Math.min(1080, it.y + it.h + it.pad) - y;
      if (w < 1 || h < 1) { it.skip = true; continue; }
      await pg.evaluate(([id, own, mk]) => {
        if (mk) { const e = document.querySelector(`[data-mk="${id}"]`); if (e) e.setAttribute("data-mkcap", "1"); return; }
        for (const e of document.querySelectorAll(own ? `[data-own="${id}"]` : `[data-u="${id}"]`))
          e.setAttribute(own ? "data-cap-own" : "data-cap", "1"); }, [it.id, it.own, !!it.mk]);
      it.arq = path.join(IMG, `s${nn}_${String(++k).padStart(3, "0")}.png`);
      it.box = { x, y, w, h };
      await pg.screenshot({ path: it.arq, clip: { x, y, width: w, height: h }, omitBackground: true });
      await pg.evaluate(() => { for (const e of document.querySelectorAll("[data-cap],[data-cap-own],[data-mkcap]")) { e.removeAttribute("data-cap"); e.removeAttribute("data-cap-own"); e.removeAttribute("data-mkcap"); } });
    }
    // resíduo: fundo do slide sem as peças exportadas
    await pg.evaluate(() => {
      document.getElementById("cap-estilo").media = "not all";
      const st = document.createElement("style");
      st.textContent = `defs *,clipPath *,mask *,marker *,pattern *,symbol *{visibility:visible!important}
        [data-u]{visibility:hidden!important}
        [data-hs]{background-color:transparent!important;border-color:transparent!important}
        [data-own]{background-image:none!important;background-color:transparent!important}
        [data-mk]::marker{color:transparent!important}`;
      document.head.appendChild(st);
    });
    await pg.waitForTimeout(30);
    const fundo = path.join(IMG, `s${nn}_000_fundo.png`);
    await pg.screenshot({ path: fundo });

    require("child_process").execFileSync("python3", [path.join(__dirname, "sangrar_png.py"), IMG, `s${nn}_`]);
    const titSec = SEC_EXTRA[sec] || (sec ? `${String(sec).padStart(2, "0")} · ${SEC[sec - 1]}` : "Abertura");
    if (sec !== secAtual) { pres.addSection({ title: titSec }); secAtual = sec; }
    const s = pres.addSlide({ masterName: "SLIDE", sectionTitle: titSec });
    s.addImage({ path: fundo, x: 0, y: 0, w: 13.333, h: 7.5, objectName: "Fundo", altText: `Slide ${n}: ${d.titulo}` });
    const cont = { img: 0, forma: 0, linha: 0, txt: 0 };
    for (const it of itens) {
      if (it.tipo === "img") {
        if (it.skip) continue;
        cont.img++;
        s.addImage({ path: it.arq, x: P(it.box.x), y: P(it.box.y), w: P(it.box.w), h: P(it.box.h), objectName: `Imagem ${cont.img}` });
      } else if (it.tipo === "forma") {
        cont.forma++;
        const sh = it.f === "oval" ? pres.shapes.OVAL : it.f === "rrect" ? pres.shapes.ROUNDED_RECTANGLE : pres.shapes.RECTANGLE;
        const o = { x: P(it.x), y: P(it.y), w: P(it.w), h: P(it.h), objectName: `Forma ${cont.forma}` };
        if (it.f === "rrect") o.rectRadius = P(Math.min(it.rad, Math.min(it.w, it.h) / 2));
        o.fill = it.fill ? { color: it.fill.c, transparency: hexA(it.fill) } : { color: "FFFFFF", transparency: 100 };
        if (it.ln) { o.line = { color: it.ln.c, width: Math.max(0.25, it.ln.w / 2), transparency: hexA(it.ln) };
          if (it.ln.dash) o.line.dashType = it.ln.dash === true ? "dash" : it.ln.dash; }
        s.addShape(sh, o);
      } else if (it.tipo === "linha") {
        cont.linha++;
        const x = Math.min(it.x1, it.x2), y = Math.min(it.y1, it.y2), w = Math.abs(it.x2 - it.x1), h = Math.abs(it.y2 - it.y1);
        const o = { x: P(x), y: P(y), w: P(w), h: P(h), objectName: `Linha ${cont.linha}`,
                    line: { color: it.c, width: Math.max(0.25, it.w / 2), transparency: hexA(it) } };
        if ((it.x2 - it.x1) * (it.y2 - it.y1) < 0) o.flipV = true;
        if (it.dash) o.line.dashType = it.dash === true ? "dash" : it.dash;
        // pontas de seta: o sentido segue x1→x2 quando a linha é «normalizada» (x1 ≤ x2)
        const inv = it.x2 < it.x1 || (it.x2 === it.x1 && it.y2 < it.y1);
        if (it.fim) o.line[inv ? "beginArrowType" : "endArrowType"] = "triangle";
        if (it.ini) o.line[inv ? "endArrowType" : "beginArrowType"] = "triangle";
        s.addShape(pres.shapes.LINE, o);
      } else if (it.tipo === "txt") {
        cont.txt++;
        const textos = [];
        for (const r of it.runs) {
          if (r.br) { if (textos.length) textos[textos.length - 1].options.breakLine = true; continue; }
          const f = FONTE[r.f] || r.f; fontes.add(f);
          const o = { fontFace: f, fontSize: Math.round(r.px / 2 * 10) / 10, bold: r.b, italic: r.i, color: r.c };
          if (r.va === "sub") o.subscript = true; if (r.va === "super") o.superscript = true;
          if (r.ls) o.charSpacing = r.ls / 2;
          if (r.a !== undefined && r.a < 0.999) o.transparency = Math.round((1 - r.a) * 100);
          textos.push({ text: r.t, options: o });
        }
        const extra = Math.max(6, it.w * 0.03);
        let x = it.x, w = it.w + extra;
        if (it.al === "left" && it.tx0 > it.x + 1) { w -= it.tx0 - it.x; x = it.tx0; }
        if (it.al === "right") x -= extra; else if (it.al === "center") x -= extra / 2;
        const linhas = it.lh ? Math.max(1, Math.round(it.h / it.lh)) : 1;
        const o = { x: P(x), y: P(it.y), w: P(w), h: P(Math.max(it.h, it.px * 1.2)), margin: 0, align: it.al, valign: "top",
                    fit: "none", wrap: true, isTextBox: true, objectName: `Texto ${cont.txt}` };
        if (it.lh) { o.lineSpacing = it.lh / 2; o.y = P(it.y - Math.max(0, (it.lh - it.px * 1.2) / 2)); o.h = P(Math.max(it.h, linhas * it.lh)); }
        if (it.svg || (!it.runs.some((r) => r.br) && it.h < (it.lh || it.px * 1.2) * 1.5)) o.wrap = false;
        s.addText(textos, o);
      }
    }
    s.addNotes(d.notas || d.titulo);
    resumo.push(`${n}: ${cont.txt} textos, ${cont.forma} formas, ${cont.linha} linhas, ${cont.img} imagens`);
    console.log(resumo[resumo.length - 1]);
  }
  await b.close();
  await pres.writeFile({ fileName: path.join(__dirname, SAIDA) });
  fs.rmSync(IMG, { recursive: true, force: true });
  console.log("ok", SAIDA, "fontes:", [...fontes].join(", "));
})();
