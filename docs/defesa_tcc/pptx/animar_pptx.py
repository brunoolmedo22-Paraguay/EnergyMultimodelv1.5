"""Anima o PPTX seccionado (saída de exportar_nativo.js): transições e entradas rápidas, automáticas.

Regras (curtas e discretas):
  • Transição: «Esmaecer» rápido entre os slides; «Transformar» (Morph) onde o mesmo elemento continua:
      2 → 3   o «01 · Contexto e objetivos» do sumário cresce até o separador;
      28 → 29 «Demonstração do SEEDS» encolhe do separador escuro para o título;
      35 → 36 a palavra «Conclusões» viaja do separador para o título (Morph por palavra).
  • Entrada: tudo o que fica abaixo do título aparece sozinho, sem clique, em blocos na ordem de leitura:
      blocos comuns «Flutuar» (esmaecer + subida curta); gráficos largos «Revelar» da esquerda;
      linhas longas «Revelar»; diagramas grandes aparecem varrendo da esquerda para a direita.
    Cada slide monta em ≈ 1–1,5 s. Título, rodapé e fonte ficam parados. Apêndice (40–45): sem animação.
Uso: python3 animar_pptx.py <entrada.pptx> <saída.pptx>
"""
import re
import sys
import zipfile

ENT, SAI = sys.argv[1], sys.argv[2]
EMU_PX = 6350                                   # 1 px (tela de 1920) = 6350 EMU
APENDICE = set(range(40, 46))
MORPH = {  # destino: (origem, [(texto na origem, texto no destino, nome)], opção)
    3: (2, [("01", "01", "!!secnum"), ("Contextoeobjetivos", "Contextoeobjetivos", "!!sectit")], "byObject"),
    29: (28, [("DemonstraçãodoSEEDS", "DemonstraçãodoSEEDS", "!!demo")], "byObject"),
    36: (35, [("Conclusõesetrabalhosfuturos", "Conclusões", "!!concl")], "byWord"),
}
FORCADOS = {}                                   # slide → {texto normalizado: nome}
for dst, (src, pares, _) in MORPH.items():
    for ts, td, nome in pares:
        FORCADOS.setdefault(src, {})[ts] = nome
        FORCADOS.setdefault(dst, {})[td] = nome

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
        texto = "".join(re.findall(r"<a:t>([^<]*)</a:t>", x))
        sz = [int(v) for v in re.findall(r' sz="(\d+)"', x)]
        geo = re.search(r'prst="(\w+)"', x)
        out.append(dict(id=int(cid.group(1)), nome=cid.group(2), tipo=m.group(1), x=X, y=Y, w=W, h=H,
                        texto=texto, sz=max(sz) / 100 if sz else 0, geo=geo.group(1) if geo else "",
                        ini=m.start(), fim=m.end()))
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


def _set(ids, sp):
    return (f'<p:set><p:cBhvr><p:cTn id="{ids()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>')


def _anim(ids, sp, attr, de, ate, dur):
    return (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}" fill="hold"/>'
            f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl><p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:tavLst><p:tav tm="0"><p:val><p:strVal val="{de}"/></p:val></p:tav>'
            f'<p:tav tm="100000"><p:val><p:strVal val="{ate}"/></p:val></p:tav></p:tavLst></p:anim>')


def efeito(ids, sp, tipo, atraso, primeiro):
    nt = "afterEffect" if primeiro else "withEffect"
    cid = ids()
    if tipo == "wipe":
        dur, pre, sub = 550, 22, 8
        corpo = _set(ids, sp) + (f'<p:animEffect transition="in" filter="wipe(left)"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}"/>'
                                 f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>')
    elif tipo == "float":
        dur, pre, sub = 450, 42, 0
        corpo = (_set(ids, sp)
                 + f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}"/>'
                   f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>'
                 + _anim(ids, sp, "ppt_x", "#ppt_x", "#ppt_x", dur)
                 + _anim(ids, sp, "ppt_y", "#ppt_y+0.025", "#ppt_y", dur))
    else:  # fade
        dur, pre, sub = 400, 10, 0
        corpo = _set(ids, sp) + (f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{ids()}" dur="{dur}"/>'
                                 f'<p:tgtEl><p:spTgt spid="{sp}"/></p:tgtEl></p:cBhvr></p:animEffect>')
    return (f'<p:par><p:cTn id="{cid}" presetID="{pre}" presetClass="entr" presetSubtype="{sub}" fill="hold" grpId="0" '
            f'nodeType="{nt}"><p:stCondLst><p:cond delay="{int(atraso)}"/></p:stCondLst><p:childTnLst>{corpo}'
            f'</p:childTnLst></p:cTn></p:par>')


def timing(lista, sps):
    """lista = [(spid, tipo, atraso_ms)] em ordem de atraso."""
    ids = Ids()
    efs = "".join(efeito(ids, sp, t, a, i == 0) for i, (sp, t, a) in enumerate(lista))
    bld = "".join(f'<p:bldP spid="{sp}" grpId="0" animBg="1"/>' for sp in sps)
    return ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
            '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
            '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/>'
            '<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{efs}'
            '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>'
            '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
            '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
            '</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
            + (f"<p:bldLst>{bld}</p:bldLst>" if bld else "") + "</p:timing>")


def transicao(n):
    if n == 1:
        return ""
    if n in MORPH:
        opc = MORPH[n][2]
        return ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
                '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
                'xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159">'
                f'<p:transition spd="slow" p14:dur="1100"><p159:morph option="{opc}"/></p:transition></mc:Choice>'
                '<mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
    return ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
            '<mc:Choice xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" Requires="p14">'
            '<p:transition spd="fast" p14:dur="400"><p:fade/></p:transition></mc:Choice>'
            '<mc:Fallback><p:transition spd="fast"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')


# ───────────────────────────────────────────── plano de montagem de um slide
def plano(n, objs):
    anim = []
    for o in objs:
        if o["nome"] == "Fundo" or (o["nome"].startswith("!!") and n in MORPH):   # chega pela Transformação
            continue
        if o["y"] + o["h"] < 165 or o["y"] > 925:          # título, legenda do topo, fonte, rodapé
            continue
        if o["w"] * o["h"] > 0.8 * 1920 * 1080:
            continue
        anim.append(o)
    if not anim:
        return []
    longa = lambda o: o["nome"].startswith("Linha") and (o["w"] > 900 or o["h"] > 380)
    soltas = [o for o in anim if longa(o)]
    resto = [o for o in anim if not longa(o)]
    # blocos = componentes conexos das caixas ampliadas
    g = 16
    pai = list(range(len(resto)))

    def acha(i):
        while pai[i] != i:
            pai[i] = pai[pai[i]]
            i = pai[i]
        return i

    for i, a in enumerate(resto):
        for j in range(i + 1, len(resto)):
            b = resto[j]
            if (a["x"] - g < b["x"] + b["w"] and b["x"] - g < a["x"] + a["w"]
                    and a["y"] - g < b["y"] + b["h"] and b["y"] - g < a["y"] + a["h"]):
                pai[acha(i)] = acha(j)
    blocos = {}
    for i, o in enumerate(resto):
        blocos.setdefault(acha(i), []).append(o)
    grupos = [dict(objs=v, longa=False) for v in blocos.values()] + [dict(objs=[o], longa=True) for o in soltas]
    for gr in grupos:
        xs = [o["x"] for o in gr["objs"]]; ys = [o["y"] for o in gr["objs"]]
        gr["x0"], gr["y0"] = min(xs), min(ys)
        gr["x1"] = max(o["x"] + o["w"] for o in gr["objs"]); gr["y1"] = max(o["y"] + o["h"] for o in gr["objs"])
        gr["area"] = (gr["x1"] - gr["x0"]) * (gr["y1"] - gr["y0"])
    # ordem de leitura: faixas de 70 px, depois x
    grupos.sort(key=lambda gr: (round(gr["y0"] / 70), gr["x0"]))
    k = len(grupos)
    passo = 150 if k <= 8 else max(60, 1100 / (k - 1))
    lista = []
    for i, gr in enumerate(grupos):
        t0 = i * passo
        varre = max(250, min(700, 1050 - t0))             # o slide inteiro monta em ≈ 1,6 s
        if gr["longa"]:
            o = gr["objs"][0]
            lista.append((o["id"], "wipe" if o["w"] > o["h"] else "fade", t0))
            continue
        grande = gr["area"] > 0.22 * 1700 * 740 and len(gr["objs"]) >= 8
        for o in gr["objs"]:
            if grande:                                     # diagrama: varre da esquerda para a direita
                fr = (o["x"] - gr["x0"]) / max(1, gr["x1"] - gr["x0"])
                lista.append((o["id"], "fade", t0 + fr * varre))
            elif o["tipo"] == "pic" and o["w"] > 260 and o["h"] > 110:
                lista.append((o["id"], "wipe", t0))
            elif o["nome"].startswith("Linha") and o["w"] > 2 * max(o["h"], 1):
                lista.append((o["id"], "wipe", t0))
            else:
                lista.append((o["id"], "float" if not grande else "fade", t0))
    teto = max((a for _, _, a in lista), default=0)
    if teto > 1050:                                        # ninguém começa depois de 1,05 s
        lista = [(sp, t, a * 1050 / teto) for sp, t, a in lista]
    lista.sort(key=lambda e: e[2])
    return lista


# ───────────────────────────────────────────── processamento
zin = zipfile.ZipFile(ENT)
zout = zipfile.ZipFile(SAI, "w", zipfile.ZIP_DEFLATED)
resumo = []
for item in zin.infolist():
    dados = zin.read(item.filename)
    m = re.fullmatch(r"ppt/slides/slide(\d+)\.xml", item.filename)
    if m:
        n = int(m.group(1))
        xml = dados.decode("utf-8")
        objs = objetos(xml)
        # nomes únicos por slide (evita casamentos acidentais da Transformação) e nomes forçados do Morph
        forc = FORCADOS.get(n, {})
        usados = set()
        for o in reversed(objs):
            novo = o["nome"]
            if o["nome"] != "Fundo":
                novo = f"s{n:02d} {o['nome']}"
            t = norm(o["texto"])
            if t in forc and forc[t] not in usados:
                novo = forc[t]; usados.add(novo)
            seg = xml[o["ini"]:o["fim"]].replace(f'name="{o["nome"]}"', f'name="{novo}"', 1)
            xml = xml[:o["ini"]] + seg + xml[o["fim"]:]
            o["nome"] = novo
        faltam = set(forc.values()) - usados
        if faltam:
            print(f"AVISO slide {n}: não achei {faltam}")
        objs = objetos(xml)
        lista = [] if n in APENDICE else plano(n, objs)
        sps = sorted({sp for sp, _, _ in lista if any(o["id"] == sp and o["tipo"] == "sp" for o in objs)})
        extra = transicao(n) + (timing(lista, sps) if lista else "")
        xml = xml.replace("</p:clrMapOvr>", "</p:clrMapOvr>" + extra, 1)
        dados = xml.encode("utf-8")
        fim = max((a for _, _, a in lista), default=0)
        resumo.append(f"{n:>2}: {len(lista):>3} entradas · monta em {(fim + 550) / 1000 if lista else 0:.1f} s"
                      + (f" · Morph ({MORPH[n][2]})" if n in MORPH else ""))
    zout.writestr(item, dados)
zout.close()
print("\n".join(resumo))
