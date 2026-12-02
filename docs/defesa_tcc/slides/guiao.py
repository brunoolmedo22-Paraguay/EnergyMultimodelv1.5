"""Guião completo da defesa (deck M, 45 slides): fala + apoio por slide.

Fonte dos números: artigo final (Seções 1–8, Apêndices A e B), rodadas gravadas e os próprios slides.
Usado por gerar_humano3.montar (notas do orador no PPTX) e por gerar_guiao_pdf.py (PDF de leitura).
Convenções na fala: [entre colchetes] = gesto ou indicação no slide; parágrafos separados por linha em branco.
"""

G = {}


def s(n, tempo, fala, numeros=(), perguntas=(), atencao=(), transicao=""):
    G[n] = dict(tempo=tempo, fala=fala.strip(), numeros=list(numeros), perguntas=list(perguntas),
                atencao=list(atencao), transicao=transicao)


# ───────────────────────────────────────────── Abertura
s(1, "0:30", """
Bom dia a todos. Bom dia à banca, ao meu orientador, professor Jorge, e ao meu coorientador, Daniel.

Meu nome é Bruno Olmedo, e vou apresentar o SEEDS: um simulador modular e expansível de microrredes, com gerenciamento energético hierárquico baseado em MILP e MPC.

[aponte o barramento] A capa resume a ideia: vários recursos ligados a um mesmo barramento, atendendo a uma demanda. A questão é como compor esses sistemas e como decidir, a cada instante, quem fornece a energia.
""",
  numeros=["SEEDS = Smart Energy Ecosystem for Decision Support"],
  atencao=["Respire e fale devagar: os primeiros 30 s definem o ritmo da apresentação.",
           "Não leia o título inteiro: a banca já o tem."],
  transicao="«O caminho que vou seguir é este.»")

s(2, "0:20", """
A apresentação tem sete partes. Começo pelo contexto e pelos objetivos, passo pela fundamentação teórica e pelo desenvolvimento do SEEDS, e apresento os dois estudos de caso.

[aponte o 05] No meio, a parte em destaque: uma demonstração ao vivo do aplicativo. Depois vêm os resultados e as conclusões.
""",
  atencao=["Não explique cada seção: é só o mapa."],
  transicao="«Começando pelo contexto.»")

# ───────────────────────────────────────────── 01 Contexto e objetivos
s(3, "0:05", "Começando pelo contexto e pelos objetivos.")

s(4, "0:50", """
As fontes renováveis intermitentes deixaram de ser uma alternativa cara. Entre 2010 e 2024, o custo nivelado da energia solar fotovoltaica caiu cerca de 90 %, e o da eólica terrestre, 70 %.

[aponte o gráfico] No Brasil, as duas fontes eram meio por cento da geração em 2011 e chegaram a 26,4 % em 2025. E boa parte dessa expansão não está em grandes usinas: 60 % da geração solar já acontece junto à carga.

[clique] Com isso, a diversificação deixou de ser uma questão só do planejamento nacional. Residências, comércios, edificações, localidades isoladas e até embarcações reúnem hoje várias fontes no mesmo sistema. E várias fontes no mesmo sistema exigem coordenação: alguém precisa decidir, a cada intervalo, quanto cada uma fornece.
""",
  numeros=["LCOE 2010–2024: −90 % solar FV, −70 % eólica terrestre [1]",
           "Eólica + solar: 0,5 % (2011) → 26,4 % (2025) da geração brasileira [3]",
           "2025: FV cresceu 33,7 % (64,8 GW); eólica 17,5 % (34,7 GW) [3]"],
  perguntas=[("Por que citar edificações, localidades isoladas e embarcações?",
              "São os três tipos de sistema que a literatura usa para mostrar várias fontes num mesmo sistema [4–6]; "
              "a embarcação é justamente um dos nossos estudos de caso.")],
  transicao="«E essa coordenação tem uma dificuldade.»")

s(5, "1:20", """
As decisões têm consequências futuras, e o setor elétrico brasileiro conhece bem esse problema. No SIN, turbinar a água hoje é barato, mas ela pode faltar amanhã e obrigar o despacho de uma térmica mais cara.

[aponte o gráfico] Esta é a forma clássica do problema, do livro do ONS. Quanto mais água guardo no reservatório, maior o custo imediato e menor o custo futuro. A melhor decisão minimiza a soma: é o ponto em que as inclinações se compensam, e essa inclinação é o valor da água.

[clique] O setor calcula isso com a cadeia de modelos do CEPEL: NEWAVE, DECOMP e DESSEM, do longo prazo à programação diária. Os modelos de horizonte maior entregam aos menores o valor da água guardada.

[clique] Numa microrrede, o dilema é o mesmo. A energia que tiro da bateria agora pode faltar na ponta, quando a tarifa é maior. Ligar uma célula a combustível obriga a mantê-la ligada por um tempo mínimo. E o objetivo depende do sistema: conectada, reduzir o custo; isolada, garantir a demanda.
""",
  numeros=["Ótimo: ∂FCI/∂V = −∂FCF/∂V (ONS 2020, p. 98, eqs. 3.1–3.2) — slide de apoio 41",
           "NEWAVE: médio e longo prazo · DECOMP: curto prazo · DESSEM: programação diária [8–10]"],
  perguntas=[("De onde vem a figura?",
              "Curvas esquemáticas, desenhadas por mim a partir da Fig. 3.16 do livro do ONS (2020), p. 98. "
              "O original está no apêndice (slide 41)."),
             ("No SIN o valor da água é calculado como?",
              "Por programação dinâmica dual estocástica [11], com problemas lineares e convexos; o valor sai dos duais. "
              "Isso volta no slide 15, porque é exatamente o que NÃO dá para fazer com decisões inteiras.")],
  atencao=["O eixo x é o volume do reservatório ao fim do período (0 % a 100 %), não o tempo."],
  transicao="«O que a literatura já fez com esse problema em microrredes?»")

s(6, "0:55", """
[aponte a tabela] Há EMS sofisticados baseados em MILP–MPC: Parisio, Fan, Vivas, Kopka, Aaslid. Mas, na última coluna, cada um foi avaliado numa microrrede de composição fixa. E cada um trata a energia no fim da janela de um jeito: sem valor final, com um mínimo fixo, com estado imposto, com custo predefinido, ou exigindo convexidade, o que impede decisões inteiras.

Do outro lado, ferramentas como HOMER, pymgrid, PyPSA, oemof e Calliope trocam a composição, mas com estratégias predefinidas ou voltadas ao planejamento.

[clique] Não encontrei uma abordagem que reunisse as duas coisas: compor microrredes diferentes a partir de modelos dos equipamentos e avaliá-las sob um mesmo gerenciamento hierárquico, com rastreabilidade entre configurações, cenários e resultados.
""",
  numeros=["Parisio [17]: estado final só limitado à faixa, sem custo terminal (eqs. 15–17 dele)",
           "Fan [20]: SOC mínimo no fim do dia · Vivas [21]: referência do nível superior",
           "Aaslid [22]: SDDP, exige convexidade · Kopka [6]: custo equivalente predefinido",
           "pymgrid [27]: 25 microrredes, modelos simplificados · HOMER [31]: despacho predefinido"],
  perguntas=[("O Aaslid já não calcula valor futuro?",
              "Calcula, por programação dinâmica dual estocástica, e considera incerteza. Mas o método exige convexidade, "
              "o que dificulta representar partida, parada e outras decisões discretas. Aqui o custo futuro é construído "
              "preservando as decisões inteiras."),
             ("E o PyPSA / oemof?",
              "Separam a descrição dos componentes da formulação, mas são voltados principalmente ao planejamento, "
              "não à operação em malha fechada com MPC e valor futuro.")],
  transicao="«Daí vem a pergunta que guia o trabalho.»")

s(7, "0:40", """
A pergunta que guia o trabalho é esta: um mesmo gerenciamento energético consegue operar microrredes de composições diferentes, levando em conta o valor futuro da energia armazenada?

O objetivo geral é apresentar o desenvolvimento do SEEDS e avaliar, por estudos computacionais, essa capacidade. [clique] Ele se desdobra em quatro objetivos específicos: integrar os modelos físicos numa representação energética comum; integrar um EMS hierárquico MILP–MPC com sinal de valor futuro; avaliar em dois sistemas distintos, uma microrrede industrial e uma embarcação híbrida; e verificar a expansibilidade e o desempenho computacional.

Vou retomar os quatro, um a um, nas conclusões.
""",
  atencao=["A pergunta não está escrita no slide: diga-a com calma, olhando para a banca. Ela é respondida no slide 36."],
  transicao="«Para responder, desenvolvi o SEEDS.»")

s(8, "0:45", """
O SEEDS é uma bancada experimental, no navegador, para compor sistemas elétricos e testar o seu gerenciamento energético.

[clique] Ele resolve justamente o que a literatura avaliava separado: composição variável e gerenciamento avançado. Como? Os modelos físicos dos equipamentos formam o sistema elétrico; um EMS hierárquico MILP–MPC, com valor futuro, decide o despacho; e cada resultado fica registrado.

O que ele oferece é isto: compor sistemas diferentes, operá-los com o mesmo EMS, comparar e reproduzir os resultados. E é pensado para quem pesquisa, ensina, projeta ou opera sistemas elétricos.
""",
  numeros=["Duas contribuições do artigo: (A) a plataforma modular; (B) o EMS hierárquico MILP–MPC com valor futuro"],
  perguntas=[("Por que no navegador?",
              "Para que qualquer pessoa use sem instalar nada: o aplicativo está publicado (Streamlit). "
              "Também facilita a reprodução: os estudos são exportados e reabertos em outra instalação.")],
  transicao="«Antes de mostrar como ele foi construído, a teoria que ele integra.»")

# ───────────────────────────────────────────── 02 Fundamentação teórica
s(9, "0:05", "Agora, a fundamentação teórica: primeiro os modelos, depois o gerenciamento.")

s(10, "0:50", """
Cada tecnologia tem o seu modelo físico. Na solar, a temperatura da célula vem da correlação NOCT de Ross, e a potência é corrigida pela temperatura. Na eólica, a curva do fabricante, com a velocidade corrigida pela densidade do ar. Na célula a combustível, o modelo eletroquímico de Altıntaş e Ertan, que parametrizamos num trabalho anterior, apresentado no ENCOM; dele sai o consumo de hidrogênio.

[clique] O ponto importante está embaixo: nenhum desses modelos entra inteiro no otimizador. Cada um entrega ao EMS só o que a decisão precisa: a potência disponível, ou o consumo de hidrogênio por potência.
""",
  numeros=["FV: Tc = Ta + (NOCT − 20)/800 · Gef ; correção por γP (eqs. 1–2)",
           "Eólica: v_eq = v (ρ/ρref)^(1/3) (eq. 3) — curva ilustrativa no slide",
           "PEMFC: P_stack = 10⁻³ N_cel V_cel I ; ṁ_H₂ = 3600 N_cel I M_H₂ /(2 F U_H₂) (eqs. 6–7)"],
  perguntas=[("A eólica foi usada nos estudos?",
              "Não nos dois estudos de caso, mas está integrada: a bancada de expansibilidade rodou a composição "
              "FV + eólica + bateria + PEMFC + rede (148 variáveis na 1.ª janela)."),
             ("Por que NOCT e não um modelo de um diodo?",
              "O SEEDS também tem o modelo de um diodo na bancada; para o EMS basta a potência disponível por intervalo, "
              "e o NOCT dá isso com os dados da ficha técnica, sem parâmetros extras.")],
  transicao="«O armazenamento e a rede entram de outro jeito.»")

s(11, "0:40", """
A bateria é representada por um balanço de energia discreto, como no guia da EPRI: a energia do próximo intervalo é a atual, mais o que entra multiplicado pela eficiência de carga, menos o que sai dividido pela eficiência de descarga, sempre entre os limites de estado de carga. No EMS, a autodescarga é desprezada: alfa igual a um.

[clique] A rede entra no ponto de acoplamento comum, como em Parisio: o custo é a energia importada vezes a tarifa de compra, menos a exportada vezes a de venda. Sentidos, limites e tarifas precisam ser declarados; numa microrrede isolada, esses termos simplesmente não existem.
""",
  numeros=["E(t+1) = α E(t) + (ηc Pc − Pd/ηd) Δt ; SOC = E / Cb (eqs. 4–5)",
           "Nos estudos: ηc = ηd = 0,95 (hipóteses de ensaio) e α = 1"],
  perguntas=[("Por que desprezar a autodescarga?",
              "Em horizontes de 2 h e 24 h ela é pequena frente às perdas de conversão, e a formulação só admite o balanço "
              "com α = 1. É uma hipótese declarada, não um esquecimento."),
             ("A ausência de tarifa de exportação vira zero?",
              "Não. Sem declaração, não há exportação: a plataforma nunca interpreta ausência como intercâmbio ilimitado.")],
  transicao="«Com esses modelos, a decisão vira um problema de otimização.»")

s(12, "0:45", """
Um problema de programação linear inteira mista, o MILP. As variáveis têm duas naturezas: contínuas, que dizem quanto — potência, energia — e binárias, que dizem sim ou não.

[clique] Por que isso importa? A célula a combustível ou está desligada, ou opera entre 10 e 50 kW. Esse conjunto tem um buraco: não é convexo, e a programação linear não o representa. Com uma binária u, ele vira duas desigualdades lineares.

[clique] E é a mesma ferramenta que o setor usa: o DESSEM, na programação diária do SIN, é um MILP; e em microrredes esse tipo de formulação já é aplicado ao despacho, como em Parisio.
""",
  numeros=["min cᵀv + gᵀw, sujeito a Av + Bw ≤ b, v ∈ ℝⁿ, w ∈ {0,1}ᵖ (eq. 9)",
           "Pg ∈ {0} ∪ [Pmin, Pmax] ⟺ Pmin·u ≤ Pg ≤ Pmax·u"],
  perguntas=[("Por que não metaheurísticas (GA, PSO…)?",
              "A versão anterior da plataforma (V1.6) usava SLSQP e metaheurísticas (GA, GWO, NGO): sem garantia de ótimo e "
              "sem tratar decisões discretas de forma exata. O MILP dá o ótimo da janela com certificado do solver, "
              "e isso é condição para a auditoria.")],
  transicao="«Na nossa microrrede, esse MILP fica assim.»")

s(13, "0:40", """
[aponte a equação] O MILP da microrrede é o balanço do barramento: a renovável aproveitada, a bateria, a célula e a importação atendem a demanda e a exportação. A renovável aproveitada fica limitada pela disponível; a diferença é vertimento.

Cada recurso traz as suas variáveis: contínuas em verde, binárias em vermelho. [clique] O objetivo soma a importação menos a exportação, o hidrogênio e as partidas e paradas. E as binárias ligam as restrições: a bateria não carrega e descarrega ao mesmo tempo, e a célula só gera se estiver ligada.
""",
  numeros=["Balanço: eq. 11 · objetivo: eq. 10 · bateria/célula: eqs. 12–13"],
  perguntas=[("Onde estão rampas e tempos mínimos?",
              "Entram como restrições adicionais por unidade (rampas, permanências ligada/desligada); estão na formulação "
              "do SEEDS, mas não cabem neste slide.")],
  transicao="«Só que o futuro só é conhecido por previsões.»")

s(14, "0:50", """
Por isso, a decisão não é tomada uma vez só: é revista a cada intervalo. Isso é o controle preditivo baseado em modelo, o MPC.

[aponte o esquema] Em cada instante, ele resolve uma janela de N intervalos, aplica só os m primeiros, atualiza o estado com o que de fato aconteceu e repete. Na CT-046, a janela tem duas horas — oito intervalos de 15 minutos — e aplicamos um.

[clique] O problema é que a janela acaba. [aponte o gráfico da direita] Sem um custo terminal, nada dá valor à energia que sobra no fim da janela, e a otimização tende a esgotá-la. Esse V_f, o custo terminal, é a peça que falta — e é o centro deste trabalho.
""",
  numeros=["Eq. 15 · CT-046: N = 8 (2 h), m = 1 · EMB: N = 4 (1 h), m = 1"],
  perguntas=[("Se a previsão é perfeita nos estudos, para que MPC?",
              "Porque o horizonte é finito: mesmo sem incerteza, a janela curta não enxerga a ponta e precisa de coordenação. "
              "O estudo isola esse efeito. E a estrutura já separa previsão de realização: cada decisão usa só o que estava "
              "disponível até aquele instante, e o estado seguinte é o executado. Avaliar erros de previsão é trabalho futuro.")],
  transicao="«Como dar valor ao que vem depois da janela?»")

s(15, "1:10", """
Pela relação de Bellman. Decidir bem é minimizar o custo de agora mais o custo de continuar a partir do estado em que eu termino. Se esse custo de continuação for exato, a janela curta reproduz o ótimo do horizonte completo.

[clique] A inclinação dessa função, em relação à energia armazenada, é o valor de um kWh guardado, em reais. É exatamente o valor da água do SIN, agora para a bateria.

[clique] Mas há uma diferença importante. [aponte o gráfico da direita] No SIN, esse valor sai dos duais de problemas lineares e convexos. Aqui, com decisões inteiras — ligar ou não a célula — a função pode ser não convexa, ter saltos, e a derivada pode nem existir. O dual do MILP não é um preço. Por isso não usamos duais: o planejador constrói essa função ponto a ponto, como vou mostrar.
""",
  numeros=["V_t(x) = min {ℓ_t(x,d) + V_{t+1}(f_t(x,d))} (eq. 16)",
           "J*_k = min {Σ ℓ_t + V_{k+N}(x_{k+N})} (eq. 17) · μ_t = −∂V_t/∂E (eq. 18)"],
  perguntas=[("Por que os duais do MILP não servem como preço?",
              "Os duais do MILP são os do problema relaxado ou com as binárias fixas: com inteiros, a função de valor pode ser "
              "não convexa ou descontínua, e não há dual que represente essa função. Por isso o custo futuro é medido "
              "diretamente, resolvendo o problema para várias energias."),
             ("O custo futuro do SEEDS é exato?",
              "Não, e o artigo diz isso: é calculado sobre uma única previsão determinística, é uma interpolação nos pontos "
              "(em geral não é cota inferior nem superior) e o horizonte do planejador é finito, com condição terminal declarada.")],
  transicao="«Juntando as peças, este é o gerenciamento hierárquico.»")

s(16, "0:50", """
[aponte da esquerda para a direita] O planejamento de horizonte ampliado, também um MILP, enxerga além da janela e estima o custo de continuar — mas não decide: o plano longo nunca é aplicado.

O que ele passa ao MPC é a informação de coordenação: o valor futuro, que entra como custo terminal da janela, na equação 17. O MPC decide o despacho, o sistema elétrico executa, e a decisão seguinte parte do estado realizado, não do planejado.

[clique] Em resumo: o planejamento não decide, o valor futuro coordena, e o MPC decide e se corrige.
""",
  numeros=["Figura 4.1 do artigo"],
  perguntas=[("Essa hierarquia é o controle primário, secundário e terciário?",
              "Não. É uma hierarquia temporal de decisão (planejamento × operação), não a hierarquia de controle de tensão e "
              "frequência das microrredes. O artigo faz essa distinção na introdução.")],
  transicao="«Agora, como isso foi construído.»")

# ───────────────────────────────────────────── 03 Desenvolvimento
s(17, "0:05", "Agora, o desenvolvimento do SEEDS.")

s(18, "0:50", """
A ideia central da arquitetura é separar o sistema físico da estratégia de gerenciamento.

[aponte a esquerda] À esquerda, a modularidade: os modelos e catálogos, a configuração de cada microrrede, com revisões, e o cenário operativo. [clique] No centro, a integração: tudo vira uma representação energética comum e passa por uma verificação de compatibilidade — o que é representável, o que é excluído, o que impede a execução. [clique] À direita, o EMS hierárquico, em malha fechada.

[clique] Assim, trocar um equipamento muda a instância do problema, não a formulação; e cada resultado fica ligado à revisão e ao cenário que o originaram.
""",
  numeros=["Figura 5.1 do artigo"],
  perguntas=[("Os modelos físicos são chamados dentro do MILP?",
              "Não. São avaliados antes da otimização, sobre as previsões do cenário, e entregam séries e curvas. "
              "O MILP só recebe a representação energética.")],
  transicao="«O que permite essa separação é a representação energética comum.»")

s(19, "0:40", """
Os recursos são muito diferentes, mas entram no mesmo MILP porque falam a mesma língua: um barramento equivalente, kW líquidos com uma convenção de sinais, potências médias por intervalo e energias nas fronteiras, na mesma malha de tempo.

E toda a não linearidade é resolvida antes do MILP. [percorra as colunas] A solar e a eólica viram um limite superior; a bateria, a energia nas fronteiras de cada banco, sem agregar bancos; a célula, uma curva de hidrogênio linear por partes, com erro verificado; a rede, sentidos, limites e tarifas declarados; e a demanda, uma série prevista.
""",
  numeros=["Potência renovável = média das amostras do intervalo, sem interpolação nem preenchimento de lacunas",
           "Curva H₂ gerada uma única vez pelo modelo estacionário e reutilizada em toda a simulação"],
  perguntas=[("Por que não agregar dois bancos num só?",
              "Porque os estados evoluem separadamente: agregar esconderia um banco cheio e outro vazio. O EMS representa até "
              "dois bancos; o custo futuro com dois bancos é uma função de duas energias, usada só com convexidade verificada.")],
  transicao="«E assim o gerenciamento foi implementado.»")

s(20, "0:50", """
[aponte o nível de planejamento] A cada instante de decisão, o planejador parte do estado executado e resolve um plano longo, que não é aplicado. Depois, reotimiza o trecho após a janela várias vezes, cada vez com uma energia inicial diferente: daí sai o custo futuro por pontos, refinado até a tolerância, uma função para cada modo das unidades. Esse é o sinal de valor futuro.

[clique] O MPC verifica o sinal antes de usá-lo — janela, causalidade, domínio e modos. Se não for válido, aplica a degradação declarada. O MILP da janela soma operação e custo futuro; a solução passa por uma verificação independente; só os m primeiros intervalos são aplicados; [clique] e o custo realizado nunca inclui o custo futuro.
""",
  numeros=["Figura 5.2 do artigo · refinamento até tolerância de R$ 0,05 · limite de viabilidade por bissecção",
           "Degradação: seguir sem valor futuro, impor a energia do plano longo, ou interromper (nos estudos: interromper)"],
  perguntas=[("Por que uma função por modo das unidades?",
              "Duas trajetórias com a mesma energia final, uma com a célula ligada e outra desligada, têm custos de continuação "
              "diferentes. Calculando por modo, o valor de manter a célula ligada não é atribuído à bateria."),
             ("Como o MILP usa uma função não convexa?",
              "Com binárias explícitas que escolhem o modo e o segmento ativo: reproduz exatamente a função interpolada, "
              "convexa ou não, sem SOS.")],
  transicao="«Para quem usa, tudo isso vira cinco etapas.»")

s(21, "0:35", """
Todo estudo segue cinco etapas. Na etapa zero, cria-se a microrrede, com o inventário em revisão. [clique] As outras quatro formam o cenário — inicialização, previsões, estratégia do EMS e execução — salvo como uma versão imutável.

[clique] Nada é presumido: um valor ausente nunca vira zero, e o que falta volta como pendência às etapas 1 a 3. Cada decisão é verificada. E cada estudo é reprodutível: reabrir uma rodada refaz a auditoria sem otimizar de novo.

São exatamente as etapas que vou mostrar no aplicativo.
""",
  numeros=["Figura 5.3 do artigo · Pyomo 6.10.1 + HiGHS 1.15.1"],
  perguntas=[("O que é a auditoria integral?",
              "Ao fim da missão, uma verificação que não usa o solver confere a sequência de janelas, a causalidade das "
              "informações, o balanço energético, os custos e os sinais de coordenação. Só então a rodada é dada como concluída.")],
  transicao="«Com a plataforma pronta, os estudos de caso.»")

# ───────────────────────────────────────────── 04 Estudos de caso
s(22, "0:05", "Com a plataforma pronta, os estudos de caso.")

s(23, "0:30", """
Avaliamos o SEEDS em dois sistemas com filosofias opostas. [aponte a esquerda] Uma microrrede industrial ligada à rede, em que o objetivo é otimizar o preço final pago à concessionária. [clique] E uma embarcação isolada, sem rede, em que é preciso usar bem a bateria e garantir o suprimento da carga com os recursos de bordo.

Os dois sistemas são hipotéticos, e o mesmo EMS, sem reformulação, opera os dois.
""",
  atencao=["As ilustrações são ilustrativas: não diga que representam instalações reais."],
  transicao="«Começo pela microrrede industrial.»")

s(24, "0:40", """
A demanda vem de uma curva real da ANEEL, a CT-046, de um dia útil da COPEL, escalada para 100 kW de pico: são 1.967 kWh no dia, com consumo mantido também na ponta.

A irradiância e a temperatura são sintéticas, de um dia de céu claro, com máximo de 970 W/m². E a tarifa é a A4 Horária Verde da COPEL: entre 18 e 21 horas, a energia custa 4,4 vezes mais.

A potência fotovoltaica não é dado de entrada: o modelo a calcula a partir da irradiância e da temperatura.
""",
  numeros=["Demanda: pico 100 kW, mín. 58,24, média 81,96 kW; 1.967,15 kWh/dia; 270,01 kWh na ponta",
           "Tarifa (REH 3.592/2026, TE + TUSD energia): 0,44234 fora de ponta; 1,93894 R$/kWh na ponta (18–21 h)",
           "Clima: GHI máx. 970 W/m², 7,125 kWh/m²·dia; 15,0 a 26,7 °C (procedência sintética)"],
  perguntas=[("Por que essa curva?",
              "Das 13 curvas A4 de dia útil da COPEL, a CT-046 é estável, mantém carga na ponta e tem a menor distância "
              "quadrática média às demais. Não é representatividade estatística do setor (apoio: slide 42)."),
             ("O clima é medido?",
              "Não. A série registrada no cenário tem procedência sintética; a ideia inicial era ERA5, mas como o registro não "
              "comprova essa origem, o artigo declara sintética (apoio: slide 43)."),
             ("O custo é uma fatura?",
              "Não: só a energia importada. Encargos de demanda e tributos ficam fora do experimento.")],
  transicao="«No SEEDS, essa microrrede vira quatro configurações.»")

s(25, "0:40", """
[aponte a matriz] Quatro configurações que só diferem na composição: só rede; rede e solar; rede e bateria; e as três juntas, com a bateria começando em 30 %. A solar tem 58 kWp, logo abaixo da demanda mínima, e a rede só importa, até 200 kW.

[clique] São 96 intervalos de 15 minutos. A cada intervalo, o MPC resolve uma janela de duas horas e aplica o primeiro; o horizonte longo cobre o resto do dia. A realização é igual à previsão, e não há condição final: quem orienta quanto guardar é o valor futuro, recalculado a cada janela.
""",
  numeros=["FV 58 kWp = 100 × CS7L-580MS (4 arranjos de 25) · bateria 200 kWh / 50 kW, SOC 10–90 %",
           "Valor futuro: PWL de 5 a 17 pontos · aceitação: ótimo sem gap, até 60 s por problema"],
  perguntas=[("Por que 58 kWp?",
              "Logo abaixo da demanda mínima de 58,24 kW: a solar nunca supera a demanda, favorece o autoconsumo, e a "
              "não exportação vem da restrição declarada no PCC."),
             ("Por que 200 kW no PCC?",
              "É uma restrição finita explícita, acima da demanda máxima somada à carga da bateria; não representa demanda contratada."),
             ("Por que SOC inicial de 30 %?",
              "Um nível moderado, para que o EMS avalie se vale carregar fora da ponta.")],
  transicao="«Na embarcação, as entradas são outras.»")

s(26, "0:35", """
A demanda é a propulsão: um perfil de potência do projeto, repetido para completar 120 minutos e agregado em médias de 15 minutos, que conservam a energia da missão, 68,21 kWh.

A irradiância e a temperatura são sintéticas, do meio-dia. E o custo é o hidrogênio, a 10 reais por quilo: um preço sintético, sem cotação de mercado.
""",
  numeros=["Missão 12:00–14:00 · média 34,10 kW · faixa das médias 7,16 a 58,77 kW",
           "Médias por integração no tempo: conservam a energia; variações mais rápidas que 15 min ficam fora da otimização"],
  perguntas=[("Por que 15 minutos se a propulsão varia mais rápido?",
              "Para usar a mesma malha nos dois estudos. A agregação conserva a energia, mas suaviza variações mais rápidas "
              "que o intervalo de decisão; o artigo declara isso como limitação. A malha automática é trabalho futuro.")],
  atencao=["Fale só «perfil de potência do projeto»."],
  transicao="«E a configuração da embarcação no SEEDS.»")

s(27, "0:35", """
A composição é a mesma nas duas configurações: 3,48 kWp de solar, uma bateria de 150 kWh e uma PEMFC de cerca de 50 kW, sempre ligada, com mínimo de 10 kW.

Muda só a bateria. Em C5, ela começa em 50 % e deve terminar com pelo menos 45 kWh. Em C6, começa quase vazia, em 12 %, sem reserva.

[clique] São oito intervalos de 15 minutos, a janela do MPC é de uma hora, e o horizonte longo cobre a missão inteira. O objetivo é consumir o mínimo de hidrogênio.
""",
  numeros=["Bateria 150 kWh / 75 kW (0,5 C), η = 0,95 · PEMFC: mín. 10 kW, rampa 120 kW/min, ligada a 30 kW há 15 min",
           "Valor futuro: PWL de 5 a 50 pontos · C5: 30 kWh acima da reserva · C6: só 3 kWh acima do mínimo"],
  perguntas=[("Por que a PEMFC não pode desligar?",
              "As transições foram bloqueadas no cenário: a unidade começa ligada e permanece ligada; o EMS decide só a "
              "potência. É uma hipótese declarada do ensaio."),
             ("De onde vem a rampa de 120 kW/min?",
              "Do menor limite de variação do modelo dinâmico, 2,0 kW/s."),
             ("A PEMFC é validada?",
              "Não. A parametrização é aproximada, com as condições nominais do Horizon VLIIPro50-22; não é calibração do "
              "equipamento comercial. O que é verificado é a curva linear por partes contra o modelo (slide 34).")],
  transicao="«Antes dos resultados, quero mostrar o SEEDS funcionando.»")

# ───────────────────────────────────────────── 05 Demonstração
s(28, "0:05", "Antes dos resultados, a demonstração ao vivo.")

s(29, "6:00", """
O SEEDS está publicado, e quem quiser pode abri-lo agora, por este QR code ou pelo endereço energymultimodelv15.streamlit.app.

Vou fazer duas coisas. Primeiro, abrir uma rodada já concluída, que o aplicativo reabre e reaudita sem resolver de novo. Depois, executar ao vivo a missão C6 da embarcação, a partir do cenário salvo.

[siga o roteiro da demonstração abaixo]
""",
  numeros=["Roteiro (6 min):",
           "0:00–0:30 · Abrir o link. Gestor de microrredes: as microrredes de exemplo (CT-046 e EMB-H2-120).",
           "0:30–2:30 · CT-046 → rodada C4 concluída. Partitura, lente Operação: a bateria carrega antes da ponta e descarrega a 50 kW. "
           "Lente Evidência: verificação aprovada ao reabrir, sem chamar o solver.",
           "2:30–3:30 · EMB-H2-120 → cenário C6: percorrer as etapas (SOC 12 %, previsões, estratégia N = 4, m = 1, H_L = 8, objetivo H₂).",
           "3:30–4:30 · Etapa 4: verificação de compatibilidade aprovada → Executar (a missão leva cerca de 11 s).",
           "4:30–6:00 · Resultado: 4,163 kg de H₂ (R$ 41,63), PEMFC com 88 % da energia, bateria termina em 15 kWh. Voltar aos slides."],
  perguntas=[("O resultado ao vivo é igual ao do artigo?",
              "Deve ser: a rodada do artigo (C6, cb1d2da6) e a reprodução deram 4,163 kg, 60,00 kWh da PEMFC e fim em 15,00 kWh. "
              "O EMS é determinístico para o mesmo cenário.")],
  atencao=["Plano B: se a internet cair ou o aplicativo demorar, diga «a rodada gravada mostra o mesmo» e vá para o slide 30; "
           "os slides 31–33 são figuras geradas pelo SEEDS a partir das rodadas.",
           "Antes da defesa: abrir o aplicativo uma vez (o Streamlit Cloud «acorda» em ~30 s) e deixar a aba pronta.",
           "Não executar a CT-046 ao vivo: o dia inteiro leva cerca de 277 s."],
  transicao="«Voltando aos slides: os resultados.»")

# ───────────────────────────────────────────── 06 Resultados
s(30, "0:05", "Voltando aos slides: os resultados.")

s(31, "1:15", """
Este é o dia da configuração C4, desenhado pelo próprio SEEDS a partir da rodada gravada. [aponte] A rede embaixo, a solar e a bateria por cima, e a faixa vermelha é a ponta.

[clique] De madrugada e de manhã, a bateria preservou os 60 kWh iniciais, que ali valeriam só 44 centavos. A partir das 15 horas, carregou fora de ponta até 178 kWh — exatamente o necessário para descarregar no limite do banco, 50 kW, durante as três horas de ponta.

[clique] Foram 150 kWh entregues na ponta. Comprados da rede, custariam 290,84 reais; carregar fora de ponta custou 54,90 a mais; o ganho líquido foi de 235,94.

[clique] E o mais importante para este trabalho: na configuração com bateria, metade dessa carga foi decidida antes de a ponta entrar no horizonte de duas horas do MPC. Nessas janelas, carregar só aumenta o custo da própria janela; quem dá valor a essa energia é o sinal de valor futuro do planejador.
""",
  numeros=["178,04 kWh às 18:00 = 20 + 150/0,95 = 177,89 kWh (diferença de 0,15 kWh)",
           "1 kWh na ponta vindo de energia fora de ponta: R$ 0,490 (ida e volta 0,9025) contra R$ 1,93894",
           "C3: só as decisões a partir de 16:15 viam a ponta; 62,50 kWh (50,3 %) decididos em janelas de 15:00–16:00",
           "Sinal de valor futuro válido nas 96 decisões"],
  perguntas=[("Por que começou a carregar às 15:00 e não de madrugada?",
              "Fora de ponta a tarifa é constante: carregar às 3:00 ou às 15:00 custa o mesmo. O carregamento começou quando "
              "restavam 12 intervalos para os 9,9 necessários, e ficou no máximo dois intervalos à frente do carregamento "
              "mais tardio possível."),
             ("Como você sabe que foi o valor futuro, e não outra coisa?",
              "Nas janelas de 15:00 a 16:00 a ponta não está no horizonte: dentro da janela, carregar só aumenta o custo. "
              "O único termo que paga por energia guardada é o custo terminal vindo do planejador. As energias planejadas para o "
              "fim dessas janelas diferiram 0,1 kWh da trajetória mais tardia compatível com a descarga plena."),
             ("Comparou com um MPC sem valor futuro?",
              "Não há essa rodada no artigo. A plataforma tem a política «sem valor futuro», que se comporta como um MPC sem "
              "coordenação; a comparação quantitativa é um próximo passo natural.")],
  transicao="«E o efeito no custo dos quatro dias.»")

s(32, "1:05", """
Os quatro dias lado a lado, custo a cada 15 minutos, na mesma escala. Só com a rede, o dia custa 1.274 reais, e 41 % disso é pago na ponta, que tem só 13,7 % da energia.

[clique] A solar baixa o custo do meio-dia; como substitui a energia mais barata, a parcela da ponta até sobe, para 47 %. A bateria achata a ponta: a parcela cai para 22 a 27 %.

[clique] Em C4, a economia é de 409,22 reais por dia, 32,1 %: exatamente a soma da solar com a bateria. Os efeitos se somam porque a solar nunca superou a demanda e a tarifa fora de ponta é única. [clique] E o custo previsto na primeira decisão difere do realizado em um centavo.
""",
  numeros=["C1 1.274,25 · C2 1.100,97 (−13,6 %) · C3 1.038,31 (−18,5 %) · C4 865,03 (−32,1 %)",
           "Parcela na ponta: 41,1 · 47,3 · 22,4 · 26,6 %",
           "1.ª decisão de C4: 865,02 = 54,34 (operação da janela) + 810,68 (continuação); em C1–C3 a diferença também ≤ R$ 0,01"],
  perguntas=[("A economia de 32,1 % não inclui o estoque inicial da bateria?",
              "Inclui, e o artigo diz isso. Sem condição final, a bateria termina com 20 kWh, contra 60 no início: 38 kWh dos "
              "150 descarregados vieram do estoque. Repor esse estoque custaria R$ 18,62; a redução do ciclo do dia em C3 seria "
              "de R$ 217,31."),
             ("Por que não houve sinergia em C4?",
              "A solar nunca superou a demanda e a tarifa fora de ponta é única: a solar reduz energia barata, a bateria desloca "
              "energia da ponta, e um não altera o valor do outro. Com excedente fotovoltaico poderia haver complementaridade."),
             ("Em C4 a bateria carregou às 12:45, no pico solar. Guardou sol?",
              "Não: a demanda líquida era 45,43 kW e a importação subiu para 95,43 kW. Com tarifa constante fora de ponta, "
              "carregar às 12:45 ou às 15:00 tem o mesmo custo; são soluções equivalentes.")],
  transicao="«Na embarcação, o mesmo EMS enfrenta outra filosofia.»")

s(33, "1:05", """
Rodamos a mesma missão duas vezes, mudando só a carga inicial da bateria. Os despachos são os do próprio SEEDS.

[aponte C5] Em C5, com a bateria a 50 % e reserva final de 45 kWh, a PEMFC fica na base, entre 10 e 20 kW, onde o hidrogênio rende melhor, e a bateria cobre as variações da demanda. A missão termina exatamente na reserva.

[clique] Em C6, com a bateria a 12 %, não há energia para gastar. A PEMFC passa a suprir 88 % da energia, entre 20 e 44 kW, recarrega a própria bateria nos intervalos de baixa demanda, e a bateria só entra nos picos.

[clique] O consumo de hidrogênio quase dobra: 4,163 contra 2,156 kg. Mesma bateria, mesma missão, mesmo EMS: o que mudou foi o estado inicial, e o gerenciamento se adaptou a ele.
""",
  numeros=["C5: PEMFC 33,80 kWh (49,6 %), bateria 28,36 kWh (41,6 %), FV 6,05 kWh (8,9 %); correlação bateria × demanda 0,986",
           "Consumo específico da PEMFC: 0,0603 kg/kWh a 10 kW → 0,0768 na potência máxima",
           "C6: PEMFC 60,00 kWh (88,0 %), 19,96–44,28 kW; 4,163 kg (R$ 41,63) = 1,93 × C5",
           "C5: modelo dinâmico aplicado depois também deu 2,156 kg (subestimação máx. 0,0002 kg)"],
  perguntas=[("Por que a PEMFC fica na base e não nos picos?",
              "Porque o consumo específico cresce com a potência: cobrir picos com a célula é operar onde o hidrogênio rende "
              "menos, enquanto a energia acima da reserva não tem custo no objetivo."),
             ("Às 13:00 a bateria carregou. Por quê?",
              "A demanda líquida caiu para 4,20 kW, abaixo do mínimo de 10 kW da célula: o EMS manteve a PEMFC em 10 kW e "
              "mandou a sobra, 5,80 kW, para a bateria."),
             ("Como o EMS sabia guardar energia para o segundo pico, além da janela de 1 h?",
              "Pelo sinal de valor futuro, válido nas oito decisões: ele levou ao MPC o valor da reserva além do horizonte. "
              "Às 13:15 a bateria deu 38,27 kW, a maior descarga da missão."),
             ("Em C6, às 13:15, por que a bateria precisou entrar?",
              "A demanda líquida era 53,10 kW, acima dos 50 kW da PEMFC: por isso a célula subiu antes, às 13:00, a 24,58 kW, "
              "para levar o banco de 15,00 a 19,84 kWh.")],
  transicao="«Por fim, a pergunta da expansibilidade e do tempo de cálculo.»")

s(34, "0:50", """
[aponte a esquerda] O mesmo código do EMS rodou nove composições, da microrrede só com rede até bateria com duas PEMFC: o MILP da primeira janela vai de 7 a 217 variáveis, com a mesma formulação, os mesmos critérios e a mesma auditoria.

[clique] A PEMFC entra no MILP por uma curva linear por partes de 15 vértices. Comparada ao modelo físico em 402 pontos independentes, o erro máximo foi de 0,087 %, e o consumo nunca foi subestimado.

[clique] As 168 janelas foram resolvidas até a otimalidade, cada decisão em até 5 segundos, e um dia inteiro da microrrede industrial em menos de 5 minutos.
""",
  numeros=["14 missões sintéticas de 12 h · 168 janelas · 9 composições (6 de um único inventário)",
           "Binárias: 1 a 105 (incluem modo terminal e segmento do valor futuro)",
           "Missões completas: 11 s (C6) a 277 s (C4)"],
  perguntas=[("Isso escala para sistemas maiores?",
              "O custo cresce com as binárias, não com o número de recursos em si. Até 217 variáveis ficou em segundos. "
              "Múltiplos bancos são uma limitação declarada: o valor futuro com dois bancos exige convexidade verificada."),
             ("O sinal do planejador tem significado econômico?",
              "Sim. Na bancada com tarifas de 1,50 e 0,50 R$/kWh, a inclinação foi 1,416 R$/kWh nos primeiros 10,53 kWh e "
              "0,466 acima: é 1 kWh entregue nas duas tarifas, descontadas a eficiência de descarga e o throughput."),
             ("402 ou 500 pontos?",
              "402 é o número registrado na rodada (o que está no slide).")],
  atencao=["O artigo diz 500 pontos de validação; o registrado é 402. Corrija o artigo antes da versão final."],
  transicao="«Para fechar, as conclusões.»")

# ───────────────────────────────────────────── 07 Conclusões
s(35, "0:05", "Para fechar, as conclusões e os trabalhos futuros.")

s(36, "0:50", """
Voltando à pergunta do início: sim, um mesmo gerenciamento operou microrredes de composições diferentes, considerando o valor futuro da energia armazenada — dentro do conjunto de recursos que a formulação representa.

[aponte a esquerda] Na microrrede industrial, a bateria carregou antes de a ponta entrar no horizonte do MPC, guiada pelo valor futuro; a economia foi a soma da solar e da bateria; e o plano coincidiu com o realizado.

[clique] Na embarcação, a demanda foi atendida sem rede: com bateria, a PEMFC ficou na base e a reserva foi cumprida; com pouca bateria, a PEMFC assumiu quase tudo e o hidrogênio quase dobrou.

[clique] Os quatro objetivos específicos foram cumpridos.
""",
  perguntas=[("Quais são as principais limitações?",
              "Realização igual à previsão; sistemas hipotéticos e clima sintético; PEMFC com parametrização aproximada e sempre "
              "ligada; bateria sem autodescarga; custo só da energia; até dois bancos; e o custo futuro é uma interpolação "
              "sobre uma previsão determinística, não o custo de continuação exato.")],
  atencao=["Diga «dentro do conjunto de recursos que a formulação representa»: protege a conclusão."],
  transicao="«E o que vem depois.»")

s(37, "0:35", """
A plataforma está pronta para avançar em cinco frentes. Primeiro, levar a geração térmica para dentro do EMS, com custos de combustível e restrições operacionais: hoje ela tem modelo físico na bancada, mas fica fora do gerenciamento. Segundo, definir automaticamente a malha temporal, que hoje é declarada no cenário. Terceiro, aperfeiçoar o custo futuro com mais de um banco de baterias. Quarto, avaliar a robustez com erros de previsão, já que nos ensaios a realização foi igual à previsão. E, por fim, comparar com dados experimentais, para validar a representatividade dos modelos.
""",
  transicao="«Encerro com os agradecimentos.»")

s(38, "0:05", "As referências citadas estão aqui, com a numeração do artigo.",
  atencao=["Não pare neste slide: passe direto ao «Obrigado!»."])

s(39, "0:20", """
Agradeço à banca pela leitura e pelas contribuições; ao CNPq, pelo apoio financeiro ao projeto; e à UNILA e ao curso de Engenharia de Energia.

O SEEDS está aberto: quem quiser pode acessá-lo agora pelo QR code. Obrigado. Fico à disposição para as perguntas.
""",
  numeros=["CNPq, projeto n.º 460014/2025-0"],
  atencao=["Depois de «Obrigado», pare de falar e espere: deixe este slide na tela durante a arguição."])

# ───────────────────────────────────────────── Apêndice (só se perguntarem)
s(40, "—", "Separador do apêndice. Só vá para cá se a banca perguntar algo que estes slides respondem.",
  atencao=["Mapa do apêndice: 41 · ONS (custo total) · 42 · curva CT-046 · 43 · procedência dos dados · "
           "44 · modelo da PEMFC (ENCOM) · 45 · software e formulação."])

s(41, "—", """
Esta é a figura original do livro do ONS. O custo total é a soma do custo imediato com o custo futuro, e o volume ótimo no fim do período é onde as inclinações das duas curvas se anulam: a derivada do custo imediato é igual a menos a derivada do custo futuro. Essa inclinação é o valor da água — e, no nosso caso, o valor de um kWh guardado na bateria.
""",
  perguntas=[("Por que a figura do slide 5 é diferente?",
              "É a mesma forma, redesenhada com curvas esquemáticas, para ter eixos legíveis e destacar o ótimo.")])

s(42, "—", """
Do conjunto CTR da ANEEL, considerei as 13 curvas completas da COPEL, subgrupo A4, dia útil, de 2026. A CT-046 foi escolhida por ser estável, manter carga durante a ponta e ter a menor distância quadrática média às demais curvas normalizadas.

Como a unidade do campo original não é explícita, usei só a forma: cada valor dividido pelo máximo e multiplicado por 100 kW. Isso preserva a variação temporal. É um critério de seleção, não uma demonstração de representatividade estatística do setor industrial.
""",
  numeros=["Máx. 100 kW, mín. 58,24 kW, média 81,96 kW · 1.967,15 kWh no dia, 270,01 kWh na ponta"])

s(43, "—", """
Esta tabela mostra de onde vem cada dado e qual é a sua natureza. A demanda e a tarifa são públicas, da ANEEL e da COPEL; o módulo fotovoltaico, da ficha técnica do fabricante; a bateria e a PEMFC, de parâmetros declarados, com a PEMFC aproximada e sem calibração; o clima e o preço do hidrogênio são sintéticos. E o custo da CT-046 é só o da energia importada.
""",
  perguntas=[("Por que não usar dados medidos?",
              "O objetivo era avaliar a plataforma e o EMS sob condições declaradas e reprodutíveis. A comparação com dados "
              "experimentais é um dos trabalhos futuros.")])

s(44, "—", """
O modelo da PEMFC vem do nosso artigo no ENCOM. Implementamos em Python a formulação de Altıntaş e Ertan e propusemos uma identificação paramétrica: os parâmetros eletroquímicos são ajustados por mínimos quadrados não lineares, com 16 inicializações e restrições físicas, nas curvas de tensão em diferentes temperaturas e pressões. O número de células e o fator de utilização saem depois, das escalas de potência e de eficiência.

O ajuste teve erro quadrático médio de 1,411 mV, cerca de 0,18 % da tensão média, com 41 células e fator de utilização de 0,6962.
""",
  numeros=["Área ativa 232 cm² · erros médios de tensão 0,154 % (298 K) e 0,101 % (373 K)",
           "Os parâmetros são um conjunto efetivo: há correlação entre coeficientes das perdas ôhmica e de concentração"],
  perguntas=[("Esse modelo foi validado experimentalmente?",
              "Não: foi validado contra as curvas publicadas por Altıntaş e Ertan. No SEEDS, a parametrização usa as condições "
              "nominais do Horizon VLIIPro50-22, como aproximação declarada.")])

s(45, "—", """
O SEEDS é feito em Python, com interface em Streamlit. O MILP de cada janela é montado no Pyomo e resolvido pelo HiGHS, de código aberto. Os modelos físicos usam NumPy, pandas e SciPy, e os dados ficam em SQLite.

Na formulação, as binárias são explícitas e a curva de hidrogênio é linear por partes sem SOS; as não linearidades são resolvidas antes do MILP. O HiGHS roda com gap zero, uma thread e limite de 60 segundos, e a solução só é aceita depois de um auditor independente, que não usa o Pyomo.
""",
  perguntas=[("Por que HiGHS e não Gurobi ou CPLEX?",
              "Porque é de código aberto (licença MIT) e resolve MILP até a otimalidade; isso permite publicar o aplicativo e "
              "reproduzir os estudos sem licença comercial.")])


# perguntas gerais (fim do guião)
GERAIS = [
    ("Qual é, em uma frase, a contribuição do trabalho?",
     "Uma plataforma modular em que microrredes de composições diferentes são compostas a partir de modelos físicos e operadas por "
     "um mesmo EMS hierárquico MILP–MPC que leva ao controlador o valor futuro da energia armazenada, com cada resultado auditado "
     "e rastreável."),
    ("Se a previsão é perfeita, para que MPC?",
     "O horizonte finito exige coordenação mesmo sem incerteza: o estudo isola esse efeito. A arquitetura já separa previsão e "
     "realização (cada decisão só usa o disponível até aquele instante); avaliar erros de previsão é trabalho futuro."),
    ("Isso é programação dinâmica exata?",
     "Não. A função terminal vem de uma previsão determinística única, é uma interpolação nos pontos (não é cota) e o horizonte do "
     "planejador é finito, com condição terminal declarada. O artigo explicita essas três diferenças em relação à eq. 17."),
    ("Como garante que a solução está certa?",
     "Três níveis: o solver certifica o ótimo da janela; uma verificação independente, sem o solver, recalcula balanço, limites, "
     "permanências, termo terminal e objetivo; e a auditoria integral confere a missão inteira. A reconstrução independente das 14 "
     "missões deu resíduos da ordem de 10⁻¹⁵."),
    ("Como reproduzo os resultados?",
     "As microrredes, os cenários e as rodadas estão no repositório e no aplicativo. Rodadas: C1 4f7da832, C2 dbccd121, "
     "C3 7252f033, C4 14d8e5b3, C6 cb1d2da6. Reabrir uma rodada refaz a verificação sem resolver de novo."),
    ("Por que SEEDS?",
     "Smart Energy Ecosystem for Decision Support: um ecossistema de modelos e de gerenciamento para apoiar decisões."),
    ("A térmica não entra?",
     "Tem modelo físico na bancada, mas fica fora do EMS: se habilitada num cenário, a verificação bloqueia e explica. "
     "Incorporá-la, com custo de combustível e restrições, é o primeiro trabalho futuro."),
    ("Por que Δ = 15 min?",
     "É a resolução da curva da ANEEL e da tarifa. Na embarcação, variações mais rápidas ficam fora da otimização, o que o artigo "
     "declara; a malha automática é trabalho futuro."),
]

LIMITACOES = [
    "Realização igual à previsão (ensaio determinístico).",
    "Sistemas hipotéticos; clima e preço do H₂ sintéticos.",
    "PEMFC com parametrização aproximada (Horizon), sempre ligada nos ensaios.",
    "Bateria sem autodescarga (α = 1), η = 0,95 declarado.",
    "Custo só da energia importada (sem encargos de demanda nem tributos).",
    "Até dois bancos de baterias no EMS; térmica fora do EMS.",
    "Custo futuro = interpolação sobre previsão determinística; horizonte do planejador finito.",
    "Δ = 15 min suaviza variações mais rápidas da propulsão.",
]


def _auto():
    import re
    for n, g in G.items():
        if n <= 39 and n != 29:
            w = len(re.sub(r"\[[^\]]*\]", "", g["fala"]).split())
            t = max(5, int(round(w / 2.3 / 5.0)) * 5)
            g["tempo"] = f"{t // 60}:{t % 60:02d}"


_auto()


def tempo_s(t):
    if not t or t == "—":
        return 0
    m, ss = t.split(":")
    return int(m) * 60 + int(ss)


def notas_pptx(n):
    """Texto das notas do orador no PPTX (texto puro)."""
    g = G[n]
    partes = [f"FALA ({g['tempo']})", g["fala"]]
    if g["numeros"]:
        partes.append("NÚMEROS\n" + "\n".join("• " + x for x in g["numeros"]))
    if g["perguntas"]:
        partes.append("SE PERGUNTAREM\n" + "\n".join(f"• {q}\n  → {a}" for q, a in g["perguntas"]))
    if g["atencao"]:
        partes.append("ATENÇÃO\n" + "\n".join("• " + x for x in g["atencao"]))
    an = animacao(n)
    if an:
        partes.append("ANIMAÇÃO: " + " · ".join(an))
    if g["transicao"]:
        partes.append("TRANSIÇÃO: " + g["transicao"])
    return "\n\n".join(partes)


def animacao(n):
    """Roteiro de animação do slide, lido do plano do PPTX animado (pptx/animar_pptx.py)."""
    import importlib.util, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pptx", "animar_pptx.py")
    spec = importlib.util.spec_from_file_location("animar_pptx", p)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.cliques(n)


if __name__ == "__main__":
    import re
    tot = sum(tempo_s(G[n]["tempo"]) for n in G if n != 29)
    pal = sum(len(re.sub(r"\[[^\]]*\]", "", G[n]["fala"]).split()) for n in G if n <= 39 and n != 29)
    print(f"slides com guião: {len(G)} · tempo de fala (sem demo): {tot//60}:{tot%60:02d} · palavras: {pal} "
          f"(≈ {pal/130:.1f} min a 130 palavras/min)")
    for n in sorted(G):
        w = len(re.sub(r"\[[^\]]*\]", "", G[n]["fala"]).split())
        if n <= 39 and tempo_s(G[n]["tempo"]):
            print(f"{n:>2} {G[n]['tempo']:>5} {w:>4} palavras  ≈ {w/130*60:>4.0f} s")
