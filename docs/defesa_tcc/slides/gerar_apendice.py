"""Apêndice (slides de apoio para a arguição), no fim do deck: separador + slides simples com a fonte original.

Saída: HAP_39.html (separador) e HAP_40.html… ; registrados no deck M por gerar_humano3.montar (APENDICE).
"""
from gerar_humano import div, salvar
from gerar_humano2 import vr, hr, X0, X1, Y0, W

A = "assets/apendice/"
ONS = ("ONS. <i>O planejamento da operação energética no Sistema Interligado Nacional: conceitos, modelagem matemática, "
       "previsão de geração e carga</i>. São Paulo: Artliber, 2020.")


def separador():
    h = (div(110, 470, 1600, None, "Apêndice", "", "font:700 110px/1.1 Gelasio,serif;color:#14213D")
         )
    return salvar("AP", 39, "", "", h, "")


def ons_custo_total():
    h = div(X0, Y0, 930, 724, f'<img src="{A}ons_fig316_figura.png" style="height:100%;display:block">')
    sig = "".join(f'<div style="display:flex;gap:18px;margin-bottom:10px"><b style="width:76px;font:700 26px Gelasio,serif;color:#14213D">{a}</b>'
                  f'<span style="font:500 25px Manrope;color:#2D3748">{b}</span></div>'
                  for a, b in (("FCT", "função de custo total"), ("FCI", "função de custo imediato"), ("FCF", "função de custo futuro")))
    eq = lambda f, w, n: (f'<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:20px">'
                          f'<img src="{A}{f}" style="width:{w}px;display:block"><span style="font:500 22px Manrope;color:#7B8794">({n})</span></div>')
    h += div(1110, Y0 + 20, 700, None,
             eq("ons_eq31.png", 290, "3.1") + eq("ons_eq32.png", 600, "3.2")
             + f'<div style="margin-top:34px">{sig}</div>'
             + '<div style="font:500 25px/1.5 Manrope;color:#2D3748;margin-top:26px">O custo total é mínimo quando as inclinações '
               'do custo imediato e do custo futuro se anulam.</div>'
             + f'<div style="font:500 20px/1.5 Manrope;color:#5B6675;margin-top:28px">{ONS} p. 98, Fig. 3.16 e eqs. (3.1)–(3.2).</div>')
    return salvar("AP", 40, "Função de custo total no planejamento do SIN", vr(1060, Y0, 896), h,
                  "Fonte: reprodução de ONS (2020), p. 98.")


def col(x, w, tit, corpo, y=None):
    return div(x, y, w, None, f'<div style="font:700 25px Gelasio,serif;color:#14213D;margin-bottom:8px">{tit}</div>'
               f'<div style="font:500 23px/1.45 Manrope;color:#2D3748">{corpo}</div>')


def curva_ct046():
    h = div(X0 + 130, Y0 - 6, 1440, None, f'<img src="{A}ct046_curvas_A2.png" style="width:1440px;display:block">')
    cw = (W - 2 * 70) / 3
    y = 752
    txt = [("Seleção", "13 curvas A4 de dia útil da COPEL. A CT-046 é estável, mantém carga na ponta e tem a menor "
                       "distância quadrática média às demais."),
           ("Escalonamento", "<i>q</i><sub>i</sub> = VlrDmd<sub>i</sub> / máx(VlrDmd)&nbsp;&nbsp;·&nbsp;&nbsp;<i>P</i><sub>i</sub> = 100&thinsp;<i>q</i><sub>i</sub>&nbsp;[kW]<br>"
                             "A unidade de VlrDmd não é explícita: só a forma é usada."),
           ("Resultado", "Máx. 100 kW, mín. 58,24 kW, média 81,96 kW<br>1&nbsp;967,15 kWh no dia, 270,01 kWh na ponta")]
    for i, (t, c) in enumerate(txt):
        h += col(X0 + i * (cw + 70), cw, t, c, y)
    return salvar("AP", 41, "Seleção da curva de demanda CT-046", hr(X0, X1, 734), h,
                  "Fonte: Apêndice A do trabalho (Fig. A.2), a partir do conjunto CTR — Curva de Carga da ANEEL (2026).")


def procedencia():
    L = [("Demanda CT-046", "ANEEL, CTR Curva de Carga (COPEL, A4, dia útil, 2026)", "Pública, escalonada a 100 kW"),
         ("Tarifa", "ANEEL e COPEL, A4 Horária Verde, REH n.º 3.592/2026", "Pública (TE + TUSD Energia)"),
         ("Irradiância e temperatura", "Série registrada no SEEDS para Foz do Iguaçu", "Sintética declarada"),
         ("Módulo CS7L-580MS", "Ficha técnica Canadian Solar (2022)", "Fabricante"),
         ("Bateria", "Modelo do SEEDS, parâmetros do estudo", "Declarada"),
         ("PEMFC", "Modelo [35] parametrizado em [36]; condições do Horizon VLIIPro50-22", "Aproximada, sem calibração"),
         ("Demanda da embarcação", "Perfil R2 fornecido ao projeto", "Arquivo de trabalho"),
         ("Hidrogênio", "R$ 10/kg", "Preço sintético")]
    linhas = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in L)
    tab = f'<table class="tb" style="font-size:26px"><tr><th>Dado</th><th>Fonte</th><th>Natureza</th></tr>{linhas}</table>'
    tab = tab.replace("<td>", '<td style="padding:17px 14px">')
    h = div(X0, Y0, W, None, tab)
    h += div(X0, 842, W, None, "O custo da CT-046 é só o da energia importada: encargos de demanda e tributos não entram.", "",
             "font:500 23px Manrope;color:#4A5568")
    return salvar("AP", 42, "Procedência dos dados de entrada", "", h,
                  "Fonte: Apêndices A e B do trabalho; [35] Altıntaş e Ertan (2024); [36] Chavez et al. (2026).")


def pemfc_encom():
    h = div(X0, Y0 + 20, 760, None, f'<img src="{A}encom_fig1.png" style="width:760px;display:block">')
    h += div(960, Y0 + 4, 850, None, f'<img src="{A}encom_fig2.png" style="width:850px;display:block">')
    nums = [("1,411 mV", "erro quadrático médio (0,183 %)"), ("16", "inicializações, mesma solução"),
            ("<i>N</i> = 41", "células"), ("<i>U</i><sub>f</sub> = 0,6962", "fator de utilização")]
    cw = W / 4
    for i, (a, b) in enumerate(nums):
        h += div(X0 + i * cw, 790, cw - 30, None, f'<div style="font:700 40px Gelasio,serif;color:#1BA39C">{a}</div>'
                 f'<div style="font:500 21px Manrope;color:#4A5568;margin-top:4px">{b}</div>')
    return salvar("AP", 43, "Modelo eletroquímico da PEMFC", hr(X0, X1, 766), h,
                  "Fonte: Chavez et al. (2026) [36], ENCOM 2026, Figs. 1 e 2; modelo de Altıntaş e Ertan (2024) [35].")


def software():
    B = [("Python 3.13", "linguagem"), ("Streamlit 1.66.1", "interface web"), ("Pyomo 6.10.1", "modelagem do MILP"),
         ("HiGHS (highspy 1.15.1)", "solver MILP"), ("NumPy 2.2.6 · pandas 2.2.3", "séries e dados"),
         ("SciPy 1.15.3", "modelos físicos e ajuste da PEMFC"), ("Plotly 6.3.0", "gráficos"), ("SQLite", "microrredes e rodadas")]
    linhas = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in B)
    h = div(X0, Y0, 820, None, f'<table class="tb" style="font-size:24px"><tr><th>Biblioteca</th><th>Uso</th></tr>{linhas}</table>')
    F = ["Um modelo Pyomo por janela do MPC.",
         "Binárias explícitas; curva de H<sub>2</sub> linear por partes, sem SOS.",
         "FV, eólica e curva de H<sub>2</sub> calculadas antes, fora do MILP.",
         "HiGHS com gap 0, 1 thread, semente 0 e limite de 60 s.",
         "A solução só é aceita depois de um auditor independente, que não usa Pyomo."]
    h += div(1020, Y0, 790, None, '<div style="font:700 25px Gelasio,serif;color:#14213D;margin-bottom:16px">Como o MILP é montado</div>'
             '<ol style="margin:0;padding-left:30px;font:500 24px/1.45 Manrope;color:#2D3748">'
             + "".join(f'<li style="margin-bottom:14px">{f}</li>' for f in F) + "</ol>")
    return salvar("AP", 44, "Software e formulação", vr(960, Y0, 896), h,
                  "Fonte: requirements do repositório do SEEDS; Tabela B.4 do trabalho.")


# (título no deck, gerador, nota do orador)
APENDICE = [("Apêndice", separador, "Slides de apoio: só aparecem se a banca perguntar."),
            ("Função de custo total no planejamento do SIN", ons_custo_total,
             "Origem da figura do slide 5. No livro do ONS, o custo total é a soma do custo imediato e do custo futuro; "
             "o volume ótimo é onde as derivadas se anulam: ∂FCI/∂V = −∂FCF/∂V. Essa inclinação é o valor da água."),
            ("Seleção da curva de demanda CT-046", curva_ct046,
             "Das 13 curvas A4 de dia útil da COPEL, a CT-046 é estável, mantém carga na ponta e é a mais próxima das demais. "
             "Não é representatividade estatística do setor industrial."),
            ("Procedência dos dados de entrada", procedencia, "De onde vem cada dado e qual é a sua natureza."),
            ("Modelo eletroquímico da PEMFC", pemfc_encom,
             "Parâmetros identificados por mínimos quadrados nas curvas de tensão; N e Uf pelas escalas de potência e eficiência."),
            ("Software e formulação", software, "Bibliotecas e como o MILP de cada janela é montado e aceito.")]

if __name__ == "__main__":
    for _, f, _ in APENDICE:
        print(f())
