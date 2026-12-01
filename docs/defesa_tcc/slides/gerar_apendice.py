"""Apêndice (slides de apoio para a arguição), no fim do deck: separador + slides simples com a fonte original.

Saída: HAP_39.html (separador) e HAP_40.html… ; registrados no deck M por gerar_humano3.montar (APENDICE).
"""
from gerar_humano import div, salvar
from gerar_humano2 import vr, X0, X1, Y0

A = "assets/apendice/"
ONS = ("ONS. <i>O planejamento da operação energética no Sistema Interligado Nacional: conceitos, modelagem matemática, "
       "previsão de geração e carga</i>. São Paulo: Artliber, 2020.")


def separador():
    h = (div(110, 360, 1600, None, "Apêndice", "", "font:700 110px/1.1 Gelasio,serif;color:#14213D")
         + div(110, 512, 1600, None, "Slides de apoio para a arguição", "", "font:600 34px Manrope;color:#5B6675"))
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


# (título no deck, gerador, nota do orador)
APENDICE = [("Apêndice", separador, "Slides de apoio: só aparecem se a banca perguntar."),
            ("Função de custo total no planejamento do SIN", ons_custo_total,
             "Origem da figura do slide 5. No livro do ONS, o custo total é a soma do custo imediato e do custo futuro; "
             "o volume ótimo é onde as derivadas se anulam: ∂FCI/∂V = −∂FCF/∂V. Essa inclinação é o valor da água.")]

if __name__ == "__main__":
    for _, f, _ in APENDICE:
        print(f())
