"""Deck «humano», segunda rodada: duas propostas a partir da B (o Bruno escolheu a B; «humano não significa feio»).
Sem quadros nas equações nem nos gráficos, alinhamento numa grade única, espaçamento que ocupa a altura útil do slide, letra maior.
  B1 — grade editorial: texto alinhado à esquerda, colunas com a mesma medianiz (80 px), filetes finos entre blocos.
  B2 — centrado e arejado: equações e figuras centradas como protagonistas; texto em colunas embaixo.
Área útil: x 110–1810, y 176–912. Mesmo conteúdo da versão aprovada; slides 1, 2, 16, 18, 20, 21, 23, 29 e 38 intocados;
31–33 e 34 seguem a B. Saída: slides/HB1_NN.html, HB2_NN.html; pptx/deck_humano_B1.json, deck_humano_B2.json."""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_humano as H
from gerar_humano import div, ul, salvar, SEC, SEC_COR, LIT, LACUNA, OG, OBJ, PITCH, FRASE, FUTUROS
from gerar_slide16 import NAVY, TEAL, BAT, PEM, T, SOLAR, REDE, WIND

D = os.path.dirname(os.path.abspath(__file__))
HAIR = "#DCE3E2"
X0, X1, Y0, Y1 = 110, 1810, 176, 912
W = X1 - X0
H.CSSH += """
.h2{font:700 32px/1.2 "Gelasio",Georgia,serif;color:#14213D}
.h3{font:700 27px/1.25 "Gelasio",Georgia,serif;color:#14213D}
.tx{font:500 27px/1.5 "Manrope";color:#2D3748}
.sm{font:500 23px/1.45 "Manrope";color:#4A5568}
"""


def hr(x1, x2, y):
    return f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{HAIR}" stroke-width="2"/>'


def vr(x, y1, y2):
    return f'<line x1="{x}" x2="{x}" y1="{y1}" y2="{y2}" stroke="{HAIR}" stroke-width="2"/>'


def topo(x, y, w, cor):
    return f'<line x1="{x}" x2="{x+w}" y1="{y}" y2="{y}" stroke="{cor}" stroke-width="5"/>'


def eqd(svg, x, y, w, h, px, al="center", num=None):
    n = f'<span style="position:absolute;right:0;top:0;font:600 17px Manrope;color:#9AA5B1">{num}</span>' if num else ""
    return div(x, y, w, h, svg + n, "eq", f"font-size:{px}px;justify-content:{al}")


# ===================================================================== separadores
def separador(v, n, sec):
    cor, nome = SEC_COR[sec], SEC[sec]
    if v == "B1":
        h = div(X0, 434, W, None, f'<span style="color:{cor};margin-right:48px">{sec+1:02d}</span>{nome}', "",
                "font:700 100px/1.1 Gelasio,serif;color:#14213D;white-space:nowrap")
    else:
        h = (div(X0, 330, W, None, f"{sec+1:02d}", "", f"font:700 120px/1 Gelasio,serif;color:{cor};text-align:center")
             + div(X0, 480, W, None, nome, "", "font:700 100px/1.1 Gelasio,serif;color:#14213D;text-align:center"))
    return salvar(v, n, "", "", h, "")


# ===================================================================== 4 · Contexto
def s04(v):
    import gerar_slide3_v3 as G3
    s, h = "", ""
    fn = 72 if v == "B1" else 86
    lcoe = ('<div class="h3" style="margin-bottom:14px">Redução do custo nivelado da energia (LCOE), 2010–2024 [1]</div>'
            f'<div style="display:flex;gap:48px"><div><div style="font:700 {fn}px/1 Gelasio,serif;color:{SOLAR};white-space:nowrap">−90&nbsp;%</div>'
            '<div class="sm" style="margin-top:6px">solar fotovoltaica</div></div>'
            f'<div><div style="font:700 {fn}px/1 Gelasio,serif;color:{WIND};white-space:nowrap">−70&nbsp;%</div><div class="sm" style="margin-top:6px">eólica terrestre</div></div></div>')
    gt = '<div class="h3">Eólica + solar: de 0,5&nbsp;% a 26,4&nbsp;% da geração do Brasil [3]</div>'
    gc = (f'<div class="sm" style="margin-top:10px">Geração anual em TWh (<b style="color:{WIND}">eólica</b> e <b style="color:{SOLAR}">solar</b>). '
          'Em 2025, 60&nbsp;% da geração solar já ocorre junto à carga [3].</div>')
    pts = ul(["<b>Pequenas cargas alimentadas por várias fontes:</b> residências e comércios [3], edificações [4], localidades isoladas [5] e embarcações [6].",
              "Várias fontes no mesmo sistema <b>exigem coordenação</b>."], 28, 28)
    if v == "B1":
        h += div(X0, Y0, 1040, None, gt + f'<div style="margin-top:14px">{G3.grafico_es(1040, 560)}</div>' + gc)
        s += vr(1230, Y0 + 8, Y1)
        h += div(1290, Y0, 520, None, lcoe)
        s += hr(1290, X1, 470)
        h += div(1290, 510, 520, None, pts, "tx")
    else:
        h += div(X0, Y0, 820, None, lcoe)
        h += div(990, Y0 + 4, 820, None, pts, "tx")
        s += hr(X0, X1, 420)
        h += div(X0, 450, W, None, gt + f'<div style="margin-top:10px">{G3.grafico_es(W, 380)}</div>' + gc)
    return salvar(v, 4, "Contexto", s, h, "Fonte: [1] IRENA (2025); [3] EPE (2026); [4] Yamashita et al. (2021); [5] Morais et al. (2010); [6] Kopka et al. (2026).")


# ===================================================================== 5 · Decisões com consequências futuras
def s05(v):
    import gerar_slide4_v6 as G4
    from gerar_slide4_v3 import AGUA
    s, h = "", ""
    ag = "No SIN, turbinar hoje é barato, mas pode exigir térmicas amanhã. O despacho busca o equilíbrio entre o custo de agora e o custo futuro."
    cad = (f'<div style="font:800 28px Manrope;margin:26px 0 10px"><span style="color:#0E4F86">NEWAVE</span> → '
           f'<span style="color:#2C6FB0">DECOMP</span> → <span style="color:{AGUA}">DESSEM</span></div>'
           '<div class="sm">Os modelos de horizonte maior entregam aos menores o valor da água guardada [8–11].</div>')
    col = [("Bateria", "A energia usada agora pode faltar na ponta, quando a tarifa é maior."),
           ("Célula a combustível", "Ligá-la obriga a mantê-la ligada por um tempo mínimo."),
           ("O objetivo depende do sistema", "Conectada, reduzir o custo; isolada, garantir a demanda.")]
    gx, gw = (760, 1050) if v == "B1" else (X0, 1060)
    tx = X0 if v == "B1" else 1250
    s += G4.grafico(gx, Y0, gw, 440, eixo=False, fs=24)
    h += div(gx + 30, Y0 + 400, gw - 60, None, '<span>← usar a água agora</span><span>guardar para depois →</span>', "",
             "display:flex;justify-content:space-between;font:700 22px Manrope;color:#14213D")
    h += div(tx, Y0, 560, None, '<div class="h2" style="margin-bottom:14px">Conceito de valor da água</div>' + ag + cad, "tx")
    s += hr(X0, X1, 650)
    h += div(X0, 674, W, None, "Na microrrede, o mesmo dilema", "h2")
    cw = (W - 2 * 80) / 3
    for i, (t, d) in enumerate(col):
        x = X0 + i * (cw + 80)
        h += div(x, 736, cw, None, f'<div class="h3" style="margin-bottom:8px">{t}</div>{d}', "tx", "font-size:25px")
    return salvar(v, 5, "Decisões com consequências futuras", s, h,
                  "Fonte: curvas adaptadas de ONS, <i>O Planejamento da Operação Energética no SIN</i> (2020), Fig. 3.15; [8–11] cadeia de modelos do CEPEL; [7, 14] microrredes.",
                  G4.DEFS.replace("<defs>", "").replace("</defs>", ""))


# ===================================================================== 6 · Trabalhos relacionados
def s06(v):
    s, h = "", ""
    linhas = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in LIT)
    linhas += '<tr class="eu"><td>SEEDS (este trabalho)</td><td>MILP–MPC hierárquico</td><td>valor futuro a cada janela</td><td>variável</td></tr>'
    st = "font-size:25px" if v == "B1" else "font-size:24px"
    tab = (f'<table class="tb" style="{st}"><tr><th>Trabalho</th><th>Gerenciamento</th><th>Energia no fim da janela</th><th>Composição</th></tr>{linhas}</table>')
    tab = tab.replace("<td>", '<td style="padding:13px 14px">').replace('<td style="padding:13px 14px"><b>', '<td style="padding:13px 14px"><b>')
    if v == "B1":
        h += div(X0, Y0, W, None, tab)
        h += div(X0, 742, W, None, f'<b style="color:#1F7A6D">A lacuna:</b> {LACUNA[len("<b>Lacuna:</b> "):]}', "tx", "font-size:29px;line-height:1.45")
    else:
        h += div(X0, Y0, 1140, None, tab)
        s += vr(1310, Y0 + 8, Y1)
        h += div(1370, 300, 440, None, '<div class="h2" style="color:#1F7A6D;margin-bottom:18px">A lacuna</div>'
                 + LACUNA[len("<b>Lacuna:</b> "):].replace("não se", "Não se"), "tx", "font-size:29px;line-height:1.5")
    return salvar(v, 6, "Trabalhos relacionados", s, h,
                  "Fonte: elaborado pelo autor a partir de [6], [17], [20–22], [27], [31] e da documentação de PyPSA, oemof, Calliope e ETHOS.FINE.")


# ===================================================================== 7 · Objetivos
def s07(v):
    s, h = "", ""
    if v == "B1":
        h += div(X0, Y0, W, None, '<div class="h2" style="color:#1F7A6D;margin-bottom:12px">Objetivo geral</div>'
                 f'<div style="font:600 34px/1.45 Manrope;color:#14213D">{OG}</div>')
        s += hr(X0, X1, 432)
        h += div(X0, 462, W, None, "Objetivos específicos", "h2", "color:#1F7A6D")
        cw = (W - 80) / 2
        for i, o in enumerate(OBJ):
            x, y = X0 + (i % 2) * (cw + 80), 530 + (i // 2) * 190
            h += div(x, y, 120, None, f"{i+1:02d}", "", "font:700 60px/1 Gelasio,serif;color:#1F7A6D")
            h += div(x + 120, y + 4, cw - 120, None, o, "tx", "font-size:29px;color:#14213D")
    else:
        h += div(X0, Y0, W, None, "Um mesmo gerenciamento energético consegue operar microrredes de composições diferentes, considerando o "
                 "valor futuro da energia armazenada?", "", "font:italic 500 30px/1.45 Gelasio,serif;color:#4A5568;text-align:center")
        s += hr(760, 1160, 300)
        cw = (W - 120) / 2
        h += div(X0, 340, cw, None, '<div class="h2" style="margin-bottom:16px">Objetivo geral</div>'
                 f'<div style="font:500 30px/1.5 Manrope;color:#14213D">{OG}</div>')
        s += vr(X0 + cw + 60, 348, Y1)
        lista = "<ol style='margin:0;padding-left:44px'>" + "".join(f"<li style='margin-bottom:26px;padding-left:10px'>{o}</li>" for o in OBJ) + "</ol>"
        h += div(X0 + cw + 120, 340, cw, None, '<div class="h2" style="margin-bottom:16px">Objetivos específicos</div>' + lista,
                 "", "font:500 29px/1.45 Manrope;color:#14213D")
    return salvar(v, 7, "Objetivos", s, h, "")


# ===================================================================== 8 · O SEEDS
def s08(v):
    s, h = "", ""
    if v == "B1":
        h += '<img src="../capa/assets/seeds.png" style="position:absolute;left:110px;top:180px;width:460px">'
        h += div(660, 196, 1150, None, FRASE, "", "font:700 40px/1.35 Gelasio,serif;color:#14213D")
        s += hr(X0, X1, 400)
        cw = (W - 80) / 2
        for i, (q, r) in enumerate(PITCH):
            x, y = X0 + (i % 2) * (cw + 80), 440 + (i // 2) * 240
            h += div(x, y, cw, None, f'<div class="h2" style="color:#1F7A6D;margin-bottom:10px">{q}</div>{r}', "tx", "font-size:28px")
    else:
        h += '<img src="../capa/assets/seeds.png" style="position:absolute;left:660px;top:176px;width:600px">'
        h += div(X0 + 150, 380, W - 300, None, FRASE, "", "font:700 38px/1.4 Gelasio,serif;color:#14213D;text-align:center")
        cw = (W - 3 * 60) / 4
        s += hr(X0, X1, 560)
        for i, (q, r) in enumerate(PITCH):
            x = X0 + i * (cw + 60)
            if i:
                s += vr(x - 30, 600, Y1)
            h += div(x, 600, cw, None, f'<div class="h2" style="color:#1F7A6D;margin-bottom:12px;font-size:30px">{q}</div>{r}', "tx", "font-size:25px")
    return salvar(v, 8, "O SEEDS", s, h, "")


# ===================================================================== 10–11 · Modelagem (sem quadros)
def _vars(G, k, size=23):
    cel = "".join(f"<span style='white-space:nowrap'>{G.SVG[f'i_{k}{i}']}</span><span>{d} <b style='color:#7B8794'>[{u}]</b></span>"
                  for i, (_, d, u) in enumerate(G.VARS[k]))
    return (f"<div style='display:grid;grid-template-columns:auto 1fr;column-gap:16px;row-gap:9px;align-items:baseline;"
            f"font:500 {size}px/1.3 Manrope;color:#2D3748'>{cel}</div>")


def _rec(G, v, r, x, w, h_eq, eqpx, figura="", yv=None, wv=None):
    k, icn, cor, nome, modelo, ref, entra, sai, _ = r
    al = "flex-start" if v == "B1" else "center"
    s, h = "", ""
    ctr = 'text-align:center' if v != 'B1' else ''
    cti = f';color:{cor}' if v == 'M' else ''                 # mix final: título na cor do recurso
    h += div(x, Y0, w, None, nome, "h2", f"font-size:34px;{ctr}{cti}")
    h += div(x, Y0 + 50, w, None, f"{modelo}, {ref.replace(' · ', '; ')}", "sm", f"font-size:22px;{ctr}")
    ye = Y0 + 150
    h += eqd(G.SVG[k], x, ye, w, h_eq, eqpx, al, G.NUM[k])
    s += figura
    h += div(x, yv or ye + h_eq + 30, wv or w, None, _vars(G, k))
    h += div(x, 856, w, None, f"{entra} → <b style='color:{cor}'>{sai}</b>", "sm", f"font-size:21px;{ctr}")
    return s, h


def s10(v):
    import gerar_slide8_v2 as G
    s, h = "", ""
    w, gap = 500, 100
    xs = [X0 + i * (w + gap) for i in range(3)]
    for i, r in enumerate(G.RES[:3]):
        if r[0] == "eol":
            a, b = _rec(G, v, r, xs[i], w, 110, 30, figura=G.curva_eolica(xs[i] + 50, 470, w - 110, 170, r[2]), yv=730)
        elif r[0] == "pem":
            a, b = _rec(G, v, r, xs[i], w, 140, 24)
        else:
            a, b = _rec(G, v, r, xs[i], w, 210, 27)
        s += a; h += b
        if i:
            s += vr(xs[i] - gap / 2, Y0 + 10, Y1 - 10)
    return salvar(v, 10, "Modelagem dos recursos energéticos", s, h,
                  "Fonte: [33] Ross (1976); [35] Altıntaş e Ertan (2024); [36] Chavez et al. (2026). Curva eólica ilustrativa.")


def s11(v):
    import gerar_slide8_v2 as G
    s, h = "", ""
    w, gap = 800, 100
    for i, r in enumerate(G.RES[3:]):
        x = X0 + i * (w + gap)
        esq = (G.esquema_bateria if r[0] == "bat" else G.esquema_rede)(x + 460, 470, w - 470, 320, r[2])
        a, b = _rec(G, v, r, x, w, 150, 29 if r[0] == "bat" else 31, figura=esq, wv=430)
        s += a; h += b
        if i:
            s += vr(x - gap / 2, Y0 + 10, Y1 - 10)
    return salvar(v, 11, "Modelagem dos recursos energéticos", s, h, "Fonte: [17] Parisio, Rikos e Glielmo (2014); [34] EPRI.",
                  '<linearGradient id="gbv8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6DB527"/><stop offset=".55" stop-color="#1E8A72"/><stop offset="1" stop-color="#0072BA"/></linearGradient>')


# ===================================================================== 12 · MILP
def s12(v):
    import gerar_slide12_v2 as G
    s, h = "", ""
    if v == "B1":
        h += eqd(G.SVG["e9"], X0, Y0, 1300, 200, 42, "flex-start", None)
        s += G.legenda(1480, 230) + T(X1, 196, "eq. 9", 17, 600, "#9AA5B1", anchor="end")
    else:
        h += eqd(G.SVG["e9"], X0, Y0, W - 300, 220, 44, "center")
        s += G.legenda(1520, 250) + T(X1, 196, "eq. 9", 17, 600, "#9AA5B1", anchor="end")
    s += hr(X0, X1, 440)
    x, y0, w = X0, 480, 760
    h += div(x, y0, w, None, "Exemplo: a célula a combustível", "h2")
    lx0, lx1, ly = x + 20, x + w - 80, y0 + 170
    px = lambda p: lx0 + (lx1 - lx0) * p / 55
    s += f'<line x1="{lx0}" x2="{lx1}" y1="{ly}" y2="{ly}" stroke="#C9D3DD" stroke-width="3"/>'
    s += f'<line x1="{px(10)}" x2="{px(50)}" y1="{ly}" y2="{ly}" stroke="{G.CT}" stroke-width="14" stroke-linecap="round"/>'
    s += f'<circle cx="{px(0)}" cy="{ly}" r="12" fill="{G.BN}"/>'
    for p in (0, 10, 50):
        s += T(px(p), ly + 46, f"{p}", 24, 700, NAVY, anchor="middle")
    s += T(lx1 + 12, ly + 46, "kW", 22, 600, "#7B8794")
    s += T(px(0), ly - 28, "desligada", 22, 700, G.BN, anchor="middle") + T(px(30), ly - 28, "em operação", 22, 700, G.CT, anchor="middle")
    h += eqd(G.SVG["set"], x, y0 + 262, w, 60, 25, "flex-start")
    h += div(x, y0 + 342, w, None, "O conjunto tem um buraco: não é convexo. A programação linear não o representa; uma binária <b>u</b> sim.", "tx", "font-size:25px")
    s += vr(960, 470, Y1)
    h += div(1020, y0, 790, None, '<div class="h2" style="margin-bottom:18px">Por que MILP?</div>' + ul([
        "<b>Decisões discretas:</b> ligar ou não a célula, como no exemplo ao lado.",
        "<b>Contínuas e discretas juntas:</b> quanto (potência, energia armazenada) e sim ou não (ligada, carrega ou descarrega, importa ou exporta) num único problema.",
        "<b>Prática do setor:</b> a programação diária do SIN (DESSEM, ONS) é um MILP [10]; em microrredes, o mesmo tipo de formulação é aplicado ao despacho [17]."],
        25, 18), "tx")
    return salvar(v, 12, "Programação linear inteira mista (MILP)", s, h,
                  "Fonte: eq. 9 do artigo; [10] Santos et al. (2020); [17] Parisio, Rikos e Glielmo (2014). PEMFC de 10 a 50 kW: Tabela 6.3.")


# ===================================================================== 13 · O MILP da microrrede
def s13(v):
    import gerar_slide12_v2 as G
    s, h = "", ""
    al = "flex-start" if v == "B1" else "center"
    h += eqd(G.SVG["e11"], X0, Y0 - 6, W, 80, 40, al, "eq. 11") + eqd(G.SVG["ren"], X0, Y0 + 74, W, 48, 26, al)
    rec = [(SOLAR, "Solar", "i_fv", "potência disponível (dado)"), (WIND, "Eólica", "i_eol", "potência disponível (dado)"),
           (BAT, "Bateria", "i_bat", "carga ou descarga"), (PEM, "Célula a combustível", "i_pem", "estado, partida e parada"),
           (REDE, "Rede (PCC)", "i_pcc", "importa ou exporta"), (NAVY, "Demanda", "i_dem", "dado da previsão")]
    cw = W / 6
    s += hr(X0, X1, 316)
    for i, (cor, nome, tx, sub) in enumerate(rec):
        x = X0 + i * cw
        if i:
            s += vr(x, 340, 540)
        s += topo(x + 24, 342, cw - 48, cor) if v == "B2" else ""
        h += div(x, 362, cw, None, nome, "h3", "text-align:center;font-size:26px")
        h += eqd(G.SVG[tx], x + 8, 410, cw - 16, 70, 30)
        h += div(x + 12, 490, cw - 24, None, sub, "sm", "text-align:center;font-size:21px")
    s += hr(X0, X1, 580)
    h += div(X0, 606, 780, None, "O que se minimiza", "h2") + eqd(G.SVG["e10"], X0, 660, 800, 230, 29, al)
    s += vr(960, 600, Y1)
    h += div(1020, 606, 790, None, "As binárias ligam as restrições", "h2")
    for j, k in enumerate(("e12", "e13a", "e13b")):
        h += eqd(G.SVG[k], 1020, 676 + j * 74, 790, 64, 28, "flex-start")
    s += f'<rect x="1440" y="92" width="24" height="24" rx="4" fill="{G.CT}"/>' + T(1474, 112, "contínua", 22, 700, NAVY)
    s += f'<rect x="1620" y="92" width="24" height="24" rx="4" fill="{G.BN}"/>' + T(1654, 112, "binária", 22, 700, NAVY)
    return salvar(v, 13, "O MILP da microrrede", s, h,
                  "Fonte: eq. 10–13 do artigo (Seção 4.1). P<sub>ren</sub> é a renovável aproveitada; a diferença para a disponível é vertimento.")


# ===================================================================== 14 · MPC
def s14(v):
    import gerar_slide14 as G
    s, h = "", ""
    al = "flex-start" if v == "B1" else "center"
    h += eqd(G.SVG["e15"], X0, Y0 - 6, W, 180, 33, al, "eq. 15")
    s += hr(X0, X1, 392)
    h += div(X0, 420, 760, None, "Como funciona", "h2")
    s += G.janelas(190, 482, 54, 40, N=8, m=1, linhas=5, gap=14)
    h += div(X0, 846, 840, None, "Resolve <b>N</b> intervalos, aplica os <b>m</b> primeiros, atualiza o estado <b>x̂<sub>k</sub></b> e repete. "
             "Na CT-046: N = 8 (2 h de 15 min) e m = 1.", "tx", "font-size:22px")
    s += vr(980, 416, Y1)
    xr = 1040
    h += div(xr, 420, 770, None, '<div class="h2" style="margin-bottom:12px">Por que MPC?</div>' + ul([
        "O futuro chega por <b>previsões</b>, revistas a cada nova informação.",
        "A <b>realimentação</b> do estado corrige o previsto pelo realizado.",
        "Cada janela é um <b>MILP</b>, com as mesmas restrições e decisões discretas."], 24, 10), "tx")
    s += hr(xr, X1, 680)
    h += div(xr, 700, 380, None, '<div class="h3" style="margin-bottom:8px">O limite: a janela acaba</div>'
             "Sem custo terminal, a otimização tende a <b>esgotar a energia armazenada</b>. <i>V<sub>f</sub></i> é a peça que falta.",
             "tx", "font-size:23px")
    s += G.miopia(xr + 420, 746, 350, 140)
    return salvar(v, 14, "Controle preditivo baseado em modelo (MPC)", s, h,
                  "Fonte: eq. 15 do artigo (Seções 4.2–4.3); [7, 14] previsões; [16] Rawlings, Mayne e Diehl; [17–19] MPC em microrredes. Trajetórias esquemáticas.")


# ===================================================================== 15 · Valor futuro
def s15(v):
    import gerar_slide15 as G
    s, h = "", ""
    if v == "B1":
        h += eqd(G.SVG["e17"], X0, Y0, 1120, 160, 38, "flex-start", "eq. 17")
        h += eqd(G.SVG["e16"], 1300, Y0 + 20, 510, 120, 24, "flex-end", "eq. 16")
    else:
        h += eqd(G.SVG["e17"], X0, Y0, W, 160, 40, "center", "eq. 17")
    s += hr(X0, X1, 370)
    cw = (W - 2 * 80) / 3
    xs = [X0 + i * (cw + 80) for i in range(3)]
    h += div(xs[0], 398, cw, None, '<div class="h2" style="margin-bottom:14px">Por que valor futuro?</div>'
             "O MPC só enxerga <b>N intervalos</b>; o que vem depois precisa entrar como custo. Pela relação de Bellman"
             + (" (eq. 16)" if v == "B1" else "") + ", decidir bem é somar o custo de agora ao <i>custo de continuar</i>. Se esse custo for exato, "
             "a janela reproduz o <b>ótimo do horizonte completo</b>.", "tx", "font-size:25px")
    if v == "B2":
        h += eqd(G.SVG["e16"], xs[0], 800, cw, 90, 21, "flex-start")
    h += div(xs[1], 398, cw, None, "Quanto vale o kWh guardado", "h2")
    s += G.eixo(xs[1] + 10, xs[1] + cw - 10, 470, 720) + G.curva_convexa(xs[1] + 10, xs[1] + cw - 10, 470, 720, e0=.40, fs=21)
    h += eqd(G.SVG["e18"], xs[1], 776, cw, 56, 32)
    h += div(xs[1], 840, cw, None, "Em R$/kWh: o <b>valor da água</b> da energia armazenada.", "sm", "text-align:center")
    h += div(xs[2], 398, cw, None, "Por que não os duais do MILP", "h2")
    s += G.eixo(xs[2] + 10, xs[2] + cw - 10, 470, 700) + G.curva_nconvexa(xs[2] + 10, xs[2] + cw - 10, 470, 700)
    h += div(xs[2], 770, cw, None, "Com decisões inteiras, <i>V</i> pode ser <b>não convexa</b> ou descontínua: a derivada pode não existir e o dual não é preço.", "tx", "font-size:23px")
    s += vr(xs[1] - 40, 396, Y1) + vr(xs[2] - 40, 396, Y1)
    return salvar(v, 15, "Coordenação hierárquica e valor futuro", s, h,
                  "Fonte: eq. 16–18 do artigo (Seção 4.4); [16] Rawlings, Mayne e Diehl; [6] aproximações da função de continuação; [8, 11] valor da água. Curvas esquemáticas.")


# ===================================================================== 19 · Representação energética comum
def s19(v):
    import gerar_slide19 as G
    s, h = "", ""
    cw = (W - 4 * 50) / 5
    for i, (k, icn, c, nome, como, det, g) in enumerate(G.REC):
        x = X0 + i * (cw + 50)
        if v == "B2":
            s += topo(x, Y0, cw, c if k != "dem" else NAVY)
        elif i:
            s += vr(x - 25, Y0, 712)
        h += div(x, Y0 + 34, cw, None, nome, "h2", "font-size:34px")
        h += div(x, Y0 + 104, cw, None, "Entra no MILP como", "sm", "font-size:22px")
        h += div(x, Y0 + 142, cw, None, como, "", f"font:700 32px/1.25 Gelasio,serif;color:{c if k != 'dem' else NAVY}")
        h += div(x, Y0 + 290, cw, None, det, "tx", "font-size:27px")
    s += hr(X0, X1, 740)
    h += div(X0, 768, W, None, "<b>Comum a todos:</b> barramento equivalente único; kW líquidos com uma convenção de sinais; potências médias por intervalo e "
             "energias nas fronteiras; a mesma malha de tempo; a não linearidade resolvida <b>antes</b> do MILP.", "tx", "font-size:27px")
    return salvar(v, 19, "Representação energética comum", s, h, "Fonte: Seção 5.2 do artigo; eq. 4 (bateria).")


# ===================================================================== 24/26 · Dados de entrada
def s_entradas(v, chave, n):
    import gerar_slide24_27 as G
    import gerar_slide24_27_v2 as G2
    from gerar_slide24_25 import DEFS as DEFS24
    c = G.CASOS[chave]
    s, h = "", ""
    h += div(X0, Y0 - 12, 1200, None, c["nota"].replace(" · ", ", "), "sm")
    a, b = G.entradas(c, X0, 250, 1150, 650)
    s += a; h += b
    s += vr(1310, Y0, Y1)
    y = Y0
    for nome, prov, cor, num, sub in G2.DESTAQUE[chave]:
        traco = "dashed" if cor == G.TEMP else "solid"
        h += div(1360, y, 450, None,
                 f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="lb" style="font-size:24px">'
                 f'<span style="display:inline-block;width:30px;border-top:5px {traco} {cor};vertical-align:middle;margin-right:12px"></span>{nome}</span>'
                 f'<span style="font:600 19px Manrope;color:#1F7A6D">{prov}</span></div>'
                 f'<div style="font:700 38px/1.2 Gelasio,serif;color:#14213D;margin-top:8px;white-space:nowrap">{G2.NB(num)}</div>'
                 f'<div class="sm" style="font-size:21px">{sub}</div>')
        y += 184
    return salvar(v, n, c["tit_e"], s, h, "Fonte: " + c["ref_e"].replace(" · ", "; ") + ".", DEFS24.replace("<defs>", "").replace("</defs>", ""))


# ===================================================================== 25/27 · Configuração
def s_config(v, chave, n):
    import gerar_slide24_27 as G
    import gerar_slide24_27_v2 as G2
    c = G.CASOS[chave]
    s, h = "", ""
    nomes = {"grid": "Rede", "sun": "Solar", "bat": "Bateria", "h2": "PEMFC"}
    lin = ""
    for nome, recs, ini, res in G2.CFG[chave]:
        b0 = f"{round(ini[0]*100)}&nbsp;% ({ini[1]}&nbsp;kWh)" if ini else "sem armazenamento"
        rf = res[1].replace("Termina com ", "") if res else "—"
        lin += f"<tr><td><b>{nome}</b></td><td>{' + '.join(nomes[r] for r in recs)}</td><td>{b0}</td><td>{G2.NB(rf)}</td></tr>"
    tab = f'<table class="tb" style="font-size:25px"><tr><th>Caso</th><th>Composição</th><th>Bateria no início</th><th>Reserva final</th></tr>{lin}</table>'
    h += div(X0, Y0 - 6, W, None, tab.replace("<td>", '<td style="padding:7px 14px">'))
    nl = len(G2.CFG[chave])
    yt = Y0 - 6 + 48 + nl * 46 + 12
    h += div(X0, yt, W, None, G2.NOTA[chave], "sm")
    ym = yt + (118 if nl == 4 else 150)
    a, b = G.malha(c, 150, ym, 1620, legenda="cima", k=24 if chave == "ct" else 2)
    s += a; h += b
    y3 = ym + (154 if nl == 4 else 170)
    cw = (W - 2 * 60) / 3
    for i, (g, rows) in enumerate(c["grupos"]):
        cx = X0 + i * (cw + 60)
        t = f'<tr><th colspan="2" style="font:700 24px Gelasio,serif;color:#14213D">{g}</th></tr>' + "".join(
            f"<tr><td style='color:#7B8794;font-size:20px;white-space:nowrap;padding:6px 10px'>{lab}</td><td style='padding:6px 10px'><b>{G2.NB(val)}</b>"
            + (f"<span style='font-size:18px;color:#1F7A6D'> · {prov}</span>" if prov else "") + "</td></tr>" for lab, val, prov in rows)
        t = t.replace("padding:6px 10px", "padding:3px 8px")
        h += div(cx, y3, cw, None, f'<table class="tb" style="font-size:22px">{t}</table>')
    return salvar(v, n, c["tit_c"], s, h, "Fonte: " + c["ref_c"].replace(" · ", "; ") + ".")


# ===================================================================== 36 · Conclusões
def s36(v):
    s, h = "", ""
    centro = "text-align:center;" if v == "B2" else ""
    h += div(X0, Y0, W, None, "Um mesmo gerenciamento energético consegue operar microrredes de composições diferentes, considerando o valor "
             "futuro da energia armazenada?", "", f"font:italic 500 29px/1.45 Gelasio,serif;color:#4A5568;{centro}")
    h += div(X0, 280, W, None, '<span style="font:700 62px Gelasio,serif;color:#1F7A6D">Sim,</span>'
             '<span style="font:700 36px Gelasio,serif;color:#14213D"> dentro do conjunto de recursos que a formulação representa.</span>', "", centro)
    s += hr(X0, X1, 388)
    ind = ul(["A bateria começou a carregar <b>antes de a ponta entrar no horizonte do MPC</b>: o valor futuro indicou que guardar valia a pena.",
              "A economia de <b>32,1&nbsp;%</b> foi a soma dos efeitos da solar e da bateria, sem sinergia adicional.",
              "O plano da primeira decisão coincidiu com o custo realizado no fim do dia (<b>R$&nbsp;0,01</b> de diferença)."], 27, 14)
    emb = ul(["A demanda foi atendida em todos os intervalos, sem conexão com a rede.",
              "Com a bateria carregada, a PEMFC ficou na base (10–20&nbsp;kW) e a bateria absorveu as variações, cumprindo a reserva final.",
              "Com pouca bateria, a PEMFC supriu <b>88&nbsp;%</b> da energia e o consumo de H₂ quase dobrou (<b>1,93&nbsp;×</b>)."], 27, 14)
    cw = (W - 120) / 2
    for i, (t, l, cor) in enumerate((("Na microrrede industrial", ind, REDE), ("Na embarcação", emb, PEM))):
        x = X0 + i * (cw + 120)
        if v == "B2":
            s += topo(x, 420, cw, cor)
        h += div(x, 436, cw, None, f'<div class="h2" style="margin-bottom:14px">{t}</div>' + l, "tx")
    s += vr(X0 + cw + 60, 420, 820) if v == "B1" else ""
    h += div(X0, 852, W, None, '<b style="color:#14213D">Objetivos específicos cumpridos:</b> representação energética comum, EMS hierárquico com valor futuro, '
             'avaliação em dois sistemas distintos e expansibilidade (7 → 217 variáveis, até 5&nbsp;s por decisão).', "sm", centro)
    return salvar(v, 36, "Conclusões", s, h, "Fonte: Seções 7 e 8 do artigo.")


# ===================================================================== 37 · Trabalhos futuros
def s37(v):
    s, h = "", ""
    cw = (W - 4 * 44) / 5
    for k, (cor, t, d, hoje) in enumerate(FUTUROS):
        x = X0 + k * (cw + 44)
        s += topo(x, Y0, cw, cor)
        h += div(x, Y0 + 30, cw, None, t, "", "font:700 33px/1.2 Gelasio,serif;color:#14213D")
        h += div(x, Y0 + 170, cw, None, d, "tx", "font-size:28px")
        s += hr(x, x + cw, 690)
        h += div(x, 714, cw, None, f"<b style='color:{cor}'>Hoje:</b> {hoje}", "tx", "font-size:24px;line-height:1.4")
    return salvar(v, 37, "Trabalhos futuros", s, h, "Fonte: Seções 7.4 e 8 do artigo.")


# ===================================================================== montagem
SEPARADORES = {3: 0, 9: 1, 17: 2, 22: 3, 28: 4, 30: 5, 35: 6}
FUNC = {4: s04, 5: s05, 6: s06, 7: s07, 8: s08, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15, 19: s19,
        24: lambda v: s_entradas(v, "ct", 24), 25: lambda v: s_config(v, "ct", 25),
        26: lambda v: s_entradas(v, "emb", 26), 27: lambda v: s_config(v, "emb", 27),
        31: lambda v: H.s31("B").replace("HB_31", f"H{v}_31"), 36: s36, 37: s37}
DA_B = (31, 32, 33, 34)          # resultados: a versão B (já sem marcas de IA), mesmo arquivo


def montar(v, so=None):
    deck = json.load(open(os.path.join(D, "..", "pptx", "deck.json"), encoding="utf-8"))
    for x in deck:
        n = x["n"]
        if so and n not in so:
            continue
        if n in SEPARADORES:
            x["html"] = separador(v, n, SEPARADORES[n])
        elif n in DA_B:
            x["html"] = f"slides/HB_{n:02d}.html"
        elif n in FUNC:
            x["html"] = FUNC[n](v)
    if not so:
        json.dump(deck, open(os.path.join(D, "..", "pptx", f"deck_humano_{v}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    so = {int(a) for a in sys.argv[2:]} or None
    for v in sys.argv[1].split(",") if len(sys.argv) > 1 else ("B1", "B2"):
        montar(v, so)
    print("ok")
