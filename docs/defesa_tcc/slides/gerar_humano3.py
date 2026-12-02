"""Deck «humano» final (mix escolhido pelo Bruno slide a slide, 2/12/2026) — saída: slides/HM_NN.html + pptx/deck_humano_M.json.
Origem de cada slide em MIX. Slides novos ou ajustados aqui:
  8  B1 em cima (logo e frase lado a lado) + B2 embaixo (quatro colunas)
  10, 11  B2 com o título na cor do recurso
  13  equação centrada (B2) · recursos em seis colunas com o nome na cor do recurso · parte de baixo da B2
  15  B2 com a eq. 16 acima do texto «Por que valor futuro?»
  19  B2 com fundo cinza muito leve nos cartões e melhor uso da altura
  25, 27  configurações em matriz (recursos × casos), recursos, malha temporal e parâmetros em faixa
  28  separador 05 invertido (fundo navy, número lima, título branco), como o cartão 05 do sumário
  31  sem o contêiner: gráfico do SEEDS à esquerda, resultados soltos à direita
  33  despachos do SEEDS mantidos; comparação embaixo sem cartões nem a caixa vermelha do «1,93 ×»
  34  B1 refinado · 36  B1 sem a pergunta e sem o «Sim, …»"""
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_humano2 as H2
from gerar_humano import div, ul, salvar, SEC, PITCH, FRASE
from gerar_humano2 import hr, vr, topo, eqd, X0, X1, Y0, Y1, W
from gerar_slide16 import NAVY, TEAL, BAT, PEM, T, SOLAR, REDE, WIND, CSSM, HEAD
from gerar_slide8 import rodape

D = os.path.dirname(os.path.abspath(__file__))
LEVE = "#F6F8F8"


# ===================================================================== 8 · O SEEDS (mix)
def s08():
    s, h = "", ""
    h += '<img src="../capa/assets/seeds.png" style="position:absolute;left:110px;top:186px;width:470px">'
    h += div(660, 200, 1150, None, FRASE, "", "font:700 40px/1.38 Gelasio,serif;color:#14213D")
    s += hr(X0, X1, 430)
    cw = (W - 3 * 70) / 4
    for i, (q, r) in enumerate(PITCH):
        x = X0 + i * (cw + 70)
        if i:
            s += vr(x - 35, 470, Y1 - 20)
        h += div(x, 474, cw, None, f'<div class="h2" style="color:#1F7A6D;margin-bottom:16px;font-size:31px">{q}</div>{r}', "tx", "font-size:27px;line-height:1.55")
    return salvar("M", 8, "O SEEDS", s, h, "")


# ===================================================================== 13 · O MILP da microrrede (mix)
def s13():
    import gerar_slide12_v2 as G
    s, h = "", ""
    h += eqd(G.SVG["e11"], X0, Y0 - 6, W, 80, 40, "center", "eq. 11") + eqd(G.SVG["ren"], X0, Y0 + 74, W, 48, 26)
    rec = [(SOLAR, "Solar", "i_fv", "potência disponível (dado)"), (WIND, "Eólica", "i_eol", "potência disponível (dado)"),
           (BAT, "Bateria", "i_bat", "carga ou descarga"), (PEM, "Célula a combustível", "i_pem", "estado, partida e parada"),
           (REDE, "Rede (PCC)", "i_pcc", "importa ou exporta"), (NAVY, "Demanda", "i_dem", "dado da previsão")]
    cw = W / 6
    s += hr(X0, X1, 318) + hr(X0, X1, 560)
    for i, (cor, nome, tx, sub) in enumerate(rec):
        x = X0 + i * cw
        if i:
            s += vr(x, 336, 542)
        h += div(x, 346, cw, None, nome, "", f"font:700 27px Gelasio,serif;color:{cor};text-align:center")
        h += eqd(G.SVG[tx], x + 8, 398, cw - 16, 76, 32)
        h += div(x + 14, 486, cw - 28, None, sub, "sm", "text-align:center;font-size:21px")
    h += div(X0, 590, 800, None, "O que se minimiza", "h2") + eqd(G.SVG["e10"], X0, 648, 800, 240, 29)
    s += vr(960, 590, Y1)
    h += div(1020, 590, 790, None, "As binárias ligam as restrições", "h2")
    for j, k in enumerate(("e12", "e13a", "e13b")):
        h += eqd(G.SVG[k], 1020, 664 + j * 76, 790, 64, 28, "flex-start")
    s += f'<rect x="1440" y="92" width="24" height="24" rx="4" fill="{G.CT}"/>' + T(1474, 112, "contínua", 22, 700, NAVY)
    s += f'<rect x="1620" y="92" width="24" height="24" rx="4" fill="{G.BN}"/>' + T(1654, 112, "binária", 22, 700, NAVY)
    return salvar("M", 13, "O MILP da microrrede", s, h,
                  "Fonte: eq. 10–13 do artigo (Seção 4.1). P<sub>ren</sub> é a renovável aproveitada; a diferença para a disponível é vertimento.")


# ===================================================================== 15 · Valor futuro (B2 com a eq. 16 acima do texto)
def s15():
    import gerar_slide15 as G
    s, h = "", ""
    h += eqd(G.SVG["e17"], X0, Y0, W, 160, 40, "center", "eq. 17")
    s += hr(X0, X1, 370)
    cw = (W - 2 * 80) / 3
    xs = [X0 + i * (cw + 80) for i in range(3)]
    h += div(xs[0], 398, cw, None, "Por que valor futuro?", "h2")
    h += eqd(G.SVG["e16"], xs[0], 456, cw, 84, 21, "flex-start", "eq. 16")
    h += div(xs[0], 566, cw, None, "O MPC só enxerga <b>N intervalos</b>; o que vem depois precisa entrar como custo. Pela relação de Bellman, "
             "decidir bem é somar o custo de agora ao <i>custo de continuar</i>. Se esse custo for exato, a janela reproduz o "
             "<b>ótimo do horizonte completo</b>.", "tx", "font-size:24px")
    h += div(xs[1], 398, cw, None, "Quanto vale o kWh guardado", "h2")
    s += G.eixo(xs[1] + 10, xs[1] + cw - 10, 470, 720) + G.curva_convexa(xs[1] + 10, xs[1] + cw - 10, 470, 720, e0=.40, fs=21)
    h += eqd(G.SVG["e18"], xs[1], 776, cw, 56, 32)
    h += div(xs[1], 840, cw, None, "Em R$/kWh: o <b>valor da água</b> da energia armazenada.", "sm", "text-align:center")
    h += div(xs[2], 398, cw, None, "Por que não os duais do MILP", "h2")
    s += G.eixo(xs[2] + 10, xs[2] + cw - 10, 470, 700) + G.curva_nconvexa(xs[2] + 10, xs[2] + cw - 10, 470, 700)
    h += div(xs[2], 770, cw, None, "Com decisões inteiras, <i>V</i> pode ser <b>não convexa</b> ou descontínua: a derivada pode não existir e o dual não é preço.", "tx", "font-size:23px")
    s += vr(xs[1] - 40, 396, Y1) + vr(xs[2] - 40, 396, Y1)
    return salvar("M", 15, "Coordenação hierárquica e valor futuro", s, h,
                  "Fonte: eq. 16–18 do artigo (Seção 4.4); [16] Rawlings, Mayne e Diehl; [6] aproximações da função de continuação; [8, 11] valor da água. Curvas esquemáticas.")


# ===================================================================== 19 · Representação energética comum (cartões com fundo leve)
def s19():
    import gerar_slide19 as G
    s, h = "", ""
    cw, gap, yc, hc = (W - 4 * 28) / 5, 28, Y0, 590
    for i, (k, icn, c, nome, como, det, g) in enumerate(G.REC):
        x = X0 + i * (cw + gap)
        cor = c if k != "dem" else NAVY
        s += f'<rect x="{x}" y="{yc}" width="{cw}" height="{hc}" rx="10" fill="{LEVE}"/>'
        s += f'<rect x="{x}" y="{yc}" width="{cw}" height="5" rx="2.5" fill="{cor}"/>'
        p = 28
        h += div(x + p, yc + 40, cw - 2 * p, None, nome, "h2", "font-size:34px")
        h += div(x + p, yc + 118, cw - 2 * p, None, "Entra no MILP como", "sm", "font-size:22px")
        h += div(x + p, yc + 156, cw - 2 * p, None, como, "", f"font:700 32px/1.25 Gelasio,serif;color:{cor}")
        s += hr(x + p, x + cw - p, yc + 290)
        h += div(x + p, yc + 316, cw - 2 * p, None, det, "tx", "font-size:26px")
    h += div(X0, yc + hc + 40, W, None, "<b>Comum a todos:</b> barramento equivalente único; kW líquidos com uma convenção de sinais; potências médias por "
             "intervalo e energias nas fronteiras; a mesma malha de tempo; a não linearidade resolvida <b>antes</b> do MILP.", "tx", "font-size:27px")
    return salvar("M", 19, "Representação energética comum", s, h, "Fonte: Seção 5.2 do artigo; eq. 4 (bateria).")


# ===================================================================== 25/27 · Configuração (matriz de casos)
NOMES = {"grid": ("Rede", REDE), "sun": ("Solar", SOLAR), "bat": ("Bateria", BAT), "h2": ("PEMFC", PEM)}


def s_config(chave, n):
    import gerar_slide24_27 as G
    import gerar_slide24_27_v2 as G2
    c = G.CASOS[chave]
    cfg = G2.CFG[chave]
    s, h = "", ""
    # --- matriz: recursos × casos
    ordem = ["grid", "sun", "bat"] if chave == "ct" else ["sun", "bat", "h2"]
    xl, xc0 = X0, X0 + 240
    cwc = (860 - 240) / len(cfg)
    for j, (nome, *_r) in enumerate(cfg):
        h += div(xc0 + j * cwc, Y0 - 6, cwc, None, nome, "", "font:700 38px Gelasio,serif;color:#14213D;text-align:center")
    s += hr(xl, xc0 + len(cfg) * cwc, Y0 + 50)
    for i, k in enumerate(ordem):
        y = Y0 + 84 + i * 50
        nome, cor = NOMES[k]
        h += div(xl, y - 18, 230, None, nome, "", f"font:700 27px Gelasio,serif;color:{cor}")
        for j, (cn, recs, ini, res) in enumerate(cfg):
            cx = xc0 + j * cwc + cwc / 2
            if k in recs:
                s += f'<circle cx="{cx}" cy="{y}" r="15" fill="{cor}"/>'
            else:
                s += f'<line x1="{cx-12}" x2="{cx+12}" y1="{y}" y2="{y}" stroke="#C9D3DD" stroke-width="3" stroke-linecap="round"/>'
    yb = Y0 + 84 + len(ordem) * 50 - 16
    s += hr(xl, xc0 + len(cfg) * cwc, yb)
    fmt = ((lambda i: f"{round(i[0]*100)}&nbsp;%<br><span style='font:500 19px Manrope;color:#7B8794'>{i[1]}&nbsp;kWh</span>")
           if chave == "ct" else (lambda i: f"{round(i[0]*100)}&nbsp;% ({i[1]}&nbsp;kWh)"))
    linhas = [("Bateria no início", [fmt(i) if i else "—" for _, _, i, _ in cfg])]
    passo = 70 if chave == "ct" else 44
    if chave == "emb":
        linhas.append(("Reserva final", [r[1].replace("Termina com ", "").replace("Sem reserva final", "nenhuma") if r else "—" for *_, r in cfg]))
    for i, (rot, vals) in enumerate(linhas):
        y = yb + 12 + i * passo
        h += div(xl, y, 240, None, rot, "sm", "font-size:22px;color:#14213D;font-weight:700")
        for j, val in enumerate(vals):
            h += div(xc0 + j * cwc, y, cwc, None, val, "", "font:600 22px Manrope;color:#2D3748;text-align:center;white-space:nowrap")
    h += div(xl, yb + 12 + len(linhas) * passo + 4, 900, None, G2.NOTA[chave], "sm", "font-size:20px;line-height:1.35")
    # --- recursos (à direita)
    s += vr(1010, Y0, 520)
    xr = 1060
    rec = c["grupos"][0][1]
    cores = {"Fotovoltaica": SOLAR, "Bateria": BAT, "Rede (PCC)": REDE, "PEMFC": PEM}
    h += div(xr, Y0 - 4, 750, None, "Recursos", "h2")
    for i, (lab, val, prov) in enumerate(rec):
        y = Y0 + 60 + i * 104
        h += div(xr, y, 750, None, f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
                 f'<span style="font:700 26px Gelasio,serif;color:{cores.get(lab, NAVY)}">{lab}</span>'
                 f'<span style="font:600 19px Manrope;color:#7B8794">{prov}</span></div>'
                 f'<div style="font:600 25px/1.35 Manrope;color:#14213D;margin-top:4px">{val}</div>')
    # --- malha temporal
    ym = 640
    a, b = G.malha(c, 150, ym, 1620, legenda="cima", k=24 if chave == "ct" else 2)
    s += a; h += b
    # --- execução e gerenciamento em faixa
    yf = 796
    s += hr(X0, X1, yf - 14)
    grupos = [c["grupos"][1], c["grupos"][2]]
    itens = [(g, lab, val) for g, rows in grupos for lab, val, _ in rows]
    cw = W / len(itens)
    for i, (g, lab, val) in enumerate(itens):
        x = X0 + i * cw
        if i == 0 or itens[i - 1][0] != g:
            h += div(x, yf, 300, None, g, "", "font:700 22px Gelasio,serif;color:#1F7A6D")
            if i:
                s += vr(x - 6, yf, Y1)
        h += div(x, yf + 38, cw - 16, None, f'<div style="font:500 19px Manrope;color:#7B8794">{lab}</div>'
                 f'<div style="font:700 21px/1.3 Manrope;color:#14213D;margin-top:2px">{val}</div>')
    return salvar("M", n, c["tit_c"], s, h, "Fonte: " + c["ref_c"].replace(" · ", "; ") + ".")


# ===================================================================== 28 · separador 05 invertido
def s28():
    css = (".slide{background:#14213D!important}.ft span{color:#AEB9CC!important}.ft b{color:#fff!important}.ft .sep{background:#3B4B6E!important}"
           ".hl{background:#2B3B5E!important}.pn{color:#fff!important}")
    body = (div(X0, 300, 1500, None, "05", "", "font:700 230px/1 Gelasio,serif;color:#C1FF72")
            + div(X0, 560, 1600, None, "Demonstração do SEEDS", "", "font:700 96px/1.1 Gelasio,serif;color:#fff")
            + div(X0, 690, 600, None, '<span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:#C1FF72;margin-right:14px"></span>ao vivo',
                  "", "font:700 30px Manrope;color:#C1FF72;display:flex;align-items:center")
            + rodape(28).replace("../capa/assets/unila.png", "../capa/assets/unila_branco.png"))
    open(os.path.join(D, "HM_28.html"), "w", encoding="utf-8").write(HEAD.format(css=H2.H.CSSH + css, body=body))
    return "slides/HM_28.html"


# ===================================================================== 31 · Operação do armazenamento (sem contêiner)
def s31():
    import gerar_slide31c as G
    from gerar_slide31b import CSS_SEEDS, legenda, GRID, FUT, INK, INK3, BAT as BATS
    s, h = "", ""
    leg = legenda(X0, Y0 - 8, 860).replace("margin-right:26px", "margin-right:18px")
    it = leg.split('<span class="leg">')
    h += it[0] + "".join('<span class="leg">' + it[i] for i in (3, 1, 2, 4, 5, 6))
    f_, fh = G.figura("seeds_c4_dia", X0 - 10, Y0 + 38, 1.6)
    s += f_; h += fh
    xr, wr = 1040, 770
    s += vr(1000, Y0, Y1)
    lin = [("até 12:45", "#14213D", "Preserva o estoque inicial", "60 kWh", "fora de ponta valeria só 0,44 R$/kWh"),
           ("12:45–18:00", "#14213D", "Carrega fora de ponta", "60 → 178 kWh", "SOC de 30 para 89 %"),
           ("18:00–21:00", GRID, "Descarrega no limite do banco", "50 kW", "178 → 20 kWh")]
    h += div(xr, Y0 - 4, wr, None, "Bateria em C4", "h2", "font-size:30px")
    for i, (hora, cor, a, v, sub) in enumerate(lin):
        y = Y0 + 52 + i * 70
        h += div(xr, y, wr, None,
                 f'<div style="display:grid;grid-template-columns:170px 1fr auto;align-items:baseline;gap:14px">'
                 f'<b style="font:800 22px Manrope;color:{cor}">{hora}</b><span class="tx" style="font-size:23px">{a}</span>'
                 f'<b style="font:700 28px Archivo,Manrope;color:#14213D;white-space:nowrap;text-align:right">{v}</b></div>'
                 f'<div style="font:500 18px Manrope;color:#7B8794;text-align:right">{sub}</div>')
    s += hr(xr, X1, 452)
    h += div(xr, 474, wr, None, "Energia entregue pela bateria na ponta", "h2", "font-size:30px")
    h += div(xr, 522, wr, None, '<span style="font:700 50px Archivo,Manrope;color:#14213D">150 kWh</span>'
             '<span class="sm" style="margin-left:14px">de 18:00 a 21:00, a 1,94 R$/kWh</span>')
    for i, (a, v, w) in enumerate((("Comprados da rede na ponta, custariam", "R$ 290,84", 500), ("Carregar fora de ponta custou a mais", "− R$ 54,90", 500),
                                    ("Ganho líquido da bateria", "R$ 235,94", 800))):
        y = 600 + i * 46
        h += div(xr, y, wr, None, f'<div style="display:flex;justify-content:space-between;font:{w} 24px Manrope;color:#14213D">'
                 f'<span>{a}</span><b style="font:700 {30 if w == 800 else 26}px Archivo,Manrope">{v}</b></div>')
    s += hr(xr, X1, 752)
    h += div(xr, 772, wr, None, "Carga decidida antes de a ponta entrar no horizonte do MPC (C3)", "h3", "font-size:25px")
    h += div(xr, 820, wr, None, f'<div style="display:flex;gap:22px;align-items:center"><b style="font:700 56px Archivo,Manrope;color:{FUT}">50,3&nbsp;%</b>'
             '<span class="sm" style="font-size:21px">da carga foi decidida antes de a ponta entrar no horizonte do MPC: <b style="color:#14213D">só o valor futuro</b> '
             'indicava que guardar valia a pena.</span></div>')
    body = ('<link rel="stylesheet" href="assets/fonts_seeds.css">' + '<div class="tt">Operação do armazenamento</div>'
            + f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">{s}</svg>' + h
            + '<div class="ref">Fonte: Tabela 7.1, Fig. 7.1–7.2 e Seção 7.1 do artigo; figura gerada pelo SEEDS a partir da rodada C4.</div>' + rodape(31))
    open(os.path.join(D, "HM_31.html"), "w", encoding="utf-8").write(HEAD.format(css=H2.H.CSSH + CSS_SEEDS + G.CSS_31, body=body))
    return "slides/HM_31.html"


# ===================================================================== 33 · Embarcação C5 × C6 (sem cartões embaixo)
def s33():
    import gerar_slide33b as G
    s, h = "", ""
    for x, cor, c, cond, nome, notas in (
            (110, G.C5, "C5", "bateria a 50 % · reserva final ≥ 45 kWh", "seeds_c5_op", [(75, "75 → 45 kWh", 4)]),
            (974, G.C6, "C6", "bateria a 12 % · sem reserva final", "seeds_c6_op", [(18, "18 → 15 kWh (limite de 10 %)", 4)])):
        a, b = G.painel(x, 166, 836, 482, cor, c, cond, nome, notas); s += a; h += b
    h += G.legenda(656)
    cols = [("Hidrogênio consumido", ("2,156&nbsp;kg", "R$&nbsp;21,56"), ("4,163&nbsp;kg", "R$&nbsp;41,63"), "C6 consome <b>1,93 vez</b> o hidrogênio de C5.", None),
            ("Energia suprida pela PEMFC", ("49,6&nbsp;%", "entre 10 e 19,9&nbsp;kW"), ("88,0&nbsp;%", "entre 20 e 44,3&nbsp;kW"), "", None),
            ("Papel da bateria", ("Variações", "acompanha a demanda"), ("Picos", "recarregada pela PEMFC"), "Mesma missão; só muda a carga inicial.", TEAL)]
    cw = (W - 2 * 80) / 3
    s += hr(X0, X1, 708)
    for i, (t, a, b, nota, dest) in enumerate(cols):
        x = X0 + i * (cw + 80)
        if i:
            s += vr(x - 40, 728, Y1)
        h += div(x, 726, cw, None, t, "", f"font:700 27px Gelasio,serif;color:{dest or '#14213D'}")
        for j, ((cn, cc), (big, sub)) in enumerate(zip((("C5", G.C5), ("C6", G.C6)), (a, b))):
            xx = x + j * cw / 2
            h += div(xx, 772, cw / 2 - 10, None, f'<div style="font:700 21px Manrope;color:{cc}">{cn}</div>'
                     f'<div style="font:700 36px/1.15 Gelasio,serif;color:{dest or "#14213D"};white-space:nowrap">{big}</div>'
                     f'<div class="sm" style="font-size:20px">{sub}</div>')
        if nota:
            h += div(x, 900 - 20, cw, None, nota, "sm", "font-size:20px")
    body = ('<link rel="stylesheet" href="assets/fonts_seeds.css">' + '<div class="tt">Embarcação híbrida (C5 × C6)</div>'
            + f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">{s}</svg>' + h
            + '<div class="ref">Fonte: Fig. 7.3–7.4 e Seção 7.2 do artigo; despachos gerados pelo SEEDS (rodada C5 e rodada C6 reproduzida, idêntica ao artigo).</div>' + rodape(33))
    from gerar_slide31b import CSS_SEEDS
    open(os.path.join(D, "HM_33.html"), "w", encoding="utf-8").write(HEAD.format(css=H2.H.CSSH + CSS_SEEDS + ".sd{position:absolute}", body=body))
    return "slides/HM_33.html"


# ===================================================================== 34 · Expansibilidade (B1 refinado)
def s34():
    import gerar_slide34 as G
    s, h = "", ""
    a, b = G.composicoes(110, 166, 600, 540)
    a2, b2 = G.curva(760, 166, 1050, 540)
    s += (a + a2).replace('fill="#EEF3F2"', 'fill="none"')
    h += (b + b2).replace("font:700 26px Gelasio,serif;color:#14213D", "font:700 30px Gelasio,serif;color:#14213D")
    s += vr(735, 186, 700)
    it = [("168 de 168", "janelas ótimas, em 14 missões"), ("≤ 0,42&nbsp;s", "por MILP de janela (C1–C5)"),
          ("≤ 5&nbsp;s", "por decisão, com o planejador"), ("277&nbsp;s", "um dia inteiro de operação (C4)"),
          ("~10<sup>−15</sup>", "resíduos da reconstrução independente")]
    w = W / 5
    s += hr(X0, X1, 736)
    for k, (num, txt) in enumerate(it):
        x = X0 + k * w
        if k:
            s += vr(x, 760, Y1)
        h += div(x + (0 if k == 0 else 30), 764, w - 44, None, f'<div style="font:700 48px/1.1 Gelasio,serif;color:{"#1F7A6D" if k == 0 else "#14213D"};white-space:nowrap">{num}</div>'
                 f'<div class="tx" style="font-size:23px;margin-top:10px">{txt}</div>')
    return salvar("M", 34, "Expansibilidade e desempenho computacional", s, h,
                  "Fonte: Tabela 7.2 e Seção 7.4 do artigo; curva da PEMFC gravada na rodada C5; bancada de 14 missões sintéticas de 12 h.")


# ===================================================================== 36 · Conclusões (B1 sem a pergunta e sem o «Sim, …»)
def s36():
    s, h = "", ""
    ind = ul(["A bateria começou a carregar <b>antes de a ponta entrar no horizonte do MPC</b>: o valor futuro indicou que guardar valia a pena.",
              "A economia de <b>32,1&nbsp;%</b> foi a soma dos efeitos da solar e da bateria, sem sinergia adicional.",
              "O plano da primeira decisão coincidiu com o custo realizado no fim do dia (<b>R$&nbsp;0,01</b> de diferença)."], 32, 34)
    emb = ul(["A demanda foi atendida em todos os intervalos, sem conexão com a rede.",
              "Com a bateria carregada, a PEMFC ficou na base (10–20&nbsp;kW) e a bateria absorveu as variações, cumprindo a reserva final.",
              "Com pouca bateria, a PEMFC supriu <b>88&nbsp;%</b> da energia e o consumo de H₂ quase dobrou (<b>1,93&nbsp;×</b>)."], 32, 34)
    cw = (W - 120) / 2
    for i, (t, l) in enumerate((("Na microrrede industrial", ind), ("Na embarcação", emb))):
        h += div(X0 + i * (cw + 120), Y0, cw, None, f'<div class="h2" style="margin-bottom:30px;font-size:38px">{t}</div>' + l, "tx")
    s += vr(X0 + cw + 60, Y0 + 8, 740)
    s += hr(X0, X1, 776)
    h += div(X0, 802, W, None, '<b style="color:#14213D">Objetivos específicos cumpridos:</b> representação energética comum, EMS hierárquico com valor futuro, '
             'avaliação em dois sistemas distintos e expansibilidade (7 → 217 variáveis, até 5&nbsp;s por decisão).', "tx", "font-size:29px;line-height:1.45;color:#4A5568")
    return salvar("M", 36, "Conclusões", s, h, "Fonte: Seções 7 e 8 do artigo.")


# ===================================================================== montagem do mix
ORIG = None                                   # mantém o html do deck aprovado
MIX = {1: ORIG, 2: ORIG, 3: "HA_03", 4: "HB1_04", 5: "H5D_05", 6: "HB2_06", 7: "HB1_07", 8: s08, 9: "HA_09",
       10: lambda: H2.s10("M"), 11: lambda: H2.s11("M"), 12: "HB2_12", 13: s13, 14: "HB2_14", 15: s15, 16: ORIG, 17: "HA_17",
       18: ORIG, 19: s19, 20: ORIG, 21: ORIG, 22: "HA_22", 23: ORIG, 24: "HB1_24", 25: lambda: s_config("ct", 25),
       26: "HB1_26", 27: lambda: s_config("emb", 27), 28: s28, 29: ORIG, 30: "HA_30", 31: s31, 32: "HB_32", 33: s33,
       34: s34, 35: "HA_35", 36: s36, 37: "HB1_37", 38: ORIG}


def montar(so=None):
    deck = json.load(open(os.path.join(D, "..", "pptx", "deck.json"), encoding="utf-8"))
    for x in deck:
        n = x["n"]
        f = MIX[n]
        if so and n not in so:
            if isinstance(f, str):
                x["html"] = f"slides/{f}.html"
            elif f is not None:
                x["html"] = f"slides/HM_{n:02d}.html"
            continue
        if isinstance(f, str):
            x["html"] = f"slides/{f}.html"
        elif f is not None:
            x["html"] = f()
    import gerar_referencias as RF              # referências antes do «Obrigado!» (proposta B, por tema)
    i38 = next(i for i, x in enumerate(deck) if x["n"] == 38)
    deck.insert(i38, {"n": 38, "titulo": "Referências", "secao": deck[i38]["secao"], "html": RF.proposta_b(), "pronto": True,
                      "notas": "Referências citadas nos slides, com a numeração do artigo, agrupadas por tema."})
    for k, x in enumerate(deck):
        x["n"] = k + 1
    import gerar_apendice as AP                 # apêndice no fim: slides de apoio para a arguição
    for i, (tit, f, nota) in enumerate(AP.APENDICE):
        deck.append({"n": len(deck) + 1, "titulo": tit, "secao": 8, "html": f(), "pronto": True, "notas": nota})
    import guiao                                  # guião completo nas notas do orador
    for x in deck:
        if int(x["n"]) in guiao.G:
            x["notas"] = guiao.notas_pptx(int(x["n"]))
    json.dump(deck, open(os.path.join(D, "..", "pptx", "deck_humano_M.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    montar({int(a) for a in sys.argv[1:]} or None)
    print("ok")
