"""Slide de referências (antes do «Obrigado!»): só as 29 que o deck cita, com a numeração e o texto do artigo (IEEE),
sem URL, DOI e data de acesso para caber em um slide. Saída: HREF_A_38.html (3 colunas) e HREF_B_38.html (por tema).
"""
from gerar_humano import div, salvar
from gerar_humano2 import X0, Y0, W

R = {
 1: 'International Renewable Energy Agency (IRENA), “Renewable power generation costs in 2024,” Abu Dhabi, 2025.',
 3: 'Empresa de Pesquisa Energética (EPE), “Balanço Energético Nacional 2026: ano base 2025,” Rio de Janeiro, Brasil, 2026.',
 4: 'D. Y. Yamashita, I. Vechiu, and J.-P. Gaubert, “Two-level hierarchical model predictive control with an optimised cost function for energy management in building microgrids,” <i>Appl. Energy</i>, vol. 285, art. 116420, 2021.',
 5: 'H. Morais <i>et al.</i>, “Optimal scheduling of a renewable micro-grid in an isolated load area using mixed-integer linear programming,” <i>Renew. Energy</i>, vol. 35, no. 1, pp. 151–156, 2010.',
 6: 'T. Kopka, A. Coraddu, and H. Polinder, “Modular energy management via distributed and predictive optimization for fuel cell-battery shipboard microgrids,” <i>IEEE Open J. Ind. Electron. Soc.</i>, vol. 7, pp. 1155–1171, 2026.',
 7: 'D. E. Olivares <i>et al.</i>, “Trends in microgrid control,” <i>IEEE Trans. Smart Grid</i>, vol. 5, no. 4, pp. 1905–1919, 2014.',
 8: 'M. E. P. Maceira <i>et al.</i>, “Twenty years of application of stochastic dual dynamic programming in official and agent studies in Brazil: Main features and improvements on the NEWAVE model,” in <i>Proc. 20th Power Syst. Comput. Conf. (PSCC)</i>, Dublin, 2018, pp. 1–7.',
 9: 'Centro de Pesquisas de Energia Elétrica (CEPEL), “Modelos de otimização energética do CEPEL,” in <i>Libs: documentação</i>. Rio de Janeiro, Brasil: CEPEL.',
 10: 'T. N. Santos <i>et al.</i>, “Hourly pricing and day-ahead dispatch setting in Brazil: The DESSEM model,” <i>Electr. Power Syst. Res.</i>, vol. 189, art. 106709, 2020.',
 11: 'M. V. F. Pereira and L. M. V. G. Pinto, “Multi-stage stochastic optimization applied to energy planning,” <i>Math. Program.</i>, vol. 52, no. 1–3, pp. 359–375, 1991.',
 14: 'Y. E. García Vera, R. Dufo-López, and J. L. Bernal-Agustín, “Energy management in microgrids with renewable energy sources: A literature review,” <i>Appl. Sci.</i>, vol. 9, no. 18, art. 3854, 2019.',
 16: 'J. B. Rawlings, D. Q. Mayne, and M. M. Diehl, <i>Model Predictive Control: Theory, Computation, and Design</i>, 2nd ed., 5th printing. Nob Hill Publishing, 2024.',
 17: 'A. Parisio, E. Rikos, and L. Glielmo, “A model predictive control approach to microgrid operation optimization,” <i>IEEE Trans. Control Syst. Technol.</i>, vol. 22, no. 5, pp. 1813–1827, 2014.',
 18: 'J. Silvente <i>et al.</i>, “A rolling horizon optimization framework for the simultaneous energy supply and demand planning in microgrids,” <i>Appl. Energy</i>, vol. 155, pp. 485–501, 2015.',
 19: 'J. Moreno-Castro <i>et al.</i>, “Microgrid management strategies for economic dispatch of electricity using model predictive control techniques: A review,” <i>Energies</i>, vol. 16, no. 16, art. 5935, 2023.',
 20: 'S. Fan, Q. Ai, and L. Piao, “Hierarchical energy management of microgrids including storage and demand response,” <i>Energies</i>, vol. 11, no. 5, art. 1111, 2018.',
 21: 'F. J. Vivas <i>et al.</i>, “A novel energy management system based on two-level hierarchical economic model predictive control for use in microgrid control,” <i>Energy Convers. Manage.: X</i>, vol. 26, art. 101027, 2025.',
 22: 'P. Aaslid <i>et al.</i>, “Stochastic optimization of microgrid operation with renewable generation and energy storages,” <i>IEEE Trans. Sustain. Energy</i>, vol. 13, no. 3, pp. 1481–1491, 2022.',
 27: 'G. Henri <i>et al.</i>, “pymgrid: An open-source Python microgrid simulator for applied artificial intelligence research,” arXiv:2011.08004, 2020.',
 31: 'T. Lambert, P. Gilman, and P. Lilienthal, “Micropower system modeling with HOMER,” in <i>Integration of Alternative Sources of Energy</i>, F. A. Farret and M. G. Simões, Eds. Wiley, 2006, ch. 15, pp. 379–418.',
 33: 'R. G. Ross, Jr., “Interface design considerations for terrestrial solar cell modules,” in <i>Proc. 12th Photovoltaic Specialists Conf.</i>, Baton Rouge, 1976.',
 34: 'Electric Power Research Institute (EPRI), “Energy storage,” in <i>DER-VET User Guide</i>.',
 35: 'N. Altıntaş and R. Ertan, “Modeling of a PEM fuel cell system in MATLAB,” in <i>Proc. 11th Int. Automotive Technologies Congress (OTEKON)</i>, Bursa, Türkiye, 2024.',
 36: 'B. M. O. Chavez <i>et al.</i>, “Desenvolvimento computacional e estimação de parâmetros de um modelo eletroquímico de célula a combustível PEM,” in <i>Anais 16ª Conferência Nacional em Comunicações, Redes e Segurança da Informação</i>, Zenodo, 2026, pp. 295–298.',
 37: 'Agência Nacional de Energia Elétrica (ANEEL), “CTR — Curva de Carga: conjunto de dados,” Brasília, DF, Brasil, 2026.',
 38: 'Agência Nacional de Energia Elétrica (ANEEL), “Tarifas de distribuidoras de energia elétrica: conjunto de dados,” Brasília, DF, Brasil, 2026.',
 39: 'COPEL Distribuição, “Tarifas de energia elétrica,” Curitiba, Brasil, 2026.',
 40: 'Canadian Solar, “HiKu7 Mono PERC: CS7L-580/585/590/595/600/605/610MS,” PV module product datasheet, v. 2.1_AU, 2022.',
 41: 'Horizon Fuel Cell Technologies, <i>VLIIPro50-22 Fuel Cell System User Manual</i>, ver. 1.3, Nov. 7, 2025.',
}
GRUPOS = [("Contexto e planejamento energético", [1, 3, 4, 5, 6, 7, 8, 9, 10, 11]),
          ("Gerenciamento de microrredes e MPC", [14, 16, 17, 18, 19, 20, 21, 22, 27, 31]),
          ("Modelos dos recursos", [33, 34, 35, 36]),
          ("Dados dos estudos de caso", [37, 38, 39, 40, 41])]
FS = 16


def item(n, fs=FS):
    return (f'<div style="display:flex;gap:10px;margin-bottom:7px;font:500 {fs}px/1.28 Manrope;color:#2D3748">'
            f'<span style="flex:0 0 38px;font-weight:800;color:#1F7A6D">[{n}]</span><span>{R[n]}</span></div>')


def colunas(blocos, ncol, gap=44):
    cw = (W - (ncol - 1) * gap) / ncol
    return "".join(div(X0 + i * (cw + gap), Y0 - 12, cw, None, b) for i, b in enumerate(blocos))


def proposta_a():
    ns = sorted(R)                                        # cortes equilibrados pelo comprimento do texto
    import re
    tam = [len(re.sub("<[^>]+>", "", R[n])) + 60 for n in ns]; alvo = sum(tam) / 3; cortes = [0]; acc = 0
    for i, t in enumerate(tam):
        acc += t
        if acc >= alvo * len(cortes) and len(cortes) < 3:
            cortes.append(i + 1)
    cortes.append(len(ns))
    blocos = ["".join(item(n, 17) for n in ns[cortes[i]:cortes[i + 1]]) for i in range(3)]
    return salvar("REF_A", 38, "Referências", "", colunas(blocos, 3), "")


def proposta_b():
    cab = lambda t: f'<div style="font:700 20px Gelasio,serif;color:#14213D;margin:0 0 8px">{t}</div>'
    g = [cab(t) + "".join(item(n) for n in ns) for t, ns in GRUPOS]
    blocos = [g[0], g[1], g[2] + '<div style="height:18px"></div>' + g[3]]
    return salvar("REF_B", 38, "Referências", "", colunas(blocos, 3), "")


if __name__ == "__main__":
    print(proposta_a(), proposta_b())
