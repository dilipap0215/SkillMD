# Personagem novo: do desenho ao 3D animável

Para que serve: levar um personagem da folha de elenco até um boneco que o kit anima sem bug — o 3D com a cara do
desenho, textura chapada, mãos de desenho, juntas que não rasgam e o registro no elenco. Vale para qualquer
personagem, história e serviço de imagem→3D. Leia antes de pedir a folha de elenco e passe cada portão antes do
seguinte. O rosto 2D fica em `rosto.md`; pegadas e objetos, em `maos-e-objetos.md`. Medidas a 24 q/s,
px no quadro a 540 de largura.

## Ordem dos passos (de dentro de `blender/`; `blender` = `blender --factory-startup`)
```text
1  folha de elenco, 2 variações     → python3 ../ferramentas/recortar_elenco.py <folha.png> <pasta> nome1 nome2 ...
2  pose A de cada um, 2 variações   (escolher braços mais perto de 45° e dedos mais separados)
3  imagem→3D (GLB com textura)      → bash ../ferramentas/elenco_tripo.sh <nome> modelo.glb
4  rig automático do corpo          (ou sem upload: blender -b -P rig_local.py -- <nome> <altura_m>)
5  juntas dos dedos                 → bash ../ferramentas/elenco_maos.sh <nome> modelo_rig.glb [saia]
6  rig próprio + desenho projetado + pesos + amplitude → bash ../ferramentas/elenco_base.sh <nome> <apose.png>
7  osso da cabeça em pé; chapar     → python3 ../ferramentas/chapar_textura.py <nome> --pele "#e98b96"
8  costas: nuca e pescoço           → blender -b -P ../ferramentas/mascara_uv.py -- <nome> nuca.json nuca
                                      python3 ../ferramentas/chapar_textura.py <nome> --nuca nuca.json
9  rosto 2D → elenco.json → blender -b -P folha_personagem.py -- base_anim/<nome>.blend <saida.png> <altura> parado
```
Ordem de grandeza: algumas dezenas de créditos por personagem nos serviços pagos (o 3D é a maior parte) e ~15 min de
máquina; quatro personagens rodam em paralelo.

## 1. Folha de elenco: silhueta, cor e corpo
- **Desenhe o elenco inteiro numa folha só, com recortes da referência como imagens de estilo.** · *Por quê:* pedidos
  separados saem com traço, cabeça e paleta diferentes e o filme vira colagem; usar um filme seu como estilo copia os
  defeitos dele. · *Medir:* a folha lado a lado com a referência, nunca com um resultado seu. · *Corrigir:* refaça a
  folha inteira em vez de remendar um personagem (16:9 até 4 personagens, 21:9 para 5-6, 2 variações, escolher).
- **Ponha todos de frente, corpo inteiro, na mesma linha de chão, separados, sobre cinza claro liso, sem texto.** ·
  *Por quê:* o recorte automático acha cada um pelas colunas de fundo entre eles; quem encosta no vizinho não sai. ·
  *Medir:* `recortar_elenco.py` recusa quando acha um número de figuras diferente do número de nomes. · *Corrigir:* nova
  variação com mais espaço, mãos à vista e braços um pouco afastados do corpo.
- **Crie elenco novo a cada história: nunca pessoa viva, nunca personagem de outro canal nem da referência.** · *Por
  quê:* elenco repetido faz o canal parecer produção em série; pessoa viva é risco de imagem e de direito (figura
  histórica já morta pode virar caricatura). · *Medir:* a lista contra as histórias anteriores. · *Corrigir:* redesenhe;
  sem marca real nem nome de estúdio no prompt.
- **Dê a cada um uma silhueta que se reconhece do outro lado da sala.** · *Por quê:* dois com a mesma silhueta se
  confundem, e no 9:16, com planos de ~1,5-2 s, ninguém tem tempo de ler rosto. · *Medir:* a folha só em silhuetas
  pretas, a ~100 px de altura: dá para dizer quem é quem. · *Corrigir:* mude altura, largura, forma da cabeça e do
  cabelo; quem aparece em duas idades mantém cabelo, cor da roupa e corpo nas duas.
- **Dê um traço de memória por personagem e uma cor de acento só.** · *Por quê:* sem gancho o público não liga o
  personagem de um plano ao outro; acentos demais brigam com o ambiente. · *Medir:* descreva cada um em cinco palavras;
  duas descrições parecidas = falha. · *Corrigir:* orelhas de abano, nariz que entra antes no quadro, coque alto, óculos
  grossos; acento quente ou verde para um ambiente azul, pouco marrom.
- **Exagere a proporção: cabeça grande e desigual, traços apertados no meio do rosto, massas simples, mãos grandes.** ·
  *Por quê:* proporção normal lê genérica ("cara de IA"); mão pequena some no quadro vertical. · *Medir:* lado a lado
  com a referência no mesmo tamanho. · *Corrigir:* escreva no prompt ("oversized, slightly uneven heads, small features
  crowded toward the middle", "thick clean outline, flat colors, blush dots, stubble strokes, big hands").
- **Escolha o traço de memória sabendo quanto ele custa no 3D.** · *Por quê:* bigode ou barba cheia tampam a boca
  desenhada (o sorriso é desenhado por cima e conferido a 4x com a cabeça erguida e baixa); óculos escondem os olhos
  acima de ~45° de cabeça + pescoço; coque alto engana o rig (osso da cabeça deitado); saia longa e casaco comprido não
  agacham nem chutam; xale ou capa é a mesma superfície da manga e rasga na emenda. · *Medir:* a lista do que a
  história pede ao corpo (agachar, braço alto, riso de perto). · *Corrigir:* troque o traço ou o roteiro antes de gerar.

## 2. Pose A
- **Redesenhe cada um em pose A a partir do recorte da folha, no mesmo traço.** · *Por quê:* o 3D copia a pose A; se
  ela muda a cara ou a cor, o 3D muda junto. · *Medir:* recorte × pose A lado a lado. · *Corrigir:* imagem 1 = o
  recorte, 2 e 3 = um layout de pose A em tinta; a mesma descrição da folha no prompt; 2 variações.
- **Braços retos a ~45° para baixo, simétricos, mãos longe do corpo, da saia e do casaco.** · *Por quê:* com a mão
  perto da coxa o rig automático dá o peso da perna à mão e ela gruda na coxa; desenhado em ação ("mirando"), o
  personagem ganha antebraço em cima do ombro e mão pesada no osso do rosto. · *Medir:* o ângulo dos braços e o vão
  mão-roupa na imagem. · *Corrigir:* "hands well away from the body / skirt / coat; the sleeves follow the arms".
- **Mãos abertas, palmas para baixo, os cinco dedos separados, segurando nada.** · *Por quê:* a marcação automática das
  juntas acha as cinco pontas pela silhueta; dedos encostados fundem na malha; objeto na mão é colado no modelo. ·
  *Medir:* cinco pontas separadas em cada mão. · *Corrigir:* "five fingers slightly spread apart, palms facing down,
  holding nothing".
- **Entregue fundo liso e nada além do personagem; quadro de vídeo se limpa antes.** · *Por quê:* fundo e legenda viram
  parte do modelo e da textura. · *Medir:* a imagem sem texto, sombra no fundo ou gente atrás. · *Corrigir:* edite a
  imagem tirando legenda, fundo e quem está atrás, com o personagem inteiro sobre cinza claro.

## 3. Imagem→3D (qualquer serviço)
- **Mande só a pose A limpa e peça malha com textura, sem PBR, na maior qualidade de geometria e de textura.** · *Por
  quê:* PBR traz brilho que o toon não usa; qualidade baixa funde dedos, orelhas e nariz. · *Medir:* a prévia toon do
  GLB (`tripo_toon.py`: frente, 3/4, perfil). · *Corrigir:* gere de novo. Serviço que aceita várias vistas recebe
  frente, lado e costas ortográficas na mesma pose A, fundo claro (`entrada_tripo.py` é o molde). Prefira a API: o
  estúdio web do gerador usado cobrava a exportação.
- **Julgue o 3D pela forma; a textura dele não vale.** · *Por quê:* o gerador segue bem a forma do desenho, mas a
  textura sai mais escura, manchada e com o rosto borrado — é ela que afasta o 3D da folha. · *Medir:* silhueta da
    prévia × pose A. · *Corrigir:* forma errada (orelha, nariz, cabelo, proporção) = gerar de novo; a textura se
  resolve nas seções 7 e 8.
- **Reduza para ~60 mil faces e vire de frente para −Y antes do rig.** · *Por quê:* o rig automático recusa malha
  pesada e encaixa o esqueleto achando que o modelo olha para a frente; o GLB costuma chegar olhando para o lado. ·
  *Medir:* a prévia de frente. · *Corrigir:* `reduzir_glb.py -- <in.glb> <out.glb> 60000 -90` (o `elenco_tripo.sh`
  baixa, reduz e faz a prévia).
- **Conte com malha rachada, lascas nos dedos e escala 0,01.** · *Por quê:* a malha vem em milhares de pedaços (o peso
  pelo calor não atravessa as rachaduras: esticas de 25 a 430x) e o esqueleto vem em centímetros: um raio de 1,5 cm
  escrito em metros pega um vértice só. · *Medir:* `malha.matrix_world.to_scale()`. · *Corrigir:* soldar
  (`rig_base.soldar`, 0,4 mm; `soldar_maos`, 3 mm só na mão); dividir todo raio em metros pela escala antes de KD-tree
  ou coordenada local. Remalhar por voxel não serve (minutos e um milhão de faces de sujeira); cortar arestas piorou.

## 4. Rig: corpo, cabeça e simetria
- **Use o rig automático só para a posição das juntas do corpo; anime o `.blend` próprio, nunca o GLB.** · *Por quê:*
  o GLB traz ossos auxiliares que puxam a pele errada (um distintivo no peito seguia a cabeça), cauda de osso a
  dezenas de metros (IK e molas não fazem nada) e dedos sem eixo. · *Medir:* o log `[rig]` do `elenco_base.sh` ("vértices sem peso"). · *Corrigir:* `rig_base.py` monta
  o `.blend` (corpo do rig automático, dedos nas juntas marcadas, eixo anatômico gravado em cada osso, ossos encurtados,
  giro por quatérnio; `head_end`/`headfront` não deformam e o peso do `headfront` vai para a cabeça e o peito). Entrada
  do rig automático: ≤ 60 mil faces, olhando para −Y, pose A, altura real em metros, sem animação; `rig_local.py` faz
  o mesmo formato sem upload.
- **Ponha o osso da cabeça em pé, do pescoço ao alto do crânio.** · *Por quê:* cabelo alto (coque) engana o rig
  automático e o osso vem deitado e com ~4 cm; o quadrado do rosto 2D sai dele (centro no meio do osso, lado = 1,15 × o
  comprimento) e a cabeça gira em volta dele. · *Medir:* o osso `Head` no descanso: quase vertical e do tamanho da cabeça sem o cabelo.
  · *Corrigir:* endireite no modo de edição, na pose de descanso (os pesos continuam valendo); só então faça o rosto.
- **Confira a simetria das juntas da perna.** · *Por quê:* o rig automático erra uma junta de um lado só (caso real: um
  tornozelo 11 cm atrás do outro) e o passo sai manco. · *Medir:* as juntas espelhadas a ±2 cm. · *Corrigir:*
  `repesar_volume.simetrizar` (roda no `importar`) espelha o lado mais perto do centro da malha.

## 5. Mãos refeitas: dedos, palma e punho
- **Marque as juntas dos dedos e confira a marcação antes do rig próprio.** · *Por quê:* achar os dedos pela superfície
  falha (rachaduras, dedos encostados); manga larga engana o punho. · *Medir:* `elenco_maos.sh` (vistas ortográficas só
  da fatia de ±8 cm da mão, `MAO_FATIA`) + `marcar_maos.py` (erro médio ~27 px em 1000); olhe `<nome>_maos_conferir.png`:
  todo ponto dentro do dedo, o punho no anel da manga. · *Corrigir:* ponto fora = à mão no `<nome>_maos.json` (pixels
  da vista; cada mão diz se a vista mostra a palma ou as costas).
- **Troque sempre a mão do 3D pela mão de desenho (`mao_nova`).** · *Por quê:* a mão gerada vem com dedos moles e
  tortos de fábrica (um anelar já dobrado ~50° no descanso) e toda pegada vira garra: "mãos estranhas". · *Medir:* a
  linha `[mao] <nome>: pele do rosto ..., do antebraço ...` ao carregar (o `personagem.py` chama `mao_nova.instalar`). ·
  *Corrigir:* `MAO_NOVA=0` só para comparar.
- **Refaça o esqueleto dos dedos reto, em leque leve, com falanges de desenho.** · *Por quê:* falange de base comprida e
  palma estreita fundem os dedos num remo; dedos tortos no descanso entortam toda pose. · *Medir:*
  `mao_nova._regularizar`: juntas alinhadas na ponta da palma a 0,28 × o comprimento da mão uma da outra; falange de
  base 0,34/0,37/0,35/0,28 da mão (indicador → mínimo, o mínimo nasce mais atrás); base : meio : ponta = 1 : 0,62 :
  0,48; leque +5/+1/−3/−8°; polegar a ~45° com metacarpo gordo (0,40/0,30/0,24). · *Corrigir:* mexa em `PROP`,
  `FALANGES` e `POLEGAR` só olhando cada pegada de quatro lados (frente, costas, lado, cima).
- **Faça o dedo grosso de desenho, sem encostar no vizinho.** · *Por quê:* dedo fino lê realista; com raio de 0,47 do
  espaço entre juntas os dedos se juntavam num remo. · *Medir:* `RAIO_DEDO` 0,42 do espaço entre juntas (polegar
  1,18×, afinando 1 : 0,88 : 0,76), palma de 2,5 raios de espessura; mão aberta com dedos separados. · *Corrigir:* virou
  remo, baixe `RAIO_DEDO`; leu realista, suba — sempre conferindo de quatro lados.
- **Faça a palma por seções, pesada no antebraço e na mão, para o punho dobrar como pele.** · *Por quê:* cortar a mão
  velha por peso deixou borda recortada com traço no punho; caixa rígida faz degrau; a junção pode ler pulseira. ·
  *Medir:* o punho dobrado para os dois lados, a 100%: sem degrau, fresta nem anel de traço (o anel ainda aparece às
  vezes). · *Corrigir:* o corte é um plano no fim do antebraço (`Y_CORTE`, −0,10 da mão) com o buraco fechado; a palma
  começa dentro do braço no tamanho do corte.
- **Pinte a mão da cor do antebraço, não da do rosto.** · *Por quê:* com o rosto vermelho de sol, as mãos leram luva. ·
  *Medir:* `mao_nova._pele_do_antebraco` (mediana dos texels do antebraço a < 8 cm do punho; só vale se parece pele, senão
  fica a do rosto em `rosto/<nome>_camadas.json`). · *Corrigir:* mão com cara de luva = a amostra caiu fora da pele
  (antebraço dentro da manga): confira a linha `[mao]` contra o antebraço no quadro.
- **Mantenha o contorno da mão mais fino que o do corpo (pendente no kit).** · *Por quê:* contorno grosso pesa a mão; na
  referência ele tem ~7% da largura do dedo. · *Medir:* perfil na borda no quadro final: ~4 px na mão grande, 2,5-3 px na
  mão longe (a 1080). · *Corrigir:* anote no parecer até o kit ter traço próprio para a mão.
- **Rode antes das mãos tudo o que mexe na malha por índice de vértice.** · *Por quê:* o corte da mão velha apaga
  vértices e os índices andam. · *Medir:* no log, o passo por índice sai antes da linha `[mao]`. · *Corrigir:*
  `Personagem(cena, col, nome, antes_das_maos=fn)`.

## 6. Pesos por volume e juntas sem rasgo
- **Repese com o padrão que mediu melhor: pesos do rig automático + ossos de giro + clavícula automática + juntas
  espelhadas.** · *Por quê:* o peso automático dá ao braço metade do tronco e à coxa a frente do casaco; pesos só pelo
  volume deixaram as junções duras e pioraram o braço baixo, a pose mais comum. · *Medir:* nas poses que o filme usa,
  não nas extremas. · *Corrigir:* `base_anim/volume/<nome>.json` = `{"cirurgia": false}` (o `elenco_base.sh` cria); a
  cirurgia (tirar só o peso proibido) ajuda só com roupa solta.
- **Grave até 8 influências por vértice.** · *Por quê:* o osso de giro é uma influência a mais; cortar em 4 estragou
  tudo. · *Medir:* `repesar_volume.importar` grava com limite 8. · *Corrigir:* não normalize para 4 depois.
- **Gire o antebraço, nunca só a mão.** · *Por quê:* mão girada sozinha mais de ~15° torce o punho como papel de bala. ·
  *Medir:* `PQ.LIMITES["mao"]` (giro ±15°). · *Corrigir:* escreva o giro em `antebraco.*`; o `pose_quadro.aplicar`
  espalha (20% no antebraço, 70% no osso de giro, 100% na mão) e desfaz 60% do giro do braço perto do ombro.
- **Dê config própria à roupa solta no JSON de pesos.** · *Por quê:* o gerador modela a saia longa como um volume só e o
  rig dá o peso dela às pernas: no passo ela abre como calça; a aba do casaco infla no agachar. · *Medir:* a folha de
  amplitude no passo e no agachado. · *Corrigir:* `{"saia": {"barra": 0.07, "perna_barra": 0.40, "perna_cintura": 0.12,
  "perfil": "quadratico"}}` ("barra" = altura da barra em fração da altura; o perfil quadrático tirou 21% da pele
  esticada no joelho); casaco ou jaleco `{"casaco": {"barra": 0.26-0.30}}`; `barba` (a frente do pescoço vai com a cabeça);
  `xale` (pela cor, segue o tronco, com rampa de ~6 cm na emenda com a manga: repesar de uma vez rasga a emenda).
- **Preserve o volume e suavize só as zonas de junta.** · *Por quê:* joelho e cotovelo murcham ao dobrar; a suavização no
  corpo inteiro riscava a calça e mexia no rosto 2D. · *Medir:* `use_deform_preserve_volume` ligado (o `importar` liga);
  `rig_base.suavizar_juntas` (Corrective Smooth, 10 passadas, fator 0,6, só no grupo `juntas_suaves`, onde o maior peso
  é < ~0,9) entra sozinho ao carregar. · *Corrigir:* `SUAVE=0` em todo passo que mexe nos pesos ou nas marcas (o grupo de
  suavizar não pode entrar nos pesos nem ficar gravado; o `repesar_volume` recusa rodar sem).
- **Meça a pele em área, não em arestas.** · *Por quê:* contar arestas esticadas acusa lascas invisíveis da malha gerada
  (< ~15 arestas, ou de < 3 mm, é lasca) e pune malha densa. · *Medir:* `medir_pele.Base(malha).medir()` dá a   área rasgada (estica > 2x) e amassada (< 0,4x) em cm², com o pior ponto; a conferência de quadro acusa aresta
  esticada acima de 2,5x. · *Corrigir:* o veredito final é a folha olhada.

## 7. Desenho projetado: o 3D com a cara da folha
- **Projete o desenho aprovado de frente e asse na textura.** · *Por quê:* é o único jeito de o 3D ficar com a cara da
  folha. · *Medir:* `projetar_desenho.py -- vistas <nome>` → `parear_desenho.py <nome> <apose.png>` →
  `projetar_desenho.py -- assar <nome>` (o `elenco_base.sh` roda os três); o pareamento imprime o IoU a cada etapa
  (caixa → silhueta → imagem → fluxo óptico) e o fluxo (mediana e p95 em px). Portão: IoU final ≥ 0,94 e
  `<nome>_conferencia.png` (desenho | vista | metade a metade) sem rosto deslocado. · *Corrigir:* IoU baixo = poses
  diferentes (braço, cabeça): refaça a pose A mais perto do 3D, ou o 3D.
- **Projete só nas faces de frente e visíveis de frente.** · *Por quê:* em face de lado o desenho estica; atrás, a cor
  da frente vai parar onde não devia (a sombra de baixo do queixo vira nuca preta). · *Medir:* `<nome>_limpa.png` (a
  textura original sem manchas, com a paleta do desenho, para lados e costas). · *Corrigir:* seção 8, nuca e pescoço.

## 8. Textura chapada e defeitos da textura e da malha
- **Chape a textura: 14 cores lisas, pele num tom só, rubor em pontinhos, traço fino devolvido.** · *Por quê:* o degradê
  pintado do gerador lê "3D pintado" e a sombra escura no rosto faz facetas. · *Medir:* `chapar_textura.py <nome> --pele
  "#e98b96"` (criança `#e9a09a`; `--forca 0.6`, `--k 14`) grava `<nome>_chapada.png`, que o personagem usa sozinho
  (`textura_chapada.trocar`; `CHAPADA=0` volta); olhe `<nome>_chapada_conferir.png`. · *Corrigir:* sombra do toon clara
  e fria (`#eceef6`; com `#cfd3ea` o rosto leu 3D pintado, com facetas lilás).
- **Chape antes de fazer o rosto 2D e refaça o rosto a cada mudança de pele.** · *Por quê:* as camadas do rosto saem da
  pele da textura; feitas antes, deixam um anel de outra cor em volta do olho. · *Medir:* o rosto a 4x. · *Corrigir:*
  rosto de novo (`rosto.md`).
- **Separe a pele por região quando a roupa tem tom de pele.** · *Por quê:* com o corte de pele mais largo
  (S ≥ 25, V ≥ 95) um colete marrom entrou como pele e o personagem inteiro virou malva. · *Medir:* o `_chapada_conferir.png` a
  cada mudança de regra. · *Corrigir:* mantenha o corte estreito do kit; se ainda pegar roupa, pinte a pele pela
  máscara UV dos ossos de cabeça, pescoço e mãos (`mascara_uv.py` é o molde).
- **Deixe o rubor em pontinhos de 3-4 px sem perder a cor do desenho.** · *Por quê:* rubor de aerógrafo lê 3D; a borda
  da mancha antiga fica como cunha laranja; calmar demais apaga a bochecha corada da folha, e rosto que perde a cor do
  desenho aprovado é reprovado. · *Medir:* close a 4x ao lado da pose A. · *Corrigir:* a calma do vermelho é por
  personagem (caso real: −20% num, só −7% no de bochecha corada); `--sem_rubor` se o desenho já traz os pontos.
- **Repinte nuca e pescoço escuros só na região.** · *Por quê:* a projeção de frente joga a sombra de baixo do queixo na
  nuca e nos lados do pescoço; de costas lê "nuca preta" e "mancha embaixo da orelha". · *Medir:* a folha de costas,
  3/4 de trás e perfil (seção 9). · *Corrigir:* `mascara_uv.py -- <nome> nuca.json nuca` (ou `pescoco`: o pescoço
  inteiro abaixo da mandíbula) + `chapar_textura.py <nome> --nuca nuca.json`.
- **Alise as normais onde o toon desenha rugas que o desenho não tem.** · *Por quê:* a malha gerada traz normais
  personalizadas que guardam rugas (testa, entre as sobrancelhas); a sombra de borda dura desenha o degrau mesmo sem
  traço, e leu "machucado, cicatriz". · *Medir:* render a 4x, de 3/4. · *Corrigir:* Laplacian Smooth que guarda o
  volume (~20 passadas, 1,5) APLICADO uma vez + `normals_split_custom_set` com as normais da malha alisada; sobrando
  degrau, a região leva um tom só (uma normal só). Smooth simples afunda e abre buracos pretos; como modificador vivo, a
  preparação foi de 1,5 para 24 min.
- **Tire o traço de dentro de dobras e emendas da malha.** · *Por quê:* o traço desenha a dobra interna da saia (grade de
  riscos andando), a emenda no meio do rosto e as pontas da barba. · *Medir:* renderize o quadro sem traço: se o risco
  some, era traço. · *Corrigir:* `SUAVE=0 blender -b -P marcar_sem_traco.py -- <nome> <regra>` (a faixa de altura e a cor
  vão no `REGRAS` do arquivo); barba clara: `pelo_branco.py` (pelo escolhido pelo próprio desenho, creme com sombra
  cinza clara; não alise as pontas, que mostram o lado de dentro, escuro).
- **Corrija avesso de roupa e lente de óculos na textura ou nos vértices, não nos pesos.** · *Por quê:* a ponta da roupa
  dobrada mostra o avesso escuro no pulso (bloquinho que não muda quando a mão mexe); a lente pintada mais clara que a
  pele apaga o olho. · *Medir:* o close a 100%. · *Corrigir:* avesso da cor de fora, ou só os vértices da ponta 1-2 cm
  para fora; vidro no tom da pele com um reflexo diagonal leve.
- **Meça a cor da roupa renderizada, em cada plano em que ela aparece.** · *Por quê:* a sombra azulada do toon tira o
  amarelo: uma calça cáqui saiu cinza (182, 175, 174) contra o pano que ela repetia (199, 182, 145) e o público achou que
  era outra peça; no macro, a luz de frente clareou o pano para creme. · *Medir:* a mediana dos pixels da peça no quadro
  final, nos dois lados de cada corte. · *Corrigir:* compense a cor na textura do personagem; no macro, um remendo do
  mesmo tecido só naquele plano.
- **Trate o macro na roupa à parte.** · *Por quê:* a 20-30 cm a textura mostra os pixels e a emenda em zigue-zague leu
  como rasgo. · *Medir:* o quadro do macro a 100%. · *Corrigir:* faces em volta sem traço, textura interpolada (Cubic);
  objeto preso ao pano pela normal média de ~1,5 cm (raio dividido pela escala), 3-4 mm acima.
- **Corrija o personagem uma vez e refaça todos os planos dele.** · *Por quê:* correção num plano só deixa o personagem
  diferente entre planos, e render de antes da correção engana a revisão. · *Medir:* a data do `.blend` contra a dos
  quadros. · *Corrigir:* defeito antigo e pequeno entra junto com outra mudança que já refaça os planos, ou numa cópia
  da textura só daquele grupo.

## 9. Conferir de todos os lados
- **Confira de frente, 3/4, perfil, costas, 3/4 de trás e de cima antes do primeiro plano.** · *Por quê:* a projeção de
  frente esconde defeitos atrás e em cima: nuca preta, mancha no pescoço e até uma cabeleira cheia de cima num personagem
  calvo de frente (a leitura cega achou que eram dois homens). · *Medir:* `folha_personagem.py` (frente, 3/4, perfil,
  costas, rosto) + uma câmera de cima e uma de 3/4 de trás. · *Corrigir:* repinte pela máscara UV com a cor do desenho.
- **Compare com a pose A aprovada, lado a lado, no mesmo tamanho.** · *Por quê:* "não parece o desenho" reprova o plano
  inteiro; os desvios típicos são o olho pintado borrado (vale o olho desenhado do rosto 2D), a barba que escurece e a
  cor que muda. · *Medir:* frente do 3D × pose A. · *Corrigir:* volte ao passo que causou (projeção, chapado, pelo).

## 10. Amplitude e limites
- **Passe a folha de amplitude antes de qualquer plano.** · *Por quê:* rasgo e balão só aparecem no limite; achá-los num
  plano custa render. · *Medir:* o passo de amplitude do `elenco_base.sh` (15 poses no limite: braço baixo, à frente e
  para cima, cotovelo, giro, mão fechada, aberta e pegando, punho, agachado, chute, tronco, cabeça) e
  `folha_amplitude.py <pasta>` (vermelho = reprovado). · *Corrigir:* portão = vermelho só em pose extrema que a cena não usa.
- **Escreva no roteiro o que este personagem não faz.** · *Por quê:* braço acima de ~130° vira a roupa em balão; saia
  longa e casaco comprido inflam no agachar e no chute; cotovelo acima de ~110°, ou desdobrando em < 8 quadros, abre
  vinco escuro na dobra; cotovelo 100% reto lê duro (mínimo 4°). · *Medir:* o `quadros.json` de cada plano. ·
  *Corrigir:* aceno na altura do ombro, cortar antes, transição de 8+ quadros em plano fechado.
- **Lembre que junta além de `PQ.LIMITES` é cortada sem aviso.** · *Por quê:* o número pedido não chega (caso real: 20°
  pedidos no punho, chegaram 15°) e a pose não lê. · *Medir:* o valor no `quadros.json`, não no código. · *Corrigir:*
  mude a estratégia (girar o antebraço, mexer o tronco), não o número.
- **Dê ao corpo muito diferente do padrão um ajuste, não uma pose nova.** · *Por quê:* as poses de alcance foram medidas
  num corpo médio; num de 2,05 m e quadril largo, os dedos da mão na cintura entraram 6-13 cm no quadril. · *Medir:* o
  erro anotado nas `notas` da pose (acima de ~5 cm é bug). · *Corrigir:* `poses_prontas.AJUSTES[(nome, pose)]` (alcance,
  mãos, juntas; caso real: punho fechado, 6 cm mais para fora e 4 cm para trás).

## 11. Registrar e testar
- **Registre com o prefixo da história e a altura real.** · *Por quê:* a altura vira a escala do ator e o tamanho de
  cada plano (o médio de quem tem 2,3 m é bem maior que o de quem tem 1,4 m); nome repetido entre histórias sobrescreve a
  base. · *Medir:* `blender/elenco.json` = `{"historia_nome": ["base_anim/historia_nome.blend", 1.72]}`, lido sozinho
  pelo `personagem.py` (nome novo ganha a sombra clara dos novos e a textura chapada). · *Corrigir:* nome já usado =
  renomeie o `.blend` e a entrada antes de gerar qualquer plano.
- **Teste a carga e a primeira pose no kit.** · *Por quê:* ator sem chave no quadro 0 fica em pose A até a primeira
  chave; a pose A tem a palma para a frente e lê "mão de manequim". · *Medir:* `PG.Personagem(cena, col, "nome")` (log
  `[mao]`), `colocar((x, y), rumo)`, `pose("parado")` (palma para a coxa, `BRACOS_BAIXOS`). · *Corrigir:*
  `chave(0, "parado")` em todo ator.

## Conferir antes de entregar
- [ ] Folha de elenco: silhuetas distintas a ~100 px, um traço de memória e um acento por personagem, ninguém vivo.
- [ ] Pose A: braços a ~45°, mãos longe da roupa, cinco dedos separados, mãos vazias, fundo liso.
- [ ] 3D com a forma da folha (prévia toon de frente, 3/4 e perfil), ~60 mil faces, olhando para −Y.
- [ ] `<nome>_maos_conferir.png` com todo ponto dentro do dedo; mão nova instalada (linha `[mao]` no log).
- [ ] Osso `Head` em pé e do tamanho da cabeça; juntas da perna espelhadas.
- [ ] IoU final do desenho projetado ≥ 0,94 e `<nome>_conferencia.png` sem rosto deslocado.
- [ ] Textura chapada (pele num tom, rubor em pontinhos de 3-4 px) e rosto 2D feito depois dela.
- [ ] Costas, 3/4 de trás, perfil e de cima sem nuca escura, mancha no pescoço ou cabelo que o desenho não tem.
- [ ] Folha de amplitude: vermelho só em pose que a cena não usa; o que ele não faz anotado no roteiro.
- [ ] Cor da roupa medida renderizada contra o objeto que ela repete.
- [ ] `elenco.json` com o prefixo da história e a altura real; carga testada com `chave(0, "parado")`.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **462. Confira o ângulo do braço solto em cada personagem novo.** · *Por quê:* a base "parado" abaixa o braço 40° a
  partir do repouso do rig; o Édouard repousa mais aberto, o braço ficou a ~40° do corpo e a mão dele caía sobre a do
  Henri (T1). · *Corrigir:* com `"braco.E": [8, -68, 0]` o braço cai ao lado do corpo; meça numa folha de teste antes
  da conferência.
- **527. (estilo) Mão e antebraço no mesmo tom no punho: matiz até 4° e valor até 3% de diferença.** · *Por quê:* a
  amostra "do antebraço" do `mao_nova` saiu #f6b197, contra #ed9995 da pele renderizada, e o punho leu luva.
  · *Corrigir:* aceite a amostra só se estiver a no máximo 5° do matiz da pele do rosto; isso muda as mãos em todos os
  planos do personagem.
- **533. Trocar o tom da pele de uma peça revela os restos do tom antigo na textura vizinha.** · *Por quê:* com a mão do
  Édouard rosa (#ed9995), duas manchas salmão (#f2ad88) da textura do antebraço vinda do 3D, junto do punho, passaram a
  ler emenda (T2 e T14). · *Corrigir:* depois da troca, olhe a pele até 6 cm da emenda e repinte esses texels pela
  máscara UV do osso, junto com uma mudança que já refaça os planos do personagem.
- **537. (estilo) O matiz da pele vale para todo o elenco: 345-355° e saturação ≥ 0,40.** · *Por quê:* no mesmo filme o
  Henri ficou em 355° (#e8868e) e o Édouard em 0-2° (#e39392, S 0,35), contra ~350° (#ef8194, S 0,46) na referência; ao
  lado do Henri, o Édouard lia bege-rosado. · *Corrigir:* confira a pele chapada de cada um antes do primeiro render
  (`chapar_textura.py --pele`); a mão nova copia a pele do rosto (527) e acompanha sozinha.
