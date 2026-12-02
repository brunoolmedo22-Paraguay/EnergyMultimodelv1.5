"""Anima o PPTX seccionado (saída de exportar_nativo.js) como um roteiro de apresentação.

Princípios
  • Cada slide entra com a sua BASE visível (título, fonte e o que abre a fala).
  • O elemento principal entra SOZINHO logo depois (gráfico «Revelar» na direção do tempo; diagrama por blocos).
  • Cada CLIQUE revela o bloco seguinte no momento em que o guião fala dele (0 a 3 cliques por slide).
  • Os blocos viram GRUPOS nomeados do PowerPoint (Painel de seleção limpo; um efeito por grupo).
  • Quatro efeitos só, sempre os mesmos, com saída suave: Esmaecer (blocos de texto), Flutuar curto (colunas),
    Revelar da esquerda (gráficos, diagramas, divisórias) e Zoom sutil (números-chave).
  • Transição: Esmaecer rápido; Transformar (Morph) onde o mesmo elemento continua: 2→3, 28→29, 35→36.
  • Apêndice (40–45) e referências sem animação.
Uso:  python3 animar_pptx.py <entrada.pptx> <saída.pptx>
O PLANO (zonas em px de uma tela 1920 × 1080) também é lido por guiao.py para escrever os cliques nas notas.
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


def K(*itens):
    return dict(gatilho="clique", itens=list(itens))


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
DUR = {"fade": 450, "rise": 500, "wipe": 800, "zoom": 450}
MORPH = {3: (2, [("01", "!!secnum"), ("Contextoeobjetivos", "!!sectit")], "byObject"),
         29: (28, [("DemonstraçãodoSEEDS", "!!demo")], "byObject"),
         36: (35, [("Conclusõesetrabalhosfuturos", "!!concl"), ("Conclusões", "!!concl")], "byWord")}


def cliques(n):
    """Resumo do roteiro de animação de um slide (para as notas e o guião)."""
    passos = PLANO.get(n, [])
    partes, k = [], 0
    for p in passos:
        nomes = ", ".join(dict.fromkeys(i["nome"] for i in p["itens"] if i["nome"] != "Divisória"))
        if p["gatilho"] == "auto":
            partes.append(f"entra sozinho: {nomes}")
        else:
            k += 1
            partes.append(f"clique {k}: {nomes}")
    return partes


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
        out.append(dict(id=int(cid.group(1)), nome=cid.group(2), tipo=m.group(1), x=X, y=Y, w=W, h=H,
                        texto="".join(re.findall(r"<a:t>([^<]*)</a:t>", x)), txt="<p:txBody>" in x,
                        ini=m.start(), fim=m.end(), xml=x))
    return out


def norm(t):
    return re.sub(r"\s+", "", t)


# ───────────────────────────────────────────── efeitos
class Ids:
    def __init__(self):
        self.n = 2

    def __call__(self):
        self.n += 1
        return self.n


def _vis(ids, sp):
    return (f'<p:set><p:cBhvr><p:cTn id="{ids()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>')


def _filtro(ids, sp, filtro, dur, suave=""):
    return (f'<p:animEffect transition="in" filter="{filtro}"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}"{suave}/>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>')


def _anim(ids, sp, attr, de, ate, dur):
    return (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}" decel="100000" fill="hold"/>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:tavLst><p:tav tm="0"><p:val><p:strVal val="{de}"/></p:val></p:tav>'
            f'<p:tav tm="100000"><p:val><p:strVal val="{ate}"/></p:val></p:tav></p:tavLst></p:anim>')


def efeito(ids, sp, ef, atraso, dur, no):
    cid = ids()
    if ef == "wipe":
        pre, sub = 22, 8
        corpo = _vis(ids, sp) + _filtro(ids, sp, "wipe(left)", dur, ' decel="60000"')
    elif ef == "rise":
        pre, sub = 42, 0
        corpo = (_vis(ids, sp) + _filtro(ids, sp, "fade", dur)
                 + _anim(ids, sp, "ppt_x", "#ppt_x", "#ppt_x", dur) + _anim(ids, sp, "ppt_y", "#ppt_y+0.02", "#ppt_y", dur))
    elif ef == "zoom":
        pre, sub = 53, 16
        corpo = (_vis(ids, sp) + _anim(ids, sp, "ppt_w", "#ppt_w*0.82", "#ppt_w", dur)
                 + _anim(ids, sp, "ppt_h", "#ppt_h*0.82", "#ppt_h", dur) + _filtro(ids, sp, "fade", dur))
    else:
        pre, sub = 10, 0
        corpo = _vis(ids, sp) + _filtro(ids, sp, "fade", dur)
    return (f'<p:par><p:cTn id="{cid}" presetID="{pre}" presetClass="entr" presetSubtype="{sub}" fill="hold" grpId="0" '
            f'nodeType="{no}"><p:stCondLst><p:cond delay="{int(atraso)}"/></p:stCondLst><p:childTnLst>{corpo}'
            f'</p:childTnLst></p:cTn></p:par>')


def timing(passos, bld):
    """passos = [(gatilho, [(spid, efeito, atraso, dur)])]."""
    ids = Ids()
    grupos = []
    for gat, efs in passos:
        if not efs:
            continue
        efs = sorted(efs, key=lambda e: e[2])
        cond = ('<p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>'
                if gat == "auto" and not grupos else '<p:cond delay="indefinite"/>')
        no0 = "afterEffect" if gat == "auto" else "clickEffect"
        c1, c2 = ids(), ids()
        corpo = "".join(efeito(ids, sp, ef, a, d, no0 if i == 0 else "withEffect") for i, (sp, ef, a, d) in enumerate(efs))
        grupos.append(f'<p:par><p:cTn id="{c1}" fill="hold"><p:stCondLst>{cond}</p:stCondLst><p:childTnLst>'
                      f'<p:par><p:cTn id="{c2}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                      f'{corpo}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    if not grupos:
        return ""
    bl = "".join(f'<p:bldP spid="{sp}" grpId="0"{"" if tx else " animBg=\"1\""}/>' for sp, tx in bld)
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
            + "".join(grupos) +
            '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>'
            '</p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>'
            '</p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
            + (f"<p:bldLst>{bl}</p:bldLst>" if bl else "") + "</p:timing>")


def transicao(n):
    if n == 1:
        return ""
    mc = '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
    if n in MORPH:
        return (mc + '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
                'xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">'
                f'<p:transition spd="slow" p14:dur="1000"><p159:morph option="{MORPH[n][2]}"/></p:transition></mc:Choice>'
                '<mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
    return (mc + '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" Requires="p14">'
            '<p:transition spd="fast" p14:dur="450"><p:fade/></p:transition></mc:Choice>'
            '<mc:Fallback><p:transition spd="fast"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')


# ───────────────────────────────────────────── um slide
def processar(n, xml):
    objs = objetos(xml)
    # nomes únicos por slide e nomes forçados da Transformação
    forc = {}
    for dst, (src, pares, _) in MORPH.items():
        if n in (src, dst):
            forc.update({t: nome for t, nome in pares})
    usados, novo_xml, pos = set(), [], 0
    for o in objs:
        nome = o["nome"] if o["nome"] == "Fundo" else f"s{n:02d} {o['nome']}"
        t = norm(o["texto"])
        if t in forc and forc[t] not in usados:
            nome = forc[t]; usados.add(nome)
        novo_xml.append(xml[pos:o["ini"]]); novo_xml.append(o["xml"].replace(f'name="{o["nome"]}"', f'name="{nome}"', 1))
        pos = o["fim"]
    novo_xml.append(xml[pos:])
    xml = "".join(novo_xml)
    objs = objetos(xml)

    plano = PLANO.get(n, [])
    itens = [(si, it) for si, p in enumerate(plano) for it in p["itens"]]
    regra = REGRA.get(n, "ultimo")
    dono = {}
    for o in objs:
        if o["nome"] == "Fundo" or o["y"] + o["h"] < 165 or o["y"] > 925:
            continue
        if o["nome"].startswith("!!") and n in MORPH:
            continue
        if o["tipo"] == "pic" and o["w"] * o["h"] > 0.75 * AREA_UTIL:
            continue                                            # moldura/estrutura do slide: fica parada
        x0, y0, x1, y1 = o["x"], o["y"], o["x"] + o["w"], o["y"] + o["h"]
        cont, inter = [], []
        for k, (si, it) in enumerate(itens):
            a, b, c, d = it["reg"]
            ov = max(0, min(x1, c) - max(x0, a)) * max(0, min(y1, d) - max(y0, b))
            area = max(1.0, o["w"] * o["h"])
            if (x0 >= a - 6 and y0 >= b - 6 and x1 <= c + 6 and y1 <= d + 6) or ov >= 0.85 * area:
                cont.append(((c - a) * (d - b), k))
            if ov > 0 or (o["w"] < 1 or o["h"] < 1) and a <= (x0 + x1) / 2 <= c and b <= (y0 + y1) / 2 <= d:
                inter.append((ov, k))
        if cont:
            dono[o["id"]] = min(cont)[1]
        elif inter:
            dono[o["id"]] = (max(inter)[1] if regra == "maior"
                             else max(inter, key=lambda e: (itens[e[1]][0], itens[e[1]][1]["atraso"]))[1])
    # grupos: membros (exceto os de nome forçado) viram <p:grpSp> na posição do primeiro membro
    membros = {}
    for o in objs:
        if o["id"] in dono:
            membros.setdefault(dono[o["id"]], []).append(o)
    prox = max(o["id"] for o in objs) + 1
    alvo, bld = {}, []
    trocas = {}                                                  # ini do 1.º membro → xml do grupo; demais membros removidos
    remover = set()
    for k, ms in membros.items():
        nome = itens[k][1]["nome"]
        soltos = [o for o in ms if o["nome"].startswith("!!")]
        grp = [o for o in ms if not o["nome"].startswith("!!")]
        alvo[k] = [o["id"] for o in soltos]
        for o in soltos:
            bld.append((o["id"], o["txt"]))
        if len(grp) == 1:
            o = grp[0]
            trocas[o["ini"]] = (o["fim"], o["xml"].replace(f'name="{o["nome"]}"', f'name="{nome}"', 1))
            alvo[k].append(o["id"])
            if o["tipo"] == "sp":
                bld.append((o["id"], o["txt"]))
        elif grp:
            X0 = min(o["x"] for o in grp); Y0 = min(o["y"] for o in grp)
            X1 = max(o["x"] + o["w"] for o in grp); Y1 = max(o["y"] + o["h"] for o in grp)
            off = f'<a:off x="{round(X0 * EMU_PX)}" y="{round(Y0 * EMU_PX)}"/>'
            ext = f'<a:ext cx="{max(1, round((X1 - X0) * EMU_PX))}" cy="{max(1, round((Y1 - Y0) * EMU_PX))}"/>'
            chf = off.replace("a:off", "a:chOff"); che = ext.replace("a:ext", "a:chExt")
            g = (f'<p:grpSp><p:nvGrpSpPr><p:cNvPr id="{prox}" name="{nome}"/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
                 f'<p:grpSpPr><a:xfrm>{off}{ext}{chf}{che}</a:xfrm></p:grpSpPr>'
                 + "".join(o["xml"] for o in sorted(grp, key=lambda o: o["ini"])) + "</p:grpSp>")
            pri = min(grp, key=lambda o: o["ini"])
            trocas[pri["ini"]] = (pri["fim"], g)
            for o in grp:
                if o is not pri:
                    remover.add(o["ini"])
            alvo[k].append(prox)
            prox += 1
    partes, pos = [], 0
    for o in objs:
        if o["ini"] in trocas:
            partes.append(xml[pos:o["ini"]]); partes.append(trocas[o["ini"]][1]); pos = o["fim"]
        elif o["ini"] in remover:
            partes.append(xml[pos:o["ini"]]); pos = o["fim"]
    partes.append(xml[pos:])
    xml = "".join(partes)

    passos = []
    for si, p in enumerate(plano):
        efs = []
        for k, (sj, it) in enumerate(itens):
            if sj != si:
                continue
            ef, dur = it["ef"], it["dur"] or DUR[it["ef"]]
            for sp in alvo.get(k, []):
                solto = any(o["id"] == sp and o["nome"].startswith("!!") for o in objs)
                efs.append((sp, "fade" if solto else ef, it["atraso"] + (120 if solto else 0), 450 if solto else dur))
        passos.append((p["gatilho"], efs))
    extra = transicao(n) + timing(passos, sorted(set(bld)))
    xml = xml.replace("</p:clrMapOvr>", "</p:clrMapOvr>" + extra, 1)
    vazios = [it["nome"] for k, (si, it) in enumerate(itens) if not alvo.get(k)]
    return xml, passos, vazios


if __name__ == "__main__":
    ENT, SAI = sys.argv[1], sys.argv[2]
    zin = zipfile.ZipFile(ENT)
    zout = zipfile.ZipFile(SAI, "w", zipfile.ZIP_DEFLATED)
    for item in zin.infolist():
        dados = zin.read(item.filename)
        m = re.fullmatch(r"ppt/slides/slide(\d+)\.xml", item.filename)
        if m:
            n = int(m.group(1))
            xml, passos, vazios = processar(n, dados.decode("utf-8"))
            dados = xml.encode("utf-8")
            if passos or n in MORPH:
                k = sum(1 for g, e in passos if g == "clique")
                auto = max((a + d for g, e in passos if g == "auto" for _, _, a, d in e), default=0)
                print(f"{n:>2}: {k} clique(s) · base + automático em {auto / 1000:.1f} s"
                      + (f" · Transformar ({MORPH[n][2]})" if n in MORPH else "")
                      + (f" · SEM OBJETOS: {vazios}" if vazios else ""))
        zout.writestr(item, dados)
    zout.close()
