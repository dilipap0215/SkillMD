# Rosto 2D sobre a cabeça 3D — regras

Para montar, gerar, instalar e conferir o rosto desenhado em camadas (olhos, pupilas, pálpebras, sobrancelhas e bocas)
sobre a cabeça 3D de qualquer personagem. Leia antes de fazer o rosto de um personagem novo, antes de gerar ou instalar
uma camada nova e sempre que um close ou um plano médio mostrar boca, olho ou testa estranhos. A atuação (para onde
olhar, quando piscar, em que ordem as expressões vêm) está em `atuacao-e-olhar.md`.

Convenções: os arquivos citados ficam em `kit/blender/` e `kit/ferramentas/`; quadro de 1080×1920 a 24 q/s; "px a 540"
é medido no quadro reduzido a 540 px de largura (o tamanho da folha da leitura cega); "px de textura" é no quadrado do
rosto, de 1024 px. Cada regra: **o que fazer** · *Por quê:* o que se leu errado · *Medir:* ferramenta, função ou
número · *Corrigir:* o que mudar.

> No kit: `blender/rosto_ajustes.py` traz `_sem_traco_boca`, `_boca_sem_rosa` (com a projeção do rosto nas faces de baixo do bigode) e `_glabela_lisa` (normais e um tom só) prontos.

## 1. A projeção de frente e o que fica fora dela

`rosto_mapa.projetar_rosto` projeta a cabeça de frente (x, z) na pose de descanso, num quadrado de `lado` metros em
volta do centro da cabeça, e só dá a UV "rosto" às faces com normal y < -0,15 que estão a menos de 0,9 × `lado` do
centro. As outras (embaixo do queixo, do nariz e do bigode, as laterais) ficam com UV (-4, -4): ali as camadas somem e
aparece a textura base. Como a projeção é feita no descanso, as camadas giram junto com a cabeça.

- **Faça o rosto depois da textura chapada, a partir da cara de frente dela.** · *Por quê:* camada tirada de outra pele
  deixa um anel em volta do olho e da boca. · *Medir:* `blender -b -P rosto_base.py -- <nome>` grava
  `rosto/<nome>_frente.png` (1024 px, ortográfica, sem traço) e `<nome>_quadro.json` (`lado` = 1,15 × o osso da
  cabeça), que o `cena_base.Ator` lê ao instalar. · *Corrigir:* mudou a textura, refaça a cara de frente e as camadas.
- **Tire, não pinte, as faces fora da projeção que passam na frente da boca.** · *Por quê:* as faces de baixo do bigode
  ficam com a textura crua e, com a cabeça erguida, cobrem a boca desenhada: leram "X", "arranhão, erro de desenho";
  pintadas da cor da barba, viraram um corte escuro, "recorte colado". · *Medir:* render de diagnóstico com as
  candidatas em verde (fora da projeção, normal z < -0,15, dentro da caixa 3D das faces de frente da boca), a 4x, no
  quadro de cabeça mais alta. · *Corrigir:* material transparente nessas faces (alfa 0, sem sombra) e marcadas sem
  traço, ou os vértices recolhidos para dentro do bigode.
- **Confira o personagem de costas, de 3/4 de trás e de perfil antes de usar.** · *Por quê:* o desenho projetado na
  textura levou a sombra de baixo do queixo para a nuca e para o lado do pescoço: "nuca preta", mancha no pescoço. ·
  *Medir:* uma folha com as três vistas. · *Corrigir:* `blender -b -P mascara_uv.py -- <nome> <saida.json> nuca` (ou
  `pescoco`: o pescoço inteiro abaixo da mandíbula) e `python3 chapar_textura.py <nome> --nuca <saida.json>`.
- **Mantenha no rosto a cor do desenho aprovado.** · *Por quê:* acalmar por igual (20%) o vermelho de nariz e bochecha
  apagou a bochecha corada que era do desenho: deixou de parecer o personagem. · *Medir:* o close lado a lado com a
  folha aprovada. · *Corrigir:* ajuste por personagem (7% onde o rubor é do desenho); rosto que perde a cor do desenho
  é reprovado.
- **Defeito antigo de textura (rubor com cunha, triângulo no pescoço) se corrige numa cópia da textura do plano.** ·
  *Por quê:* a leitura cega só o vê depois que os defeitos grandes saem, e mexer no personagem muda todos os planos já
  aprovados. · *Medir:* entra como baixo, com a nota "antigo, todos os planos". · *Corrigir:* cópia da textura só no
  plano, ou junto com outra mudança que já refaça todos os planos do personagem.

## 2. Gerar as camadas

`python3 rosto_expressoes.py <nome>` lê a cara de frente e as marcas aproximadas de `MARCAS[<nome>]` (px de textura:
`olhos`, `sobr`, `boca`, `pele`, `pelo`) e desenha no mesmo quadrado: `branco`, `olhos`, `pupilas`, `meio`, `fechado`,
`feliz`, `sobr_<expressão>`, `boca_<forma>`, a folha `<nome>_conferir.png` (13 casos) e `<nome>_camadas.json` (a ordem
de composição). O neutro é o desenho aprovado; a sobrancelha de expressão é a do próprio desenho, girada e movida.
Expressão é sempre camada: shape keys só servem para movimento grosso (queixo, bochecha).

- **Redesenhe o olho no traço do personagem e deixe a pupila andar só dentro do branco.** · *Por quê:* olho pintado na
  textura sai borrado, não olha nem pisca: "não parece o desenho". · *Medir:* `<nome>_conferir.png` (o desenho
  aprovado ao lado do neutro e dos olhares para os lados). · *Corrigir:* a camada `olhos` apaga o olho pintado
  (preenchimento com a pele em volta) e desenha a amêndoa do tamanho achado, pálpebra grossa e íris da cor medida.
- **Olho desenhado menor que o pintado: apague pelo tamanho achado.** · *Por quê:* sobrou um halo do olho velho em volta
  do novo. · *Medir:* o olho a 4x. · *Corrigir:* `"olho_tam": (meia largura, meia altura)` nas MARCAS (o apagado usa o
  maior entre o achado e o desenhado); folha de elenco com olho de ponto pede `"sem_brilho": True`.
- **Atrás de óculos, o olho vai na marca e a lente fica no tom da pele.** · *Por quê:* a lente pintada mais clara que a
  pele apagou o olho. · *Medir:* em todo close, o olho aparece através da lente? · *Corrigir:* `"oculos": True` e
  `"olho_tam"` nas MARCAS (na pele chapada atrás do vidro o branco não se acha); vidro no tom da pele, com um reflexo
  diagonal leve.
- **Cubra a sobrancelha do desenho com a pele boa em volta, halo incluído.** · *Por quê:* ficou um contorno claro onde
  estava a sobrancelha e a nova saiu serrilhada. · *Medir:* a sobrancelha nova a 4x com a camada dos olhos por cima (é
  como sai no render). · *Corrigir:* `sobr_modo` ("escura"; "cor" para castanha ou ruiva; "branca" para grisalha com
  contorno), `jan_sobr`, `sobr_corta_olho`; `ROSTO_DEBUG=1` grava `<nome>_debug_sobr.png` com o apagado, o cabelo e o
  olho protegidos.

## 3. Camada nova sem regravar as pintadas à mão

- **Gere a camada nova numa pasta temporária e copie só o PNG novo.** · *Por quê:* a regeneração nem sempre reproduz as
  aprovadas (uma camada `olhos` saiu com 4.037 px diferentes) e gravaria por cima da camada pintada à mão. · *Medir:*
  diferença pixel a pixel das camadas regeneradas contra as instaladas; a nova composta sobre `<nome>_frente.png` com a
  boca aprovada. · *Corrigir:* `rosto_expressoes.PASTA = <pasta temporária>` antes de `camadas(nome, MARCAS[nome])`,
  com uma cópia do `<nome>_frente.png` lá (o gerador lê a cara de frente da `PASTA`);
  sobrancelha nova é uma entrada em `expr_sobr` (giro em graus, + = ponta de dentro desce; subida em alturas de
  sobrancelha, negativa para cima, com a altura contada até 36 px).
- **Camada pintada à mão se lê de `PASTA_PINTADOS` e nunca se grava.** · *Por quê:* o gerador deriva dela o riso e o
  sorriso coberto; sobrescrita, perde-se o desenho aprovado. · *Medir:* o derivado sai idêntico ao instalado
  (diferença 0). · *Corrigir:* `"sorriso_pintado": True` nas MARCAS: o gerador lê `<nome>_boca_sorriso.png` de
  `PASTA_PINTADOS`, põe em `nao_gravar` e só deriva.
- **Registre o nome novo no fim da lista e no `_camadas.json`.** · *Por quê:* a posição na lista é o valor da
  propriedade do osso de controle: inserida no meio, muda o sentido dos números já gravados nos planos. · *Medir:*
  `rosto.BOCAS`, `rosto.SOBRANCELHAS`, `rosto.PALPEBRAS` e a lista `camadas` de `<nome>_camadas.json` (ordem de
  composição: pálpebra nova logo depois do `fechado`). · *Corrigir:* sobrancelha e boca novas ligam sozinhas pelo nome
  (`sobr_*`, `boca_*`); pálpebra nova pede um ramo próprio em `rosto.instalar_camadas`, como o do `feliz`.
- **Uma correção de rosto vale para todos os planos do personagem, conferida no render de cada um.** · *Por quê:* a
  primeira versão das dobras do sorriso, boa no close, virou um risco rosa em cima do bigode nos planos médios. ·
  *Medir:* um quadro de cada plano do personagem, a 4x e a 540. · *Corrigir:* refaça todo plano renderizado antes da
  correção (confira no log de cada um que a camada nova entrou).

## 4. Tamanho do detalhe: px de tela, não de textura

- **Escreva a meta do detalhe em px a 540 e converta antes de gerar a camada.** · *Por quê:* as pontas de um sorriso
  fechado com 16 px de textura deram 2-3 px a 540 e leram "meio sorriso, ironia". · *Medir:* px de textura por px de
  tela = 1024 ÷ (o `lado` do quadrado do rosto na tela, em px a 540); projete com `projetar.py` dois pontos da cabeça a
  `lado` metros um do outro. Num plano médio dá ~6,5; num close, bem menos. · *Corrigir:* gere com o tamanho
  convertido e olhe a camada reduzida à escala da tela antes de instalar.
- **Boca de expressão com ≥ 8 px a 540 no quadro do plano.** · *Por quê:* o "o" de uma surpresa com 2-3 px não leu. ·
  *Medir:* a altura da boca no quadro a 540 (a `boca_o` padrão, com ~38 px de textura, dá ~6 px num plano médio). ·
  *Corrigir:* camada maior só para aquele plano (§3) ou a câmera mais perto.
- **Arco do olho feliz com ≥ 2,5 px a 540 (≥ 5 px a 1080).** · *Por quê:* com 1,6 vez o traço da pálpebra o arco deu
  1,3-2 px no plano médio e o olho sumiu. · *Medir:* a espessura do arco no quadro a 540. · *Corrigir:* traço do arco =
  2,8 × o traço da pálpebra (o padrão atual do gerador).

## 5. Olhos e pálpebras

- **Use a pálpebra `meio` só de 3/4, com o queixo para cima.** · *Por quê:* de frente ela fecha ~70% do olho e leu sono
  ou desdém em vez de "mandona". · *Medir:* o ângulo do rosto contra a lente (`rosto_ang.py`). · *Corrigir:* de frente,
  a braveza vai na sobrancelha (§6).
- **Olho contente é o `feliz` (arco de pontas para baixo e meio para cima), nunca o `fechado` do piscar.** · *Por quê:*
  o fechado curva para baixo e leu "dormindo". · *Medir:* o caso "contente" de `<nome>_conferir.png`. · *Corrigir:*
  `palpebra="feliz"` (índice 2).
- **No olho feliz, a tampa cobre o vinco do canto de dentro e o arco é um traço cheio.** · *Por quê:* o vinco escuro do
  desenho junto com o arco leu "olho apertado" de 3/4; o arco com falhas de 1-2 px tremia. · *Medir:* o olho feliz de
  3/4, a 4x. · *Corrigir:* `"vinco_feliz": [(cx, cy, rx, ry), ...]` nas MARCAS (elipses repintadas só no `feliz`); o
  gerador já estende a tampa 7 px para o lado do nariz e desenha um círculo em cada ponto do arco.

## 6. Sobrancelhas

- **Brava com ~20° de giro.** · *Por quê:* a brava padrão (13°) com o olho redondo leu neutra. · *Medir:* o caso
  "bravo" da folha de conferência e o quadro a 540. · *Corrigir:* `"expr_sobr": {"brava": (20, 0.5)}` nas MARCAS.
- **Todo sorriso diz a sobrancelha.** · *Por quê:* sorriso com a sobrancelha do desenho (ponta de dentro baixa) leu
  careta. · *Medir:* em todo quadro de sorriso, a sobrancelha é de expressão? · *Corrigir:* sorriso com
  `sobrancelha="contente"` ou `"contente_alta"`; orgulho com a sobrancelha levantada.
- **A contente é simétrica, meio levantada, com a ponta de dentro um pouco acima.** · *Por quê:* a sobrancelha do
  desenho lia brava, e a `surpresa` vista de 3/4 leu "esperto, desconfiado". · *Medir:* de frente e de 3/4, a 540. ·
  *Corrigir:* `contente = (-5, -0.55)` e a que sobe na decisão `contente_alta = (-7, -1.05)` (padrões do gerador;
  ajuste em `expr_sobr`).
- **A sobrancelha contente apaga a glabela do desenho.** · *Por quê:* as rugas verticais entre as sobrancelhas, com
  olhos em arco e sorriso, leram "riso nervoso" ou "dor". · *Medir:* o caso "contente" a 4x. · *Corrigir:*
  `"glabela": (cx, cy, rx, ry)` nas MARCAS (elipse em px de textura, larga o bastante para cobrir também as marcas da
  textura em volta); a glabela desenhada pela malha é outro problema (§10).

## 7. Bocas

`rosto.BOCAS`: 0 é a do desenho; `a` e `o` (fala), `sorriso`, `triste`, `riso` (aberto), `neutra` (lábio reto),
`sorriso_fechado` (lábio de pontas para cima), `sorriso_coberto` (o sorriso com o lábio do desenho tampado por baixo).

- **A boca vem da fala e fecha no fim dela.** · *Por quê:* uma pose de explicar com a boca aberta deixou o personagem 40
  quadros de boca aberta parada: "travado". · *Medir:* nos últimos 3 quadros de cada fala a boca fecha e fica fechada.
  · *Corrigir:* `ator.falar(q, dur)` (a, o e fechada no ritmo das sílabas: 2-3 quadros aberta, 1-2 fechada, e um aceno
  de cabeça de 2,5° a cada duas sílabas abertas, que faz a fala ler até debaixo do bigode); pose sem rosto já fecha a
  boca; com voz gravada, as bocas saem de um lip sync fonético.
- **Toda surpresa diz a boca.** · *Por quê:* só a sobrancelha `surpresa` leu "preocupado". · *Medir:* a boca nos
  primeiros quadros da surpresa. · *Corrigir:* `boca="o"` nesses quadros, com ≥ 8 px a 540 (§4).
- **Tire o "beiço" do desenho: `neutra` depois da surpresa, `sorriso_fechado` antes do riso.** · *Por quê:* a boca do
  desenho de cantos para baixo puxou todo quadro sem sorriso para o negativo ("exasperação", "conformado"). · *Medir:*
  a boca a 4x: sobrou um fantasma avermelhado do arco velho? · *Corrigir:* `"labio": (x0, y0, x1, y1)` nas MARCAS (a
  caixa do lábio do desenho): o gerador acha o rosa pela cor, apaga com 9 px de folga e puxa o preenchimento metade para
  a cor em volta (com 4 px ficava o fantasma); o traço de cima do lábio novo com ~2 px a 540 (fino, sumia).
- **Toda boca que troca a do desenho tampa o lábio dele por baixo.** · *Por quê:* o sorriso de dentes não cobria o beiço
  e "asas" rosa apareciam embaixo das pontas, sumindo e voltando a cada troca com o riso. · *Medir:* sorriso e riso
  alternados quadro a quadro, a 4x. · *Corrigir:* `boca="sorriso_coberto"`; `riso`, `neutra` e `sorriso_fechado` já
  levam a tampa quando há `labio`.
- **No riso, cresça só o miolo escuro.** · *Por quê:* a camada do sorriso esticada inteira 1,75 vez leu "mostrando a
  língua". · *Medir:* dentes e traço de cima do riso do tamanho dos do sorriso. · *Corrigir:*
  `rosto_expressoes.riso_de_sorriso(camada, k=1.75)`: abaixo da última linha dos dentes a boca cresce `k` vezes, o
  miolo vira o escuro da boca e a língua fica menor e mais escura.
- **Sorriso simétrico.** · *Por quê:* um defeito numa ponta (corte, falha) com a outra subindo leu "sorriso de canto". ·
  *Medir:* as duas pontas a 4x em todos os quadros do sorriso. · *Corrigir:* refaça a ponta ou tire o que a corta (§1,
  §8, §9).

## 8. Sorriso debaixo de bigode e barba

- **Com barba ou bigode, desenhe o sorriso por cima do pelo.** · *Por quê:* por baixo do pelo o sorriso sumia; o traço
  fino da boca atrás do bigode deixou o close final "preocupado". · *Medir:* o sorriso a 540 no close e no médio. ·
  *Corrigir:* o lábio do `sorriso_fechado` logo abaixo do bigode (o gerador já o desenha por cima) ou um sorriso aberto
  pintado à mão (§3); as bocas desenhadas pela função `boca()` do gerador (a, o, sorriso, triste) passam por baixo do
  pelo (`mascara_pelo`, pela cor de `"pelo"` nas MARCAS), o que serve para a fala; barba cheia pede sorriso desenhado em
  todo personagem.
- **Desenhe contra o bigode 3D, não contra o da textura.** · *Por quê:* o bigode da malha é maior que o desenhado: as
  dobras "( )" postas na textura caíram em cima dele (preto no preto, não leram) ou viraram risco rosa nos planos
  médios. · *Medir:* no render de cada plano, nunca só na textura. · *Corrigir:* dobras só onde caem em pele, acima da
  silhueta do bigode; senão, fora (`"dobra": None` em `"sorriso_fechado"`): o sorriso lê pela boca abaixo do bigode.
- **Sorriso fechado sob bigode escuro: lábio de baixo ≤ 3 px a 540 no quadro de cabeça mais baixa, sem gancho.** ·
  *Por quê:* com 5-6 px a meia-lua rosa leu "boca aberta, no meio de uma fala" (a cabeça que desce estica a camada); o
  gancho nas pontas leu "recorte colado" com a cabeça erguida. · *Medir:* o lábio a 540 no quadro de cabeça mais baixa.
  · *Corrigir:* num plano médio (~6,5 px de textura por px a 540), `"sorriso_fechado": {"curva": 28, "larg": 1.95,
  "grosso": 12, "traco": 12, "gancho": 0}`: lábio de 18 px no meio (~2,8 px a 540) e 6 px nas pontas.

## 9. Traço do Freestyle na boca e no rosto

O traço do personagem tem dois conjuntos (`plano_policial.tinta_por_colecao`): `personagem_fora` (contorno, 6 px a
100%) e `personagem_dentro` (silhueta, 2,6 px), que pula as faces com o atributo `freestyle_face`.

- **Tire o traço de dentro da boca e das faces de bigode na frente dela, só no plano.** · *Por quê:* o contorno do bigode
  3D riscou a boca aberta desenhada e partiu o sorriso. · *Medir:* toda boca aberta a 4x. · *Corrigir:* no motor do
  plano, `freestyle_face` nas faces cuja UV "rosto" cai na caixa da boca (u = x/1024, v = 1 − y/1024 a partir das
  MARCAS); `marcar_sem_traco.py` grava no `.blend` do personagem e obriga a refazer todos os planos dele.
- **Risco no meio do rosto de frente é emenda da malha: marque sem traço.** · *Por quê:* aparece um risco que o desenho
  não tem, no meio da cara. · *Medir:* o mesmo quadro renderizado sem Freestyle: se some, é traço. · *Corrigir:*
  `freestyle_face` nas faces da emenda.
- **Filtre por comprimento as pintas de traço que piscam no rosto.** · *Por quê:* pontinhos pretos aparecendo e sumindo
  na pele. · *Medir:* 8 quadros seguidos de close a 100%. · *Corrigir:* `plano_policial.MIN_COMPRIMENTO` ~8 px a 1080.

## 10. Glabela e rugas desenhadas pela malha

- **Confira a testa no render, a 4x e de 3/4, não só na camada.** · *Por quê:* a testa lisa da camada não bastou: o
  traço e a sombra da malha desenharam a glabela de novo. · *Medir:* um quadro de 3/4 a 4x. · *Corrigir:* as regras
  abaixo.
- **Para alisar ruga da malha, troque as normais personalizadas.** · *Por quê:* a sombra do toon segue as normais
  personalizadas da malha gerada, que guardam as rugas; tirar só o traço não mudou nada. · *Medir:* o degrau de sombra
  na região, com a luz do plano. · *Corrigir:* Laplacian Smooth que guarda o volume (20 passadas × 1,5) e
  `normals_split_custom_set` com as normais da malha alisada, misturadas pelo peso; aplique uma vez (`modifier_apply`):
  como modificador, as 20 passadas a cada avaliação levaram a preparação de 1,5 para 24 min. O Smooth simples afunda a
  região e abre buracos pretos.
- **A região da glabela leva um tom só.** · *Por quê:* alisada e sem traço, ainda sobrou um degrau de sombra serrilhado
  em estrela, que leu "machucado ou cicatriz". · *Medir:* a região a 4x no quadro mais claro e no mais escuro do plano.
  · *Corrigir:* uma normal só (a do centro da testa) ou uma máscara que fixa o tom claro, com a elipse da `glabela`
  cobrindo as marcas da textura em volta.
- **No riso, mantenha a sobrancelha que subiu e tire a glabela da malha.** · *Por quê:* sobrancelha baixa com as rugas
  3D, em tamanho pequeno, leu "nervoso, choro ou dor". · *Medir:* os quadros do riso na folha a 540. · *Corrigir:*
  `contente_alta` até o fim do riso e as duas regras acima.

## 11. O rosto contra a linha da câmera

- **Em plano de emoção, o rosto fica no máximo 20° abaixo da linha da câmera.** · *Por quê:* a camada é uma projeção de
  frente; vista de cima, a sobrancelha levantada vira "\ /" e leu brava, e o sorriso leu boca aberta. · *Medir:*
  `python3 rosto_ang.py <pasta> <ator> q0 q1` (lê `pontos.json`, `camera.json` e `quadros.json`) avisa os quadros com o
  rosto > 20° abaixo da linha da câmera. · *Corrigir:* câmera mais baixa, alvo do olhar mais alto, ou a expressão em
  outro momento do plano.
- **Confira a boca no quadro de cabeça mais alta e no de cabeça mais baixa de cada plano.** · *Por quê:* a cabeça que
  desce estica a camada (o lábio cresce e "fala"); com a cabeça 20-25° para trás, a malha do bigode partiu o sorriso e
  as faces de baixo dele apareceram. · *Medir:* os dois quadros extremos (coluna "abaixo da linha da câmera" do
  `rosto_ang.py`), a 4x e a 540. · *Corrigir:* o sorriso entra com a cabeça pouco inclinada; §1, §8 e §9 para o resto.

## 12. Controle por quadro

`rosto.instalar(malha, esqueleto, nome, lado)` liga as camadas ao osso `controle_rosto` (filho da cabeça): `olhar_x` e
`olhar_y` (px), `piscar` (≥ 0,5 fecha), `palpebra` (0 aberto, 1 meio, 2 feliz), `boca` e `sobrancelha` (a posição em
`rosto.BOCAS` e `rosto.SOBRANCELHAS`). Cada camada é liga/desliga: não há meio-termo entre duas expressões, e a troca se
esconde (ver piscadas na atuação). Personagem de pálpebra pesada leva `"palpebra_neutra": "meio"` nas MARCAS.

- **Escreva a expressão no osso e direto no material.** · *Por quê:* no segundo personagem da cena o Blender marcou o
  driver inválido e o rosto saiu congelado no render (ninguém piscava, a boca não abria, a sobrancelha brava não
  aparecia). · *Medir:* no render, um quadro de "a" ao lado de um de boca fechada, e um quadro de piscada. ·
  *Corrigir:* `rosto.pose(ctrl, ...)` (chama `pose_nova`, que grava nos dois lugares, e `revalidar`); nunca só o
  driver.
- **Expressões encadeadas não deixam um quadro sem rosto.** · *Por quê:* entre duas camadas a sobrancelha voltou à do
  desenho por 1 quadro. · *Medir:* o `rosto` de cada quadro no `quadros.json` nas emendas. · *Corrigir:* a camada de
  rosto vale de `de` a `ate` inclusive (`movimento.Atuacao.aditivo`): a seguinte começa no `ate` da anterior.
- **Toda função que refaz a atuação do plano leva a expressão junto.** · *Por quê:* uma função que refazia os olhares
  reescreveu o roteiro sem a sobrancelha, e ela sumiu do close. · *Medir:* o `rosto` do `quadros.json` depois de cada
  mudança. · *Corrigir:* olhar e expressão escritos no mesmo lugar do código.

## 13. Conferência a 4x e no tamanho da folha cega

- **Confira a 4x toda boca aberta, todo sorriso sob pelo e a testa de 3/4.** · *Por quê:* o "X" rosa, o traço do bigode
  cruzando os dentes, a mancha da glabela e o fantasma do lábio velho só aparecem ampliados. · *Medir:* recorte da boca
  e da testa ampliado 4 vezes, nos quadros extremos do plano (§11). · *Corrigir:* §1, §7-§10.
- **Julgue a expressão no quadro reduzido a 540 px de largura.** · *Por quê:* é o tamanho em que a leitura cega lê;
  detalhe que só existe a 1080 (lábio, arco, boca de 2-3 px) não lê ou lê outra coisa. · *Medir:* o quadro a 540 visto
  a 100%, ao lado do mesmo quadro a 4x. · *Corrigir:* §4; o sentimento quem decide é a leitura cega (atuação, §10).

## Conferir antes de entregar

- [ ] Rosto feito sobre a textura chapada; `<nome>_conferir.png` olhado (neutro = desenho aprovado, cor do desenho).
- [ ] Personagem visto de costas, de 3/4 de trás e de perfil (nuca e pescoço sem a sombra do queixo).
- [ ] Faces fora da projeção na frente da boca transparentes ou recolhidas, conferidas no quadro de cabeça mais alta.
- [ ] Camada nova gerada em pasta temporária; só o PNG novo copiado; pintadas à mão intactas; nome no fim da lista.
- [ ] Bocas de expressão ≥ 8 px a 540; arco feliz ≥ 2,5 px; sorriso fechado sob bigode com lábio ≤ 3 px.
- [ ] Todo sorriso com sobrancelha de expressão; toda surpresa com boca "o"; beiço do desenho coberto.
- [ ] Bigode ou barba: sorriso por cima do pelo, dobras só em pele (no render), faces da boca sem traço no plano.
- [ ] Glabela lisa na camada e no render (normais da malha alisada, tom único), a 4x e de 3/4.
- [ ] `rosto_ang.py` sem rosto > 20° abaixo da linha da câmera nos trechos de emoção.
- [ ] Quadro de "a", de boca fechada e de piscada lado a lado no render: o rosto não congelou.
- [ ] Cada rosto conferido a 4x e a 540; correção de rosto refeita em todos os planos do personagem.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **484. Rosto regerado de uma frente nova perde o que vinha da textura antiga.** · *Por quê:* a frente do lenhador
  remontado não tinha a faixa clara dos dentes, e o `boca_sorriso` virou uma linha escura de 231 px coberta pela barba:
  ele passou a ler sério. · *Corrigir:* depois de regerar `rosto/<nome>_*`, compare cada boca e sobrancelha do filme com
  um quadro de antes; barbudo que sorri leva `"sorriso_aberto": True, "sorriso_sobre_pelo": True` em `MARCAS`.
- **491. Personagem de pálpebra pesada no desenho leva `palpebra="aberta"` em toda expressão positiva.** · *Por quê:* em
  ideia, decisão e contente, a pálpebra do desenho volta e lê tédio ou desdém. · *Corrigir:* `palpebra="aberta"` em cada
  expressão positiva desse personagem.
- **497. Efeito preso à cabeça (gota, lágrima, estrelinha) vai na pele vista pela câmera.** · *Por quê:* a gota a 10 cm
  do centro de uma cabeça de 30 cm ficou dentro dela o plano inteiro. · *Corrigir:* o lugar sai de um raio da câmera até
  a pele, 1 cm na frente; a prova é a cor do efeito contada no quadro final ("aparece no quadro" não sabe de oclusão).
- **498. Boca pequena em cima de uma curva de queixo duplo lê sorriso.** · *Por quê:* o "o" de 9 px com a curva do queixo
  embaixo leu "sorriso maroto" no pânico e no espanto. · *Corrigir:* em close de emoção, boca aberta grande ("a") e a
  câmera na altura dos olhos.
- **499. Nome de expressão que o personagem não tem cai calado na boca do desenho.** · *Por quê:* `boca="sorriso_fechado"`
  existe em `rosto.BOCAS`, mas não nas camadas do personagem, e o "seguro de si" saiu sério. · *Corrigir:* confira cada
  nome contra `rosto/<nome>_camadas.json` antes de escrever a atuação.
