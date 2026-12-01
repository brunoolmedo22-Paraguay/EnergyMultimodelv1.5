# Auditoria: deixar o deck com cara de feito por uma pessoa (1/12/2026)

Pedido do professor: «tá com muita cara de IA, muito texto». Auditoria feita sobre o deck de 38 slides (`pptx/SEEDS_Defesa_TCC.pdf`).
Nada foi aplicado ainda: esperar a decisão do Bruno sobre o nível (leve, médio ou forte).

## O que denuncia «IA» no deck (padrões que se repetem)

1. **Sopa de cartões:** quase todo conteúdo mora em caixas cinza-claro arredondadas, em grades de 3, 4 ou 5, todas iguais.
   Uma pessoa varia: um gráfico grande aqui, uma tabela ali, texto solto acolá.
2. **O trio de frases embaixo** (título curto em negrito + frase), nos slides 14, 15, 16, 18, 20 e 21. É o padrão mais típico de
   texto gerado. Essas frases são a fala: devem ser ditas, não escritas.
3. **Frases-slogan:** «O planejamento não decide», «Nada é presumido», «O plano se cumpre», «Os efeitos se somam», «Decide antes de
   ver a ponta», «A plataforma está pronta para avançar em:», «Uma bancada experimental, no navegador, para…». Slide acadêmico humano
   usa rótulo descritivo («Custo previsto × realizado»), não manchete.
4. **Filetes coloridos na lateral dos cartões** (31, 32, 33, 36, 38) e a **faixa navy de resumo** no slide 4. São marcas clássicas de
   design gerado (o próprio Bruno já tinha vetado faixas e filetes).
5. **Ícones em círculo por toda parte** (10, 11, 13, 19, 25, 27, 34, 36, 37), **chips/pílulas** («MILP», «Declarado», «Sintética»,
   «Hoje», «ao vivo») e **interruptores de interface** desenhados no slide 12.
6. **Microtexto:** legendas de 10–16 px em quase todos os slides («eq. 11 · balanço no barramento», «curvas esquemáticas», a linha de
   fontes com vários «·»). Ninguém lê, e o slide parece «cheio».
7. **Pontuação de máquina:** travessão nos títulos («Resultados — custos…»), cadeias de «·», «×» como conector.
8. **Separadores muito produzidos:** 7 separadores com barra de chevrons, número gigante, ícone e lista de cartões. Além de
   parecerem template, custam cerca de 35 s cada no tempo da defesa.
9. **Ilustrações 3D brilhantes** no slide 23 (a fábrica e o barco): é o elemento que mais «grita IA» numa banca de engenharia.

## Regras para a versão «humana»

- **Um slide, uma ideia, um elemento principal** (figura, tabela ou equação). No máximo 3 tópicos curtos, ou nenhum.
- **Fundo branco**, sem cartão quando não há necessidade. Separar por espaço e alinhamento, não por caixas.
- **Figuras do artigo ou capturas reais do aplicativo SEEDS:** são autênticas, e a banca reconhece.
- **Fonte no padrão acadêmico,** uma linha só: «Fonte: adaptado de [17]» ou «Fonte: elaborado pelo autor (2026)».
- **Títulos descritivos, sem travessão.** A seção já diz «Resultados», então «Custos operacionais» basta.
- **Texto mínimo de 20 px na tela.** O que não cabe vai para a fala.
- **Manter a identidade** (cores, fontes e o barramento da capa), mas usá-la com moderação.

## Slide por slide

| Nº | Slide | O que parece IA | Proposta |
|---|---|---|---|
| 1 | Capa | Nada grave | Manter |
| 2 | Sumário | Zigue-zague com chevrons e o «ao vivo» | Lista simples de 1 a 7, numerada |
| 3, 9, 17, 22, 28, 30, 35 | Separadores | Chevrons, número gigante, ícone e cartões | Só número + título da seção, ou eliminar alguns e mostrar a seção como sobretítulo pequeno no slide |
| 4 | Contexto | Denso; faixa navy de resumo; diagrama de fios com 4 cartões | Gráfico 2011–2025 grande + os dois números de LCOE; tirar a faixa; «cargas pequenas» vira uma frase com 3 exemplos (ou fotos) |
| 5 | Decisões com consequências futuras | Muita coisa pequena; 3 mini-widgets embaixo | Curva do valor da água grande + uma frase: «na microrrede, o mesmo dilema: usar a bateria agora ou guardar para a ponta» |
| 6 | Trabalhos relacionados | 3 colunas, glifos, «A lacuna» em 3 partes com ícones | **Tabela simples**: trabalho × (composição variável · decisões discretas · valor futuro), com ✓/–; a lacuna numa frase |
| 7 | Objetivos | Caixas de seleção vazias (artifício); cartão navy | Objetivo geral + lista numerada; a pergunta sem cartão |
| 8 | O SEEDS | Cartão-slogan + ficha «O que resolve / Como / O que oferece / Para quem» (pitch) | **Captura real da tela do SEEDS** + 3 tópicos curtos |
| 10–11 | Modelagem | Tabelas de símbolos miúdas, legendas «→ potência disponível [kW]» | Só as equações numeradas, grandes; símbolos explicados na fala |
| 12 | MILP | 3 cartões numerados; interruptores desenhados | Equação + o exemplo da célula (desligada ou 10–50 kW) desenhado simples |
| 13 | O MILP da microrrede | Fileira de ícones e cartões | Balanço (eq. 11) + função objetivo; pode ficar o barramento, sem cartões |
| 14 | MPC | 3 cartões numerados | A figura da janela deslizante grande + eq. 15 |
| 15 | Valor futuro | 3 cartões numerados | eq. 17 + o gráfico V(E) grande; «por que não duais» vai para o auxiliar |
| 16, 18, 20, 21 | Figuras 4.1, 5.1, 5.2, 5.3 | O trio de frases embaixo | **Só a figura, maior.** As frases vão para a fala |
| 19 | Representação comum | 5 cartões, mini-gráficos, faixa «Comum a todos» | Tabela: recurso · entra no MILP como · observação |
| 23 | Estratégia de avaliação | Ilustrações 3D geradas | Esquema simples da Fig. 6.2 do artigo (composições) ou fotos reais; manter os dois objetivos |
| 24, 26 | Dados de entrada | Cartões com chips de procedência | Manter o gráfico; os 4 cartões viram uma tabelinha de 4 linhas |
| 25, 27 | Configuração | Muitos micro-elementos | **Tabelas 6.1/6.2 do artigo** (enxutas) + a malha temporal |
| 29 | QR do aplicativo | Nada grave | Manter |
| 31 | Operação do armazenamento | Chips de horário; filete lateral | Gráfico do SEEDS + 3 números grandes, sem chips e sem filete |
| 32 | Custos C1–C4 | Filete; título-slogan «O plano se cumpre» | «Custo previsto × realizado (C4)»; sem filete |
| 33 | Embarcação C5 × C6 | Pouco | Manter; só tirar microtexto |
| 34 | Expansibilidade | 5 «tiles» de painel de controle | Os dois gráficos + uma linha com os números de desempenho |
| 36 | Conclusões | «Sim,» de efeito, ✓ verdes, filetes | Resposta direta + 4 tópicos; sem ✓ nem cartões |
| 37 | Trabalhos futuros | 5 cartões com ícone e «Hoje» | Lista simples de 4 ou 5 itens |
| 38 | Agradecimentos | Pouco | Manter (talvez sem o cartão do QR) |

## Níveis possíveis

- **Leve (mais rápido):** tirar filetes, a faixa do slide 4, os chips, o microtexto, os travessões dos títulos e os trios de frases;
  simplificar os separadores. Muda pouco o desenho.
- **Médio:** o leve + refazer 2, 6, 8, 12, 14, 15, 19, 23, 25, 27, 36 e 37 com tabela, figura ou captura real.
- **Forte:** refazer tudo num modelo acadêmico simples (fundo branco, título, figura, fonte), mantendo só os gráficos e as figuras.
