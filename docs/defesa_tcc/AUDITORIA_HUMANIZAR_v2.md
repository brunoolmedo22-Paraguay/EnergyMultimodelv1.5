# Auditoria 2: o deck M está com cara de feito por uma pessoa? (2/12/2026)

Deck auditado: `pptx/SEEDS_Defesa_humano_M.pdf` (45 slides: 37 de apresentação + referências + «Obrigado!» + 6 de apêndice).
Mesmos critérios da primeira auditoria (`AUDITORIA_HUMANIZAR.md`), agora com medidas tiradas dos HTML renderizados.

## Antes × depois (mesmos 38 slides; sem referências nem apêndice)

| Medida | Deck original | Deck M | Variação |
|---|---|---|---|
| Palavras na tela | 4 000 | 3 643 | −9 % |
| Palavras com letra < 20 px | 1 160 | 669 | **−42 %** |
| Caixas/cartões de fundo claro | 95 | 13 | **−86 %** |
| Slides com algum texto < 16 px | 15 | 9 | −6 slides |
| Separadores com chevrons, ícone e cartões | 7 | 0 | todos viraram número + título |

O que mais pesava na primeira auditoria (sopa de cartões, separadores de template, filetes laterais, faixa navy, ícones em
círculo nas listas e caixas ao redor das equações) **saiu**. O deck agora lê como trabalho acadêmico: figura ou equação
grande, texto solto, linhas finas separando as partes.

## O que ainda denuncia «IA» (do mais forte ao mais fraco)

1. **Slide 23, ilustrações 3D da fábrica e do barco.** Continua sendo o sinal mais forte do deck. Você decidiu mantê-lo;
   se quiser trocar, o esquema das composições (Fig. 6.2 do artigo) ou uma foto real resolvem.
2. **Trio de frases-slogan embaixo das figuras** nos slides 16, 18, 20 e 21 («O planejamento não decide», «O valor futuro
   coordena», «O MPC decide e se corrige», «Nada é presumido»). É o padrão de texto gerado mais reconhecível. Esses slides
   ficaram intocados por decisão sua; a troca mais leve é apagar só as três frases e deixar a figura maior.
3. **Grades de 5 colunas iguais com o mesmo rótulo repetido:** slide 19 («Entra no MILP como» ×5 e «Comum a todos:») e
   slide 37 («Hoje:» ×5, com barrinhas coloridas no topo). Lêem como template.
4. **Cartão-KPI no slide 32:** o painel cinza da parcela na ponta e a caixa verde «Economia de C1 para C4» com três
   números. É o último «dashboard» do deck.
5. **Ficha-pitch no slide 8** («O que resolve / Como / O que oferece / Para quem»). Sem cartões ficou bem melhor, mas a
   estrutura de quatro perguntas ainda é de pitch.
6. **Microtexto em esquemas desenhados** (não nas figuras do artigo): slides 10, 11 (31 % do texto < 20 px: tabelas de
   símbolos e rótulos de 12 px da bateria e do PCC), 14 (rótulos de 13 px da janela deslizante) e 25/27 (faixa
   Execução/Gerenciamento em 18–19 px).
7. **Detalhes de tipografia:** «contínuas — quanto / binárias — sim ou não» no slide 12 (travessão), «200 kWh · 50 kW ·
   SOC 10–90 %» nos slides 25 e 27 (cadeia de pontos médios). Pequeno.
8. **Slide 2 (sumário em zigue-zague com chevrons e «ao vivo»)** e **slide 39 (fundo em degradê com cartão de vidro do
   QR)**: estilo de página web. Ambos aprovados por você; aparecem uma vez cada.

**Não contam como sinal de IA:** o microtexto das figuras do artigo (16, 18, 20) e dos gráficos do SEEDS (31, 33), porque
são figuras autênticas; a letra de 16 px nas referências (é o normal num slide de referências).

## Slide por slide

✅ humano · ⚠️ ainda tem um ponto · ❌ sinal forte

| Nº | Slide | Situação | Observação |
|---|---|---|---|
| 1 | Capa | ✅ | — |
| 2 | Sumário | ⚠️ | chevrons e cartões (mantido por decisão) |
| 3, 9, 17, 22, 30, 35 | Separadores | ✅ | só número + título |
| 4 | Contexto | ✅ | gráfico + dois números + dois tópicos |
| 5 | Decisões com consequências futuras | ✅ | figura nova; fonte ainda diz «Fig. 3.15» (a figura atual corresponde à 3.16, p. 98) |
| 6 | Trabalhos relacionados | ✅ | tabela |
| 7 | Objetivos | ✅ | — |
| 8 | O SEEDS | ⚠️ | estrutura de pitch em 4 perguntas |
| 10 | Modelagem (FV, eólica, PEMFC) | ⚠️ | tabelas de símbolos e rodapés «→ potência disponível» em letra miúda |
| 11 | Modelagem (bateria, PCC) | ⚠️ | 31 % do texto < 20 px; desenhos com rótulos de 12 px |
| 12 | MILP | ✅ | só o travessão da legenda |
| 13 | O MILP da microrrede | ✅ | — |
| 14 | MPC | ⚠️ | rótulos de 13 px no esquema |
| 15 | Valor futuro | ✅ | três colunas sem cartão; letra das curvas um pouco pequena |
| 16 | Gerenciamento hierárquico (Fig. 4.1) | ⚠️ | trio de frases-slogan |
| 18 | Arquitetura (Fig. 5.1) | ⚠️ | trio de frases-slogan |
| 19 | Representação energética comum | ⚠️ | 5 cartões iguais + «Comum a todos:» |
| 20 | Gerenciamento no SEEDS (Fig. 5.2) | ⚠️ | trio de frases-slogan |
| 21 | Verificação e fluxo (Fig. 5.3) | ⚠️ | trio de frases, com «Nada é presumido» |
| 23 | Estratégia de avaliação | ❌ | ilustrações 3D |
| 24, 26 | Dados de entrada | ✅ | — |
| 25, 27 | Configuração | ⚠️ | faixa inferior densa, 18–19 px |
| 28, 29 | Demonstração | ✅ | — |
| 31 | Operação do armazenamento | ✅ | microtexto só no gráfico do SEEDS |
| 32 | Custos operacionais | ⚠️ | painel cinza + caixa verde de KPI |
| 33 | Embarcação C5 × C6 | ✅ | — |
| 34 | Expansibilidade | ✅ | fileira de números, sem cartões |
| 36 | Conclusões | ✅ | — |
| 37 | Trabalhos futuros | ⚠️ | 5 colunas iguais + «Hoje:» repetido |
| 38 | Referências | ✅ | — |
| 39 | Obrigado | ⚠️ | degradê + cartão de vidro (leve) |
| 40–45 | Apêndice | ✅ | simples, sem cartões |

## Placar

- **Apresentação (37 slides):** 23 ✅, 13 ⚠️, 1 ❌. Na primeira auditoria quase todos tinham algum dos padrões.
- **Referências e apêndice (7 slides):** todos ✅.

## Se quiser dar o último passo (do mais barato ao mais caro)

1. Apagar os trios de frases dos slides 16, 18, 20 e 21 e aumentar a figura (as frases vão para a fala). **Maior ganho.**
2. Trocar «Fig. 3.15» por «Fig. 3.16, p. 98» na fonte do slide 5.
3. Slide 32: tirar o fundo do painel cinza e da caixa verde, mantendo os números.
4. Slides 19 e 37: tirar o rótulo repetido («Entra no MILP como», «Hoje:») ou transformar em tabela.
5. Slide 23: trocar as ilustrações 3D.
