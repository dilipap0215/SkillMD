# Atuação e olhar — regras

Para escrever a atuação de um plano com rosto: para onde e como o personagem olha (cabeça e pupila), quando pisca, como
pensa, decide e ri, e em que ordem. Leia antes de escrever os olhares, as expressões e os acenos de um plano, e de novo
sempre que a leitura cega ler um sentimento diferente do pretendido (a §9 é o índice dessas leituras). O desenho das
camadas (tamanho em px, bigode, glabela) está em `rosto.md`.

Convenções (24 q/s; arquivos em `kit/blender/` e `kit/ferramentas/`): `olhar_x` + = pupila para a esquerda do
personagem (de frente para a câmera, a direita da tela), `olhar_y` + = para baixo, em px do quadrado do rosto (1024); o
curso da pupila é x ±24, y ±14 (`movimento._olhar_quadro`). Juntas em `[flexão, lado, giro]` graus, flexão + = cabeça
para baixo. Expressão = camada de rosto: `ator.camada(q, lambda qq: {"rosto": {...}}, ate=q2)` (o atalho
`expressao(ator, q, q2, **rosto)` do `testes_filme.py`). Cada regra: **o que fazer** · *Por quê:* o que se leu errado ·
*Medir:* ferramenta, função ou número · *Corrigir:* o que mudar.

> No kit: `blender/atuacao.py` traz `expressao`, `piscar`, `varre_leitura`, `riso_cabeca`, `que_sim` e `acenar` prontos.

## 1. Uma ideia por batida

- **Termine uma ação antes de começar a próxima.** · *Por quê:* andando, virando, gesticulando e falando ao mesmo tempo,
  nada leu, e o giro caiu no meio da caminhada. · *Medir:* no `quadros.json`, cada batida (passos, giro, gesto, fala,
  olhar, aceno) começa depois que a anterior chegou. · *Corrigir:* anda → para → vira → gesto → fala; em plano curto o
  personagem já começa parado na marca (o `movimento` só empurra o giro para o fim da caminhada; a ordem é sua).
- **A mão sai de um apoio devagar e depois da virada do corpo.** · *Por quê:* a mão saiu do queixo varrendo o peito em
  4 quadros: "tapa no ar". · *Medir:* a duração da chave de saída e o quadro em que o `virar` termina. · *Corrigir:*
  saída de ~22 quadros, começando quando o corpo já virou.
- **Mostre a ação do plano dentro dele.** · *Por quê:* braços que abriram fora do quadro deixaram o plano com 1 s de pose
  parada; ombros que caíram durante um inserto fizeram o plano seguinte abrir com a cabeça subindo. · *Medir:* o
  primeiro e o último quadro de cada plano. · *Corrigir:* o gesto começa depois do corte do plano que o mostra; o que
  vem antes termina antes do corte.
- **A expressão do momento manda sobre a que a pose traz.** · *Por quê:* a pose de mãos na cintura trouxe a sobrancelha
  brava para um momento de orgulho. · *Medir:* o `rosto` do `quadros.json` em cada pose pronta usada. · *Corrigir:*
  camada de expressão por cima (orgulho: sobrancelha neutra ou levantada, queixo para cima).
- **Endireite o corpo entre pousar e pensar; aceitar lê pelo corpo inteiro.** · *Por quê:* curvado sobre a mesa, o rosto
  sumiu e o "pensa" não apareceu; debruçado, de cabeça baixa e olhos na lente, o aceitar leu "olhar por baixo das
  sobrancelhas", bravo, "parece um não". · *Medir:* o tronco somado (coluna1 + coluna2 + peito) no `quadros.json`, não
  a inclinação pedida. · *Corrigir:* depois do gesto o tronco sobe e o sorriso olha o objeto.
- **Um formato de mão por gesto.** · *Por quê:* três formatos em 1 s (polegar, indicador, mão aberta) leram três gestos.
  · *Medir:* a pegada de cada chave do gesto. · *Corrigir:* uma pegada do começo ao fim do gesto.
- **Quando o corpo não pode dizer, a emoção vai para o rosto.** · *Por quê:* mão na cintura de um lado só leu "cheio de
  si"; as mãos no peito, uma sobre a outra, leram "esfregando as mãos" ou "mão no coração"; baixar os ombros com as
  mãos plantadas escorregou as mãos 2,2 cm. · *Medir:* projete a parte do corpo do gesto na câmera do plano
  (`conferir_camera.py <pasta> "<ator>:mao.E:acima:0.59:a-b"`, com 0.59 trocado pelo topo da sua legenda). ·
  *Corrigir:* contente pede o corpo aberto e simétrico; se não cabe acima da legenda, a mão fica onde a ação terminou e
  o rosto carrega a emoção.

## 2. O olhar: cabeça, pescoço, peito e pupila

`ator.olhar(q, alvo, ate=None, cruza=8, peito=1.0, tronco=False)` (alvo: ponto, outro ator ou função de q) divide o giro
em peito 15%, pescoço 35% e cabeça 45%, dentro dos limites das juntas; a inclinação vai inteira para pescoço (40%) e
cabeça (60%). O resto do giro vai para a pupila (× 0,8), que ainda acompanha 0,3 × a inclinação. O olho sai 2 quadros
antes da cabeça, o peito 4 depois, e a pupila não anda mais que 6 px por quadro (`_suavizar_rosto`).

- **As pupilas apontam para quem ele olha.** · *Por quê:* a cabeça virou para o outro personagem e as pupilas foram para
  o lado contrário. · *Medir:* no close, a pupila aponta o alvo? · *Corrigir:* confira o sinal no quadro, não na conta,
  e inverta na camada.
- **Passou de ~45°, o corpo vira junto; alvo atrás dele, ele não olha.** · *Por quê:* só a cabeça girando 70° com os
  ombros de frente leu "pescoço de coruja". · *Medir:* o giro de pescoço + cabeça no `quadros.json`. · *Corrigir:*
  `ator.virar(q, graus)` antes do olhar.
- **Cada olhar substitui o anterior e começa depois que ele chegou.** · *Por quê:* dois olhares somados deixaram a cabeça
  baixa no alvo errado; um olhar que começou antes de o anterior chegar somou os dois restos e a pupila foi ao fim do
  curso (-24). · *Medir:* a cabeça chega a cada alvo; o seguinte começa em `q + cruza` do anterior (ou quase). ·
  *Corrigir:* olhar sem `ate` já termina quando o próximo começa (sai no `cruza` dele); encurtou um `cruza`, confira de
  novo a velocidade da cabeça (≤ 5° por quadro).
- **Levante a cabeça devagar: `cruza` 12-14.** · *Por quê:* 35° em 4 quadros leu cabeça subindo de supetão. · *Medir:*
  graus por quadro de pescoço + cabeça. · *Corrigir:* `olhar(..., cruza=14)`; o padrão 8 é para virada rápida.
- **Comece o olhar antes do plano.** · *Por quê:* o primeiro olhar no quadro 0 deu um tique de cabeça na abertura; depois
  de um plano sem a cabeça, o olhar que começou no corte subiu a cabeça de 48° para 15° bem no "os ombros caem". ·
  *Medir:* pescoço + cabeça nos 12 primeiros quadros do plano. · *Corrigir:* olhar de abertura com `q` negativo; olhar
  do plano seguinte 12-16 quadros antes do corte; num plano de "cair", a cabeça nunca sobe (um olhar com fim deixou a
  cabeça subir 25° enquanto os ombros caíam).
- **Zere o desvio de olho da expressão anterior quando o olhar novo começa.** · *Por quê:* o "pensar" deixou os olhos
  26° para o lado: o olhar seguinte somou em cima e ele olhou para fora do alvo, e no meio da virada as pupilas rolaram
  para a lente. · *Medir:* o `olhar` do `rosto` no `quadros.json` no começo de cada olhar. · *Corrigir:* camada com
  `olhar=(0, 0)` desde o quadro em que o olhar novo começa (pose sem rosto já tira o desvio).
- **Olhar só com os olhos é camada de rosto, não `olhar()`.** · *Por quê:* `olhar()` joga a inclinação inteira na cabeça
  (40° num close). · *Medir:* pescoço + cabeça no `quadros.json`. · *Corrigir:*
  `ator.camada(q, lambda qq: {"rosto": {"olhar": (x, y)}}, ate=q2)`.
- **No close, ~15° de cabeça, o resto no olho e espaço à frente do rosto.** · *Por quê:* olhando para a borda, o nariz
  encostou nela. · *Medir:* o espaço do lado do olhar maior que o de trás da cabeça (com o nariz a 15% da borda já
  faltou espaço). · *Corrigir:* alvo que dá ~15° de cabeça e a pupila na camada; a mira da câmera 7 cm para o lado do
  olhar enquanto ele dura (entra e sai em 10 quadros).
- **Com o tronco inclinado, `olhar(..., tronco=True)`.** · *Por quê:* o alvo era medido pela raiz: com o tronco a 25°, a
  cabeça parou 25° abaixo do alvo, a pupila voltou ao centro e o personagem encarou a lente sem ninguém pedir. ·
  *Medir:* pescoço + cabeça ≤ 5° por quadro (o caminho passa a somar o tronco). · *Corrigir:* `tronco=True` com
  `cruza` maior (de 8 para 20 num pouso); o alvo sai da posição da cabeça na pose inclinada.

## 3. A pupila e a lente

- **Com o rosto a menos de ~25-30° da lente, ponha 30-40% do desvio na pupila.** · *Por quê:* pupila no centro de uma
  cabeça virada para a câmera leu "olhando a câmera" (ele mostrou o objeto olhando a lente); olhar a lente sem motivo
  leu "fala com o público". · *Medir:* `python3 rosto_ang.py <pasta> <ator> q0 q1` avisa "encarando a lente" (rosto
  < 30° e pupila < 5 px; olhos fechados não contam); ele lê o `pontos.json` com a caixa da cabeça em metros, que tem de
  ser da mesma preparação do `quadros.json` (compare os horários). · *Corrigir:* pupila na camada; pupila no centro só
  com o rosto a ≥ 30° da lente.
- **Perto da lente, tire o olhar pela horizontal.** · *Por quê:* no olho de pálpebra pesada, a pupila só para baixo leu
  "olhando para quem assiste". · *Medir:* o `olhar_x` dos quadros com o rosto a < 30° da lente. · *Corrigir:* |x| ≥ 5 px
  para o lado do alvo.
- **Some a pupila da cabeça com a da expressão, a cada mudança.** · *Por quê:* a pupila final é o resto do `olhar()` mais
  a da camada: "+10 para o objeto" mandou os olhos para o lado da tela longe dele; um pensar esticado com a pupila no
  meio encarou a lente quando a cabeça chegou (o resto caiu para ~-2). · *Medir:* o `olhar` final no `quadros.json` e o
  `rosto_ang.py` depois de cada mudança de expressão. · *Corrigir:* ajuste a camada pelo valor somado, não pelo pedido.

## 4. Olhar para baixo e alvo fora do alcance da pupila

- **Olhando o que está na mão ou no tampo, cabeça + pescoço ≤ ~30°.** · *Por quê:* com o alvo no próprio objeto a cabeça
  dobrou 59-66° e o rosto sumiu. · *Medir:* a conferência marca `cabeca_baixa` acima de 35° (`revisar_animacao.py`). ·
  *Corrigir:* alvo 15-25 cm acima do objeto e o resto na pupila; alvo no próprio corpo escrito no referencial dele e à
  frente dele (`local_de`), nunca atrás.
- **Quem pega olha o que pega, com a cabeça: 20-30° de flexão.** · *Por quê:* só com o olho, ele pareceu olhar para a
  lente. · *Medir:* a flexão de pescoço + cabeça na pose de pega. · *Corrigir:* a flexão vai na pose (ou o alvo do
  olhar no objeto), dentro do limite acima.
- **Close de quem olha para baixo: câmera abaixo dos olhos ou o objeto mais alto.** · *Por quê:* câmera na altura dos
  olhos com a cabeça baixa mostrou só o cabelo. · *Medir:* no close a cabeça desce no máximo ~20-26°. · *Corrigir:*
  câmera no peito olhando para cima, ou o objeto na frente do peito; o resto é olho.
- **Rosto virado para baixo não fica escondido da câmera.** · *Por quê:* "olhar para baixo" com a cabeça a 56-74° mostrou
  só o alto da cabeça. · *Medir:* `rosto_escondido` da conferência (pescoço + cabeça > 25° e o rosto a 75-125° da
  câmera; debruçado, com pescoço + cabeça + tronco > 50°, já a 52°). · *Corrigir:* desânimo e olhar para baixo vão na
  pupila e nos ombros; o alvo sai da posição nova da cabeça, para a frente e para o lado, ≥ 30° da lente.
- **Personagem de óculos: cabeça + pescoço ≤ 40° em plano de emoção.** · *Por quê:* acima de ~45° os olhos sumiram atrás
  do aro. · *Medir:* pescoço + cabeça no `quadros.json`. · *Corrigir:* o resto no olho, ou a câmera mais baixa.
- **Confira pela geometria se a pupila alcança o alvo antes de escrever a atuação.** · *Por quê:* o objeto ficou 74-80°
  abaixo da frente do rosto: "sorrir olhando o objeto" não cabia naquela câmera e a pupila não chegava. · *Medir:* o
  ângulo entre a frente do rosto e o objeto; de 57-78° abaixo, a pupila já vai ao fim do curso (y 14) com x perto de 0.
  · *Corrigir:* a cabeça desce até a pupila alcançar (a ordem está na §7), ou mude a câmera.
- **Alvo fora do alcance na pausa de um gesto: feche os olhos em arco.** · *Por quê:* olhos abertos com o alvo além do
  curso leram "olhando para alguém fora de quadro". · *Medir:* a regra acima. · *Corrigir:* `palpebra="feliz"` com o
  sorriso na pausa; o gesto lê pela forma e pela descida. Com o alvo ao alcance, os olhos abertos nele.
- **Ler é a pupila correndo no sentido da escrita.** · *Por quê:* mudar o alvo da cabeça ±5 cm não leu como leitura. ·
  *Medir:* a pupila muda de lugar entre os quadros da folha. · *Corrigir:* varreduras na camada: ~6 px da esquerda dele
  para a direita (`olhar_x` diminuindo) em ~10 quadros, volta em 3, repete.

## 5. Piscadas

A camada de piscar é liga/desliga (≥ 0,5 fecha): uma piscada são 3-4 quadros de olho fechado. O kit pisca sozinho a
cada 1,6-3,7 s (a camada 0 de cada ator) e no meio de cada transição de pose com rosto diferente (`piscadas_de_troca`),
onde a piscada esconde a troca de camada.

- **Uma piscada por troca de expressão, sem piscadas seguidas.** · *Por quê:* três piscadas em 27 quadros foram
  reprovadas como piscada demais. · *Medir:* os quadros com `piscar` ≥ 0,5 no `quadros.json`. · *Corrigir:* troca feita
  por camada (não por pose) não pisca sozinha: ponha uma ou nenhuma, e tire as automáticas que caírem perto
  (`ator.sem_piscar(de, ate)`).
- **Ninguém fica mais de ~2 s sem piscar nem respirar.** · *Por quê:* parado, leu congelado. · *Medir:* as piscadas
  automáticas e a respiração (ciclo de 3,6 s) seguem ligadas no trecho. · *Corrigir:* se congelou, `sem_vida` ou
  `sem_piscar` foram além da conta.
- **Esconda numa piscada a pupila que atravessa o centro perto da lente.** · *Por quê:* 2 quadros de pupila no meio, a
  caminho do outro lado, leram "encarou a lente". · *Medir:* `rosto_ang.py` nos quadros da passagem. · *Corrigir:* o
  olho segura e salta em ≤ 3 quadros, com a piscada no salto (`ator.camada(q, acoes.olhar(giro, inclina))` já faz
  assim); nunca deriva devagar ("olho de peixe"); olhar parado que passeia: `rosto.olhar_passeia`.
- **Não pisque no auge de um gesto.** · *Por quê:* olho fechado com o objeto erguido leu careta. · *Medir:* piscadas nos
  quadros de pico. · *Corrigir:* `ator.sem_piscar(de, ate)` no pico.
- **Olho que fecha e fica fechado: um quadro de `meio` antes do arco, e nenhuma piscada por cima.** · *Por quê:* do
  aberto ao arco num quadro, junto com a troca da sobrancelha, leu estalo. · *Medir:* a sequência de `palpebra` no
  `quadros.json`. · *Corrigir:* `palpebra="meio"` por 1 quadro, depois `"feliz"`; `sem_piscar` em todo o trecho
  fechado; o aceno vem depois da piscada da batida.

## 6. Pensar

- **Pense com o rosto um pouco acima da linha da câmera e a pupila perto do meio.** · *Por quê:* cabeça reta com a pupila
  no canto de cima leu "revirar os olhos"; a cabeça jogada para trás leu exasperação. · *Medir:* o rosto ~6-8° acima
  da linha da câmera (`rosto_ang.py`: valor negativo na coluna "abaixo da linha"); a pupila somada a ≤ ~50% do curso
  (|x| ≤ 12, |y| ≤ 7), com a íris inteira à vista. · *Corrigir:* alvo do pensar só alto o bastante para esse ângulo; o
  resto na pupila.
- **Pense com a testa lisa.** · *Por quê:* com a sobrancelha franzida do desenho no pensar e no sorrir, o riso de olhos
  fechados leu "amargo". · *Medir:* a `sobrancelha` do trecho no `quadros.json`. · *Corrigir:*
  `sobrancelha="contente"` no pensar e no sorrir.

## 7. Decisão: o olhar vem antes do sorriso

- **Na decisão, a cabeça e os olhos descem primeiro; o sorriso vem depois.** · *Por quê:* do pensar direto para o
  sorriso, a leitura cega leu deboche. · *Medir:* no `quadros.json`, o pico do aceno e a pupila descendo antes do
  primeiro quadro de sorriso. · *Corrigir:* aceno de decisão → olhos no objeto → sorriso.
- **O aceno da decisão desce sem virar.** · *Por quê:* o alvo novo 13 cm para o lado levou a pupila de esguelha. ·
  *Medir:* o x do alvo novo igual ao do anterior. · *Corrigir:* mude só a altura do alvo.
- **O rosto se ilumina antes do riso.** · *Por quê:* sem isso, o caminho até o riso leu "riso conformado, fazer o quê".
  · *Medir:* a sequência de `sobrancelha` e `boca` no `quadros.json`. · *Corrigir:* surpresa (boca `o`) → `neutra` →
  pensar → decisão com `contente_alta` → `sorriso_fechado` → batida → riso.
- **O aceno começa quando o olhar chega, e se conta pelo rosto no mundo.** · *Por quê:* um aceno somado a um olhar que
  ainda subia sumiu. · *Medir:* o ângulo do rosto no mundo (`rosto_ang.py`), não o valor da camada. · *Corrigir:*
  início do aceno = início do olhar + `cruza`.
- **Aceno de 12 quadros, um ou dois, de ~10°.** · *Por quê:* acenos de 6 quadros (4 por segundo) leram tremida. ·
  *Medir:* o período no `quadros.json`. · *Corrigir:* com seno², o período real é metade do escrito:
  `ator.camada(q, lambda qq: {"juntas": {"cabeca": [10 * math.sin(2 * math.pi * qq / 24) ** 2, 0, 0]}}, ate=q + 24)`.
- **O último pico do aceno cai ≥ 6 quadros antes do fim da camada.** · *Por quê:* dentro da rampa de saída
  (`movimento.RAMPA` = 6), o último aceno saía menor. · *Medir:* o pico pelo ângulo do rosto no mundo. · *Corrigir:*
  adiante o aceno ou estique o `ate`.

## 8. Riso

- **Riso lê no rosto: boca aberta e olhos visíveis, com a câmera na altura dos olhos.** · *Por quê:* com a câmera de
  baixo, o nariz tampou a boca. · *Medir:* o quadro do riso a 540. · *Corrigir:* suba a câmera até os olhos.
- **Contente é olhos fechados em arco, sorriso e sobrancelha levantada.** · *Por quê:* foi a única combinação que leu
  contente (os desvios estão na §9). · *Medir:* a folha cega do trecho. · *Corrigir:* camada de rosto
  `{"boca": "sorriso", "sobrancelha": "contente", "palpebra": "feliz"}`, um aceno devagar e as mãos paradas onde a ação
  terminou.
- **O riso mexe, em balanços que apareçam na folha.** · *Por quê:* parado 1,25 s, o riso leu careta; um balanço de 6
  quadros sumiu na folha de 1 quadro a cada 6 (caía sempre na mesma fase). · *Medir:* ≥ 10° no mundo e ≥ 8 px entre
  pico e repouso nos quadros da folha (q0, q0 + passo, ...). · *Corrigir:* dois balanços curtos: camada de cabeça 10° e
  pescoço 4°, em fase, seno² com período escrito 16 (balanços de 8 quadros); período nunca igual ao passo da folha.
- **Mude o desenho entre as fases, não só o lugar.** · *Por quê:* com a mesma boca em todos os quadros da folha, o
  balanço ainda leu máscara. · *Medir:* nos quadros da folha, a boca alterna ou a silhueta muda. · *Corrigir:*
  `boca="riso"` nos picos e `"sorriso_coberto"` no repouso (≥ 8 px de altura a 540), e a cabeça inclinando de lado ±6°.
- **Inclinação que troca de lado a cada balanço é um seno com o período de dois balanços.** · *Por quê:* com seno² ela
  fica sempre do mesmo lado; com o período de um balanço, troca no meio dele. · *Medir:* o sinal da inclinação nos
  picos. · *Corrigir:* `rol * math.sin(2 * math.pi * qq / periodo)` no eixo "lado" da cabeça, picos a cada
  `periodo / 2`.
- **Os ombros sacodem com a cabeça.** · *Por quê:* riso de boca aberta com ombros e peito parados leu "boneco". ·
  *Medir:* o contorno do ombro anda 10-26 px entre quadros da folha (com o peito parado, a gola não serve de medida). ·
  *Corrigir:* duas poses de clavícula em fase com a cabeça; com as mãos plantadas, as palmas presas no lugar nas duas.
- **O riso entra com a batida.** · *Por quê:* o caminho até o riso leu "conformado, fazer o quê"; parte da correção foi
  segurar o riso até a batida. · *Medir:* o primeiro quadro de `riso` no quadro do som da batida (±1). · *Corrigir:*
  até a batida, sorriso fechado e os olhos da pausa (§4).
- **A batida lê até no quadro que a folha não mostra.** · *Por quê:* a batida caiu entre dois quadros da folha e a mão
  erguida leu "fazer o quê". · *Medir:* o sinal do impacto nos quadros da folha, medido contra a superfície (vão,
  sombra, inclinação), não contra a borda. · *Corrigir:* um objeto reage e fica marcado: pula ~1,2-1,6 cm e quica, a
  sombra de contato (um tom abaixo da superfície, borda macia) fica na mesa e encolhe, ele inclina 6-10° para longe e
  escorrega ~3 mm; e um sinal junto da mão (o canto do papel sobe).

## 9. Leituras que deram errado (índice)

| A leitura cega leu | O que causou | O que leu certo |
|---|---|---|
| "maroto" | sorriso olhando um ponto vazio de lado | o sorriso olha o objeto da cena (o aceito, o recebido) ou fecha os olhos em arco |
| "malícia" | sorriso de dentes com o olhar de lado, mesmo de testa lisa | olhar de lado com sorriso por no máximo ~3 quadros |
| "deboche", "incredulidade" | pensar de cabeça reta com a pupila no canto; mão erguida com os dedos caindo ("abano de pouco caso"); riso parado; três quadros seguidos da folha com sinal de "lado" (olhar de lado, sorriso torto, dedo apontando com a boca "falando") | §6, §8, §10; mão erguida com os dedos juntos e retos, o médio a ≤ ~35° da horizontal da imagem |
| "meio sorriso", "ironia" | sorriso fechado com 2-3 px a 540; uma ponta da boca com defeito e a outra subindo | detalhe medido em px de tela, sorriso simétrico (rosto.md §4 e §7) |
| "conformado", "fazer o quê" | pensar de cabeça para trás com a boca do desenho de cantos para baixo; rosto que não se ilumina antes do riso; mão erguida em leque ("palma para cima"); batida entre dois quadros da folha | §6, boca `neutra`, §7, dedos juntos (pontas/nós ≤ 1,0), §8 |
| "apontar", "eu?" | mão parada ao lado do corpo com os dedos juntos convergindo para o objeto; polegar emendado no indicador | mão da batida com a palma para baixo e os dedos na horizontal da imagem; ponta do polegar antes da do indicador (t ≤ 0,9) e ≥ 6 px da reta dele, do lado da palma |
| "riso nervoso", "dor", "choro" | testa franzida (glabela do desenho ou da malha) com olhos em arco e sorriso; sobrancelha baixa no riso; ombros altos | sobrancelha `contente`/`contente_alta` e glabela lisa (rosto.md §6 e §10) |
| "amargo" | testa franzida no pensar e no sorrir | §6 |
| "careta", "máscara", "boneco" | riso parado; sorriso com a sobrancelha do desenho; piscada no auge do gesto; ombros parados | §8, §5, rosto.md §6 |
| "revirar os olhos" / "exasperação" | pupila no canto de cima com a cabeça reta / cabeça jogada para trás | §6 |
| "esperto, desconfiado" | uma sobrancelha erguida, ou a surpresa vista de 3/4 | sobrancelha contente simétrica |
| "sorriso de canto" | pálpebra a meio com sorriso de dentes e pupila de lado | pálpebra aberta ou em arco; aceno que desce sem virar (§7) |
| "dormindo" | o olho do piscar (curva para baixo) usado no contente | `palpebra="feliz"` |
| "preocupado" | surpresa só com a sobrancelha; sorriso escondido pelo bigode | boca `o`; sorriso por cima do pelo (rosto.md §7 e §8) |
| "bravo", "parece um não" | debruçado, olhando a lente por baixo das sobrancelhas; sobrancelha levantada com o rosto > 20° abaixo da linha da câmera | §1; rosto.md §11 |
| "olhando a câmera", "fala com o público" | pupila no centro com o rosto < 30° da lente; pupila só para baixo | §3 |
| "olhando alguém fora de quadro" | olhos abertos na pausa com o alvo fora do curso da pupila | §4 |
| "boca falando" | lábio do sorriso fechado com 5-6 px a 540 | rosto.md §8 |
| "cheio de si" | mão na cintura de um lado só | §1 |
| "esfregando as mãos", "mão no coração", "passar mal" | mãos no peito ou na barriga; mão erguida encostada na roupa, na câmera de frente | mão de gesto ≥ 15 cm à frente da roupa e fora dela na projeção (§1) |
| "sono", "desdém" | pálpebra `meio` de frente | rosto.md §5 |

## 10. A leitura cega decide o sentimento

- **O sentimento é o que a leitura cega leu, não o que o revisor leu.** · *Por quê:* em duas passadas seguidas o revisor
  leu "contente" e as cegas leram "deboche" e "conformado" (caso real: um plano de 9 s com 18 rodadas de revisão). ·
  *Medir:* um agente sem contexto, só com as folhas (sem legenda, sem roteiro), conta o que cada plano mostra e o que o
  personagem sente. · *Corrigir:* o revisor mede e descreve, e o veredito do sentimento espera a cega; os dois rodam
  juntos a cada versão, e cada leitura errada vira correção e regra numerada na hora.
- **Faça a folha como o público vê.** · *Por quê:* a 220 px por quadro o rosto ficou pequeno demais para ler. ·
  *Medir:* só o trecho usado de cada plano, na ordem da montagem, 1 quadro a cada 6-8 (1/4 a 1/3 s), sem legenda,
  numerados, cada quadro com ≥ 540 px de largura. · *Corrigir:* `ferramentas/folha_cega.py <pasta> <q0> <q1> 6` (540 px, sem
  legenda, em duas folhas).
- **Cada quadro da folha diz uma coisa só.** · *Por quê:* três quadros seguidos com sinal de "lado" deram o tom do fim
  inteiro: "incredulidade ou deboche" passou na frente de "alegria". · *Medir:* no trecho da emoção, pergunte de cada
  quadro sozinho: "o que este quadro diz?". · *Corrigir:* nenhum quadro do trecho pode dizer ironia, dúvida ou fala;
  mude olhar, boca ou mão até cada um dizer o sentimento.
- **O que tem de ler está nos quadros que a folha mostra.** · *Por quê:* movimento com período igual ao passo da folha
  cai sempre na mesma fase e some; batida entre dois quadros não existe para quem lê. · *Medir:* as amplitudes nos
  quadros q0 + k × passo (≥ 8 px entre pico e repouso). · *Corrigir:* mude o período ou a fase (§8), não só a
  amplitude, e deixe uma marca que dura (§8, a batida).

## 11. Movimento liso: curva, mola e inércia (1.1, regras 538–541, 546–550)

O `movimento.py` soma as poses-chave com uma curva por transição, põe o atraso de cada junta (o quadril lidera, a mão
chega 4 quadros depois) e passa um filtro de velocidade. Na 1.1 entraram três peças, ligadas por padrão
(`MV.TRANSICAO = "quintica"`, `MV.ACOMPANHAMENTO = True`, `MV.SEM_PULO = True`), e uma régua para medir
(`kit/blender/medir_suavidade.py`). As ideias da mola exata e da inércia vêm do BoneDry (motor de animação em Rust,
`objetos-com-sculta.md`); o código é nosso, em Python, dentro do kit (`kit/blender/mola_exata.py`).

- **A curva da transição depende da duração.** A smoothstep começa e termina com aceleração (um tranco no primeiro e
  no último quadro de um gesto lento); a quíntica zera isso, mas concentra o gesto no meio.
- **O acompanhamento é física, por cima da curva.** A chave com mola continua com a `_mola` de 1.0 (regra 548). Por
  cima dela, cada eixo da cabeça, do pescoço, da clavícula, do antebraço e da mão segue
  a própria curva com uma mola resolvida pela fórmula exata, e só o resto entra: arrasto quando a junta acelera,
  passa-e-assenta quando ela freia, zero em velocidade constante ou parada. Gesto rápido passa mais; lento, quase
  nada. A meia-vida (25–35 ms) e o excesso de cada junta estão em `MV.ACOMPANHA`; o teto é `MV.ACOMPANHA_MAX` (5°).
- **O passe sem pulo absorve o que sobrou.** Onde uma junta ainda pula num quadro só (acima do limite da
  conferência, 9°/q²), ela continua no ritmo que vinha e o desvio some em 6 quadros com a inércia quíntica, que não
  passa do ponto. Ele roda antes da mola.
- **Onde nada disso mexe:** pernas e quadril (a trava do pé manda), o braço em contato (`contato`), o braço em
  `sem_vida`, as transições com `mola=False` (pega, pressa) e o movimento vibrado de propósito (riso, aceno, fala).
  Ali a mão está num ponto medido, e passar do ponto é entrar no objeto. A cabeça fica livre no passe sem pulo,
  porque nunca encosta em nada.

- **538. A curva quíntica só em transição de 14 quadros ou mais (a 24 q/s).** · *Por quê:* a primeira versão da 1.1
  pôs a quíntica em toda transição, e o acidente piorou onde o gesto é curto. Os dedos fechando no pouso (5 quadros)
  foram de 8,1 para 11,3°/q² de tranco, e o pé no agachamento (10 quadros) de 8,9 para 13,0. Por quadro, a quíntica
  dá 17–43% mais aceleração que a smoothstep em 3–10 quadros, empata em 12 e só ganha a partir de 14 (o solavanco
  cai 13% em 14, 29% em 20 e 33% em 30). · *Corrigir:* `_curva(u, dur)` usa a quíntica a partir de `QUINTICA_MIN`
  (14) e a smoothstep abaixo disso; as rampas de camada (6 quadros) também ficam na smoothstep. Pernas e quadril
  ficam sempre na smoothstep: a trava do pé foi afinada nela, e com a quíntica o pé de apoio escorregou 3 quadros no
  erguer do acidente (q173–175).
- **539. A antecipação desce e volta antes do gesto.** · *Por quê:* a de 1.0 descia 10% em 4 quadros e voltava a
  zero de uma vez no primeiro quadro do gesto. Num braço que sobe 60°, isso é 5° de volta num quadro só, em todo braço
  que sobe mais de 25° sem `antecipa=False`. A primeira correção (um sino centrado no começo do gesto) afundou o braço
  no meio dele: o Henri apontando no T13 desceu 3,4° a mais e voltou mais seco (revisor, 10/12). · *Corrigir:* um sino
  de 6 quadros (sen²) que termina com velocidade zero no quadro em que o gesto começa. A volta sobe em 3 quadros, e o
  gesto não muda.
- **540. A correção do refinador se espalha num sino liso, não num triângulo.** · *Por quê:* o triângulo de 9 quadros
  tem bico no quadro corrigido e nas duas pontas. Uma correção de 8° dá 1,8°/q² no bico, e o refinador fez 37
  correções numa cena do vidro. · *Corrigir:* peso `_liso(1 − |dq|/9)`: 0,55°/q² na mesma correção.
- **541. Acompanhamento pela mola exata e passe sem pulo, com a régua antes e depois.** · *Por quê:* a mola antiga
  (`molas.py`) anda por Euler: com a rigidez do antebraço, o mesmo alvo dá até 16° de diferença entre 1 e 4 passos
  por quadro, e o filme do vidro nem a usava (o "passa do ponto" era uma curva fixa de 5% em todo gesto, rápido ou
  lento). E o olhar que troca de alvo (o frasco que passa do chão para a mão no q159 do acidente) dava um pulo de
  12° na cabeça que nenhum filtro pegava. · *Corrigir:* `mola_exata.acompanhamento` (0,000000° de diferença entre 1
  e 4 passos por quadro; `python3 mola_exata.py` prova) e `Cena._sem_pulo` com `mola_exata.inercia`. Medir sempre com
  `python3 medir_suavidade.py antes.json depois.json`. Medido no vidro com tudo ligado (10/12/2026): no acidente,
  pulos de junta 2 → 0 (a cabeça desce, assenta e sobe para o frasco em 5 quadros, no lugar do estalo de 19° do
  q159), tremidas 16 → 0, trancos fora de contato 16 → 13, solavanco da cabeça −31% e do pescoço −24%; o
  passa-do-ponto médio do braço subiu de 1,5° para 2,2° (antebraço 3,1° → 3,4°). No T11, o riso ficou idêntico ao de
  1.0 e o braço passou mais (Édouard 3,3° → 4,9°, Henri 4,4° → 6,6°). Na conferência completa, nenhuma categoria
  andou mais que um achado para pior (atravessa cenário 46 → 44 e 5 → 4; corpo dentro de si 24 → 25 e 129 → 124).
  As poucas "tremidas" novas do T11 são o começo do riso e dois degraus de 2° da cabeça do Henri alisados, com
  vaivém de 0,3–0,5°.
- **546. O passe sem pulo detecta na série original, com trava e teto.** · *Por quê:* a primeira versão media o pulo
  na própria saída. Cada quadro corrigido parecia um pulo novo, a velocidade antiga seguia para sempre, e a cabeça do
  Édouard chegou a −1.500° no fim do acidente (o olhar do fim tinha −8°). · *Corrigir:* a aceleração vem da série
  original; a segunda aceleração do mesmo pulo (2 quadros) não dispara outra; o desvio absorvido tem teto de 12°
  (`SEM_PULO_MAX`); e só dispara acima do limite da conferência (9°/q²). Um critério a mais, "pico isolado acima de
  4°/q²", pegava o começo de todo gesto: no q154 do acidente a cabeça ficou parada em 33° quando devia descer,
  depois afundou até 1,8° e voltou a 29° (pior que o pulo que era para tirar). Depois de mexer no passe, conferir o
  maior ângulo de cada junta na cena inteira e a curva do trecho corrigido, não só a contagem da régua.
- **547. Movimento vibrado de propósito fica fora da mola e do passe sem pulo, e a mola roda depois do passe.** ·
  *Por quê:* no riso do fim do T11, a cabeça sacode ±3° a cada 4 quadros (6 Hz). A mola de 50 ms (3,9 Hz) ficava
  abaixo disso e o passe tratava cada pico como pulo: a sacudida virou um borrão de 8°. E a mola rodando antes do
  passe tocava o pulo do olhar como sino (a cabeça somava 10° depois do q159). · *Corrigir:* `_vibrado` zera os dois
  onde a série troca de sentido 2+ vezes em ±4 quadros, contando só a troca em que as DUAS velocidades passam de
  0,3°/q (o pulo do q159 desce, sobe 11° e para: com a maior das duas, ele contava como sacudida e ficava sem passe);
  molas de 25–35 ms (6–7 Hz) com teto de 5°; a ordem é filtro → sem pulo → acompanhamento → filtro.
- **548. A chave com mola continua com a `_mola` de 1.0; a mola exata soma por cima.** · *Por quê:* duas tentativas
  de tirar o "passa do ponto" da curva e deixar só para a mola deram errado. Uma curva que chega em 100% da duração
  atrasou o braço que larga o martelo até 30° e o pôs dentro do corpo em 12 quadros novos (T11, q221–233). Uma curva
  que chega em 65% sem passar deixou o braço parando seco: o revisor mediu o passa-do-ponto médio da mão caindo de
  0,75° para 0,06° (risco de "robô"), porque no vidro o braço está quase sempre em contato e ali a mola exata não age.
  · *Corrigir:* `_mola(u)` em toda chave com `mola=True`, como em 1.0. A mola exata soma por cima, fora de contato, com
  70 ms no antebraço e na mão (assenta em 3–6 quadros). Mudar a curva de uma chave muda o tempo da cena inteira:
  conferir com a conferência completa e com o passa-do-ponto, não só com a régua.
- **549. Personagem levado para outro projeto leva a textura chapada.** · *Por quê:* o exemplo da 1.0 não trazia
  `base_anim/desenho/<nome>_chapada.png`, e o `textura_chapada.py` voltava calado para a textura assada do gerador: pele
  pêssego, mão rosa com antebraço salmão ("luva") e rubor em disco vermelho (o revisor viu nos quadros renderizados
  pelo pacote). · *Corrigir:* as duas chapadas foram para `exemplos/vidro/dados/base_anim/desenho/`, e o
  `textura_chapada.trocar` agora imprime `[textura] AVISO` quando a chapada falta. Ao copiar um personagem, copie o
  `.blend`, os `_maos*.json`, as camadas do rosto e a chapada.

- **550. O que o revisor ainda vê no movimento 1.1 (baixo, a corrigir no roteiro ou no ajuste fino).** · *Por quê:*
  na segunda passada (10/12/2026), o revisor aprovou o movimento 1.1 como padrão e deixou quatro defeitos baixos, que
  não aparecem nos recortes. · *Corrigir:*
  1. Depois do passe sem pulo, a cabeça desce até 6,9°/q (acidente q162–165), acima dos 5°/q da regra 373. No roteiro:
     o olhar que troca de alvo entra com `cruza=14` e `tronco=True` alguns quadros antes.
  2. O sino da antecipação termina parado, e um gesto rápido (8 quadros) entra a 6°/q logo depois: tranco de 5,4°/q²
     (T13, q251→252). Dê 2–3 quadros a mais ao gesto, ou `antecipa=False` nele.
  3. Num gesto em que o braço e o antebraço andam juntos, o cotovelo pode parar um quadro no meio da extensão (T13,
     q258). A mão não para.
  4. Um acento curto da cabeça (menos de 4 quadros) ganha um repique de ~1° da mola (1–2 px no plano a dois, 3–4 px no
     close). Se aparecer, use excesso 0 na cabeça (`MV.ACOMPANHA["cabeca"] = (0.045, 0.0)`): amortecimento crítico.

## Conferir antes de entregar

- [ ] `medir_suavidade.py` na cena: fora de contato, zero pulo e zero tremida; pulo em contato com motivo escrito.
- [ ] Transição lenta (≥ 14 quadros) na quíntica; gesto curto na smoothstep; acompanhamento e sem pulo ligados.
- [ ] Uma batida por vez: andar, virar, gesto, fala, olhar e aceno não se sobrepõem.
- [ ] Cada olhar chega antes do próximo começar; cabeça ≤ 5° por quadro; levantar com `cruza` 12-14.
- [ ] Pupilas apontam o alvo no quadro (sinal conferido); desvio da expressão anterior zerado.
- [ ] `rosto_ang.py` sem "encarando a lente" fora de propósito e sem rosto > 20° abaixo da linha da câmera na emoção.
- [ ] Cabeça + pescoço ≤ 30° olhando objeto, sem `cabeca_baixa` nem `rosto_escondido`; óculos ≤ 40°.
- [ ] Alvo dentro do curso da pupila (x ±24, y ±14) ou olhos em arco; geometria conferida antes de escrever.
- [ ] Uma piscada por troca; nenhuma no auge do gesto nem sobre os olhos em arco; um quadro de `meio` antes do arco.
- [ ] Pensar: rosto 6-8° acima da linha da câmera, pupila ≤ 50% do curso, testa lisa.
- [ ] Decisão: aceno que desce sem virar, começando quando o olhar chega; olhos descem antes do sorriso.
- [ ] Riso: olhos em arco, boca alternando nos picos, balanço ≥ 10° e ≥ 8 px na folha, ombros sacudindo, entra na batida.
- [ ] Batida legível nos quadros da folha (um objeto reage e fica marcado).
- [ ] Leitura cega feita (folhas a 540 px, na ordem da montagem) e cada quadro do trecho da emoção conferido sozinho.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **465. O braço não sobe no fim de um plano para chegar pronto no seguinte.** · *Por quê:* subindo em 7 quadros, 4 deles
  no fim do close, o picolé saltou ~290 px no corte. · *Corrigir:* a mão para no fim do plano e sobe dentro do plano
  novo, em ≥ 14 quadros, sem mola.
- **468. Riso visto de cima não lê.** · *Por quê:* com a cabeça 26-32° para baixo, o nariz tapou a boca, os óculos
  esconderam os olhos e a "surpresa" leu brava. · *Corrigir:* no riso, olhar à frente, ao lado da lente (cabeça ≤ 5°
  para baixo), boca "riso" e sobrancelha "contente".
- **473. Expressão de ideia é sobrancelha que sobe e sorriso fechado.** · *Por quê:* "surpresa" com sorriso de dentes
  olhando para o alto leu "sem graça, constrangido" na leitura cega do vidro. · *Corrigir:* troque a "surpresa" de
  dentes pela sobrancelha subindo com a boca de sorriso fechado.
- **494. Agachar só depois do último passo.** · *Por quê:* com o agachamento sobreposto à passada, as pernas cruzaram em
  X. · *Corrigir:* a chave do agachamento começa no fim impresso em `[movimento] anda ... (quadros a-b)` (amplia a §1:
  termine uma ação antes de começar a próxima).
- **501. Personagem de cabelo alto perde o rosto antes do limite de graus.** · *Por quê:* com cabeça + pescoço a 55° e a
  câmera abaixo dos olhos, o cabelo cobriu o rosto por 1,6 s e a conferência só deu `cabeca_baixa`. · *Corrigir:* nesses
  personagens, cabeça + pescoço ≤ 30° em todo plano com rosto (alvo do olhar alto, o resto na pupila).
