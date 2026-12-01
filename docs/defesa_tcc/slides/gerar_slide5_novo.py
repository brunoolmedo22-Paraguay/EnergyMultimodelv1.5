"""Slide 5 (Decisões com consequências futuras): três propostas com a figura do valor da água refeita em matplotlib.

Curvas ESQUEMÁTICAS (forma da Fig. 3.15 do ONS): custo imediato cresce com a água guardada, custo futuro decresce;
o ótimo é o mínimo do custo total, onde as inclinações se anulam (dCI/dV = −dCF/dV = valor da água).
Saída: H5A_05.html, H5B_05.html, H5C_05.html.
"""
import io
import re
import numpy as np
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from gerar_humano import div, salvar
from gerar_humano2 import hr, vr, X0, X1, Y0, W

NAVY, TEAL = "#14213D", "#1F7A6D"
CI, CF, TOT = "#2E9E6B", "#C0532F", "#14213D"       # imediato (verde), futuro (laranja), total (navy)
CINZA = "#5B6675"
SEQ = [("NEWAVE", "médio e longo prazo", "#0E4F86"), ("DECOMP", "curto prazo", "#2C6FB0"), ("DESSEM", "diário", "#2F7CC0")]

plt.rcParams.update({"svg.fonttype": "none", "font.family": "Manrope", "axes.edgecolor": NAVY,
                     "axes.linewidth": 1.6, "xtick.major.size": 0, "ytick.major.size": 0})

v = np.linspace(0, 1, 600)
ci = 0.10 + 1.60 * v ** 2.6                          # custo imediato: guardar água exige térmica agora
cf = 0.22 + 1.50 * np.exp(-3.2 * v)                 # custo futuro: menos água guardada, mais térmica depois
tot = ci + cf
k = int(np.argmin(tot)); v0, t0 = v[k], tot[k]
inc = np.gradient(cf, v)[k]                         # inclinação do custo futuro no ótimo (= −valor da água)


def figura(wpx, hpx, estilo):
    """SVG com 1 pt = 1 px do slide (as fontes vêm do CSS da página)."""
    fig = plt.figure(figsize=(wpx / 72, hpx / 72))
    bot = 0.27 if estilo == "B" else 0.14
    top = 0.86 if estilo in "AC" else 0.97
    ax = fig.add_axes([0.07, bot, 0.92, top - bot])
    ax.set_xlim(0, 1); ax.set_ylim(0, 2.0)
    for e in ("top", "right"):
        ax.spines[e].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    # setas nas pontas dos eixos
    ax.plot(1, 0, ">", color=NAVY, ms=9, transform=ax.get_yaxis_transform(), clip_on=False)
    ax.plot(0, 1, "^", color=NAVY, ms=9, transform=ax.get_xaxis_transform(), clip_on=False)
    ax.set_ylabel("Custo de operação", fontsize=21, color=NAVY, labelpad=12, fontweight=700)
    yl = -0.035
    xl, esq, dir_ = (("Volume do reservatório ao fim do período", "volume 0 %", "volume 100 %") if estilo == "D"
                     else ("Água guardada ao fim do período", "← usar agora", "guardar →"))
    ax.text(0.5, yl, xl, transform=ax.transAxes, fontsize=21, color=NAVY, va="top", ha="center", fontweight=700)
    ax.text(0.0, yl, esq, transform=ax.transAxes, fontsize=19, color=CINZA, va="top")
    ax.text(1.0, yl, dir_, transform=ax.transAxes, fontsize=19, color=CINZA, va="top", ha="right")

    lw = 4.2
    if estilo == "A":
        ax.fill_between(v, 0, tot, color=TOT, alpha=0.035, lw=0)
        ax.plot(v, ci, color=CI, lw=lw, solid_capstyle="round", label="Custo imediato")
        ax.plot(v, cf, color=CF, lw=lw, solid_capstyle="round", label="Custo futuro")
        ax.plot(v, tot, color=TOT, lw=lw, ls=(0, (1.2, 1.8)), dash_capstyle="round", label="Custo total")
        ax.vlines(v0, 0, t0, color=TEAL, lw=2, ls=(0, (4, 4)))
        ax.plot(v0, t0, "o", ms=20, color=TEAL, alpha=0.18, zorder=5)
        ax.plot(v0, t0, "o", ms=11, color=TEAL, mec="white", mew=2.5, zorder=6)
        ax.annotate("decisão ótima\nmínimo do custo total", (v0, t0), xytext=(v0, t0 + 0.42), ha="center", va="bottom",
                    fontsize=20, color=TEAL, fontweight=700, linespacing=1.25,
                    arrowprops=dict(arrowstyle="-", color=TEAL, lw=1.6, shrinkA=4, shrinkB=12))
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=3, frameon=False, fontsize=20,
                  handlelength=2.2, columnspacing=2.4, labelcolor=NAVY)
    elif estilo == "B":
        ax.plot(v, ci, color=CI, lw=lw, solid_capstyle="round", label="Custo imediato")
        ax.plot(v, cf, color=CF, lw=lw, solid_capstyle="round", label="Custo futuro")
        ax.plot(v, tot, color=TOT, lw=lw + 0.6, solid_capstyle="round", label="Custo total = imediato + futuro")
        # inclinações iguais e opostas no ótimo: o valor da água
        d = 0.15
        ax.plot([v0 - d, v0 + d], [cf[k] - inc * d, cf[k] + inc * d], color=CF, lw=2, ls=(0, (3, 3)))
        ax.plot([v0 - d, v0 + d], [ci[k] + inc * d, ci[k] - inc * d], color=CI, lw=2, ls=(0, (3, 3)))
        ax.vlines(v0, 0, t0, color=TEAL, lw=2, ls=(0, (4, 4)))
        for y in (ci[k], cf[k]):
            ax.plot(v0, y, "o", ms=7, color="white", mec=NAVY, mew=1.8, zorder=6)
        ax.plot(v0, t0, "o", ms=13, color=TEAL, mec="white", mew=2.5, zorder=7)
        ax.annotate("decisão ótima", (v0, t0), xytext=(v0 + 0.06, t0 + 0.30), fontsize=21, color=TEAL, fontweight=700,
                    arrowprops=dict(arrowstyle="-", color=TEAL, lw=1.6, shrinkB=9))
        ax.text(0.5, 1.55, "No ótimo, as inclinações (tracejadas) são\niguais e opostas: é o valor da água", fontsize=18,
                color=CINZA, va="center", ha="center", linespacing=1.4)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=3, frameon=False, fontsize=20,
                  handlelength=2.2, columnspacing=2.4, labelcolor=NAVY)
    elif estilo == "D":  # final: áreas claras sob as parcelas, soma em preto, ótimo com tracejados até os eixos
        from matplotlib.colors import to_rgb
        for y, cor in ((cf, CF), (ci, CI)):            # área clara em degradê: forte junto à curva, some no eixo
            poly = ax.fill_between(v, 0, y, color="none", lw=0)
            g = np.zeros((256, 2, 4)); g[..., :3] = to_rgb(cor)
            g[..., 3] = np.linspace(0, 0.20, 256)[:, None]
            im = ax.imshow(g, extent=[0, 1, 0, 2.0], origin="lower", aspect="auto", interpolation="bilinear", zorder=1)
            im.set_clip_path(poly.get_paths()[0], transform=ax.transData)
        ax.plot(v, ci, color=CI, lw=3.6, solid_capstyle="round")
        ax.plot(v, cf, color=CF, lw=3.6, solid_capstyle="round")
        ax.plot(v, tot, color=TOT, lw=5.5, solid_capstyle="round")
        ax.hlines(t0, 0, v0, color=TEAL, lw=1.8, ls=(0, (4, 4)))
        ax.vlines(v0, 0, t0, color=TEAL, lw=1.8, ls=(0, (4, 4)))
        ax.plot(v0, t0, "o", ms=24, color=TEAL, alpha=0.18, zorder=5)
        ax.plot(v0, t0, "o", ms=12, color=TEAL, mec="white", mew=2.5, zorder=6)
        ax.text(v0, t0 + 0.10, "decisão ótima", ha="center", va="bottom", fontsize=22, color=TEAL, fontweight=700)
        ax.text(0.995, 0.80, "Custo imediato", color=CI, fontsize=22, fontweight=700, ha="right", va="center")
        ax.text(0.995, cf[-1] + 0.08, "Custo futuro", color=CF, fontsize=22, fontweight=700, ha="right", va="bottom")
        i2 = int(0.10 * len(v))
        ax.text(v[i2] + 0.02, tot[i2], "Custo total", color=TOT, fontsize=22, fontweight=700, ha="left", va="bottom")
    else:  # C: custo total em destaque; parcelas finas; rótulos diretos nas curvas
        ax.plot(v, ci, color=CI, lw=3.2, alpha=0.95)
        ax.plot(v, cf, color=CF, lw=3.2, alpha=0.95)
        ax.fill_between(v, tot, 2.0, where=tot <= 2.0, color="white", lw=0)
        ax.plot(v, tot, color=TOT, lw=5.5, solid_capstyle="round")
        ax.hlines(t0, 0, v0, color=TEAL, lw=1.8, ls=(0, (4, 4)))
        ax.vlines(v0, 0, t0, color=TEAL, lw=1.8, ls=(0, (4, 4)))
        ax.plot(v0, t0, "o", ms=24, color=TEAL, alpha=0.18, zorder=5)
        ax.plot(v0, t0, "o", ms=12, color=TEAL, mec="white", mew=2.5, zorder=6)
        ax.text(v0, t0 + 0.10, "decisão ótima", ha="center", va="bottom", fontsize=21, color=TEAL, fontweight=700)
        i1 = int(0.93 * len(v)); i2 = int(0.10 * len(v)); i3 = int(0.86 * len(v))
        ax.text(0.83, 0.66, "custo imediato", color=CI, fontsize=21, fontweight=700, ha="left", va="center")
        ax.text(0.86, cf[-1] + 0.07, "custo futuro", color=CF, fontsize=21, fontweight=700, ha="left", va="bottom")
        ax.text(v[i2] + 0.02, tot[i2], "custo total", color=TOT, fontsize=21, fontweight=700, ha="left", va="bottom")
        ax.text(0.5, 1.06, "Custo total = custo imediato + custo futuro", transform=ax.transAxes, ha="center",
                fontsize=20, color=NAVY)
    buf = io.StringIO(); fig.savefig(buf, format="svg", transparent=True, dpi=200); plt.close(fig)
    svg = buf.getvalue()
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r'width="[\d.]+pt" height="[\d.]+pt"', f'width="{wpx}" height="{hpx}"', svg, count=1)
    return svg


def cadeia(estilo):
    if estilo == "A":   # cadeia grande em linha, com o horizonte embaixo
        cel = "".join(f'<div><div style="font:800 36px Manrope;color:{c}">{n}</div>'
                      f'<div style="font:600 19px Manrope;color:#5B6675;margin-top:2px;white-space:nowrap">{hz}</div></div>'
                      + ('<div style="padding:12px 16px 0"><svg width="46" height="24" viewBox="0 0 46 24"><path d="M3 12H38M28 4l10 8-10 8" '
                         'fill="none" stroke="#7B8794" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>' if i < 2 else "")
                      for i, (n, hz, c) in enumerate(SEQ))
        return f'<div style="display:flex;align-items:flex-start;margin:34px 0 14px">{cel}</div>'
    if estilo == "B":   # degraus: cada modelo com horizonte menor
        cel = "".join(f'<div style="display:flex;align-items:baseline;gap:18px;margin-left:{i*44}px;margin-bottom:6px">'
                      f'<span style="font:800 40px Manrope;color:{c}">{n}</span>'
                      f'<span style="font:600 20px Manrope;color:#5B6675">{hz}</span></div>'
                      for i, (n, hz, c) in enumerate(SEQ))
        return f'<div style="margin:30px 0 12px">{cel}</div>'
    cel = "".join(f'<span style="color:{c}">{n}</span>' + ('<span style="color:#9AA5B1;font-weight:400"> → </span>' if i < 2 else "")
                  for i, (n, hz, c) in enumerate(SEQ))
    return f'<div style="font:800 40px Manrope;margin:34px 0 12px;white-space:nowrap">{cel}</div>'


COL = [("Bateria", "A energia usada agora pode faltar na ponta, quando a tarifa é maior."),
       ("Célula a combustível", "Ligá-la obriga a mantê-la ligada por um tempo mínimo."),
       ("O objetivo depende do sistema", "<b>Conectada:</b> reduzir o custo.<br><b>Isolada:</b> garantir a demanda.")]
AG = "No SIN, turbinar hoje é barato, mas pode exigir térmicas amanhã. O despacho busca o equilíbrio entre o custo de agora e o custo futuro."
FONTE = ("Fonte: curvas esquemáticas adaptadas de ONS, <i>O Planejamento da Operação Energética no SIN</i> (2020), Fig. 3.15; "
         "[8–11] cadeia de modelos do CEPEL; [7, 14] microrredes.")


def montar(estilo):
    s, h = "", ""
    gx, gw, gh = 790, 1030, 480
    h += div(gx, Y0 - 10, gw, None, figura(gw, gh, estilo))
    h += div(X0, Y0, 600, None, '<div class="h2" style="margin-bottom:14px">Conceito de valor da água</div>' + AG + cadeia("A" if estilo == "D" else estilo)
             + ("" if estilo == "D" else '<div class="sm" style="font-size:22px">Os modelos de horizonte maior entregam aos menores o valor da água guardada [8–11].</div>'), "tx")
    if estilo == "D":   # frase centrada na vertical entre a cadeia e a linha (y = 672)
        h += div(X0, 466, 600, 206, '<div style="font:italic 700 25px/1.45 Manrope;color:#14213D">Os modelos de horizonte maior entregam '
                 'aos menores o valor da água guardada [8–11].</div>', "", "display:flex;align-items:center")
    s += hr(X0, X1, 672)
    h += div(X0, 694, W, None, "Na microrrede, o mesmo dilema", "h2")
    cw = (W - 2 * 80) / 3
    for i, (t, d) in enumerate(COL):
        x = X0 + i * (cw + 80)
        cor = {"Bateria": "#7B6CF6", "Célula a combustível": "#1BA39C"}.get(t) if estilo == "D" else None
        ct = f";color:{cor}" if cor else ""
        h += div(x, 754, cw, None, f'<div class="h3" style="margin-bottom:8px{ct}">{t}</div>{d}', "tx", "font-size:25px")
    return salvar(f"5{estilo}", 5, "Decisões com consequências futuras", s, h, FONTE)


if __name__ == "__main__":
    for e in "ABCD":
        print(montar(e))
