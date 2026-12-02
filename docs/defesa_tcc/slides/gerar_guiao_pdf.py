"""PDF de leitura do guião (A4): para cada slide, a imagem do slide e, abaixo, a fala e o apoio.

Uso (de slides/):  PYTHONDONTWRITEBYTECODE=1 python3 gerar_guiao_pdf.py <pasta_temporaria>
Requer pptx/SEEDS_Defesa_humano_M.pdf (para as imagens) e pptx/deck_humano_M.json (títulos e ordem).
Saída: pptx/SEEDS_Guiao_Defesa.pdf
"""
import html
import json
import os
import re
import subprocess
import sys

import guiao as GU

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, ".."))
TMP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "_guiao_tmp"))
os.makedirs(TMP, exist_ok=True)

deck = json.load(open(os.path.join(RAIZ, "pptx", "deck_humano_M.json"), encoding="utf-8"))
SEC = {0: "Abertura", 1: "01 · Contexto e objetivos", 2: "02 · Fundamentação teórica", 3: "03 · Desenvolvimento do SEEDS",
       4: "04 · Estudos de caso", 5: "05 · Demonstração do SEEDS", 6: "06 · Resultados", 7: "07 · Conclusões e trabalhos futuros",
       8: "Apêndice"}

# imagens dos slides a partir do PDF do deck
pdf = os.path.join(RAIZ, "pptx", "SEEDS_Defesa_humano_M.pdf")
if not os.path.exists(os.path.join(TMP, f"s-{len(deck):02d}.jpg")):
    subprocess.run(["pdftoppm", "-r", "72", "-jpeg", "-jpegopt", "quality=88", pdf, os.path.join(TMP, "s")], check=True)
img = {int(re.search(r"s-0*(\d+)\.jpg", f).group(1)): os.path.join(TMP, f) for f in os.listdir(TMP) if re.match(r"s-\d+\.jpg", f)}


def tit(t):
    t = t.replace("Demonstração do SEEDS — acesso ao aplicativo", "Demonstração do SEEDS")
    if t.startswith("Resultados — "):
        t = t[len("Resultados — "):]
        t = t[0].upper() + t[1:]
    return t


def esc(t):
    t = html.escape(t)
    t = t.replace("[clique]", '<span class="clk">▶ clique</span>')
    t = re.sub(r"\[([a-zà-ú«][^\]]*)\]", r'<span class="cue">\1</span>', t)   # gestos; citações [n] ficam como estão
    return t


def fala_html(t):
    return "".join(f"<p>{esc(p.strip())}</p>" for p in t.split("\n\n") if p.strip())


def mmss(s):
    return f"{s // 60}:{s % 60:02d}"


# cronograma (relógio acumulado: momento em que cada slide começa)
relogio, inicio = 0, {}
for x in deck:
    n = int(x["n"])
    inicio[n] = relogio
    if n <= 39:
        relogio += GU.tempo_s(GU.G[n]["tempo"])
TOTAL = relogio

CSS = """
@page { size: A4; margin: 13mm 14mm 14mm 14mm; }
:root { --navy:#14213D; --teal:#1F7A6D; --cinza:#5B6675; --linha:#DCE3E2; --laranja:#C0532F; }
* { box-sizing: border-box; }
body { margin:0; font-family: Manrope, sans-serif; color:#2D3748; font-size:10.2pt; line-height:1.5; }
h1,h2,h3 { font-family: Gelasio, serif; color: var(--navy); margin:0; }
.pag { break-before: page; }
.capa h1 { font-size: 30pt; margin-top: 36mm; line-height:1.15; }
.capa .sub { font-size: 13pt; color: var(--teal); font-weight:700; margin-top: 6mm; }
.capa .meta { margin-top: 10mm; color: var(--cinza); font-size: 10.5pt; line-height:1.7; }
.leg { margin-top: 12mm; border-top: 1px solid var(--linha); padding-top: 5mm; font-size: 9.6pt; }
.leg b { color: var(--navy); }
table.cr { width:100%; border-collapse: collapse; font-size: 9.2pt; margin-top: 4mm; }
table.cr th { text-align:left; font-weight:700; color: var(--cinza); border-bottom: 1.5px solid var(--navy); padding: 3px 6px; font-size:8.4pt; }
table.cr td { padding: 3px 6px; border-bottom: 1px solid var(--linha); }
table.cr td.n, table.cr td.t { text-align:right; font-variant-numeric: tabular-nums; white-space: nowrap; }
table.cr tr.sec td { color: var(--teal); font-weight: 700; padding-top: 7px; border-bottom: none; font-size: 8.6pt; }
table.cr tr.demo td { background: #EEF6F4; font-weight:700; color: var(--navy); }
.cab { display:flex; justify-content: space-between; align-items: baseline; border-bottom: 1.5px solid var(--navy); padding-bottom: 2mm; margin-bottom: 3mm; }
.cab .sec { font-size: 8.4pt; color: var(--teal); font-weight:700; letter-spacing: .02em; }
.cab h2 { font-size: 15pt; }
.cab .tm { font-size: 9pt; color: var(--cinza); white-space: nowrap; text-align:right; }
.cab .tm b { color: var(--navy); font-size: 11pt; }
.slide img { width: 100%; display:block; border: 1px solid var(--linha); border-radius: 2px; }
.slide.peq img { width: 46%; }
.fala { margin-top: 4mm; font-size: 11pt; line-height: 1.6; color: #1A2233; }
.fala p { margin: 0 0 2.6mm 0; }
.clk { display:inline-block; font: 800 8.6pt Manrope; color:#fff; background: var(--teal); border-radius: 3px;
       padding: 0 4px; margin-right: 2px; letter-spacing:.02em; }
.anim { margin-top: 2mm; font-size: 9pt; color: var(--cinza); }
.anim b { color: var(--teal); font-size: 8.2pt; letter-spacing:.06em; text-transform: uppercase; margin-right: 2mm; }
.cue { font-style: italic; color: var(--teal); font-size: 9.4pt; }
.cue::before { content: "["; } .cue::after { content: "]"; }
.rot { font-size: 8.2pt; font-weight: 800; color: var(--cinza); letter-spacing: .06em; text-transform: uppercase; margin: 3.5mm 0 1.2mm; }
.apoio { margin-top: 2mm; border-top: 1px solid var(--linha); }
ul.num { margin: 0; padding-left: 4.5mm; font-size: 9.4pt; }
ul.num li { margin-bottom: 1mm; }
.qa { font-size: 9.4pt; margin-bottom: 2mm; break-inside: avoid; }
.qa .q { font-weight: 700; color: var(--navy); }
.qa .a { padding-left: 4mm; border-left: 2px solid var(--linha); margin-top: .6mm; }
ul.at { margin: 0; padding-left: 4.5mm; font-size: 9.4pt; color: var(--laranja); }
.tr { margin-top: 3mm; font-size: 9.6pt; color: var(--navy); }
.tr b { font-size: 8.2pt; color: var(--cinza); letter-spacing:.06em; text-transform: uppercase; margin-right: 2mm; }
.grp { break-inside: avoid; }
.final h2 { font-size: 16pt; margin-bottom: 3mm; }
.final ul { padding-left: 5mm; }
"""


def bloco(x):
    n = int(x["n"])
    g = GU.G[n]
    curto = len(g["fala"].split()) < 18 and not g["numeros"] and not g["perguntas"]
    sec = SEC.get(int(x["secao"]), "")
    if n <= 39:
        k = g["fala"].count("[clique]")
        tm = (f'<b>{g["tempo"]}</b>{" · " + str(k) + (" clique" if k == 1 else " cliques") if k else ""}<br>começa aos {mmss(inicio[n])}' if n != 29
              else f'<b>{g["tempo"]}</b> de demonstração<br>começa aos {mmss(inicio[n])}')
    else:
        tm = "só se perguntarem"
    h = [f'<section class="pag"><div class="cab"><div><div class="sec">{html.escape(sec)}</div>'
         f'<h2>{n} · {html.escape(tit(x["titulo"]))}</h2></div><div class="tm">{tm}</div></div>',
         f'<div class="slide{" peq" if curto else ""}"><img src="file://{img[n]}"></div>',
         f'<div class="rot">Fala</div><div class="fala">{fala_html(g["fala"])}</div>']
    an = GU.animacao(n)
    if an:
        h.append(f'<div class="anim"><b>Animação</b>{esc(" · ".join(an))}</div>')
    if g["numeros"] or g["perguntas"] or g["atencao"]:
        h.append('<div class="apoio">')
        if g["numeros"]:
            rot = "Roteiro e números" if n == 29 else "Números para ter na ponta da língua"
            h.append(f'<div class="grp"><div class="rot">{rot}</div><ul class="num">' + "".join(f"<li>{esc(v)}</li>" for v in g["numeros"]) + "</ul></div>")
        if g["perguntas"]:
            qs = [f'<div class="qa"><div class="q">{esc(q)}</div><div class="a">{esc(a)}</div></div>' for q, a in g["perguntas"]]
            h.append('<div class="grp"><div class="rot">Se perguntarem</div>' + qs[0] + "</div>" + "".join(qs[1:]))
        if g["atencao"]:
            h.append('<div class="grp"><div class="rot">Atenção</div><ul class="at">' + "".join(f"<li>{esc(v)}</li>" for v in g["atencao"]) + "</ul></div>")
        h.append("</div>")
    if g["transicao"]:
        h.append(f'<div class="tr"><b>Transição</b>{esc(g["transicao"])}</div>')
    h.append("</section>")
    return "".join(h)


def capa():
    linhas, ult = [], None
    for x in deck:
        n, sc = int(x["n"]), int(x["secao"])
        if sc != ult:
            linhas.append(f'<tr class="sec"><td colspan="3">{html.escape(SEC.get(sc, ""))}</td></tr>')
            ult = sc
        t = GU.G[n]["tempo"] if n <= 39 else "—"
        cls = ' class="demo"' if n == 29 else ""
        linhas.append(f'<tr{cls}><td class="n">{n}</td><td>{html.escape(tit(x["titulo"]))}</td>'
                      f'<td class="t">{t}{"" if n > 39 else " · aos " + mmss(inicio[n])}</td></tr>')
    fala_min = sum(GU.tempo_s(GU.G[n]["tempo"]) for n in GU.G if n <= 39 and n != 29)
    return (f'<section class="capa"><h1>Guião da defesa</h1>'
            f'<div class="sub">SEEDS: Desenvolvimento e Avaliação de um Simulador Modular Expansível com Gerenciamento '
            f'Energético Hierárquico Baseado em MILP–MPC</div>'
            f'<div class="meta">Bruno Manuel Olmedo Chávez · Engenharia de Energia · ILATIT/UNILA<br>'
            f'Defesa de TCC · Foz do Iguaçu, 9 de dezembro de 2026<br>'
            f'Fala: {mmss(fala_min)} · demonstração: 6:00 · total: {mmss(TOTAL)} (limite de 30:00)</div>'
            f'<div class="leg"><b>Como ler.</b> Cada página traz o slide e, embaixo, a <b>fala</b> (o que dizer, em voz alta), '
            f'os <b>números</b> que convém saber de cor, as <b>perguntas</b> prováveis da banca com uma resposta curta, os pontos de '
            f'<b>atenção</b> e a <b>transição</b> para o slide seguinte. <span class="cue">Entre colchetes</span>: gesto ou indicação '
            f'no slide; <span class="clk">▶ clique</span> marca o momento de avançar a animação. Os tempos supõem fala calma (≈ 138 palavras por minuto). Os slides 40 a 45 (apêndice) só entram se a banca '
            f'perguntar.</div></section>'
            f'<section class="pag"><h2>Cronograma</h2><table class="cr"><tr><th>Nº</th><th>Slide</th><th>Tempo · início</th></tr>'
            + "".join(linhas) + "</table></section>")


def final():
    q = "".join(f'<div class="qa"><div class="q">{esc(a)}</div><div class="a">{esc(b)}</div></div>' for a, b in GU.GERAIS)
    lim = "".join(f"<li>{esc(v)}</li>" for v in GU.LIMITACOES)
    return (f'<section class="pag final"><h2>Perguntas gerais da banca</h2>{q}</section>'
            f'<section class="pag final"><h2>Limitações declaradas no artigo</h2>'
            f'<p>Diga-as com tranquilidade: estão no artigo e protegem as conclusões.</p><ul class="num" style="font-size:10.5pt">{lim}</ul>'
            f'<div class="rot" style="margin-top:8mm">Pendências fora do deck</div><ul class="at">'
            f'<li>Corrigir no artigo: «500 pontos de validação» → 402 (valor registrado na rodada).</li>'
            f'<li>Fonte do slide 5: a figura corresponde à Fig. 3.16 (p. 98) do livro do ONS; o slide ainda diz «Fig. 3.15».</li>'
            f'<li>Antes de entrar na sala: abrir o aplicativo uma vez, deixar a aba pronta e ter o PDF do deck à mão (plano B).</li>'
            f'</ul></section>')


doc = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
       f'<link rel="stylesheet" href="file://{os.path.join(RAIZ, "capa", "assets", "fonts.css")}">'
       f'<style>{CSS}</style></head><body>{capa()}' + "".join(bloco(x) for x in deck) + final() + "</body></html>")
out_html = os.path.join(TMP, "guiao.html")
open(out_html, "w", encoding="utf-8").write(doc)

js = os.path.join(TMP, "imprimir.js")
open(js, "w").write(
    "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
    f"await p.goto('file://{out_html}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);"
    f"await p.pdf({{path:'{os.path.join(RAIZ, 'pptx', 'SEEDS_Guiao_Defesa.pdf')}',format:'A4',printBackground:true,"
    "margin:{top:'13mm',bottom:'14mm',left:'14mm',right:'14mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',"
    "footerTemplate:'<div style=\"font:8px Helvetica;color:#7B8794;width:100%;text-align:center\">Guião da defesa · "
    "<span class=pageNumber></span>/<span class=totalPages></span></div>'});await b.close();console.log('ok')})();")
npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
subprocess.run(["node", js], check=True, env={**os.environ, "NODE_PATH": npm_root})
print("total", mmss(TOTAL))
