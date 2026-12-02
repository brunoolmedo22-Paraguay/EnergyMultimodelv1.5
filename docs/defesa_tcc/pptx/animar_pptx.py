"""Anima o PPTX seccionado (saída de exportar_nativo.js): montagem automática, peça por peça, discreta.

Princípios
  • Sem cliques: cada slide se monta sozinho logo após a transição (≈ 1–1,5 s).
  • Peça por peça, como se o slide fosse desenhado na hora: em cada bloco, primeiro moldura, eixos e linhas;
    depois as barras crescendo da base, uma a uma, da esquerda para a direita; depois curvas, pontos e ícones;
    por último os rótulos. Nos diagramas, cada caixa surge e em seguida o seu texto.
  • Nada desliza: Esmaecer curto nos textos; escala mínima (97 % → 100 %) nas caixas e cartões; «Esticar» da base
    nas barras; um zoom pequeno nos pontos e ícones. Todas com saída suave.
  • Transformar (Morph) em todas as transições: o título de um slide vira o título do seguinte; quando os títulos
    têm uma palavra em comum, ela viaja até o novo lugar (Morph por palavra). Casos especiais: 2→3, 28→29, 35→36.
  • A ordem dos blocos segue o guião (zonas do PLANO, em px de uma tela 1920 × 1080).
Uso:  python3 animar_pptx.py <entrada.pptx> <saída.pptx>
"""
import re
import sys
import zipfile

EMU_PX = 6350
AREA_UTIL = 1700 * 750


def I(nome, reg, ef="fade", atraso=0, dur=None):
    return dict(nome=nome, reg=reg, ef=ef, atraso=atraso, dur=dur)


def A(*itens):
    return dict(gatilho="auto", itens=list(itens))


K = A                                    # sem cliques: os antigos passos de clique continuam como blocos, na ordem


def colunas(nomes, x0, x1, y0, y1, ef="rise", passo=140, inicio=0):
    w = (x1 - x0) / len(nomes)
    return [I(n, (x0 + i * w, y0, x0 + (i + 1) * w, y1), ef, inicio + i * passo) for i, n in enumerate(nomes)]


PLANO = {
    1: [A(I("Barramento e recursos", (880, 530, 1830, 960), "wipe", 250, 1100))],
    2: [A(I("Sumário", (100, 190, 1830, 900), "wipe", 0, 1000))],
    4: [A(I("Gráfico 2011–2025", (100, 240, 1200, 880), "wipe", 150, 1100)),
        K(I("Pequenas cargas, várias fontes", (1300, 480, 1830, 860), "rise"))],
    5: [A(I("Curvas de custo", (780, 150, 1830, 660), "wipe", 150, 1100)),
        K(I("NEWAVE → DECOMP → DESSEM", (100, 375, 770, 470), "wipe", 0, 700),
          I("Frase dos modelos", (100, 515, 770, 610), "fade", 350)),
        K(I("Divisória", (100, 662, 1830, 682), "wipe", 0, 600),
          I("Na microrrede, o mesmo dilema", (100, 684, 1830, 742), "fade", 100),
          *colunas(["Bateria", "Célula a combustível", "O objetivo depende do sistema"], 100, 1840, 744, 900, inicio=250))],
    6: [K(I("A lacuna", (1290, 175, 1840, 915), "fade"))],
    7: [K(I("Objetivos específicos", (100, 420, 1870, 515), "fade"),
          I("01", (100, 515, 970, 640), "rise", 150), I("02", (980, 515, 1840, 640), "rise", 290),
          I("03", (100, 690, 970, 830), "rise", 430), I("04", (980, 690, 1840, 830), "rise", 570))],
    8: [K(I("Divisória", (100, 420, 1830, 440), "wipe", 0, 600),
          *colunas(["O que resolve", "Como", "O que oferece", "Para quem"], 100, 1840, 460, 905, inicio=120))],
    10: [A(*colunas(["Solar fotovoltaica", "Eólica", "Célula a combustível"], 90, 1840, 165, 840, "fade", 180)),
         K(*colunas(["Entrega: solar", "Entrega: eólica", "Entrega: PEMFC"], 90, 1840, 845, 925))],
    11: [A(I("Bateria", (90, 165, 945, 925), "fade", 100)),
         K(I("Rede elétrica (PCC)", (975, 165, 1840, 925), "fade"))],
    12: [K(I("Exemplo: a célula a combustível", (60, 455, 930, 915), "fade")),
         K(I("Por que MILP?", (990, 455, 1850, 915), "fade"))],
    13: [A(I("Recursos e variáveis", (100, 310, 1830, 556), "wipe", 200, 900)),
         K(I("O que se minimiza", (100, 565, 950, 915), "fade"),
           I("As binárias ligam as restrições", (970, 565, 1850, 915), "fade", 220))],
    14: [A(I("Janela deslizante", (90, 370, 1000, 925), "wipe", 200, 1100)),
         K(I("O limite: a janela acaba", (1020, 680, 1860, 925), "fade"))],
    15: [A(I("Por que valor futuro?", (95, 355, 655, 915), "fade", 150)),
         K(I("Quanto vale o kWh guardado", (660, 355, 1250, 915), "fade")),
         K(I("Por que não os duais do MILP", (1252, 355, 1850, 915), "fade"))],
    16: [A(I("Diagrama hierárquico", (100, 220, 1830, 735), "wipe", 200, 1200)),
         K(*colunas(["O planejamento não decide", "O valor futuro coordena", "O MPC decide e se corrige"],
                    100, 1840, 740, 915))],
    18: [A(I("Modularidade", (95, 165, 650, 795), "fade", 100)),
         K(I("Integração", (651, 165, 1225, 795), "fade")),
         K(I("EMS hierárquico", (1226, 165, 1840, 795), "fade")),
         K(*colunas(["Físico separado da estratégia", "Uma representação comum", "Resultados rastreáveis"],
                    100, 1840, 800, 925))],
    19: [A(*colunas(["Solar e eólica", "Bateria", "PEMFC", "Rede (PCC)", "Demanda"], 100, 1830, 165, 785, "rise", 120),
           I("Comum a todos", (100, 790, 1870, 905), "fade", 700))],
    20: [A(I("Nível de planejamento", (90, 160, 690, 800), "fade", 100)),
         K(I("Nível operacional", (691, 160, 1830, 800), "wipe", 0, 1000)),
         K(*colunas(["Custo futuro calculado por pontos", "Sinal verificado antes do uso", "Realizado ≠ futuro"],
                    100, 1840, 801, 925))],
    21: [A(I("Etapa 0", (90, 175, 440, 760), "fade", 100)),
         K(I("Etapas 1 a 4", (441, 175, 1830, 760), "wipe", 0, 1000)),
         K(*colunas(["Nada é presumido", "Cada decisão é verificada", "Cada estudo é reprodutível"], 100, 1840, 765, 925))],
    23: [A(I("Ligado à rede", (90, 175, 960, 910), "rise", 150)),
         K(I("Isolado", (961, 175, 1840, 910), "rise"))],
    24: [A(I("Gráfico do dia", (90, 200, 1320, 925), "wipe", 150, 1200),
           I("Demanda", (1330, 165, 1840, 350), "rise", 500), I("Irradiância", (1330, 351, 1840, 535), "rise", 640),
           I("Temperatura", (1330, 536, 1840, 715), "rise", 780), I("Tarifa", (1330, 716, 1840, 900), "rise", 920))],
    25: [K(I("Malha temporal do EMS", (100, 560, 1880, 790), "wipe", 0, 900),
           I("Execução e gerenciamento", (100, 791, 1880, 925), "fade", 350))],
    26: [A(I("Gráfico da missão", (90, 200, 1320, 925), "wipe", 150, 1200),
           I("Demanda", (1330, 165, 1840, 350), "rise", 500), I("Irradiância", (1330, 351, 1840, 535), "rise", 640),
           I("Temperatura", (1330, 536, 1840, 715), "rise", 780), I("Hidrogênio", (1330, 716, 1840, 900), "rise", 920))],
    27: [K(I("Malha temporal do EMS", (100, 560, 1880, 790), "wipe", 0, 900),
           I("Execução e gerenciamento", (100, 791, 1880, 925), "fade", 350))],
    28: [A(I("ao vivo", (100, 680, 760, 745), "fade", 350))],
    29: [A(I("Logo e endereço", (100, 220, 1000, 900), "fade", 200),
           I("QR code", (1100, 200, 1850, 910), "zoom", 400))],
    31: [A(I("Despacho de C4", (100, 160, 990, 915), "wipe", 150, 1300)),
         K(I("Bateria em C4", (1010, 160, 1850, 215), "fade"),
           I("até 12:45", (1010, 216, 1850, 290), "rise", 100), I("12:45–18:00", (1010, 291, 1850, 360), "rise", 240),
           I("18:00–21:00", (1010, 361, 1850, 440), "rise", 380)),
         K(I("Energia entregue na ponta", (1010, 441, 1850, 745), "fade")),
         K(I("50,3 % decidido antes da ponta", (1010, 746, 1850, 920), "zoom"))],
    32: [A(I("Custo a cada 15 min", (100, 160, 1045, 700), "wipe", 150, 1200)),
         K(I("Parcela paga na ponta", (1050, 160, 1840, 705), "fade")),
         K(I("Economia de C1 para C4", (960, 710, 1840, 915), "zoom")),
         K(I("Custo previsto × realizado", (100, 710, 955, 915), "fade"))],
    33: [A(I("Despacho C5", (100, 160, 955, 700), "wipe", 150, 1000),
           I("Legenda", (500, 676, 1420, 706), "fade", 600)),
         K(I("Despacho C6", (960, 160, 1840, 675), "wipe", 0, 1000)),
         K(I("Divisória", (100, 700, 1840, 716), "wipe", 0, 600),
           *colunas(["Hidrogênio consumido", "Energia suprida pela PEMFC", "Papel da bateria"], 100, 1840, 717, 915, inicio=120))],
    34: [A(I("Mesmo código, nove composições", (100, 175, 880, 765), "wipe", 150, 1000)),
         K(I("Título da PEMFC no MILP", (780, 175, 1840, 228), "fade"),
           I("Curva PWL", (881, 229, 1350, 765), "wipe", 100, 800), I("Erro da curva", (1351, 229, 1840, 765), "wipe", 400, 800)),
         K(*colunas(["168 de 168", "≤ 0,42 s", "≤ 5 s", "277 s", "~10⁻¹⁵"], 100, 1840, 766, 925, passo=110))],
    36: [A(I("Na microrrede industrial", (100, 165, 955, 700), "fade", 150)),
         K(I("Na embarcação", (965, 165, 1840, 700), "fade")),
         K(I("Divisória", (100, 760, 1840, 792), "wipe", 0, 600),
           I("Objetivos específicos cumpridos", (100, 793, 1870, 905), "rise", 150))],
    37: [A(*colunas(["Geração térmica no EMS", "Malha temporal automática", "Custo futuro com vários bancos",
                     "Previsão × realidade", "Dados experimentais"], 100, 1830, 165, 840, "rise", 130))],
    39: [A(I("À banca", (100, 340, 1100, 470), "rise", 150), I("Ao CNPq", (100, 480, 1100, 610), "rise", 290),
           I("À UNILA", (100, 620, 1100, 750), "rise", 430), I("Acesse o SEEDS", (1140, 145, 1830, 915), "fade", 600))],
}
REGRA = {14: "maior", 24: "maior", 25: "maior", 26: "maior", 27: "maior", 34: "maior"}   # demais: o passo mais tardio
MORPH = {3: (2, [("01", "!!secnum"), ("Contextoeobjetivos", "!!sectit")], "byObject"),
         29: (28, [("DemonstraçãodoSEEDS", "!!demo")], "byObject"),
         36: (35, [("Conclusõesetrabalhosfuturos", "!!concl"), ("Conclusões", "!!concl")], "byWord")}
SEPARADORES = {3, 9, 17, 22, 28, 30, 35, 40}
VAZIAS = {"de", "do", "da", "dos", "das", "e", "a", "o", "no", "na", "em", "com", "para", "×", "—", "–"}


# ───────────────────────────────────────────── leitura do XML
R_OBJ = re.compile(r"<p:(sp|pic)>.*?</p:\1>", re.S)


def objetos(xml):
    out = []
    for m in R_OBJ.finditer(xml):
        x = m.group(0)
        cid = re.search(r'<p:cNvPr id="(\d+)" name="([^"]*)"', x)
        off = re.search(r'<a:off x="(-?\d+)" y="(-?\d+)"/>\s*<a:ext cx="(\d+)" cy="(\d+)"', x)
        if not cid or not off:
            continue
        X, Y, W, H = (int(v) / EMU_PX for v in off.groups())
        geo = re.search(r'<a:prstGeom prst="(\w+)"', x)
        sz = [int(v) for v in re.findall(r' sz="(\d+)"', x)]
        out.append(dict(id=int(cid.group(1)), nome=cid.group(2), tipo=m.group(1), x=X, y=Y, w=W, h=H,
                        texto="".join(re.findall(r"<a:t>([^<]*)</a:t>", x)), txt="<p:txBody>" in x,
                        geo=geo.group(1) if geo else "", sz=max(sz) if sz else 0,
                        ini=m.start(), fim=m.end(), xml=x))
    return out


def norm(t):
    return re.sub(r"\s+", "", t)


# ───────────────────────────────────────────── efeitos (XML do PowerPoint)
class Ids:
    def __init__(self):
        self.n = 4

    def __call__(self):
        self.n += 1
        return self.n


def _vis(ids, sp):
    return (f'<p:set><p:cBhvr><p:cTn id="{ids()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>')


def _fade(ids, sp, dur):
    return (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}"/>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>')


def _anim(ids, sp, attr, de, ate, dur):
    val = lambda v: f'<p:fltVal val="{v}"/>' if isinstance(v, (int, float)) else f'<p:strVal val="{v}"/>'
    return (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}" decel="100000" fill="hold"/>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:tavLst><p:tav tm="0"><p:val>{val(de)}</p:val></p:tav>'
            f'<p:tav tm="100000"><p:val>{val(ate)}</p:val></p:tav></p:tavLst></p:anim>')


# efeito → (presetID, subtipo, duração ms, corpo)
def efeito(ids, sp, ef, atraso, primeiro):
    cid = ids()
    if ef == "barra_v":                                  # Esticar a partir da base
        pre, sub, dur = 17, 4, 420
        corpo = (_vis(ids, sp) + _anim(ids, sp, "ppt_x", "#ppt_x", "#ppt_x", dur)
                 + _anim(ids, sp, "ppt_y", "#ppt_y+#ppt_h/2", "#ppt_y", dur)
                 + _anim(ids, sp, "ppt_w", "#ppt_w", "#ppt_w", dur) + _anim(ids, sp, "ppt_h", 0, "#ppt_h", dur)
                 + _fade(ids, sp, 160))
    elif ef == "barra_h":                                # Esticar a partir da esquerda
        pre, sub, dur = 17, 8, 480
        corpo = (_vis(ids, sp) + _anim(ids, sp, "ppt_x", "#ppt_x-#ppt_w/2", "#ppt_x", dur)
                 + _anim(ids, sp, "ppt_y", "#ppt_y", "#ppt_y", dur)
                 + _anim(ids, sp, "ppt_w", 0, "#ppt_w", dur) + _anim(ids, sp, "ppt_h", "#ppt_h", "#ppt_h", dur)
                 + _fade(ids, sp, 160))
    elif ef in ("caixa", "destaque", "ponto"):           # Zoom discreto com esmaecer
        esc = {"caixa": 0.97, "destaque": 0.92, "ponto": 0.55}[ef]
        pre, sub, dur = 53, 16, {"caixa": 420, "destaque": 450, "ponto": 320}[ef]
        corpo = (_vis(ids, sp) + _anim(ids, sp, "ppt_w", f"#ppt_w*{esc}", "#ppt_w", dur)
                 + _anim(ids, sp, "ppt_h", f"#ppt_h*{esc}", "#ppt_h", dur) + _fade(ids, sp, dur))
    else:                                                # Esmaecer
        pre, sub, dur = 10, 0, 380
        corpo = _vis(ids, sp) + _fade(ids, sp, dur)
    no = "afterEffect" if primeiro else "withEffect"
    return (f'<p:par><p:cTn id="{cid}" presetID="{pre}" presetClass="entr" presetSubtype="{sub}" fill="hold" grpId="0" '
            f'nodeType="{no}"><p:stCondLst><p:cond delay="{int(atraso)}"/></p:stCondLst><p:childTnLst>{corpo}'
            f'</p:childTnLst></p:cTn></p:par>')


def timing(lista, bld):
    """lista = [(spid, efeito, atraso_ms)]: tudo num único bloco automático, logo após a transição."""
    if not lista:
        return ""
    ids = Ids()
    lista = sorted(lista, key=lambda e: e[2])
    efs = "".join(efeito(ids, sp, ef, a, i == 0) for i, (sp, ef, a) in enumerate(lista))
    bl = "".join(f'<p:bldP spid="{sp}" grpId="0"{"" if tx else " animBg=\"1\""}/>' for sp, tx in bld)
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
            '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>'
            '<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{efs}'
            '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>'
            '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
            '</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
            + (f"<p:bldLst>{bl}</p:bldLst>" if bl else "") + "</p:timing>")


def transicao(n, opcao):
    if n == 1:
        return ""
    mc = '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
    if opcao == "fade":
        return (mc + '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" Requires="p14">'
                '<p:transition spd="med" p14:dur="600"><p:fade/></p:transition></mc:Choice>'
                '<mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
    return (mc + '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
            'xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">'
            f'<p:transition spd="slow" p14:dur="800"><p159:morph option="{opcao}"/></p:transition></mc:Choice>'
            '<mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')


# ───────────────────────────────────────────── classificação e ordem das peças
def classe(o):
    a = o["w"] * o["h"]
    if o["txt"] and o["texto"].strip():
        return "texto"
    if o["nome"].split()[-2:-1] == ["Linha"] or o["geo"] == "line":
        return "linha"
    if o["tipo"] == "sp":
        if o["geo"] == "ellipse" and a < 6000:
            return "ponto"
        if o["geo"] in ("rect", "roundRect", "") and o["w"] <= 70 and o["h"] >= 1.3 * o["w"] and o["h"] > 12:
            return "barra_v"
        if o["geo"] in ("rect", "roundRect") and o["h"] <= 44 and o["w"] >= 2.5 * o["h"] and o["w"] < 900 and o["h"] > 6:
            return "barra_h"
        return "caixa"
    return "icone" if a < 5000 else "imagem"


def dentro(o, c):
    cx, cy = o["x"] + o["w"] / 2, o["y"] + o["h"] / 2
    return c is not o and c["x"] <= cx <= c["x"] + c["w"] and c["y"] <= cy <= c["y"] + c["h"] and o["w"] * o["h"] < c["w"] * c["h"]


def ordenar_bloco(ms, destaque):
    """Devolve [(obj, efeito, atraso_relativo)] para um bloco: peça por peça, como se fosse desenhado."""
    for o in ms:
        o["cl"] = classe(o)
    caixas = [o for o in ms if o["cl"] == "caixa" and o["w"] * o["h"] > 4000]
    n_caixas = sum(1 for c in caixas if sum(1 for o in ms if dentro(o, c)) >= 1)
    if n_caixas < 3:                                     # gráfico: barras-imagem e segmentos empilhados também crescem
        for o in ms:
            if o["tipo"] == "pic" and o["w"] <= 70 and o["h"] >= 1.3 * o["w"] and o["h"] > 12:
                o["cl"] = "barra_v"
        base = {}                                        # barras sobre a mesma linha de base (inclusive as baixinhas)
        for o in ms:
            if o["cl"] in ("caixa", "icone", "imagem", "barra_v") and o["w"] <= 70 and o["h"] >= 2 and not o["txt"]:
                base.setdefault(round((o["y"] + o["h"]) / 4), []).append(o)
        for grupo in base.values():
            if len(grupo) >= 4:
                for o in grupo:
                    o["cl"] = "barra_v"
        barras = [o for o in ms if o["cl"] == "barra_v"]
        for o in ms:
            if o["cl"] in ("icone", "imagem", "caixa", "barra_v") and o["w"] <= 70:
                cx = o["x"] + o["w"] / 2
                base = [b for b in barras if b is not o and abs(cx - (b["x"] + b["w"] / 2)) < 8 and abs(o["y"] + o["h"] - b["y"]) < 5]
                if base:
                    o["cl"] = "barra_v"; o["sobre"] = base[0]["id"]
    pai = {}
    for o in ms:
        cs = [c for c in caixas if dentro(o, c)]
        if cs:
            pai[o["id"]] = min(cs, key=lambda c: c["w"] * c["h"])["id"]
    topo = [o for o in ms if o["id"] not in pai]
    diagrama = sum(1 for c in caixas if c["id"] not in pai and any(p == c["id"] for p in pai.values())) >= 3
    RANK = {"caixa": 0, "linha": 1, "barra_v": 2, "barra_h": 2, "imagem": 3, "ponto": 4, "icone": 4, "texto": 5}
    if diagrama:
        topo.sort(key=lambda o: (round(o["x"] / 160), o["y"]))
    else:
        topo.sort(key=lambda o: (RANK[o["cl"]], round(o["y"] / 14) if o["cl"] == "texto" else 0,
                                 round(o["x"] / 8) if o["cl"] == "barra_v" else o["x"],
                                 -(o["y"] + o["h"]) if o["cl"] == "barra_v" else o["y"]))
    n = len(topo)
    passo = max(22, min(70, 520 / max(1, n - 1)))
    saida, t = [], {}
    for j, o in enumerate(topo):
        t[o["id"]] = j * passo
    for _ in range(3):                                   # segmento empilhado cresce quando a base quase terminou
        for o in topo:
            if o.get("sobre") in t:
                t[o["id"]] = t[o["sobre"]] + 330
    filhos = {}
    for o in ms:
        if o["id"] in pai:
            filhos.setdefault(pai[o["id"]], []).append(o)
    pendentes = list(filhos.items())
    while pendentes:                                     # filhos aparecem logo depois da sua caixa
        resto = []
        for cid, fs in pendentes:
            if cid not in t:
                resto.append((cid, fs)); continue
            fs.sort(key=lambda o: (RANK[o["cl"]] if o["cl"] != "texto" else 5, round(o["y"] / 14), o["x"]))
            for k, o in enumerate(fs):
                t[o["id"]] = t[cid] + 110 + k * 35
        if len(resto) == len(pendentes):
            break
        pendentes = resto
    for o in ms:
        ef = {"texto": "fade", "linha": "fade", "imagem": "fade", "caixa": "caixa", "ponto": "ponto",
              "icone": "ponto", "barra_v": "barra_v", "barra_h": "barra_h"}[o["cl"]]
        if destaque and o["cl"] == "texto":
            ef = "destaque"
        saida.append((o, ef, t.get(o["id"], 0)))
    fim = max((a for _, _, a in saida), default=0)
    return saida, fim


# ───────────────────────────────────────────── título e Morph
def titulo(objs, n):
    tx = [o for o in objs if o["txt"] and o["texto"].strip() and o["y"] < 925]
    if n in SEPARADORES:
        c = [o for o in tx if not o["texto"].strip().isdigit() and o["y"] > 200]
    else:
        c = [o for o in tx if o["y"] + o["h"] < 170]
    return max(c, key=lambda o: o["sz"]) if c else None


def palavras(t):
    return {w.lower().strip("():,.") for w in t.split()} - VAZIAS


def opcao_morph(n, tit, tit_ant):
    if n == 1:
        return None
    if n == 2:
        return "fade"
    if n in MORPH:
        return MORPH[n][2]
    if tit and tit_ant and {w for w in palavras(tit) & palavras(tit_ant) if len(w) >= 3}:
        return "byWord"
    return "byObject"


# ───────────────────────────────────────────── um slide
HERDA = {4: "!!sectit", 30: "!!demo", 37: "!!concl"}          # o título seguinte herda o nome especial (pareamento)


def processar(n, xml, tit_ant, nome_ant):
    objs = objetos(xml)
    forc = {}
    for dst, (src, pares, _) in MORPH.items():
        if n in (src, dst):
            forc.update({t: nome for t, nome in pares})
    t_obj = titulo(objs, n)
    usados, partes, pos = set(), [], 0
    for o in objs:
        nome = o["nome"] if o["nome"] == "Fundo" else f"s{n:02d} {o['nome']}"
        t = norm(o["texto"])
        if t in forc and forc[t] not in usados:
            nome = forc[t]; usados.add(nome)
        elif t_obj is not None and o["id"] == t_obj["id"] and n != 1:
            nome = HERDA.get(n, "!!titulo")
        partes.append(xml[pos:o["ini"]]); partes.append(o["xml"].replace(f'name="{o["nome"]}"', f'name="{nome}"', 1))
        pos = o["fim"]
    partes.append(xml[pos:])
    xml = "".join(partes)
    objs = objetos(xml)
    tobj = next((o for o in objs if o["nome"].startswith("!!") and o["nome"] != "!!secnum"), None)
    tit, nome_tit = (tobj["texto"], tobj["nome"]) if tobj else ("", "")

    plano = PLANO.get(n, [])
    itens = [it for p in plano for it in p["itens"]]
    regra = REGRA.get(n, "ultimo")
    animaveis = []
    for o in objs:
        if o["nome"] == "Fundo" or o["nome"].startswith("!!"):
            continue                                        # título e peças da Transformação chegam com a transição
        if o["tipo"] == "pic" and o["w"] * o["h"] > 0.75 * AREA_UTIL:
            continue                                        # estrutura do slide (réguas): fica parada
        if o["y"] > 960 or (o["y"] > 925 and not o["txt"]):
            continue                                        # rodapé institucional e número da página
        if o["txt"] and re.fullmatch(r"\d+", o["texto"].strip()) and o["y"] > 960:
            continue
        animaveis.append(o)
    if not plano:
        animaveis = [] if (n in SEPARADORES or n == 38 or n >= 40) else animaveis
    blocos = [[] for _ in itens]
    resto = []
    for o in animaveis:
        x0, y0, x1, y1 = o["x"], o["y"], o["x"] + o["w"], o["y"] + o["h"]
        cont, inter = [], []
        for k, it in enumerate(itens):
            a, b, c, d = it["reg"]
            ov = max(0, min(x1, c) - max(x0, a)) * max(0, min(y1, d) - max(y0, b))
            if (x0 >= a - 6 and y0 >= b - 6 and x1 <= c + 6 and y1 <= d + 6) or ov >= 0.85 * max(1.0, o["w"] * o["h"]):
                cont.append(((c - a) * (d - b), k))
            elif ov > 0:
                inter.append((ov, k))
        if cont:
            blocos[min(cont)[1]].append(o)
        elif inter:
            blocos[(max(inter)[1] if regra == "maior" else max(k for _, k in inter))].append(o)
        else:
            resto.append(o)
    fonte = [o for o in resto if o["y"] > 925]
    resto = [o for o in resto if o["y"] <= 925]
    # sequência: o que não está em bloco (equações, textos de base) primeiro; depois os blocos na ordem do guião
    seq = ([(resto, False)] if resto else []) + [(b, itens[k]["ef"] == "zoom") for k, b in enumerate(blocos) if b]
    lista, t0, fims = [], 0, []
    for ms, dest in seq:
        sai, fim = ordenar_bloco(ms, dest)
        lista += [(o, ef, t0 + a) for o, ef, a in sai]
        t0 += max(140, min(320, 0.55 * fim + 120))
    if fonte:
        lista += [(o, "fade", max(0, t0 - 200)) for o in fonte]
    teto = max((a for _, _, a in lista), default=0)
    if teto > 1150:
        lista = [(o, ef, a * 1150 / teto) for o, ef, a in lista]
    bld = sorted({(o["id"], bool(o["txt"] and o["texto"].strip())) for o, _, _ in lista if o["tipo"] == "sp"})
    opc = opcao_morph(n, tit, tit_ant)
    if opc == "byWord" and n not in MORPH and nome_tit != nome_ant:
        opc = "byObject"                                    # palavras só viajam entre títulos pareados
    extra = (transicao(n, opc) if opc else "") + timing([(o["id"], ef, a) for o, ef, a in lista], bld)
    xml = xml.replace("</p:clrMapOvr>", "</p:clrMapOvr>" + extra, 1)
    fim = max((a for _, _, a in lista), default=0)
    return xml, tit, opc, len(lista), fim, nome_tit


if __name__ == "__main__":
    ENT, SAI = sys.argv[1], sys.argv[2]
    zin = zipfile.ZipFile(ENT)
    zout = zipfile.ZipFile(SAI, "w", zipfile.ZIP_DEFLATED)
    slides = {}
    for item in zin.infolist():
        m = re.fullmatch(r"ppt/slides/slide(\d+)\.xml", item.filename)
        if m:
            slides[int(m.group(1))] = item.filename
    feitos, tit_ant, nome_ant = {}, "", ""
    for n in sorted(slides):
        xml, tit, opc, k, fim, nome_ant_novo = processar(n, zin.read(slides[n]).decode("utf-8"), tit_ant, nome_ant)
        feitos[slides[n]] = xml.encode("utf-8")
        print(f"{n:>2}: {k:>3} peças · monta em {(fim + 420) / 1000 if k else 0:.1f} s · transição {opc or '—'}")
        tit_ant, nome_ant = tit, nome_ant_novo
    for item in zin.infolist():
        zout.writestr(item, feitos.get(item.filename, zin.read(item.filename)))
    zout.close()
