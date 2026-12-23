# Revisão em ciclo: do quadro preparado ao vídeo entregue

Para que serve: o ciclo que toda cena atravessa antes de ir para o autor (conferência automática, medidas de contato,
revisor de animação, leitura cega, juiz de estilo) e como cada achado vira regra. Leia antes da primeira preparação de
uma cena, a cada rodada de revisão e na hora de decidir se entrega. Arquivos citados: `kit/blender/` e `kit/ferramentas/`
da skill animacao-cel-3d. Câmera e luz: `camera-e-luz.md`; montagem e som: `montagem-e-som.md`.

## 1. O ciclo

1. Preparar com `SEM_REVISAO=1` (teste rápido): ler os avisos `[camera]` e `[poses]` e as linhas `[medir]`; ajustar.
   Passar a régua de suavidade (`python3 medir_suavidade.py .../quadros.json`; com dois arquivos, antes × depois):
   fora de contato, zero pulo e zero tremida (regra 541).
2. Preparar com a conferência (`revisar_animacao.revisar`): `revisao/revisao.json`, folhas e piores quadros.
3. Renderizar a 100% numa pasta nova e montar.
4. Revisor de animação e leitura cega, em paralelo, sobre o render pronto.
5. Juiz de estilo, depois do revisor.
6. Cada achado vira regra numerada na hora; corrigir.
7. Voltar ao passo 1 com a correção: ela também é revisada.
8. Parar quando a seção 12 fecha; entregar com a lista do que ficou.

## 2. Conferência automática na preparação

- **R1. Rode a conferência na preparação de todo plano que vai para revisão.** · *Por quê:* pé escorregando, pulo de
  junta, tranco de câmera e mão dentro do móvel passam despercebidos numa folha de 1 a cada 3 quadros. · *Medir:*
  `RA.revisar(cena_mv, quadros, cams, plano, pasta, roteiro="...", por_quadro=pq)` grava em `<pasta>/revisao/` o
  `revisao.json` (limiares, resumo, quadros graves, problemas com quadro, categoria, gravidade, onde, medida e sugestão),
  `folha_<k>_<tipo>_<tamanho>.png` (1 a cada 3 quadros, render rápido sem traço, borda vermelha perto do que foi marcado),
  `quadro_<q>.png` (até 12 piores, a 540×960) e `roteiro.md`. · *Corrigir:* passe o `por_quadro` (a função que põe os
  objetos em cada quadro); sem ele os objetos aparecem parados na folha.

| categoria | dispara quando | gravidade |
|---|---|---|
| `pe_escorrega` | pé de apoio anda > 2 cm entre dois quadros em que já era apoio; pé parado, sem passo, > 0,5 cm | alta |
| `pulo_junta` | aceleração > 9°/q² com a junta a > 60% da velocidade máxima dela | média |
| `caminhada_tranco` | a raiz cai abaixo de 30% da mediana do trecho de caminhada (trechos > 12 quadros) | média |
| `pulo_raiz` | raiz anda > 9 cm num quadro (alta) ou gira > 8° (média); a elipse marcada no corte não conta | alta/média |
| `limite` | junta fora de `PQ.LIMITES` | média |
| `atravessa`, `proprio` | osso ≥ 1,5 cm dentro do outro ou do próprio corpo, só o que a câmera vê (alta acima de 4 cm) | média/alta |
| `atravessa_cenario` | cotovelo, antebraço, pulso, ponta da mão ou cabeça > 1 cm dentro de móvel ou parede | alta |
| `pele` | > 60 cm² de pele esticada mais de 2× além do que já havia no quadro 0 | média |
| `perto_demais` | raízes mais perto que 17% da altura de cada um, somados, + 30 cm | média |
| `camera_dentro`, `camera_pulo`, `camera_tranco` | < 25 cm de um corpo; > 15 cm/q (mira > 6°/q: média); > 1,5 cm/q² ou 0,6°/q² | alta |
| `cabeca_fora`, `regra_camera` | avisos do `Plano`: cabeça fora e eixo cruzado (alta); pulo de corte, tomada < 1,5 s, mão do gesto fora, parte do outro na borda (média) | alta/média |
| `saida_rapida`, `some_no_quadro`, `aparece_no_quadro` | objeto que anda cruza a borda em < 5 quadros; some ou surge com ≥ 25% dentro do quadro | média/alta |
| `pele_objeto` | mão > 6 mm dentro de objeto perto (alta acima de 12 mm; folha fina, 1 mm) | média/alta |
| `assunto_tampado` | objeto passado em `assuntos=` mais de 1/3 coberto por um corpo | alta |
| `rosto_escondido` | cabeça + pescoço > 25° e o rosto a 75-125° da câmera (52° com o tronco somado > 50°), ≥ 4 quadros | média |
| `cabeca_baixa` | cabeça + pescoço > 35° por ≥ 4 quadros | baixa |

- **R2. Use a medida como pista; o veredito sai da imagem.** · *Por quê:* a conferência mede mas não sabe o que lê mal
  (antebraço "dentro" escondido sob o xale não é defeito; mão sumindo na barriga é). · *Medir:* abra o quadro grande de
  cada borda vermelha. · *Corrigir:* anote no parecer o que foi marcado e não aparece (`falsos_positivos`).
- **R3. Conheça os falsos positivos e os pontos cegos.** · *Por quê:* cada um já custou uma rodada. ·
  *Medir e corrigir:*
  - `proprio` com a mão a ~20 cm do corpo é normal invertida na roupa; pele das costas também marca à toa.
  - `[poses] (mira)` é informativo (o que vale é o erro final do ponto que segura); `[poses] (gesto)` é mão no ar, sem
    contato, e não conta para o AVISO de 3 cm; AVISO que a medida final desmente não bloqueia.
  - `atravessa_cenario` mede um ponto só da mão (a ponta estimada a 9 cm do pulso): a mão que rola afunda o mínimo no
    tampo sem acusar; leia o `[medir]` das quatro pontas.
  - Os ossos ficam ~1 cm dentro da pele: folga de dedo contra folha se mede na malha (limite de 1 mm).
  - `conferir_camera.py` não sabe de oclusão: o que está atrás da parede conta como dentro do quadro.
  - Objeto fora da colisão (`_sem_colisao`) não é medido pela conferência: precisa de medida própria. Zero problemas pode
    ser falta de medida; preparação sem pele contra objeto não vai para revisão.
  - A folha rápida (sem traço) deixa cinza o lado de fora da porta e esconde quem está lá: entrada por porta se confere no
    render final. Objeto parado na folha e andando no render reprova a folha, não a cena.
  - Um braço inteiro tampando o objeto revelado só aparece com `assuntos=` declarado.
- **R4. Regra que diz "a conferência marca X" tem a chamada conferida.** · *Por quê:* uma regra dizia que a cabeça baixa
  era reprovada e a função nunca era chamada. · *Medir:* a categoria aparece no `revisao.json` de um caso conhecido. ·
  *Corrigir:* implemente e chame a medida dentro de `revisar_animacao.revisar` antes de dar a regra como feita.

## 3. Medir pega, pouso e contato

- **R5. Toda pega, pouso e contato sai medido no log da preparação.** · *Por quê:* a conferência não mede a mão contra o
  objeto que ela segura; sem medida, a mão ficou 11 cm acima do copo, o polegar atravessou o vidro e nada acusou. ·
  *Medir:* as linhas `[medir]` do motor (`testes_filme.medir`, `_pele_dentro`): palma ou pinça × ponto de pega, pele dentro
  do objeto solto, onde o objeto pousa, partículas dentro do corpo (deve dar 0). · *Corrigir:* o alvo leva o erro medido do
  alcance (alvo = ponto desejado − erro); mede-se na cena, nunca no teste isolado da pose (a mesma pose deu a mão 5 cm
  mais alta na cena).
- **R6. Estes números bloqueiam o render.** · *Por quê:* cada um já apareceu na tela como mão no ar, objeto pulando ou
  braço dentro do corpo. · *Medir:* no log e no `revisao.json`: AVISO de contato (pegar, puxar, pousar, apoio, tapa)
  acima de 3 cm; pinça a mais de 1,5 cm do ponto de pega (`registrar_pinca` leva a pinça a ≤ 5 mm do alvo); aviso de
  alcance acima de 8 cm; peça na mão que muda > 15% de forma ou tamanho num quadro; `proprio` alto contínuo num plano de
  gesto; `atravessa` alto entre personagens visíveis. · *Corrigir:* alcance acima de 8 cm: mude a marca no chão, não a
  pose; o resto, a pose ou o caminho da mão.
- **R7. Mão apoiada e mão plantada se conferem pela pele.** · *Por quê:* "peso 0,9" no código não garante a palma chapada.
  · *Medir:* normal da palma com z ≤ -0,9; as quatro pontas a ≤ 1,5 cm da superfície; polegar e base da palma ≥ -0,5 cm; a
  palma plantada não anda mais de 1 cm do contato ao fim (por quadro e acumulado); pouso sem salto > 1 cm num quadro;
  batida encostando no quadro do som (≤ 3 mm). · *Corrigir:* refaça o `[medir]` na pose que vai para a tela (dedos
  refeitos por cima da busca mudam a medida).

## 4. Preparação e quadros do mesmo momento

- **R8. `pontos.json`, `quadros.json`, `camera.json` e os quadros saem da mesma preparação.** · *Por quê:* as ferramentas
  mediram a animação velha (mãos com até 43 cm de diferença) porque o `pontos.json` era da tentativa anterior. · *Medir:*
  `ls -lt quadros.json camera.json pontos.json q*.png | head` na pasta do grupo: nenhum arquivo de medida e nenhum quadro
  mais velho que o `quadros.json`. · *Corrigir:* a preparação que muda a animação grava o `pontos.json` na mesma rodada
  (`PONTOS=...`) ou apaga o velho; preparou de novo, renderize de novo (máscaras também).
- **R9. `PONTOS_TRECHO` é `[a, b)`, como o `range`.** · *Por quê:* com `b = N-1` o último quadro fica sem medida. ·
  *Corrigir:* `PONTOS_TRECHO="0,N"` (com `,passo` opcional).

Formato do `pontos.json` que `conferir_camera.py` e `rosto_ang.py` leem, por quadro: `"<objeto>"` → cantos das caixas do
objeto e dos filhos visíveis; `"<ator>:mao.E"` → pontas dos 5 dedos, nós do indicador e do mínimo, pulso e o polegar
inteiro; `"<ator>:cotovelo.E"` → a junta ± 7 cm nos três eixos; `"<ator>:cabeca"` → 6 pontos (origem, topo, dois lados,
frente e trás). Tudo em metros, com a escala do esqueleto descontada (malha importada em centímetros deu uma caixa de
2,2 mm em vez de 22 cm). O molde do kit (`testes_filme.py`) grava com `PONTOS="obj,maos,cabecas,cotovelos" PONTOS_TRECHO="a,b"`.

## 5. A pasta que um revisor lê

- **R10. Nunca renderize na pasta que um revisor está lendo.** · *Por quê:* a versão nova sobrescreveu os quadros no meio
  da revisão da anterior, e o parecer deixou de valer para as duas. · *Medir:* a revisão só começa com o render pronto. · *Corrigir:*
  espere o relatório ou renderize em pasta nova (`SAIDA_RENDER=<pasta>`); guarde cada versão até o veredito da seguinte.
- **R11. Render feito antes de corrigir um módulo comum é refeito.** · *Por quê:* um grupo saiu de antes da mão nova e foi
  revisado como se fosse o atual. · *Medir:* no log de cada grupo, as linhas que dizem a versão dos módulos comuns (mão,
  rosto, traço), antes da revisão. · *Corrigir:* refaça todos os grupos que usam o módulo; correção de rosto vale para
  todos os planos do personagem e se confere no render de cada um.

## 6. Revisor de animação

- **R12. Entregue ao revisor o pacote inteiro.** · *Por quê:* sem o roteiro ele não sabe se a ação lê; sem o desenho
  aprovado não sabe se o personagem é o mesmo. · *Corrigir:* `roteiro.md` (o que cada tomada mostra), `revisao.json`,
  folhas e piores quadros, os quadros finais ou o mp4, o log da preparação (`[camera]`, `[poses]`, `[medir]`), o desenho
  aprovado de cada personagem e o catálogo de regras.
- **R13. Olhe tomada por tomada: primeiro a ação, depois o que a medida não pega.** · *Por quê:* a conferência não vê
  atuação, leitura nem semelhança com o desenho. · *Medir:* uma linha por folha do que acontece, contra o roteiro (a ação
  lê? quem fala está visível? o gesto acontece?); depois deformação (roupa em balão com braço acima de ~130°, junta
  quebrada, pele esticada), contato (mão que não toca, pé flutuando), tempo (robô, estalo em < 5 quadros, gesto
  lento, de mais de 1 s, sem motivo, congelado por mais de 2 s, boca aberta depois da fala), atuação (olhar errado,
  gesto tampando o rosto, os dois sem se olhar), câmera (`camera-e-luz.md`, seções 4-7) e o personagem igual ao
  desenho de frente, de costas, de perfil e de cima. · *Corrigir:* cada achado com quadro, medida e correção (R16).
- **R14. Meça o vídeo pronto, não só as folhas.** · *Por quê:* a folha de 1 a cada 3 quadros esconde pulo de um quadro,
  tremida e congelamento. · *Medir:* diferença média entre quadros seguidos (tons de cinza, 135×240): pulo = mais que
  max(6, 3× a mediana da tomada) num quadro, voltando no seguinte; tremida = a diferença sobe e desce alternando por 6+
  quadros; congelado = 48+ quadros com diferença < 0,4; inícios de tomada não contam. · *Corrigir:* abra o quadro achado e
  corrija a causa.
- **R15. Inserto, mão e rosto se conferem no tamanho em que leem.** · *Por quê:* inserto sem personagem ficava fora da
  revisão; detalhe de rosto medido na textura some na tela (16 px na textura deram 2-3 px a 540). · *Medir:* inserto (com
  ou sem gente) entra como tomada, com folha e medida; mão em primeiro plano a 100%; boca e olhos a 4×; metas de rosto em
  px a 540 (boca de expressão ≥ 8 px, traço do olho fechado ≥ 2,5 px). · *Corrigir:* converta a meta de tela em px de
  textura antes de desenhar a camada.
- **R16. Reporte cada problema com quadro, medida e correção.** · *Por quê:* "o braço está estranho" não se corrige;
  "q86-q92, polegar 13 mm dentro da folha: folha 3 mm para o lado da câmera" se corrige numa rodada. · *Corrigir:* grave
  `revisao/parecer.json`; gravidade alta = aparece e quebra a cena, média = aparece, baixa = detalhe; na dúvida, "corrigir".

```json
{"veredito": "aprovado | corrigir",
 "tomadas": [{"tomada": "T3 ...", "veredito": "ok | corrigir", "o_que_mostra": "...",
   "problemas": [{"quadros": "q30-q42", "categoria": "...", "gravidade": "alta | media | baixa", "o_que_se_ve": "...",
                  "medida": "...", "causa_provavel": "...", "correcao": "função + valor"}]}],
 "falsos_positivos": ["..."], "resumo": "3 a 6 linhas"}
```

## 7. Leitura cega

- **R17. Leitura cega: um agente sem contexto, só com folhas sem legenda.** · *Por quê:* quem conhece o roteiro vê o que
  não está lá; a cega achou o que o revisor e o juiz não acharam (objeto que some e surge, ferramenta sem leitura, gesto
  ambíguo, cor de roupa que muda entre planos, expressão que lê o contrário, quem faz o quê). · *Medir:* o agente não
  recebe roteiro, briefing, título, legenda, som nem catálogo. · *Corrigir:* cada "não entendi X" vira correção e regra.
- **R18. Folhas: 1 quadro a cada 1/4 s, ≥ 540 px de largura, só o trecho usado, na ordem da montagem.** · *Por quê:* a
  200-220 px o rosto fica pequeno demais para ler expressão; fora de ordem a história não se monta. · *Medir:* 1 a cada 6
  quadros a 24 q/s, numerados em sequência. · *Corrigir:* `ferramentas/folha_cega.py <pasta_dos_quadros> <q0> <q1> 6` (o filme inteiro, na
  ordem da montagem: `folha_cega_filme.py`, com `fs[::6]` e `w = 540`). De um mp4 sem legenda:
  `ffmpeg -i sem_legenda.mp4 -vf "fps=4,scale=540:-1,tile=4x3" cega_%02d.png`.
- **R19. Pergunte aberto, sem entregar a resposta.** · *Por quê:* "ele está contente?" já diz o que se quer ouvir. ·
  *Corrigir:* "O que acontece, na ordem? Quem faz o quê, com quê, e como pega? O que cada um sente em cada trecho, e em que
  quadros você vê isso? Onde ficou confuso?"; no trecho da virada, "o que este quadro diz, sozinho?".
- **R20. A cega decide o sentimento; o revisor mede e descreve.** · *Por quê:* duas vezes o revisor leu "contente" e as
  cegas leram "deboche" e "conformado". · *Corrigir:* o parecer descreve sobrancelha, boca, olhar e corpo; quando o
  sentimento da cega não é o do briefing, o plano volta para correção.
- **R21. Três quadros seguidos com o mesmo sinal dão o tom do trecho inteiro.** · *Por quê:* olhar de lado, sorriso torto e
  dedo apontando com a boca "falando", em três quadros seguidos, puxaram um riso de alívio para "incredulidade ou deboche".
  · *Medir:* no trecho que decide a emoção, cada quadro da folha conferido sozinho. · *Corrigir:* nenhum quadro desse
  trecho pode dizer ironia, dúvida ou fala: mude o olhar, a boca ou a mão nesses quadros.
- **R22. O que tem de ler precisa cair nos quadros da folha.** · *Por quê:* um balanço de 6 quadros cai sempre na mesma
  fase numa folha de 1 a cada 6 e some; uma batida entre dois quadros vira "mão parada, fazer o quê". · *Medir:* nos
  quadros q0 + 6k, pico e repouso se alternam com ≥ 8 px de diferença a 540. · *Corrigir:* outro período (16 funcionou),
  desenho que muda entre as fases (boca, silhueta), um objeto que reage ao golpe.
- **R23. Rode a cega junto com o revisor, com um agente novo a cada rodada.** · *Por quê:* rodando depois, as correções do
  revisor já mudaram o filme; um agente que viu a versão anterior lê com memória. · *Corrigir:* em paralelo com o revisor;
  duas cegas quando o que está em jogo é o sentimento (as duas leram "cheio de si" numa mão na cintura de um lado só).

## 8. Juiz de estilo

- **R24. Juiz de estilo depois do revisor, sempre contra a referência.** · *Por quê:* não adianta afinar a cor de um plano
  que vai mudar por movimento quebrado; comparado a um filme anterior seu, o juiz aprova os defeitos dele (caso real: foi o
  juiz que achou o contorno pela metade no render cheio). · *Medir:* `medir_estilo.py <pasta_ou_mp4>` e `lado_a_lado.py`
  (um quadro por plano, do tipo mais parecido). · *Corrigir:* ele devolve nota de 0 a 10 de semelhança por plano e para o
  vídeo; as 3-7 mudanças de maior impacto (plano, o que difere citando o quadro da referência, arquivo e valor); o que já
  está igual (não mexer); e cada diferença nova como item da régua. Diferença de estilo é a que o espectador percebe; o
  resto é gosto.

## 9. Todo achado vira regra numerada na hora

- **R25. Escreva a regra no momento do achado, sem esperar o autor pedir.** · *Por quê:* corrigido só no plano, o erro
  voltou nos seguintes (o objeto saindo na direção da lente reapareceu porque a saída ainda subia demais). · *Corrigir:*
  número seguinte, no catálogo e no arquivo de regras do assunto: **título em imperativo**, o caso (plano, quadro,
  medida), a correção que funcionou com a ferramenta; regra que corrige outra diz "corrige a N"; revisor, cega, juiz e
  autor alimentam a mesma lista.
- **R26. A regra traz número, não adjetivo.** · *Por quê:* "mão perto do corpo" não se confere; "mãos no balcão a ±15 cm
  do corpo, cotovelos para baixo (a ±24 cm liam boneco de braços abertos)" se confere. · *Corrigir:* escreva o limite, a
  ferramenta que mede e o caso que mostrou o erro.

- **R27. Em plano a dois, meça na tela a distância entre as mãos vizinhas (≥ 7°).** · *Por quê:* a 4,7° as mãos se
  tocavam e o plano lia "de mãos dadas" (vidro, T1). · *Corrigir:* afaste o segundo personagem ou ponha a câmera mais de
  frente; confira também o ângulo do braço solto de cada rig (a pose-base abaixa a partir do repouso, que muda por
  personagem).
- **R28. Objeto erguido junto do rosto fica ≥ 10 cm para o lado da cara e abaixo dos olhos, e sobe dentro do plano.** ·
  *Por quê:* o palito passava entre o nariz e o olho, e o braço subindo no fim do plano anterior fazia o objeto saltar no
  corte. · *Corrigir:* pinça ao lado e abaixo, cabeça sem subir o queixo, subida de ≥ 14 quadros no plano novo, sem mola.
- **R29. Legenda que entra com escala não pode mudar de leiaute.** · *Por quê:* a frase cabia numa linha a 92% e quebrava
  a 100%: pulava de uma para duas linhas. · *Corrigir:* pedaços que caibam numa linha no tamanho cheio.

## 10. A promessa do briefing

- **R27. Antes de entregar, confira cada promessa do briefing contra a leitura cega.** · *Por quê:* o plano pode estar
  limpo e não contar o que a frase promete (o lugar "com máquinas" sem máquinas à vista). · *Medir:* por plano, o que o
  roteiro promete (quem, o quê, com quê, o sentimento) ao lado do que a cega contou. · *Corrigir:* promessa não cumprida
  volta para o plano; cada oração tem um plano que a mostra.
- **R28. Confira pela geometria antes de prometer uma atuação.** · *Por quê:* "sorrir olhando o objeto na mesa" não cabia
  na câmera: o objeto ficava 76-80° abaixo dos olhos e a pupila não chegava. · *Medir:* ângulo do objeto contra a frente
  do rosto e a linha da câmera (`rosto_ang.py`, `projetar.py`). · *Corrigir:* mude a câmera, o lugar do objeto ou a
  atuação antes de animar.
- **R29. Correção que promete um estado mostra a prova: o quadro e a medida.** · *Por quê:* "chega parado antes do corte"
  com a caminhada ainda no log depois do corte; "palma chapada" com AVISO de 3-6 cm. · *Corrigir:* todo "corrigido" no
  parecer leva o quadro e a linha do log que o provam.

## 11. A correção que causa defeito novo

- **R30. A correção de uma regra confere as outras no mesmo quadro.** · *Por quê:* o martelo afastado do rosto saiu pela
  borda; o objeto erguido acima da legenda foi para a boca e leu caneca; a mira baixa do close cortou o alto da cabeça. ·
  *Medir:* rosto, borda, legenda e leitura do gesto, de novo, nos quadros mexidos. · *Corrigir:* uma busca com todas as
  condições juntas (`buscar_camera.py`), não uma de cada vez. Mudou → refaça:

| mudou | refaça |
|---|---|
| câmera (lente, mira, posição) | faixa da legenda, bordas, placas e pulo de corte com as duas vizinhas |
| número de quadros de uma tomada | a câmera inteira dela (a trilha se espalha pelos quadros novos) |
| duração de uma saída | o tempo "sozinho" do que fica (saída mais lenta começa mais cedo) |
| o corte | o primeiro quadro novo em todas as contas |
| pose de contato, alvo ou dedos | o `[medir]` na pose final |
| objeto movido para fugir da legenda | a linha lente-rosto em todos os quadros do plano |
| `olhar` com `cruza` mais curto | a velocidade da cabeça (≤ 5°/q) |
| módulo comum (mão, rosto, traço, faces sem traço) | todos os planos do personagem (R11) |

- **R31. Tentativa que piora é desfeita e anotada.** · *Por quê:* sem a nota, a mesma tentativa volta (12 cm de subida com
  lente de 70 mm piorou o cotovelo; baixar os ombros com as mãos plantadas escorregou as mãos 2,2 cm). · *Corrigir:* volte
  à versão anterior e escreva o que foi tentado e por que caiu.
- **R32. Quando não converge, troque a estratégia, não o número.** · *Por quê:* valor de junta além do limite é cortado
  sem aviso; a parte do corpo que não cabe acima da legenda não lê, por mais ajuste que se faça. · *Corrigir:* outra
  câmera, outra ação, ou a emoção no rosto em vez do gesto; técnica que não chega lá é trocada, não remendada.

## 12. Quando parar e o que dizer ao autor

- **R33. Pare quando os três fecham.** · *Medir:* o revisor sem problema alto nem médio; o juiz sem diferença de estilo que
  o espectador perceba (ou com ela na lista do que ficou); a cega contando a história do briefing, com o sentimento certo e
  sem "não entendi". · *Corrigir:* faltou um, nova rodada desde o passo 1 do ciclo.
- **R34. Defeito antigo que só aparece depois que os grandes saem entra como baixo, "antigo, todos os planos".** ·
  *Por quê:* corrigi-lo no personagem obriga a refazer todos os planos dele. · *Corrigir:* junto com outra mudança que já refaça
  esses planos, ou numa cópia da textura só daquele grupo.
- **R35. Junto com o vídeo, diga ao autor o que ficou.** · *Por quê:* o autor precisa decidir sabendo o que viu e o que
  não foi resolvido. · *Corrigir:* (1) o veredito do revisor e a nota do juiz; (2) a leitura cega numa frase: o que ela
  entendeu e o sentimento; (3) cada baixo que ficou, com quadro, o que se vê e por que não foi corrigido; (4) o que saiu
  mais fraco que o planejado, com franqueza; (5) os números de estilo contra a régua; (6) as regras novas da rodada.
- **R36. Piloto primeiro e o "pode" a cada etapa.** · *Por quê:* errar o tom ou o estilo no filme inteiro custa todas as
  rodadas de novo. · *Corrigir:* planejamento completo, render só dos primeiros 10-15 s e a aprovação antes do resto,
  salvo quando o autor manda fazer sem aprovação: aí os portões automáticos e os revisores bastam.

## Conferir antes de entregar

- [ ] Conferência rodada na preparação atual; todo alto explicado na imagem; falsos positivos anotados no parecer.
- [ ] Linhas `[medir]` lidas: nenhum AVISO de contato > 3 cm, nenhuma pele × objeto > 6 mm, pouso sem salto > 1 cm.
- [ ] `pontos.json`, `quadros.json`, `camera.json`, quadros e máscaras da mesma preparação (horários conferidos).
- [ ] Nenhum render na pasta durante a revisão; versão nova em pasta nova.
- [ ] Revisor sem alto nem médio; cada problema com quadro, medida e correção; vídeo pronto medido (pulo, tremida, congelado).
- [ ] Leitura cega por agente novo, folhas sem legenda, 1 quadro a cada 6, ≥ 540 px, na ordem da montagem.
- [ ] A história e o sentimento que a cega conta batem com o briefing; nenhum trio de quadros lendo o sinal errado.
- [ ] Juiz de estilo rodado depois do revisor, com `medir_estilo.py` e `lado_a_lado.py`.
- [ ] Cada achado novo virou regra numerada (caso, medida, correção), no catálogo e no arquivo do assunto.
- [ ] Toda correção reconferiu as outras contas nos quadros mexidos (tabela da seção 11).
- [ ] Mensagem ao autor pronta: vídeo, vereditos, leitura cega, o que ficou fraco e as regras novas.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **509. Câmera nova num inserto com vidro: confira de novo, pela imagem, o contato de tudo perto da chapa.** · *Por
  quê:* o que fica abaixo da face do vidro aparece desbotado e sem traço através dele; mudar o lado da câmera do T11
  mostrou o punho do martelo dentro da quina e do tampo, que a câmera antiga escondia. · *Corrigir:* a cada câmera nova,
  refaça pela imagem a conferência de contato (amplia 488 e 500).
- **512. Inserto sem personagem também é tomada na conferência.** · *Por quê:* amostrar a cada 3 quadros a partir do
  q176 pulou o golpe inteiro. · *Corrigir:* a medida de contato é quadro a quadro em toda a janela do contato, do
  primeiro quadro em que a mão ou a ferramenta chega perto até ela sair.
- **529. Correção renderizada numa tomada só fica presa a essa tomada no código.** · *Por quê:* a trinca sem traço entrou
  para o T6 depois do render do grupo e só o T6 foi refeito: o v2 e a cega viram T3-T5 com traço grosso, e ligada no
  grupo todo ela afinava trincas que ninguém revisou. · *Corrigir:* `_sem_traco(..., ligar=252 <= q < 298)` em
  `acidente_por_quadro`, ou refaça e revise o grupo na hora; para achar o caso, horas de quadro e edição no mesmo fuso.
- **530. Re-render para trocar um material: compare cada quadro novo com o anterior.** · *Por quê:* só os pixels da peça
  trocada podem mudar; no vidro v3 a mão mudou 0,1-1,2% do quadro (8,9% no close do susto) e T3, T6 e T10 deram zero.
  · *Corrigir:* diferença por quadro (soma RGB > 30), porcentagem e caixa do que mudou, por tomada; mudança fora da caixa
  é estado errado (correção não renderizada, pose velha, variável de ambiente) e se explica antes de montar.
- **532. Mudou a animação de uma tomada: refaça cor, máscara e luz das tomadas que olham para ela.** · *Por quê:* o olhar
  do Henri segue o martelo medido (`martelo_q`); a v2 mudou o martelo e o T12 mostrou o Henri olhando o lugar velho, e na
  v3 a máscara de foco velha abriu o close com a cabeça borrada por 3 quadros. · *Corrigir:* quadro de cor refeito com
  pose nova refaz `mascara` e `luz` do mesmo quadro; a diferença v2 × v3 (530) diz quais mudaram de pose.
