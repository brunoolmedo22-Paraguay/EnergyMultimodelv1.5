"""Versão «humana» do deck (pedido do professor: «muita cara de IA, muito texto») — duas propostas, A e B.
Auditoria e decisões do Bruno: `AUDITORIA_HUMANIZAR.md` (1/12/2026). Regras: NÃO tirar conteúdo; manter a identidade (cores,
fontes, gráficos); tirar o que denuncia IA: subtítulo do subtítulo, ícone em todo canto, chips, filetes, faixas de resumo, trio de
frases-slogan, cartões numerados, microtexto, travessão em títulos. Slides NÃO tocados: 1, 2, 16, 18, 20, 21, 23, 29, 38.
  A — «Ajuste fino»: mesma disposição dos slides aprovados; painéis planos (cinza muito claro, canto pequeno), sem enfeites.
  B — «Mais solto»: sem painéis; espaço em branco e filetes finos; figuras e equações como imagens coladas (moldura fina).
Saída: slides/H{A,B}_NN.html, montados em pptx/deck_humano_{A,B}.json e exportados por pptx/exportar_pdf.js."""
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_slide16 import CSSM, DEF2, HEAD, NAVY, SLATE, TEAL, LINE, BAT, PEM, T, ic, SOLAR, REDE, FUT, WIND
from gerar_slide8 import rodape

D = os.path.dirname(os.path.abspath(__file__))
INK, CINZA = "#2D3748", "#7B8794"
PAINEL = "#F2F5F4"
CSSH = CSSM + """
.d{position:absolute}
.ref{font:500 16px "Manrope";color:#8A94A0;bottom:122px}
.tx{font:500 26px/1.45 "Manrope";color:#2D3748}
.tx b{font-weight:800;color:#14213D}
.tx i{font-style:normal;color:#C0532F;font-weight:800}
.h2{font:700 30px/1.2 "Gelasio",Georgia,serif;color:#14213D}
.lb{font:700 24px "Manrope";color:#14213D}
ul.bl{margin:0;padding-left:28px}
ul.bl li{margin:0 0 16px 0;padding-left:4px}
ul.bl li::marker{color:#1F7A6D}
.eq{display:flex;align-items:center;justify-content:center;color:#14213D}
.eq svg{overflow:visible}
table.tb{border-collapse:collapse;width:100%;font:500 23px/1.3 "Manrope";color:#2D3748}
table.tb th{font:700 21px "Manrope";color:#7B8794;text-align:left;padding:8px 14px;border-bottom:2px solid #14213D}
table.tb td{padding:10px 14px;border-bottom:1.5px solid #DCE3E2;vertical-align:top}
table.tb td b{color:#14213D}
table.tb tr.eu td{background:#E3F1EE;color:#14213D;font-weight:700}
table.tb.cp td{padding:6px 12px}table.tb.cp th{padding:6px 12px}
table.tb tr.gr td{font:700 20px "Manrope";color:#1F7A6D;padding-top:16px;border-bottom:1.5px solid #DCE3E2}
"""
SHADOW = '<filter id="ps" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#14213D" flood-opacity=".14"/></filter>'
SEC = ["Contexto e objetivos", "Fundamentação teórica", "Desenvolvimento do SEEDS", "Estudos de caso",
       "Demonstração do SEEDS", "Resultados", "Conclusões e trabalhos futuros"]
SEC_COR = ["#5CAC37", "#4AA249", "#37985A", "#258E6B", "#19867E", "#107F92", "#0878A7"]


def div(x, y, w, h, inner, cls="", st=""):
    hh = f"height:{h}px;" if h else ""
    return f'<div class="d {cls}" style="left:{x}px;top:{y}px;width:{w}px;{hh}{st}">{inner}</div>'


def ul(itens, size=26, gap=16):
    return (f'<ul class="bl" style="font-size:{size}px">'
            + "".join(f'<li style="margin-bottom:{gap}px">{t}</li>' for t in itens) + "</ul>")


def painel(v, x, y, w, h):
    """A: painel plano; B: nada (o espaço separa)."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PAINEL}"/>' if v == "A" else ""


def colado(v, x, y, w, h):
    """B: figura/equação «colada» — fundo branco, moldura fina e sombra leve. A: nada."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="#D9DFE3" stroke-width="1.5" filter="url(#ps)"/>'
            if v == "B" else "")


def salvar(v, n, titulo, s, h, fonte, defs_extra=""):
    tit = f'<div class="tt">{titulo}</div>' if titulo else ""
    svg = (f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">'
           f'{DEF2.replace("</defs>", SHADOW + defs_extra + "</defs>")}{s}</svg>')
    ref = f'<div class="ref">{fonte}</div>' if fonte else ""
    nome = f"H{v}_{n:02d}"
    open(os.path.join(D, nome + ".html"), "w", encoding="utf-8").write(HEAD.format(css=CSSH, body=tit + svg + h + ref + rodape(n)))
    return f"slides/{nome}.html"


# ===================================================================== separadores: só número e título
def separador(v, n, sec):
    cor, nome = SEC_COR[sec], SEC[sec]
    if v == "A":
        h = (div(110, 300, 1500, None, f"{sec+1:02d}", "", f"font:700 230px/1 Gelasio,serif;color:{cor}")
             + div(110, 560, 1600, None, nome, "", "font:700 96px/1.1 Gelasio,serif;color:#14213D"))
    else:
        h = div(110, 430, 1700, None, f'<span style="color:{cor};margin-right:46px">{sec+1:02d}</span>{nome}', "",
                "font:700 96px/1.1 Gelasio,serif;color:#14213D;white-space:nowrap")
    return salvar(v, n, "", "", h, "")


# ===================================================================== 4 · Contexto
def s04(v):
    import gerar_slide3_v3 as G3
    s, h = "", ""
    num = (f'<div style="display:flex;gap:56px;align-items:flex-end">'
           f'<div><div style="font:700 72px/1 Gelasio,serif;color:{SOLAR}">−90&nbsp;%</div><div class="tx" style="font-size:22px">solar fotovoltaica</div></div>'
           f'<div><div style="font:700 72px/1 Gelasio,serif;color:{WIND}">−70&nbsp;%</div><div class="tx" style="font-size:22px">eólica terrestre</div></div></div>')
    cab = '<div class="lb" style="margin-bottom:12px">Redução do custo nivelado da energia (LCOE), 2010–2024 [1]</div>'
    graf_tit = '<div class="lb">Eólica + solar: de 0,5&nbsp;% a 26,4&nbsp;% da geração do Brasil [3]</div>'
    graf_cap = ('<div class="tx" style="font-size:21px;color:#4A5568;margin-top:6px">Geração anual em TWh '
                f'(<span style="color:{WIND};font-weight:800">eólica</span> e <span style="color:{SOLAR};font-weight:800">solar</span>). '
                'Em 2025, 60&nbsp;% da geração solar já ocorre junto à carga [3].</div>')
    pontos = ul(["<b>Pequenas cargas alimentadas por várias fontes:</b> residências e comércios [3], edificações [4], "
                 "localidades isoladas [5] e embarcações [6].",
                 "Várias fontes no mesmo sistema <b>exigem coordenação</b>."], 28, 26)
    if v == "A":
        h += div(110, 172, 980, None, cab + num)
        h += div(110, 392, 1000, None, graf_tit + f'<div style="margin-top:8px">{G3.grafico_es(1000, 400)}</div>' + graf_cap)
        s += painel(v, 1170, 172, 640, 740)
        h += div(1210, 210, 570, None, pontos, "tx")
    else:
        h += div(110, 178, 1060, None, graf_tit + f'<div style="margin-top:8px">{G3.grafico_es(1060, 520)}</div>' + graf_cap)
        h += div(1250, 178, 560, None, cab + num)
        s += f'<line x1="1250" x2="1810" y1="418" y2="418" stroke="{LINE}" stroke-width="2"/>'
        h += div(1250, 450, 560, None, pontos, "tx")
    return salvar(v, 4, "Contexto", s, h, "Fonte: [1] IRENA (2025); [3] EPE (2026); [4] Yamashita et al. (2021); [5] Morais et al. (2010); [6] Kopka et al. (2026).")


# ===================================================================== 5 · Decisões com consequências futuras
def s05(v):
    import gerar_slide4_v6 as G4
    from gerar_slide4_v3 import chevrons, AGUA
    s, h = "", ""
    ag = ("No SIN, turbinar hoje é barato, mas pode exigir térmicas amanhã. O despacho busca o equilíbrio entre o custo "
          "de agora e o custo futuro.")
    cad = "Os modelos de horizonte maior entregam aos menores o valor da água guardada [8–11]."
    micro = ul(["<b>Bateria:</b> a energia usada agora pode faltar na ponta, quando a tarifa é maior.",
                "<b>Célula a combustível:</b> ligá-la obriga a mantê-la ligada por um tempo mínimo.",
                "<b>O objetivo depende do sistema:</b> conectada, reduzir o custo; isolada, garantir a demanda."], 24, 12)
    seq = [("NEWAVE", "", 170, "#0E4F86"), ("DECOMP", "", 150, "#2C6FB0"), ("DESSEM", "", 142, AGUA)]
    if v == "A":
        s += painel(v, 110, 168, 1700, 470)
        h += div(150, 196, 470, None, '<div class="h2" style="margin-bottom:12px">Conceito de valor da água</div>' + ag, "tx", "font-size:24px")
        s += chevrons(150, 420, seq, h=44, gap=6)
        h += div(150, 484, 470, None, cad, "tx", "font-size:21px;color:#4A5568")
        s += G4.grafico(650, 186, 1130, 440, eixo=False, fs=22)
        h += div(680, 586, 1080, None, '<span>← usar a água agora</span><span>guardar para depois →</span>', "",
                 "display:flex;justify-content:space-between;font:700 20px Manrope;color:#14213D")
        h += div(110, 672, 1700, None, '<div class="h2" style="margin-bottom:14px">Na microrrede, o mesmo dilema</div>' + micro, "tx")
    else:
        s += colado(v, 760, 172, 1050, 470)
        s += G4.grafico(770, 186, 1030, 420, eixo=False, fs=22)
        h += div(800, 590, 980, None, '<span>← usar a água agora</span><span>guardar para depois →</span>', "",
                 "display:flex;justify-content:space-between;font:700 20px Manrope;color:#14213D")
        h += div(110, 176, 600, None, '<div class="h2" style="margin-bottom:12px">Conceito de valor da água</div>' + ag, "tx", "font-size:25px")
        h += div(110, 430, 600, None, f'<b style="color:#0E4F86">NEWAVE</b> → <b style="color:#2C6FB0">DECOMP</b> → <b style="color:{AGUA}">DESSEM</b>', "tx", "font-size:28px")
        h += div(110, 480, 600, None, cad, "tx", "font-size:23px;color:#4A5568")
        s += f'<line x1="110" x2="1810" y1="672" y2="672" stroke="{LINE}" stroke-width="2"/>'
        h += div(110, 690, 1700, None, '<div class="h2" style="margin-bottom:12px">Na microrrede, o mesmo dilema</div>' + micro, "tx")
    return salvar(v, 5, "Decisões com consequências futuras", s, h,
                  "Fonte: curvas adaptadas de ONS, <i>O Planejamento da Operação Energética no SIN</i> (2020), Fig. 3.15; [8–11] cadeia de modelos do CEPEL; [7, 14] microrredes.",
                  G4.DEFS.replace("<defs>", "").replace("</defs>", ""))


# ===================================================================== 6 · Trabalhos relacionados
LIT = [("Parisio et al. [17]", "MILP–MPC", "sem valor final", "fixa"),
       ("Fan et al. [20]", "MILP–MPC", "limite mínimo fixo", "fixa"),
       ("Vivas et al. [21]", "MILP–MPC", "estado final imposto", "fixa"),
       ("Kopka et al. [6]", "MILP–MPC", "custo predefinido", "fixa"),
       ("Aaslid et al. [22]", "MILP–MPC", "exige convexidade", "fixa"),
       ("HOMER [31], pymgrid [27]", "simulador", "estratégia predefinida", "variável"),
       ("PyPSA, oemof, Calliope, ETHOS.FINE", "planejamento", "foco no planejamento", "variável")]
LACUNA = ("<b>Lacuna:</b> não se identificou uma abordagem que reunisse a <b>composição de diferentes microrredes</b> a partir de modelos "
          "dos equipamentos, sua <b>avaliação operacional sob um mesmo gerenciamento hierárquico</b> e a <b>rastreabilidade</b> entre "
          "configurações, cenários e resultados.")


def s06(v):
    s, h = "", ""
    linhas = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in LIT)
    linhas += '<tr class="eu"><td>SEEDS (este trabalho)</td><td>MILP–MPC hierárquico</td><td>valor futuro a cada janela</td><td>variável</td></tr>'
    tab = (f'<table class="tb"><tr><th>Trabalho</th><th>Gerenciamento</th><th>Energia no fim da janela</th><th>Composição</th></tr>{linhas}</table>')
    if v == "A":
        h += div(110, 168, 1700, None, tab.replace('class="tb"', 'class="tb" style="font-size:25px"'))
        s += f'<rect x="110" y="770" width="1700" height="144" rx="12" fill="#E3F1EE"/>'
        h += div(140, 784, 1640, 116, f"<span>{LACUNA}</span>", "tx", "font-size:27px;display:flex;align-items:center")
    else:
        h += div(110, 168, 1180, None, tab.replace("font:500 23px", "font:500 22px"))
        h += div(1350, 190, 460, None, LACUNA, "tx", "font-size:29px;line-height:1.5")
        s += f'<line x1="1320" x2="1320" y1="180" y2="900" stroke="{TEAL}" stroke-width="3"/>'
    return salvar(v, 6, "Trabalhos relacionados", s, h,
                  "Fonte: elaborado pelo autor a partir de [6], [17], [20–22], [27], [31] e da documentação de PyPSA, oemof, Calliope e ETHOS.FINE.")


# ===================================================================== 7 · Objetivos
OG = ("Apresentar o desenvolvimento do SEEDS e avaliar, por meio de estudos computacionais, sua capacidade de representar diferentes "
      "configurações de microrredes e coordenar o despacho energético sob restrições operacionais.")
OBJ = ["Integrar modelos físicos dos equipamentos em uma representação energética comum.",
       "Integrar um EMS hierárquico MILP–MPC com sinal de valor futuro.",
       "Avaliar em dois sistemas distintos: microrrede industrial e embarcação híbrida.",
       "Verificar a expansibilidade e o desempenho computacional."]


def s07(v):
    s, h = "", ""
    lista = "<ol style='margin:0;padding-left:40px'>" + "".join(f"<li style='margin-bottom:22px;padding-left:8px'>{o}</li>" for o in OBJ) + "</ol>"
    if v == "A":
        h += div(110, 180, 1700, None, '<div class="h2" style="color:#1F7A6D;margin-bottom:10px">Objetivo geral</div>' + OG, "tx", "font-size:31px;color:#14213D")
        h += div(110, 450, 1700, None, '<div class="h2" style="color:#1F7A6D;margin-bottom:18px">Objetivos específicos</div>' + lista, "tx", "font-size:29px;color:#14213D")
    else:
        h += div(110, 176, 1700, None, "<i style='color:#4A5568;font-weight:500'>Um mesmo gerenciamento energético consegue operar microrredes de composições "
                 "diferentes, considerando o valor futuro da energia armazenada?</i>", "tx", "font-size:27px;font-style:italic")
        s += f'<line x1="110" x2="1810" y1="292" y2="292" stroke="{LINE}" stroke-width="2"/>'
        h += div(110, 326, 760, None, '<div class="h2" style="margin-bottom:12px">Objetivo geral</div>' + OG, "tx", "font-size:28px;color:#14213D")
        h += div(960, 326, 850, None, '<div class="h2" style="margin-bottom:16px">Objetivos específicos</div>' + lista, "tx", "font-size:27px;color:#14213D")
    return salvar(v, 7, "Objetivos", s, h, "")


# ===================================================================== 8 · O SEEDS (pitch)
PITCH = [("O que resolve", "Reúne o que a literatura avaliava separado: <b>composição variável</b> e <b>gerenciamento avançado</b>."),
         ("Como", "Modelos físicos dos equipamentos → sistema elétrico → <b>EMS hierárquico MILP–MPC</b> com valor futuro → resultados registrados."),
         ("O que oferece", "Compor sistemas elétricos diferentes, operá-los com o mesmo EMS, <b>comparar e reproduzir</b> resultados."),
         ("Para quem", "Quem <b>pesquisa</b>, <b>ensina</b>, <b>projeta</b> ou <b>opera</b> sistemas elétricos.")]
FRASE = "Uma bancada experimental, no navegador, para compor sistemas elétricos e testar o seu gerenciamento energético."


def s08(v):
    s, h = "", ""
    if v == "A":
        h += '<img src="../capa/assets/seeds.png" style="position:absolute;left:110px;top:172px;width:420px">'
        h += div(600, 180, 1210, None, FRASE, "", "font:700 36px/1.35 Gelasio,serif;color:#14213D")
        for i, (q, r) in enumerate(PITCH):
            x, y = 110 + (i % 2) * 870, 450 + (i // 2) * 230
            h += div(x, y, 830, None, f'<div class="h2" style="color:#1F7A6D;margin-bottom:8px">{q}</div>{r}', "tx", "font-size:26px")
    else:
        h += '<img src="../capa/assets/seeds.png" style="position:absolute;left:110px;top:200px;width:520px">'
        h += div(110, 400, 560, None, FRASE, "", "font:700 34px/1.4 Gelasio,serif;color:#14213D")
        X, y0, dy = 760, 172, 182
        for i, (q, r) in enumerate(PITCH):
            y = y0 + i * dy
            if i:
                s += f'<line x1="{X}" x2="1810" y1="{y}" y2="{y}" stroke="{LINE}" stroke-width="1.5"/>'
            h += div(X, y + 30, 260, None, q, "", "font:700 29px Gelasio,serif;color:#1F7A6D")
            h += div(X + 270, y + 30, 780, None, r, "tx", "font-size:26px")
    return salvar(v, 8, "O SEEDS", s, h, "")


# ===================================================================== 10–11 · Modelagem (equações «coladas»)
def _vars(G, k, size=22, cols=1):
    itens = [f'<span style="display:inline-block;min-width:70px">{G.SVG[f"i_{k}{i}"]}</span> {d} <b style="color:#7B8794">[{u}]</b>'
             for i, (_, d, u) in enumerate(G.VARS[k])]
    if cols == 2:
        meio = (len(itens) + 1) // 2
        col = lambda xs: "".join(f"<div style='margin-bottom:8px'>{t}</div>" for t in xs)
        return f"<div style='display:grid;grid-template-columns:1fr 1fr;column-gap:24px;font:500 {size}px Manrope;color:#2D3748'><div>{col(itens[:meio])}</div><div>{col(itens[meio:])}</div></div>"
    return "".join(f"<div style='font:500 {size}px Manrope;color:#2D3748;margin-bottom:8px'>{t}</div>" for t in itens)


def _rec(G, v, r, x, y, w, h_eq, eqpx, extra_s="", extra_y=None, cols=1, vy=None):
    k, icn, cor, nome, modelo, ref, entra, sai, _ = r
    s, h = "", ""
    h += div(x, y, w, None, f'<span style="color:{cor}">■</span> {nome}', "h2", "font-size:32px")
    h += div(x, y + 46, w, None, f"{modelo}, {ref.replace(' · ', '; ')}", "tx", "font-size:21px;color:#4A5568;line-height:1.3")
    ye = y + 152
    s += colado(v, x - 8, ye - 8, w + 16, h_eq + 16)
    h += div(x, ye, w, h_eq, G.SVG[k] + f'<span style="position:absolute;right:6px;top:2px;font:600 15px Manrope;color:#9AA5B1">{G.NUM[k]}</span>', "eq", f"font-size:{eqpx}px")
    s += extra_s
    yv = vy if vy else ye + h_eq + 26
    h += div(x, yv, w, None, _vars(G, k, cols=cols))
    h += div(x, 846, w, None, f"{entra} → <b style='color:{cor}'>{sai}</b>", "tx", "font-size:21px;color:#4A5568")
    return s, h


def s10(v):
    import gerar_slide8_v2 as G
    s, h = "", ""
    w, gap = 520, 70
    xs = [110 + i * (w + gap) for i in range(3)]
    for i, r in enumerate(G.RES[:3]):
        if r[0] == "eol":
            a, b = _rec(G, v, r, xs[i], 176, w, 110, 28, extra_s=G.curva_eolica(xs[i] + 50, 470, w - 120, 150, r[2]), vy=690)
        elif r[0] == "pem":
            a, b = _rec(G, v, r, xs[i], 176, w, 150, 22)
        else:
            a, b = _rec(G, v, r, xs[i], 176, w, 210, 25)
        s += a; h += b
        if i and v == "A":
            s += f'<line x1="{xs[i]-35}" x2="{xs[i]-35}" y1="186" y2="900" stroke="{LINE}" stroke-width="1.5"/>'
    return salvar(v, 10, "Modelagem dos recursos energéticos", s, h,
                  "Fonte: [33] Ross (1976); [35] Altıntaş e Ertan (2024); [36] Chavez et al. (2026). Curva eólica ilustrativa.")


def s11(v):
    import gerar_slide8_v2 as G
    s, h = "", ""
    w, gap = 820, 60
    for i, r in enumerate(G.RES[3:]):
        x = 110 + i * (w + gap)
        esq = (G.esquema_bateria if r[0] == "bat" else G.esquema_rede)(x + 470, 470, w - 480, 300, r[2])
        a, b = _rec(G, v, r, x, 176, w, 150, 27 if r[0] == "bat" else 29, extra_s=esq)
        s += a; h += b
        if i and v == "A":
            s += f'<line x1="{x-30}" x2="{x-30}" y1="186" y2="900" stroke="{LINE}" stroke-width="1.5"/>'
    h = h.replace("width:820px;\"><div style='font:500 22px", "width:440px;\"><div style='font:500 22px")
    return salvar(v, 11, "Modelagem dos recursos energéticos", s, h, "Fonte: [17] Parisio, Rikos e Glielmo (2014); [34] EPRI.",
                  '<linearGradient id="gbv8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6DB527"/><stop offset=".55" stop-color="#1E8A72"/><stop offset="1" stop-color="#0072BA"/></linearGradient>')


# ===================================================================== 12 · MILP
def s12(v):
    import gerar_slide12_v2 as G
    s, h = "", ""
    s += painel(v, 110, 168, 1700, 230) + colado(v, 110, 168, 1700, 230)
    h += div(140, 180, 1220, 206, G.SVG["e9"], "eq", "font-size:38px")
    s += G.legenda(1440, 246) + T(1770, 200, "eq. 9", 15, 600, "#9AA5B1", anchor="end")
    # exemplo da célula (desligada ou 10–50 kW)
    x, y0, w = 110, 470, 760
    h += div(x, y0, w, None, "Exemplo: a célula a combustível", "h2")
    lx0, lx1, ly = x + 30, x + w - 70, y0 + 150
    px = lambda p: lx0 + (lx1 - lx0) * p / 55
    s += f'<line x1="{lx0}" x2="{lx1}" y1="{ly}" y2="{ly}" stroke="#C9D3DD" stroke-width="3"/>'
    s += f'<line x1="{px(10)}" x2="{px(50)}" y1="{ly}" y2="{ly}" stroke="{G.CT}" stroke-width="12" stroke-linecap="round"/>'
    s += f'<circle cx="{px(0)}" cy="{ly}" r="11" fill="{G.BN}"/>'
    for p in (0, 10, 50):
        s += T(px(p), ly + 42, f"{p}", 22, 700, NAVY, anchor="middle")
    s += T(lx1 + 8, ly + 42, "kW", 20, 600, CINZA)
    s += T(px(0), ly - 26, "desligada", 20, 700, G.BN, anchor="middle") + T(px(30), ly - 26, "em operação", 20, 700, G.CT, anchor="middle")
    h += div(x, y0 + 236, w, 60, G.SVG["set"], "eq", "font-size:23px;justify-content:flex-start")
    h += div(x, y0 + 316, w, None, "O conjunto tem um buraco: não é convexo. A programação linear não o representa; uma binária <b>u</b> sim.", "tx", "font-size:23px")
    # por que MILP
    xr = 980
    if v == "A":
        s += f'<line x1="{xr-50}" x2="{xr-50}" y1="480" y2="900" stroke="{LINE}" stroke-width="1.5"/>'
    h += div(xr, y0, 830, None, '<div class="h2" style="margin-bottom:16px">Por que MILP?</div>' + ul([
        "<b>Decisões discretas:</b> ligar ou não a célula, como no exemplo ao lado.",
        "<b>Contínuas e discretas juntas:</b> quanto (potência de cada fonte, energia armazenada) e sim ou não "
        "(máquina ligada, bateria carrega ou descarrega, rede importa ou exporta) num único problema.",
        "<b>Prática do setor:</b> a programação diária do SIN (DESSEM, usada pelo ONS) é formulada como MILP [10]; em microrredes, "
        "o mesmo tipo de formulação é aplicado ao despacho [17]."], 24, 14), "tx")
    return salvar(v, 12, "Programação linear inteira mista (MILP)", s, h,
                  "Fonte: eq. 9 do artigo; [10] Santos et al. (2020); [17] Parisio, Rikos e Glielmo (2014). PEMFC de 10 a 50 kW: Tabela 6.3.")


# ===================================================================== 13 · O MILP da microrrede
def s13(v):
    import gerar_slide12_v2 as G
    s, h = "", ""
    s += colado(v, 110, 158, 1700, 132)
    h += div(110, 162, 1700, 76, G.SVG["e11"], "eq", "font-size:36px") + div(110, 234, 1700, 44, G.SVG["ren"], "eq", "font-size:24px")
    s += T(1800, 184, "eq. 11", 15, 600, "#9AA5B1", anchor="end")
    rec = [(SOLAR, "Solar", "i_fv", "potência disponível (dado)"), (WIND, "Eólica", "i_eol", "potência disponível (dado)"),
           (BAT, "Bateria", "i_bat", "carga ou descarga"), (PEM, "Célula a combustível", "i_pem", "estado, partida e parada"),
           (REDE, "Rede (PCC)", "i_pcc", "importa ou exporta"), (NAVY, "Demanda", "i_dem", "dado da previsão")]
    w = 1700 / 6
    for i, (cor, nome, tx, sub) in enumerate(rec):
        x = 110 + i * w
        if i:
            s += f'<line x1="{x}" x2="{x}" y1="330" y2="540" stroke="{LINE}" stroke-width="1.5"/>'
        h += div(x, 330, w, None, f'<span style="color:{cor}">■</span> {nome}', "", "font:700 24px Gelasio,serif;color:#14213D;text-align:center")
        h += div(x + 8, 380, w - 16, 70, G.SVG[tx], "eq", "font-size:27px")
        h += div(x + 8, 470, w - 16, None, sub, "tx", "font-size:20px;text-align:center;color:#4A5568")
    s += painel(v, 110, 590, 790, 320) + painel(v, 930, 590, 880, 320)
    h += div(140, 610, 730, None, "O que se minimiza", "h2") + div(130, 660, 750, 220, G.SVG["e10"], "eq", "font-size:27px")
    h += div(960, 610, 820, None, "As binárias ligam as restrições", "h2")
    h += (div(960, 674, 830, 60, G.SVG["e12"], "eq", "font-size:26px;justify-content:flex-start")
          + div(960, 744, 830, 60, G.SVG["e13a"], "eq", "font-size:26px;justify-content:flex-start")
          + div(960, 814, 830, 60, G.SVG["e13b"], "eq", "font-size:26px;justify-content:flex-start"))
    s += f'<rect x="1440" y="92" width="22" height="22" rx="4" fill="{G.CT}"/>' + T(1472, 110, "contínua", 20, 700, NAVY)
    s += f'<rect x="1610" y="92" width="22" height="22" rx="4" fill="{G.BN}"/>' + T(1642, 110, "binária", 20, 700, NAVY)
    return salvar(v, 13, "O MILP da microrrede", s, h,
                  "Fonte: eq. 10–13 do artigo (Seção 4.1). P<sub>ren</sub> é a renovável aproveitada; a diferença para a disponível é vertimento.")


# ===================================================================== 14 · MPC
def s14(v):
    import gerar_slide14 as G
    s, h = "", ""
    s += painel(v, 110, 166, 1700, 182) + colado(v, 110, 166, 1700, 182)
    h += div(130, 170, 1660, 174, G.SVG["e15"], "eq", "font-size:30px")
    s += T(1790, 192, "eq. 15", 15, 600, "#9AA5B1", anchor="end")
    # como funciona: janelas (figura grande)
    h += div(110, 388, 700, None, "Como funciona", "h2")
    s += G.janelas(190, 450, 46, 38, N=8, m=1, linhas=5, gap=14, estreito=False)
    h += div(110, 790, 760, None, "Resolve <b>N</b> intervalos, aplica os <b>m</b> primeiros, atualiza o estado <b>x̂<sub>k</sub></b> e repete. "
             "Na CT-046: N = 8 (2 h de 15 min) e m = 1.", "tx", "font-size:23px")
    # por quê + limite
    xr = 960
    h += div(xr, 388, 850, None, '<div class="h2" style="margin-bottom:12px">Por que MPC?</div>' + ul([
        "O futuro chega por <b>previsões</b>, revistas a cada nova informação.",
        "A <b>realimentação</b> do estado corrige o previsto pelo realizado.",
        "Cada janela é um <b>MILP</b>, com as mesmas restrições e decisões discretas."], 23, 8), "tx")
    s += f'<line x1="{xr}" x2="1810" y1="660" y2="660" stroke="{LINE}" stroke-width="1.5"/>'
    h += div(xr, 676, 420, None, '<div class="h2" style="margin-bottom:8px">O limite: a janela acaba</div>'
             "Sem custo terminal, a otimização tende a <b>esgotar a energia armazenada</b> no fim do horizonte. <i>V<sub>f</sub></i> é a peça que falta.",
             "tx", "font-size:22px")
    s += G.miopia(xr + 460, 716, 360, 150)
    return salvar(v, 14, "Controle preditivo baseado em modelo (MPC)", s, h,
                  "Fonte: eq. 15 do artigo (Seções 4.2–4.3); [7, 14] previsões; [16] Rawlings, Mayne e Diehl; [17–19] MPC em microrredes. Trajetórias esquemáticas.")


# ===================================================================== 15 · Valor futuro
def s15(v):
    import gerar_slide15 as G
    s, h = "", ""
    s += painel(v, 110, 166, 1700, 170) + colado(v, 110, 166, 1700, 170)
    h += div(130, 170, 1100, 162, G.SVG["e17"], "eq", "font-size:34px")
    s += T(1215, 196, "eq. 17", 15, 600, "#9AA5B1", anchor="end")
    h += div(1270, 180, 520, 120, G.SVG["e16"], "eq", "font-size:22px")
    s += T(1790, 196, "Bellman, eq. 16", 15, 600, "#9AA5B1", anchor="end")
    # texto à esquerda
    h += div(110, 380, 560, None, '<div class="h2" style="margin-bottom:12px">Por que valor futuro?</div>'
             "O MPC só enxerga <b>N intervalos</b>; o que vem depois precisa entrar como custo. Pela relação de Bellman, decidir bem é somar "
             "o custo de agora ao <i>custo de continuar</i> a partir do estado final. Se esse custo for exato, a janela reproduz o "
             "<b>ótimo do horizonte completo</b>.", "tx", "font-size:23px")
    # V(E) grande
    X0, X1, Y0, Y1 = 740, 1220, 400, 700
    s += G.eixo(X0, X1, Y0, Y1) + G.curva_convexa(X0, X1, Y0, Y1, e0=.40, fs=20)
    h += div(700, 760, 560, 56, G.SVG["e18"], "eq", "font-size:30px")
    h += div(700, 830, 560, None, "Em R$/kWh: o <b>valor da água</b>, agora para a energia armazenada.", "tx", "font-size:21px;text-align:center")
    # duais
    X0, X1, Y0, Y1 = 1340, 1800, 430, 680
    h += div(1310, 380, 500, None, "Por que não os duais do MILP", "h2", "font-size:26px")
    s += G.eixo(X0, X1, Y0, Y1) + G.curva_nconvexa(X0, X1, Y0, Y1)
    h += div(1310, 740, 500, None, "Com decisões inteiras, <i>V</i> pode ser <b>não convexa</b> ou descontínua: a derivada pode não existir e o dual não é preço.",
             "tx", "font-size:21px")
    if v == "A":
        s += f'<line x1="680" x2="680" y1="390" y2="900" stroke="{LINE}" stroke-width="1.5"/><line x1="1280" x2="1280" y1="390" y2="900" stroke="{LINE}" stroke-width="1.5"/>'
    return salvar(v, 15, "Coordenação hierárquica e valor futuro", s, h,
                  "Fonte: eq. 16–18 do artigo (Seção 4.4); [16] Rawlings, Mayne e Diehl; [6] aproximações da função de continuação; [8, 11] valor da água. Curvas esquemáticas.")


# ===================================================================== 19 · Representação energética comum
def s19(v):
    import gerar_slide19 as G
    s, h = "", ""
    h += div(110, 168, 1700, None, "Como cada recurso entra no MILP:", "tx", "font-size:27px;color:#4A5568")
    n, w, gap = 5, 322, 22
    for i, (k, icn, c, nome, como, det, g) in enumerate(G.REC):
        x = 110 + i * (w + gap)
        s += painel(v, x, 236, w, 500)
        if v == "B":
            s += f'<rect x="{x}" y="236" width="{w}" height="6" fill="{c}"/>' if False else ""
            if i:
                s += f'<line x1="{x-11}" x2="{x-11}" y1="246" y2="726" stroke="{LINE}" stroke-width="1.5"/>'
        h += div(x + 26, 268, w - 52, None, nome, "", "font:700 30px Gelasio,serif;color:#14213D")
        h += div(x + 26, 330, w - 52, None, como, "", f"font:700 29px/1.25 Gelasio,serif;color:{c if k != 'dem' else NAVY}")
        h += div(x + 26, 450, w - 52, None, det, "tx", "font-size:25px;line-height:1.5")
    s += f'<line x1="110" x2="1810" y1="776" y2="776" stroke="{LINE}" stroke-width="1.5"/>' if v == "B" else ""
    h += div(110, 796, 1700, None, "<b>Comum a todos:</b> barramento equivalente único; kW líquidos com uma convenção de sinais; potências médias "
             "por intervalo e energias nas fronteiras; a mesma malha de tempo; a não linearidade resolvida <b>antes</b> do MILP.", "tx", "font-size:24px")
    return salvar(v, 19, "Representação energética comum", s, h, "Fonte: Seção 5.2 do artigo; eq. 4 (bateria).")


# ===================================================================== 24 e 26 · Dados de entrada (gráfico + tabela)
def s_entradas(v, chave, n):
    import gerar_slide24_27 as G
    import gerar_slide24_27_v2 as G2
    from gerar_slide24_25 import DEFS as DEFS24
    c = G.CASOS[chave]
    s, h = "", ""
    h += div(110, 160, 1200, None, c["nota"].replace(" · ", ", "), "tx", "font-size:24px;color:#4A5568")
    s += colado(v, 110, 212, 1180, 700) if v == "B" else f'<rect x="110" y="212" width="1180" height="700" rx="12" fill="#fff" stroke="#DCE3E2" stroke-width="1.5"/>'
    a, b = G.entradas(c, 130, 260, 1140, 620)
    s += a; h += b
    linhas = ""
    for nome, prov, cor, num, sub in G2.DESTAQUE[chave]:
        traco = "border-top:4px dashed" if cor == G.TEMP else "border-top:5px solid"
        linhas += (f'<tr><td style="white-space:nowrap"><span style="display:inline-block;width:26px;{traco} {cor};vertical-align:middle;margin-right:10px"></span>'
                   f'<b>{nome}</b><div style="font-size:20px;color:#7B8794;margin-top:4px">{prov}</div></td>'
                   f'<td><b style="font:700 28px Gelasio,serif;white-space:nowrap">{G2.NB(num)}</b><div style="font-size:20px;color:#4A5568;margin-top:2px">{sub}</div></td></tr>')
    h += div(1330, 200, 480, None, f'<table class="tb">{linhas}</table>')
    return salvar(v, n, c["tit_e"], s, h, "Fonte: " + c["ref_e"].replace(" · ", "; ") + ".",
                  DEFS24.replace("<defs>", "").replace("</defs>", ""))


# ===================================================================== 25 e 27 · Configuração (tabelas enxutas + malha)
def s_config(v, chave, n):
    import gerar_slide24_27 as G
    import gerar_slide24_27_v2 as G2
    c = G.CASOS[chave]
    s, h = "", ""
    cab = "<tr><th>Caso</th><th>Composição</th><th>Bateria no início</th><th>Reserva final</th></tr>"
    lin = ""
    nomes = {"grid": "Rede", "sun": "Solar", "bat": "Bateria", "h2": "PEMFC"}
    for nome, recs, ini, res in G2.CFG[chave]:
        comp = " + ".join(nomes[r] for r in recs)
        b0 = f"{round(ini[0]*100)}&nbsp;% ({ini[1]}&nbsp;kWh)" if ini else "sem armazenamento"
        rf = res[1].replace("Termina com ", "") if res else "—"
        lin += f"<tr><td><b>{nome}</b></td><td>{comp}</td><td>{b0}</td><td>{G2.NB(rf)}</td></tr>"
    h += div(110, 160, 1700, None, f'<table class="tb cp">{cab}{lin}</table>')
    yt = 160 + 48 + 46 * len(G2.CFG[chave]) + 12
    h += div(110, yt, 1700, None, G2.NOTA[chave], "tx", "font-size:22px;color:#4A5568")
    ym = yt + 112
    a, b = G.malha(c, 150, ym, 1620, legenda="cima", k=24 if chave == "ct" else 2)
    s += a; h += b
    # parâmetros: três colunas de tabela simples
    cols = [(110, 540), (690, 540), (1270, 540)]
    y3 = ym + 150
    for (g, rows), (cx, cw) in zip(c["grupos"], cols):
        t = f'<tr><th colspan="2">{g}</th></tr>' + "".join(
            f"<tr><td style='color:#7B8794;font-size:20px;white-space:nowrap'>{lab}</td><td><b>{G2.NB(val)}</b>"
            + (f"<div style='font-size:18px;color:#1F7A6D'>{prov}</div>" if prov else "") + "</td></tr>" for lab, val, prov in rows)
        h += div(cx, y3, cw, None, f'<table class="tb cp" style="font-size:21px">{t}</table>')
    return salvar(v, n, c["tit_c"], s, h, "Fonte: " + c["ref_c"].replace(" · ", "; ") + ".")


# ===================================================================== 31–34 · resultados: o mesmo conteúdo, sem marcas de IA
def resultado(v, n, html_aprovado, trocas, fonte, css_extra=""):
    t = open(os.path.join(D, html_aprovado), encoding="utf-8").read()
    for a, b in trocas:
        if a not in t:
            raise RuntimeError(f"{html_aprovado}: trecho não encontrado: {a[:50]}")
        t = t.replace(a, b)
    t = re.sub(r'<div class="ref">.*?</div>', f'<div class="ref">{fonte}</div>', t, count=1, flags=re.S)
    css = ('.ref{font:500 16px "Manrope"!important;color:#8A94A0!important}.card::before{display:none!important}'
           '.chip{border:0!important;background:none!important;padding:0!important;font:800 22px Manrope!important;color:#14213D!important;'
           'justify-content:flex-start!important}.chip.p{color:#E0524F!important}' + css_extra)
    t = t.replace("</style>", css + "</style>", 1)
    nome = f"H{v}_{n:02d}"
    open(os.path.join(D, nome + ".html"), "w", encoding="utf-8").write(t)
    return f"slides/{nome}.html"


def s31(v):
    return resultado(v, 31, "slide31_aprovado.html", [
        ("Resultados — operação do armazenamento", "Operação do armazenamento"),
        ("<h3>O que a bateria fez em C4</h3>", "<h3>Bateria em C4</h3>"),
        ("<h3>Decide antes de ver a ponta</h3>", "<h3>Carga decidida antes de a ponta entrar no horizonte do MPC (C3)</h3>"),
        ("da carga de C3 foi decidida antes de a ponta entrar no horizonte do MPC: ", "da carga foi decidida antes de a ponta entrar no horizonte do MPC: ")],
        "Fonte: Tabela 7.1, Fig. 7.1–7.2 e Seção 7.1 do artigo; figura gerada pelo SEEDS a partir da rodada C4.",
        ".card h3{font-size:24px!important;color:#14213D!important}" if v == "A" else
        ".card h3{font-size:24px!important;color:#14213D!important}.card{background:transparent!important}")


def s32(v):
    return resultado(v, 32, "slide32_aprovado.html", [
        ("Resultados — custos operacionais (C1–C4)", "Custos operacionais (C1–C4)"),
        ("O plano se cumpre (C4)", "Custo previsto × realizado (C4)")],
        "Fonte: Tabela 7.1 e Seção 7.1 do artigo; séries das rodadas C1 a C4 (custos realizados, sem o custo futuro estimado).")


def s33(v):
    return resultado(v, 33, "slide33_aprovado.html", [
        ("Resultados — embarcação híbrida (C5 × C6)", "Embarcação híbrida (C5 × C6)")],
        "Fonte: Fig. 7.3–7.4 e Seção 7.2 do artigo; despachos gerados pelo SEEDS (rodada C5 e rodada C6 reproduzida, idêntica ao artigo).")


def s34(v):
    import gerar_slide34 as G
    s, h = "", ""
    for f in (lambda: G.composicoes(110, 166, 560, 524), lambda: G.curva(690, 166, 1120, 524)):
        a, b = f(); s += a; h += b
    if v == "B":
        s = s.replace('fill="#EEF3F2"', 'fill="none"')
    it = [("168 de 168", "janelas ótimas, em 14 missões"), ("≤ 0,42&nbsp;s", "por MILP de janela (C1–C5)"),
          ("≤ 5&nbsp;s", "por decisão, com o planejador"), ("277&nbsp;s", "um dia inteiro de operação (C4)"),
          ("~10<sup>−15</sup>", "resíduos da reconstrução independente")]
    w = 1700 / 5
    s += f'<line x1="110" x2="1810" y1="722" y2="722" stroke="{LINE}" stroke-width="2"/>'
    for k, (num, txt) in enumerate(it):
        x = 110 + k * w
        if k:
            s += f'<line x1="{x}" x2="{x}" y1="748" y2="896" stroke="{LINE}" stroke-width="1.5"/>'
        h += div(x + (0 if k == 0 else 28), 750, w - 40, None, f'<div style="font:700 44px/1.1 Gelasio,serif;color:{"#1F7A6D" if k == 0 else "#14213D"};white-space:nowrap">{num}</div>'
                 f'<div class="tx" style="font-size:23px;margin-top:8px">{txt}</div>')
    return salvar(v, 34, "Expansibilidade e desempenho computacional", s, h,
                  "Fonte: Tabela 7.2 e Seção 7.4 do artigo; curva da PEMFC gravada na rodada C5; bancada de 14 missões sintéticas de 12 h.")


# ===================================================================== 36 · Conclusões
def s36(v):
    s, h = "", ""
    h += div(110, 168, 1700, None, "Um mesmo gerenciamento energético consegue operar microrredes de composições diferentes, considerando o valor "
             "futuro da energia armazenada?", "tx", "font-size:29px;font-style:italic;color:#4A5568")
    h += div(110, 268, 1700, None, '<span style="font:700 58px Gelasio,serif;color:#1F7A6D">Sim,</span>'
             '<span style="font:700 36px Gelasio,serif;color:#14213D"> dentro do conjunto de recursos que a formulação representa.</span>')
    s += f'<line x1="110" x2="1810" y1="364" y2="364" stroke="{LINE}" stroke-width="2"/>'
    ind = ul(["A bateria começou a carregar <b>antes de a ponta entrar no horizonte do MPC</b>: o valor futuro indicou que guardar valia a pena.",
              "A economia de <b>32,1&nbsp;%</b> foi a soma dos efeitos da solar e da bateria, sem sinergia adicional.",
              "O plano da primeira decisão coincidiu com o custo realizado no fim do dia (<b>R$&nbsp;0,01</b> de diferença)."], 27, 12)
    emb = ul(["A demanda foi atendida em todos os intervalos, sem conexão com a rede.",
              "Com a bateria carregada, a PEMFC ficou na base (10–20&nbsp;kW) e a bateria absorveu as variações, cumprindo a reserva final.",
              "Com pouca bateria, a PEMFC supriu <b>88&nbsp;%</b> da energia e o consumo de H₂ quase dobrou (<b>1,93&nbsp;×</b>)."], 27, 12)
    s += painel(v, 110, 388, 830, 420) + painel(v, 980, 388, 830, 420)
    pad = 30 if v == "A" else 0
    h += div(110 + pad, 408, 830 - 2 * pad, None, '<div class="h2" style="margin-bottom:12px">Na microrrede industrial</div>' + ind, "tx")
    h += div(980 + pad, 408, 830 - 2 * pad, None, '<div class="h2" style="margin-bottom:12px">Na embarcação</div>' + emb, "tx")
    if v == "B":
        s += f'<line x1="955" x2="955" y1="396" y2="800" stroke="{LINE}" stroke-width="1.5"/>'
    h += div(110, 832, 1700, None, '<b style="color:#14213D">Objetivos específicos cumpridos:</b> representação energética comum (9 composições, sem inconsistências), '
             'EMS hierárquico com valor futuro em todas as decisões (168 janelas ótimas), avaliação em dois sistemas distintos e '
             'expansibilidade (7 → 217 variáveis, até 5&nbsp;s por decisão).', "tx", "font-size:24px;color:#4A5568")
    return salvar(v, 36, "Conclusões", s, h, "Fonte: Seções 7 e 8 do artigo.")


# ===================================================================== 37 · Trabalhos futuros (5 cartões, sem ícones)
FUTUROS = [("#C0532F", "Geração térmica no EMS", "Custos de combustível e restrições operacionais na formulação.", "Modelo físico na bancada, ainda fora do EMS."),
           ("#2C6FB0", "Malha temporal automática", "Definir o passo e os horizontes a partir dos dados e dos recursos.", "Passo, N e H<sub>L</sub> declarados no cenário."),
           ("#7B6CF6", "Custo futuro com vários bancos", "Aproximação mais fiel quando há mais de um armazenamento.", "Até dois bancos, por envoltória convexa."),
           ("#4C8DD6", "Previsão × realidade", "Avaliar a robustez com erros de previsão de demanda e clima.", "Realização igual à previsão (ensaio)."),
           ("#1F7A6D", "Dados experimentais", "Comparar com medições para validar a representatividade dos modelos.", "Modelos parametrizados, não calibrados.")]


def s37(v):
    s, h = "", ""
    w, g, y0, hc = (1700 - 4 * 22) / 5, 22, 180, 620
    for k, (cor, t, d, hoje) in enumerate(FUTUROS):
        x = 110 + k * (w + g)
        if v == "A":
            s += f'<rect x="{x}" y="{y0}" width="{w}" height="{hc}" rx="12" fill="{PAINEL}"/>'
            s += f'<rect x="{x}" y="{y0}" width="{w}" height="6" fill="{cor}"/>'
        else:
            s += f'<line x1="{x}" x2="{x+w}" y1="{y0}" y2="{y0}" stroke="{cor}" stroke-width="5"/>'
        pad = 28 if v == "A" else 4
        h += div(x + pad, y0 + 34, w - 2 * pad, None, t, "", "font:700 32px/1.2 Gelasio,serif;color:#14213D")
        h += div(x + pad, y0 + 190, w - 2 * pad, None, d, "tx", "font-size:27px;line-height:1.42")
        h += div(x + pad, y0 + hc - 170, w - 2 * pad, None, f"<b style='color:{cor}'>Hoje:</b> {hoje}", "tx", "font-size:24px;line-height:1.38")
    return salvar(v, 37, "Trabalhos futuros", s, h, "Fonte: Seções 7.4 e 8 do artigo.")


# ===================================================================== montagem
SEPARADORES = {3: 0, 9: 1, 17: 2, 22: 3, 28: 4, 30: 5, 35: 6}
FUNC = {4: s04, 5: s05, 6: s06, 7: s07, 8: s08, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15, 19: s19,
        24: lambda v: s_entradas(v, "ct", 24), 25: lambda v: s_config(v, "ct", 25),
        26: lambda v: s_entradas(v, "emb", 26), 27: lambda v: s_config(v, "emb", 27),
        31: s31, 32: s32, 33: s33, 34: s34, 36: s36, 37: s37}


def montar(v, so=None):
    deck = json.load(open(os.path.join(D, "..", "pptx", "deck.json"), encoding="utf-8"))
    for x in deck:
        n = x["n"]
        if so and n not in so:
            continue
        if n in SEPARADORES:
            x["html"] = separador(v, n, SEPARADORES[n])
        elif n in FUNC:
            x["html"] = FUNC[n](v)
    if not so:
        json.dump(deck, open(os.path.join(D, "..", "pptx", f"deck_humano_{v}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    so = {int(a) for a in sys.argv[2:]} or None
    for v in (sys.argv[1] if len(sys.argv) > 1 else "AB"):
        montar(v, so)
    print("ok")
