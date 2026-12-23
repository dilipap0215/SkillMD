# Câmera, luz e traço: regras medidas

Para que serve: pôr a câmera de cada tomada no quadro vertical 9:16 (1080×1920, 24 q/s) e acertar o visual de cel
antigo (luz, cor, sombra do toon, traço, névoa, desfoque, grão) com os números que funcionaram em produção.
Leia antes de escrever a câmera de qualquer tomada, antes de montar luz e materiais de um cenário novo e sempre que
o juiz de estilo disser "não parece a referência". Arquivos citados: `kit/blender/` e `kit/ferramentas/` da skill
animacao-cel-3d. A ordem dos efeitos na montagem fica em `montagem-e-som.md`; o ciclo de revisão, em `revisao.md`.

## 1. A régua do estilo (alvos medidos)

O estilo: cel antigo chapado e claro; ambiente em azuis-jeans dessaturados; UMA luz motivada (janela, porta, pôr do
sol) que entra em manchas pêssego de borda dura, com um filete laranja-avermelhado na borda; sombra azul-marinho;
pele rosa chapada, quase sem sombra (o volume vem do traço); traço preto grosso e limpo por fora, fino por dentro,
afinando nas pontas; fundo desfocado e grão leve. Números medidos numa referência desse estilo (85 s, 29 quadros,
um por tipo de plano, sem a faixa da legenda). São o ponto de partida: meça a sua referência (C3).

| medida (`medir_estilo.py`) | referência | faixa aceita |
|---|---|---|
| valor (brilho HSV) mediano | 0,53 | 0,45-0,62 |
| saturação mediana | 0,49 | 0,38-0,60 |
| azuis no quadro | 47% | 30-65% |
| marrons no quadro | 1% | < 28% (acima de 30% vira sépia) |
| luz quente (pêssego/rosa) | 17% | 8-30% |
| sombra escura (V < 0,25) | 9% | 4-18% |
| traço (px quase pretos por 1000) | 109 | 0,7-1,4× a referência |

- Por tipo de plano: geral com valor 0,52 e 22% de luz quente; close 0,48; dois 0,54; inserto 0,53 e 23%.
- Paleta dominante: #364a7e 17%, #293b5d 12%, #61729c 11%, #e88f83 11% (pele e luz), #1b2730 9%, #040704 6%
  (traço), #7b98c9 6%, #78634f 6%, #a48b92 6%, #543e3b 5%, #edbfac 5%, #b55a5d 5%.
- Luz: mancha #f3b186; filete #e0603e (~10 px em degradê #dd6171 → #f08870), com vermelho saturado em até ~2% do quadro
  (a referência tem 1,8%); contraluz #f6c27a de 3-6 px; 10-30% do quadro aceso, em duas ou mais manchas.
- Pele: rosa frio, matiz 345-355° (#e98b96, #ec818f), também na criança (o #e9a09a já lê salmão); rubor em
  pontinhos de 3-4 px (#d9653f, #ce6c6b); sombra do toon do personagem #eceef6.
- Traço: contorno de fora 6-8 px a 1080 de largura, quase preto (#141016), limpo, ponta redonda; por dentro 3-4 px,
  só em dobra ou sobreposição; marcas pequenas (barba, fio) 2-3 px por 8-16 px; cenário ~3 px; objeto principal 6 px;
  mão ~7% da largura do dedo (4 px na mão grande, 2,5-3 px na mão longe).
- Câmera: ângulos variados (contra-plongée, por cima do ombro, perfil, close extremo de mão e de rosto, plano aberto) e
  movimento em ~95% dos quadros. Ritmo de corte: `montagem-e-som.md`.

- **C1. Compare com a referência, nunca com um filme seu.** · *Por quê:* o resultado anterior já tem defeitos que a
  referência não tem; copiar dele soma os erros. · *Medir:* `python3 lado_a_lado.py saida.png nosso.png:close
  outro.png:ots` (cada quadro nosso ao lado do quadro da referência do mesmo tipo de plano). · *Corrigir:* refaça
  olhando o quadro da referência.
- **C2. Meça cor e luz depois de cada ajuste.** · *Por quê:* o olho se acostuma e o quadro afunda (caso real: cenário
  de madeira deu valor 0,37 e 31% de marrom). · *Medir:* `python3 medir_estilo.py <pasta_ou_mp4> "rótulo"` (corta os
  25% de baixo e grava `estilo_medidas.json`). · *Corrigir:* seção 8.
- **C3. Meça a sua referência antes de desenhar.** · *Por quê:* os números acima são de uma referência; a sua pode ser
  mais escura, mais quente ou ter outro traço. · *Medir:* um quadro cheio por tipo de plano numa pasta e
  `DESENHO_REFERENCIA=<pasta> python3 medir_estilo.py referencia` (grava `medidas_referencia.json`; os arquivos levam o
  prefixo de nome que `quadros_de` procura). · *Corrigir:* troque as faixas do dicionário `ALVO` pelas suas e aponte o
  `TIPOS` do `lado_a_lado.py` (tipo de plano → arquivo) para os seus quadros.

## 2. Lente, altura e tamanho de plano

- **C4. Escolha o tamanho pela altura do personagem.** · *Por quê:* o mesmo "médio" num personagem de 2,3 m e num de
  1,4 m dá planos diferentes. · *Medir:* `camera_plano.TAMANHOS` (fração da altura do personagem que cabe na altura do
  quadro): geral 1,35, americano 0,72, médio 0,50, close 0,26; lentes padrão 30, 38, 45 e 60 mm. · *Corrigir:*
  `plano.tomada(a, b, "unico", [ator], tamanho="close", angulo=-30, movimento="aproxima")`; inserto é `close` com `lente=`.
- **C5. Nunca mostre o rosto de cima.** · *Por quê:* com a câmera na altura dos olhos, a cabeça baixa vira cabelo; rosto
  mais de 20° abaixo da linha da câmera troca a expressão (sobrancelha erguida lê brava, sorriso lê boca aberta). ·
  *Medir:* `python3 rosto_ang.py <pasta> <ator> q0 q1` (avisa os quadros > 20° abaixo da linha). · *Corrigir:* quem lê,
  olha a mesa ou fica triste tem a câmera abaixo dos olhos (no peito, olhando para cima) ou o objeto sobe; no close a
  cabeça desce até ~20° e o resto é olho; riso com a câmera na altura do olho (de baixo, o nariz tampa a boca).
- **C6. Nenhuma superfície vazia acima de ~20% do quadro.** · *Por quê:* tampo, chão ou teto liso tomando o quadro
  lê cenário vazio. · *Medir:* na folha de contato. · *Corrigir:* subir a mira, fechar o plano ou pôr a ação no tampo.
- **C7. Por cima do ombro de verdade: ombro e nuca na beira, conferidos em graus.** · *Por quê:* com a cabeça de costas
  a 23° do eixo não aparece ombro nenhum; perto e de baixo, ela vira um rosto gigante. · *Medir:* a partir da mira, o
  centro da cabeça de costas 9-11° para dentro da beira (lente 40-42 mm), a ≥ 13° do rosto de quem fala (≥ 5° de vão
  livre); o gesto de quem está de frente a ≥ 40 px da cabeça de costas em todos os quadros. · *Corrigir:* câmera ~40 cm
  para o lado e ~1,2 m atrás, na altura da orelha; cotovelo da frente aberto para a câmera: suba 25 cm (12 cm com 70 mm
  piorou, a lente aumenta o cotovelo junto); quem chega andando já está parado na marca (elipse no corte).
- **C8. Inserto de verdade: o objeto ocupa 35-60% da largura e a câmera está onde ele está.** · *Por quê:* apertado
  demais corta as pontas (75 mm a 35 cm deu um quadro de 10 cm); a % é da largura, não da área. · *Medir:* chave `ler`
  do `buscar_camera.py`. · *Corrigir:* lente pela distância (ali, 50 mm); a câmera segue o ponto onde o objeto pousou de
  fato; objeto deitado no tampo pede ≥ 20° de queda; pano estendido, ≥ 45°; dois objetos interagindo, de lado para o
  eixo da ação e com o fundo mais escuro que eles; inserto de cima com mão: ~70 mm, mão inteira (câmera a ~0,95 m do tampo).
- **C9. Câmera de pega do lado oposto ao braço que pega.** · *Por quê:* do lado do braço, na altura da mão, ele tampa o
  rosto inteiro. · *Medir:* projetar mão, antebraço e caixa do rosto. · *Corrigir:* do outro lado, ≤ 10 cm acima do olho,
  a mão abaixo do rosto. Ponto de vista: câmera ≥ 12 cm à frente do rosto (a 0 ela fica dentro da cabeça).
- **C10. Dois no 9:16 ficam em profundidade, não lado a lado.** · *Por quê:* o quadro estreito não cabe dois lado a lado;
  com mais de ~3 m entre eles, os dois ficam pequenos e cortados. · *Medir:* no "dois", cabeças ≥ 6% da borda e o corpo
  inteiro (cotovelos, joelhos, saia) ≥ 3%. · *Corrigir:* um atrás do outro em relação à câmera, mira no meio dos rostos
  (não das raízes); acima de ~3 m, acompanhe um e mostre o outro na tomada seguinte; móvel no caminho sai do grupo.
- **C11. Atrás da cabeça não fica nada que vire chifre ou chapéu.** · *Por quê:* em câmera baixa, poste ou lampião "sai"
  da cabeça; objeto claro atrás da cabeça no close vira careca ou chapéu; riscos colados à nuca leem como saindo dela. ·
  *Medir:* em cada câmera do plano, não só na primeira. · *Corrigir:* mover o objeto ou a câmera; tirá-lo do plano.

## 3. Câmera sempre andando

- **C12. Toda tomada anda, e o corte acontece com a câmera em movimento.** · *Por quê:* tomada que sai de 0 e volta a 0
  cm/q tem cara de máquina. · *Medir:* `CV.velocidades(cams, a, b)` não volta a zero no corte. · *Corrigir:*
  `CV.trilha(cams, a, b, [p0, p1], [o0, o1], lente=40, entra=0.0, sai=0.0)` (rampa só no começo e no fim da sequência)
  e `CV.balanco(cams, 0, n, graus=0.3, cm=1.2)` por cima, horizonte reto: deriva, aproximação, contorno, panorâmica lenta.
- **C13. Sem tranco: velocidade e aceleração dentro dos limites.** · *Por quê:* câmera que muda de velocidade de repente
  dá solavanco; mira que gira rápido treme. · *Medir:* a conferência marca `camera_pulo` (> 15 cm/q ou mira > 6°/q) e
  `camera_tranco` (> 1,5 cm/q² ou 0,6°/q²); o `Plano` limita a 4°/q e 9 cm/q e alisa o enquadramento (máximo móvel de 10
  quadros + gaussiana σ 5: abre antes de alguém sair). · *Corrigir:* panorâmica com a mira em linha reta acelera quando o
  ponto passa perto: até ~45-50° em 20 quadros; quem segue alguém que para alisa ~15 quadros (9 deu tranco); câmera
  parada antes do plano e andando depois dá tranco: o mesmo caminho dos dois lados do corte.
- **C14. Panorâmica que segue quem anda mira na raiz alisada, com espaço à frente.** · *Por quê:* mirar no peito balança
  a câmera a cada passo. · *Medir:* tranco de mira (C13). · *Corrigir:* mira = raiz alisada (gaussiana de ~6 quadros, só do
  próprio plano) + ~35 cm na direção da caminhada; câmera quase parada, lente fixa.
- **C15. Quem segue o objeto não larga o personagem.** · *Por quê:* a câmera foi atrás do objeto e a cabeça foi de 21% a
  7% da largura, cortada, logo antes do close dela. · *Medir:* `conferir_camera.py <pasta> "ator:cabeca:dentro:0.10:a-b"`
  até o último quadro. · *Corrigir:* abrir a lente no fim ou cortar antes.
- **C16. Câmera que recua perde paralaxe: projete antes.** · *Por quê:* recuando 30 cm, a mão da pega colou na orelha. ·
  *Medir:* pele da mão contra o contorno da cabeça em todos os quadros: ~40 px de folga. · *Corrigir:* tirar a câmera
  para o lado do objeto (17 cm deram 37-84 px), em vez de mexer na pose.
- **C17. Nada de preto do mundo nem câmera dentro de coisa.** · *Por quê:* no chicote ou na câmera baixa a mira passa do
  céu e mostra o preto; câmera atrás de móvel cai dentro de um objeto; sala sem a parede da frente fica preta. · *Medir:*
  a conferência marca `camera_dentro` (< 25 cm de um corpo); o `Plano` mantém 35 cm e a câmera dentro de `limites=`. ·
  *Corrigir:* no World, `Light Path → Is Camera Ray` mistura a cor do céu (câmera) com preto (luz: céu claro como luz
  ambiente apaga as sombras); céu alto e largo; planos de fora largos para qualquer ângulo; giro do chicote ≤ ~25°.
- **C18. Mudou o número de quadros de uma tomada: refaça a câmera dela inteira.** · *Por quê:* a trilha de velocidade
  constante se espalha pelos quadros novos (8 quadros a mais levaram o objeto a 6,5% da borda). · *Medir:* as contas da
  seção 4 no plano inteiro. · *Corrigir:* prenda a trilha aos quadros antigos ou reconfira tudo.

## 4. Bordas e faixa da legenda (números)

| o quê | folga |
|---|---|
| área segura do `Plano` (`margem=`) | 8% dos lados, 6% em cima e embaixo |
| cabeça | ≥ 10% da borda (≥ 6% no "dois") |
| objeto principal, mão do gesto, manga, cotovelo | ≥ 8% (peça ≥ 10% na conta pelos ossos: a pele fica ~1,5% mais perto) |
| mão em inserto ou macro | inteira dentro (≥ 8%) ou fora; nunca só os dedos |
| corpo inteiro de dois no 9:16 | ≥ 3% |
| placa, letreiro, texto do cenário | inteiro e ≥ 3% da borda, ou fora |
| legenda no estilo da referência (centro a 80%) | rosto, boca, mão do gesto e objeto da ação acima de 74% da altura |
| caixa escura a 66% (alternativa) | faixa 63-69% (1 linha), 61-71% (2), 59-73% (3); o que importa até ~58% |

- **C19. Ponha a faixa da legenda na conta de toda câmera.** · *Por quê:* a legenda tampou a boca no close, o objeto da
  ação e o dedo do toque. · *Medir:* `LEGENDA=referencia python3 projetar.py "<pos>" "<olha>" <lente> "<ponto>" ...` (avisa
  "NA LEGENDA"); `conferir_camera.py <pasta> "ator:mao.D:acima:0.74:a-b"`; `buscar_camera.py` com `"teto_legenda": 0.74`.
  · *Corrigir:* baixar a mira (o assunto sobe no quadro); no close, a cabeça inteira entre 8% do topo e o topo da faixa;
  legenda no alto quando embaixo há o que ler. Câmera mexida refaz a conta.
- **C20. Espaço de olhar na frente do rosto, no close inteiro.** · *Por quê:* nariz a 15% da borda para onde ele olha lê
  preso; mudar o ângulo para resolver outra coisa tirou o espaço de outro trecho. · *Medir:* a caixa do rosto em cada
  quadro do close. · *Corrigir:* mira 7 cm para o lado do olhar enquanto ele durar (entra e sai em 10 quadros); cabeça
  vira ≤ ~15° e o resto é olho; close do lado para onde ele vira (senão é nuca); aproximação curta (`intensidade=0.5`).
- **C21. Confira a câmera pela projeção antes de renderizar.** · *Por quê:* "x cm ≈ y%" erra (a mira andou 6 cm pela
  estimativa e o objeto foi de 0% para 2,2%: estava ~6% fora); render de tentativa custa uma rodada. · *Medir:* a
  preparação com `SEM_REVISAO=1 PONTOS="objeto,maos,cabecas,cotovelos" PONTOS_TRECHO="a,b"` grava `pontos.json`
  (formato em `revisao.md`); depois `python3 conferir_camera.py <pasta> "objeto:dentro:0.08:a-b"
  "ator:mao.D:dentro:0.10:a-b" "lampiao:fora:0:a-b"` dá a pior folga e os quadros que falham (bate com a imagem: 3,6% na
  conta, 3,7% no render). · *Corrigir:* ajustar, medir, repetir.
  O `conferir_camera` não sabe de oclusão: o que está atrás da parede conta como dentro; olhe a imagem antes de mexer.
- **C22. Ache a câmera por uma busca com todas as condições juntas.** · *Por quê:* corrigir uma condição de cada vez
  custou três renders (cada correção desfazia outra). · *Medir:* `python3 buscar_camera.py config.json 12` com `dentro` +
  `margem`, `acima_da_legenda` + `teto_legenda`, `ler`, `fora` + `margem_fora`, `esferas_fora` (a cabeça pelo raio
  angular: perto da lente ela é enorme), `paredes` e `plano_anterior` + `angulo_min: 30`. · *Corrigir:* cole a posição,
  a mira e a lente na `CV.trilha`.
- **C23. Abriu a lente ou mexeu a mira: confira o que estava logo fora.** · *Por quê:* a lente mais aberta trouxe,
  cortada, a base de um lampião; tirar um personagem da borda empurrou o outro para a borda oposta. · *Medir:* projetar
  os objetos do cenário até ~10% fora do quadro no 1º e no último quadro, a paisagem da janela também. · *Corrigir:*
  o objeto entra inteiro ou fica fora (mova o objeto).
- **C24. Enquadre também o começo do plano.** · *Por quê:* pensada para a marca final, a câmera corta o rosto de quem
  ainda dá o passo nos primeiros quadros. · *Medir:* as contas desde o primeiro quadro. · *Corrigir:* a mira acompanha o
  passo; mudou o corte, o primeiro quadro novo passa por todas as contas (legenda, bordas, mãos).

## 5. Eixo e corte

- **C25. Regra dos 180°: todas as câmeras de uma cena do mesmo lado da linha entre os dois.** · *Por quê:* cruzar troca
  quem está à esquerda e os dois parecem olhar para o mesmo lado. · *Medir:* `CP.Plano(..., eixo=(a, b), lado=+1)` avisa
  "câmera do outro lado do eixo" (o sinal do produto vetorial é o mesmo em todas). · *Corrigir:* mudou a marca de um,
  refaça a linha; câmera do lado para onde o personagem olha (atrás do móvel quando olham para ele); se sobra pouco
  espaço entre as duas condições, procure dentro dele (subir, abrir a lente), nunca cruzando nem filmando as costas.
- **C26. Sozinho no plano, o eixo é o lado do objeto e do olhar.** · *Por quê:* médio e close em lados opostos trocam o
  objeto e o rosto de lado no corte. · *Medir:* o lado do objeto nos dois lados do corte. · *Corrigir:* do mesmo lado.
- **C27. Corte do mesmo personagem: ≥ 30° de giro ou tamanho bem diferente.** · *Por quê:* mesmo tamanho e ângulo
  parecido lê erro de montagem (pulo de corte; casos reais com 2° e com 17°). · *Medir:* direções no `camera.json` dos
  dois lados do corte; close ≥ 1,5× a altura da cabeça do plano anterior; o `Plano` avisa "pulo de corte". · *Corrigir:*
  mude tamanho ou ângulo; câmera nova refaz a conta com as duas vizinhas; planos seguidos não repetem a câmera.
- **C28. Corte casado se mede no primeiro quadro do uso.** · *Por quê:* o casamento (o mesmo gesto, objeto ou cor) só
  funciona se o olho não pular. · *Medir:* mesmo tamanho (±25%) e mesmo lugar (±8% do quadro) do plano anterior; a cor
  do que se repete medida nos dois lados (mediana renderizada). · *Corrigir:* mira e lente do plano seguinte.

## 6. Linha de visão

- **C29. Nada entre a lente e o protagonista na ação principal.** · *Por quê:* balaústre, poste ou grade na frente da ação;
  objeto grande no primeiro plano deixa o assunto minúsculo. · *Medir:* raios da câmera a vários pontos do objeto da ação
  (cantos e topo) contra o que está no caminho; a ação ocupa ≥ ~15% do quadro. · *Corrigir:* mova a câmera; o objeto
  grande vai atrás do assunto; personagem colado ao móvel vai 20-25 cm mais longe (o móvel cobre só as pernas).
- **C30. Objeto mostrado nunca fica entre a lente e o rosto.** · *Por quê:* a peça erguida tampou a boca e os óculos. ·
  *Medir:* projeção do objeto contra a caixa olhos-boca em todos os quadros. · *Corrigir:* ao lado do rosto, na altura do
  ombro, ≥ 3% da largura fora da caixa; objeto, mão e rosto a ≥ 8% da borda; se não couber, abra a lente.
- **C31. Inserto de cima de quem se debruça: câmera nunca em cima da cabeça.** · *Por quê:* deu 2,5 s de cabelo no lugar
  do objeto. · *Medir:* a conta dos raios inclui cabeça e cabelo; cabelo em mais de ~30% do quadro reprova. · *Corrigir:*
  desvie ≥ 30 cm para o lado.
- **C32. O braço que trabalha não tampa o que a mão revela.** · *Por quê:* segurando a tampa até o corte, o antebraço
  cobriu o objeto revelado o plano inteiro, com a conferência limpa. · *Medir:* `revisar_animacao.revisar(...,
  assuntos=[(de, ate, objeto, "nome")])` marca `assunto_tampado` acima de 1/3 coberto. · *Corrigir:* câmera do lado oposto
  ao braço, alta, por cima da beira (~75°), ombro e cabeça fora do quadro; a mão abre, solta e sai; o revelado fica
  ~20 quadros sozinho.
- **C33. Porta e janela mostram o lado de fora.** · *Por quê:* vão que dá numa parede lê armário; vitrine vira buraco
  preto. · *Medir:* no render final (a folha rápida sai cinza lá fora e esconde quem está na rua). · *Corrigir:* fachada
  longe e baixa, céu alto, chão claro, luz entrando pelo chão; vidro com moldura, travessas e uma faixa de reflexo; quem
  entra por porta é filmado de dentro, com a porta aberta no quadro; portão mostra as bordas e a verga.
- **C34. A mão do outro personagem não entra perto da lente nem pisca na borda.** · *Por quê:* perto dele, a mão entra
  enorme no canto; num plano de um só, 2-3 quadros dela na borda já parecem defeito. · *Medir:* o `Plano` avisa "parte do
  outro personagem entra no quadro". · *Corrigir:* afaste a câmera ou termine a ação do outro antes do corte.

## 7. Cortado pela borda, claro revelado, membro tangente

- **C35. Texto e objeto do cenário: inteiros ou fora.** · *Por quê:* placa cortada vira letra solta ao lado do
  personagem ou outra palavra. · *Medir:* cantos projetados, de novo a cada mudança de câmera. · *Corrigir:* esconder
  ou enquadrar inteiro, ≥ 3% da borda; placa na frente de tudo, numa faixa só dela; texto em inserto vertical em linhas
  de até ~12,5 cm, a linha ocupando ~80% da largura do quadro.
- **C36. Claro revelado pela borda entra depressa e com a moldura.** · *Por quê:* a janela clara entrando a ~1,2 px por
  quadro virou um filete branco por muitos quadros ("borda branca sem fundo"). · *Medir:* quantos px por quadro a
  borda clara anda na imagem. · *Corrigir:* entra com a moldura escura junto, depressa (≥ 10 px/q), ou fica fora.
- **C37. Panorâmica que revela não deixa toco na borda.** · *Por quê:* o objeto parado que já entrava pela borda fica
  cortado na faixa revelada. · *Medir:* projetar também o que já estava na borda. · *Corrigir:* tirar o objeto da faixa
  revelada ou fazê-lo entrar onde a câmera anda depressa.
- **C38. Membro na borda: ≥ 8% dentro ou cruzando com sobra até o último quadro.** · *Por quê:* numa câmera que anda, o
  membro cortado volta e fica tangente à borda. · *Medir:* pelo contorno da roupa, não pela junta: `PONTOS="cotovelos"` (a
  junta e 7 cm em volta) e `conferir_camera.py ... "ator:cotovelo.E:dentro:0.08:a-b"`; mão pendurada de personagem largo
  medida no último quadro. · *Corrigir:* abrir a lente no fim, apoiar a mão ou pôr a câmera do lado do braço que gesticula.
- **C39. O que sai do quadro sai pelo próprio eixo, para longe da lente, em ≥ 5 quadros.** · *Por quê:* saindo na direção
  da lente vira um bloco enorme; atravessando a borda em 2 quadros, pisca. · *Medir:* `saida_rapida` da conferência, pela
  ponta (os 8 cantos da caixa), não pelo centro; objeto já cortado ou perto da altura da câmera: ≤ 1/5 da altura dele por
  quadro na borda. · *Corrigir:* sem mola no trecho da borda; ferramenta sai inteira (não fica parada cortada); objeto
  erguido que fica no plano, ≥ 8% da borda com a mira acompanhando.

## 8. Luz: uma fonte motivada, ambiente frio, mancha quente de borda dura

- **C40. Uma luz motivada só, de borda dura.** · *Por quê:* várias luzes ou sombra macia tiram o desenho de cel; penumbra
  de 1,5° no Eevee sai pontilhada. · *Medir:* borda da mancha limpa no quadro final. · *Corrigir:* um sol (`SUN`) com
  `angle = 0`, `shadow_filter_radius = 0`, sem jitter e `shadow_maximum_resolution = 0.0004` (molde `cenario_testes._base`),
  motivado por janela, porta ou pôr do sol; quem recorta o sol é um anteparo invisível para a câmera com os vãos
  (`plano_policial.janelas_de_sol`) ou paredes que fazem sombra de verdade.
- **C41. Ambiente frio em três valores, luz quente em manchas.** · *Por quê:* azul royal (saturação 0,60-0,66) ou
  azul-marinho fechado (valor 0,3) afundam o quadro; madeira marrom vira sépia. · *Medir:* `medir_estilo.py`. ·
  *Corrigir:* `mat_chapado(nome, sombra_azul, luz_pessego)`; madeira cinza-azulada; janela acendendo 10-30% do quadro em
  duas ou mais manchas (a cruz do caixilho no chão e no personagem); valor mediano ~0,5.
- **C42. A noite tem acento escuro e lua com halo.** · *Por quê:* noite toda num azul só fica chapada e sem profundidade.
  · *Medir:* ~9% do quadro com V < 0,25. · *Corrigir:* luz salmão/pêssego contra sombra cobalto em azul-jeans; azul-marinho
  fundo (#1b2740) nas sombras de contato e de oclusão; lua clara com halo em degradê transparente, sem traço (`_halo`).
- **C43. Material em dois tons chapados, sem transformação de cor.** · *Por quê:* Filmic/AgX e sombra suave mudam o hex e
  dão volume de 3D pintado. · *Medir:* o conta-gotas no quadro dá o hex do material. · *Corrigir:* Diffuse → Shader to
  RGB → ColorRamp `CONSTANT` → Emission (`mat_chapado`, `kit_blender.material_desenho`) e `view_transform = "Standard"`
  (`K.configurar_render`); objeto em 2-3 tons, sem textura procedural (mosaico leu erro); branco chapado com sombra
  azul-acinzentada; duas faces à vista, uma cor na luz e outra na sombra; ferramenta contrasta com o fundo (creme no cobalto).
- **C44. O filete da borda da luz se desenha na montagem, não na rampa.** · *Por quê:* com sombra dura a faixa da rampa
  (0,42-0,47) nunca aparece na borda e pinta inteira a superfície cuja luz cheia cai nela (o chão saiu todo vermelho). ·
  *Medir:* vermelho saturado ≤ ~2% do quadro, só onde o quadro sem montagem muda de tom. · *Corrigir:* na rampa, a faixa
  no pé (0,03 filete → 0,10 luz: `_m3`, `_tabuas`); render da máscara de luz (modo `luz`, com personagens, céu, janela,
  vidro e objetos pequenos em holdout) e o filete por ela (`testes_montar.filete`), só em superfície grande.
- **C45. Contraluz e brilho saem das luzes, pela luminância.** · *Por quê:* pela média do RGB a janela pêssego (média
  0,77, luminância 0,80) nunca acende. · *Medir:* a parede ao lado da janela clareia. · *Corrigir:* brilho com limiar de
  luminância 0,78 (ou máscara dos emissores); contraluz pêssego de 3-6 px nos ombros e no objeto, legível no quadro inteiro.
- **C46. Para passar o tempo, gire o sol.** · *Por quê:* as manchas são sombra de verdade; pintadas, não andam. ·
  *Corrigir:* sol girado entre os grupos e o tom quente (entardecer) na montagem.

## 9. Sombra do toon

- **C47. Personagem chapado: sombra do toon quase branca.** · *Por quê:* com sombra #cfd3ea o rosto lia 3D pintado, com
  facetas lilás. · *Medir:* close lado a lado com a referência. · *Corrigir:* rampa constante (sombra, depois branco)
  multiplicando a textura chapada, com o tom de sombra #eceef6 (`personagem.SOMBRA_NOVOS`, que o `Ator` grava no
  primeiro ponto da rampa); nunca sombra escura no rosto.
- **C48. A sombra do toon segue as normais da malha: alise as normais, não só os vértices.** · *Por quê:* a malha gerada
  guarda as rugas nas normais personalizadas; alisar os vértices não tirou o degrau (a mancha serrilhada leu machucado). ·
  *Medir:* no render a 4× e de 3/4. · *Corrigir:* `normals_split_custom_set` com as normais da malha alisada (Laplacian
  que guarda o volume, aplicado uma vez com `modifier_apply`: como modificador, a preparação foi de 1,5 para 24 min), uma
  normal só na região ou uma máscara que fixa o tom claro.
- **C49. Sombra de contato: um tom abaixo da superfície, borda macia.** · *Por quê:* disco escuro de borda dura leu
  "octógono descolado"; papel com a sombra da mão leu mancha. · *Corrigir:* a cor da superfície um tom abaixo, alfa radial,
  sem traço; papel que traz notícia quase chapado (sombra um tom abaixo da luz).

## 10. Traço (Freestyle)

- **C50. A espessura do traço segue a porcentagem do render.** · *Por quê:* com a escala presa em 50%, todo render a 100%
  saiu com contorno de 3 px (o alvo é 6-8). · *Medir:* perfil na borda do personagem no quadro final (o número de traço do
  `medir_estilo` também conta azul-marinho chapado). · *Corrigir:* `line_thickness_mode = "ABSOLUTE"`, espessura × PCT/100,
  e todo motor faz `CB.P.PCT = PCT` antes de `CB.tinta`: a prévia a 50% vira o mesmo desenho reduzido.
- **C51. Um conjunto de linhas por coleção, com os números do estilo.** · *Por quê:* traço único dá adesivo (grosso e
  uniforme) ou cenário sem desenho. · *Medir:* lado a lado com a referência. · *Corrigir:* `plano_policial.tinta_por_colecao`:
  personagem por fora `contour` 6,0 px (ponta mínima 0,4), por dentro `silhouette` 2,6 px (0,15) sem as faces marcadas,
  cenário 3,0 px (`ESP_CENARIO`); o objeto principal ganha os 6 px num conjunto próprio; cor #141016, ponta `ROUND`,
  `crease_angle` 120°, afinando nas pontas (`K._ponta`); `MIN_COMPRIMENTO` ~8 px tira as pintas que piscam no rosto.
- **C52. Faces que dobram por dentro ficam sem traço.** · *Por quê:* saia, barba e emendas ganham riscos (a saia
  tracejada andando, o risco no meio do rosto). · *Medir:* renderize o quadro sem traço: se o risco some, é Freestyle. ·
  *Corrigir:* `marcar_sem_traco.py` (atributo `freestyle_face`, conjunto com `face_mark_negation = "EXCLUSIVE"`); paredes
  numa coleção sem traço nas emendas; vista distante sem traço ou subdividida; marcar muda o personagem: refaça os planos dele.
- **C53. Traço dentro da boca e do rosto se confere a 4×.** · *Por quê:* o traço do bigode 3D corta a boca desenhada; faces
  de baixo, fora da projeção do rosto, aparecem como risco rosa com a cabeça erguida. · *Medir:* toda boca aberta a 4×, no
  quadro de cabeça mais alta e no de mais baixa. · *Corrigir:* faces na frente da boca sem traço; faces escondidas que
  passam na frente se tiram (alfa 0, sem sombra, sem traço), não se pintam.
- **C54. Móvel na frente de personagem é subdividido antes do traço.** · *Por quê:* o Freestyle erra a visibilidade atrás
  de face comprida (um corrimão de 2,3 m deixava passar a roupa e as pernas). · *Medir:* 0 px de traço do personagem fora
  da máscara visível dele; nenhuma linha atravessa superfície opaca. · *Corrigir:* Subdivision `Simple` nível 5 (ou faces
  ≤ ~10 cm) em corrimão, poste, tampo, piso e paisagem; objeto pousado sobe 2 mm (senão perde o contorno da base); nenhuma
  peça termina dentro de outra; se persistir, a peça da frente vai por cima com máscara.
- **C55. Mais traço no cenário, numa direção só.** · *Por quê:* cenário liso tem menos tinta que a referência (75 contra
  109 por mil). · *Corrigir:* frestas, rodapés, molduras, pontilhado fino de parede; ripa e tábua num sentido só (grade nos
  dois vira ladrilho); teto em placas grandes ou ripas, nunca malha miúda; sem anel de traço no punho (lê pulseira);
  brilho, lua e halo sem contorno.

## 11. Névoa, desfoque e grão

- **C56. Névoa tem borda e transparência.** · *Por quê:* faixa opaca e grossa esconde as casas e deixa os riscos delas
  aparecerem; mastro que termina na borda de uma faixa denuncia a névoa opaca. · *Medir:* o que está na frente da névoa
  continua inteiro. · *Corrigir:* faixas finas e transparentes, com borda; num plano com origem no zero do mundo, mexa nos
  vértices, não na escala do objeto (a escala leva o plano para perto da câmera).
- **C57. Desfoque de profundidade por máscara, na montagem.** · *Por quê:* o desfoque do Eevee não borra o traço do
  Freestyle (sai nítido por cima). · *Medir:* foco e apoio no quadro final. · *Corrigir:* render `mascara` (o foco em branco,
  o resto em holdout, que respeita a oclusão); "fundo" do plano médio para dentro (close, inserto) e "frente" no por cima
  do ombro; raio de 7-16 px a 1080 (médio ~8-12, inserto ~12-14, close ~16); o apoio do objeto em foco (tampo, corrimão) e a
  mão que o toca ficam nítidos; no modo "frente" a máscara dilata ~13 px para levar o contorno.
- **C58. Grão leve no quadro inteiro.** · *Por quê:* a referência tem; sem ele o chapado lê digital. · *Corrigir:* ruído
  gaussiano σ ≈ 3 (em 0-255), semente por quadro, antes da legenda; codificar com `-tune grain`.

## Conferir antes de entregar

- [ ] `medir_estilo.py` dentro das faixas (valor 0,45-0,62; azuis ≥ 30%; marrons < 28%) e a folha `lado_a_lado.py` vista.
- [ ] Contorno de 6-8 px a 1080 medido num quadro final (`CB.P.PCT = PCT` no motor).
- [ ] `conferir_camera.py` sem falha em cada tomada: cabeça ≥ 10%, objeto e mãos ≥ 8% (10% na conta), ação acima da legenda.
- [ ] Nenhum aviso do `Plano` sem explicação: eixo, pulo de corte, cabeça fora, parte do outro personagem na borda.
- [ ] Toda tomada andando, sem `camera_tranco`, `camera_pulo` nem `camera_dentro`.
- [ ] Corte do mesmo personagem com ≥ 30° ou ≥ 1,5× de tamanho; planos seguidos sem repetir a câmera.
- [ ] Nada entre a lente e a ação; nenhum objeto na frente do rosto; nenhum rosto > 20° abaixo da linha da câmera.
- [ ] Placas e objetos do cenário inteiros ou fora; nenhum claro lento nem membro tangente na borda.
- [ ] Uma luz motivada de borda dura; filete ≤ ~2% do quadro; noite com ~9% de sombra escura.
- [ ] Nenhum traço vazando por móvel nem risco em saia, emenda ou boca (conferido a 4×).
- [ ] Desfoque (fundo no close e no inserto, frente no por cima do ombro), brilho e grão aplicados.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **463. Em plano a dois, a distância na tela entre as mãos vizinhas é ≥ 7°.** · *Por quê:* a 4,7° (câmera oblíqua, os
  dois quase em fila) as mãos se tocavam e lia "de mãos dadas". · *Corrigir:* o Henri 10 cm mais longe e a câmera do T1
  mais de frente.
- **469. Altura se mostra com a câmera subindo junto do olhar.** · *Por quê:* "o primeiro forno tinha 1,8 metro" sobre um
  plano parado não leu altura. · *Corrigir:* a mira sobe do Percy ao alto da máquina durante a fala.
- **489. Câmera baixa que vê uma janela de baixo passa do plano do céu.** · *Por quê:* vista de baixo, a janela mostra o
  que fica acima do plano do céu, e os vidros saíram pretos. · *Corrigir:* em todo plano com câmera abaixo de ~1 m ou
  mirando para cima, projete os cantos de cima de cada janela até o plano do céu, ou use um mundo que é céu só para o
  raio da câmera (`Is Camera Ray`; a luz continua preta).
- **490. Inserto de queda mira o ponto do impacto (onde nasce a estrela), não o repouso.** · *Por quê:* o impacto ficou a
  22 cm do repouso, com 17,5 cm de meia-largura no quadro. · *Corrigir:* impacto e estrela ≥ 10% da borda, e o rolar
  depois entra no quadro.
- **493. Busca de câmera que exige "braço fora do quadro" mede pelas pontas dos dedos e pelo cotovelo.** · *Por quê:* na
  46 mm a meia-abertura vertical do 9:16 é 21,4° (a diagonal, 24,5°), e com "fora > 20°" a cunha rosa ficou no canto do
  macro. · *Corrigir:* o limite é a meia-abertura vertical + 5°, medido nas pontas e no cotovelo.
- **495. Pegar do chão num plano médio: no quadro da pega, mão e objeto ≥ 10% da borda de baixo.** · *Por quê:* o T4
  mirava 0,6-0,95 m e a pega era a 0,10 m, cortada. · *Corrigir:* mire a pega e só suba a mira depois dela.
- **503. Freestyle abaixo de 100%: não multiplique a espessura pela porcentagem.** · *Por quê:* o Blender 5.2 já escala
  pelo render; a 40%, a espessura × 0,4 saiu com 0,6 px. · *Corrigir:* prévia de estilo só a 100%, ou com a espessura
  dividida pela porcentagem (régua).
- **504. Lousa do cenário em verde-oliva com V ≥ 0,35.** · *Por quê:* o quadro-negro escuro sozinho pôs 9-13% do quadro
  abaixo de V 0,25, quando a sombra escura da referência é ~9% no total. · *Corrigir:* lousa verde-oliva com V ≥ 0,35.
- **505. Macro de objeto transparente é contra a luz, com o detalhe virado para a lente.** · *Por quê:* contra a parede
  lisa, o balão era uma bola bege. · *Corrigir:* a busca da câmera pesa a janela atrás e o lado das trincas para a lente.
- **506. O que a legenda diz que está "na luz" tem de acender.** · *Por quê:* vidro de emissão não recebe o sol.
  · *Corrigir:* feixe de luz e brilho na borda clara mostram que ele está na luz.
- **507. Onomatopeia gráfica (estrela de impacto) sem contorno preto e em no máximo 3-4 quadros.** · *Por quê:* a
  referência não tem contorno de tinta nesse tipo de efeito. · *Corrigir:* a estrela fica na coleção "efeitos" (sem
  traço) e aparece só 3-4 quadros.
- **508. Inserto da mão fica do mesmo lado do eixo do plano anterior.** · *Por quê:* no T11 o inserto do martelo foi
  feito do lado esquerdo do Édouard, oposto ao do T9, e o martelo pareceu trocar de mão (leitura cega A×B).
  · *Corrigir:* câmera do inserto do lado da mão que age e do plano aberto anterior; no último quadro do aberto e no
  primeiro do inserto, lado a lado, a ferramenta entra pelo mesmo lado da tela.
- **516. Lente mais aberta num inserto traz o outro personagem pela borda.** · *Por quê:* a 26,5 mm, a mão do Henri
  entrou até 80% da largura. · *Corrigir:* mudou a lente, confira as mãos e os gestos do outro em todos os quadros; se
  ele não está no inserto, esconda-o dessa câmera (`visible_camera = False`; a sombra fica).
- **520. Ferramenta erguida perto de uma câmera de inserto: projete a caixa da peça antes de escolher o alvo.**
  · *Por quê:* subir 22 cm na direção de uma lente a 45 cm dobrou a cabeça do martelo, e o canto dela ficou cortado na
  borda por 20 quadros (T11, q185-q204). · *Corrigir:* os 8 cantos a ≥ 6% das bordas em todos os quadros e o
  crescimento ≤ 1,5× (medido como na 524).
- **524. O crescimento de uma peça que gira se mede pela altura ou pela área, não pela largura da caixa.** · *Por quê:*
  do q172 ao q194 do T11, a caixa da cabeça do martelo cresceu 1,84× porque ela virou de quina para a face larga; pela
  altura, foi 1,19×. · *Corrigir:* use a altura ou a área projetada no limite de 1,5× da 520.
- **526. (estilo) A mancha de luz nunca fica em área desfocada.** · *Por quê:* no inserto de cima do T11, o tampo borrado
  perdeu a borda dura e o filete (0,01% do quadro, contra 1,8% na referência), e os calços flutuavam nítidos.
  · *Corrigir:* visto de cima, o plano de apoio inteiro entra no foco: some o `bancada_tampo` ao `teste_foco` do plano.
- **528. (estilo) No inserto, o objeto fica metade na luz e metade na sombra, com no máximo 30% do quadro aceso.**
  · *Por quê:* com a câmera de cima sobre o tampo aceso, o T11 ficou com valor 0,63 e 25% de azuis, contra 0,53 e 47%
  da régua. · *Corrigir:* uma bandeira só de sombra (`visible_camera=False`, fora das coleções de tinta; montagem na 531).
- **531. Bandeira só de sombra: tamanho pelo sol da cena, fora dos raios, vista uma vez, sem lasca.** · *Por quê:* a
  sombra de algo a h do apoio anda h·(dx/−dz, dy/−dz) do sol (T11, hora dourada: 0,44 m a 10 cm), e sobrou uma lasca
  acesa de 1-5 cm entre ela e a sombra da chapa. · *Corrigir:* `hide_viewport = True` (senão `ray_cast` e conferência
  batem nela), `hide_render` por quadro, um quadro com `BANDEIRA_VER=1`, e a borda em L até encostar na outra sombra.
- **534. (estilo) A sombra corrige a cor, não a composição.** · *Por quê:* a bandeira levou o T11 aos números da
  referência (valor 0,52, azuis 49%, luz quente 16%), mas deixou o tampo de um azul só em 36-38% do quadro, sem forma.
  · *Corrigir:* deixe uma fenda de 4-5 cm paralela à borda da sombra, para uma faixa de luz cruzar o primeiro plano;
  superfície de um tom só (distância de cor < 30 do tom de sombra do apoio) em no máximo 25% do quadro.
- **536. (estilo) O apoio nítido se confere plano a plano.** · *Por quê:* o T11 foi corrigido (526), e o T9, com o mesmo
  martelo e a mesma chapa, continuou com tampo e calços borrados por baixo deles. · *Corrigir:* todo objeto apoiado em
  foco leva o apoio na máscara de foco, em todos os planos com o mesmo apoio (o ramo de cada tomada no `teste_foco`).
