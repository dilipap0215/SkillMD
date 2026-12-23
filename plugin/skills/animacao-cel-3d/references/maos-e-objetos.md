# Mãos e objetos: pegar, apoiar, soltar e bater de um jeito que se lê sem som

Para que serve: as regras da mão em contato e do objeto de cena — pegadas com nome, toda pega medida, mão chapada numa
mesa, objeto preso ao osso, objeto que conta a história sozinho, batida que lê num quadro parado e os gestos que leram
outra coisa. Leia ao escrever qualquer plano com pega, apoio, pouso, tapa ou objeto na mão, e de novo quando a leitura
cega disser "não entendi o que ele segura". Alvos no referencial do personagem (`pegada.local_de`: +X a esquerda dele,
−Y a frente, Z a altura do chão); tempos a 24 q/s; px no quadro a 540 de largura.

## 1. Pegadas com nome
- **Dê a toda mão que age uma pegada de `PQ.PEGADAS`: relaxada, aberta, apoio, pinca, cilindro, punho, chama, aponta.**
  · *Por quê:* o mesmo "fecha" em todos os dedos lê garra; mão de desenho pega com os dedos todos e o polegar do outro
  lado. · *Medir:* `"maos": {"D": {"pega": "pinca"}}` ou `{"pega": "cilindro", "forca": 0.8}` (a força escala a curva).
  · *Corrigir:* `polegar_lado` negativo é a oposição (o polegar vai para os dedos), nas duas mãos.
- **Escolha a pegada pelo tamanho do que segura.** · *Por quê:* `cilindro` tem o diâmetro de um copo: num palito o polegar
  não encosta; "fecha 0,12" numa mão apoiada deixa o polegar em pé e lê "joinha". · *Medir:* a mão a 100% na câmera do
  plano. · *Corrigir:* copo ou rolo = `cilindro`; cabo fino (palito, pena, cabo de ferramenta) = `punho`; borda (papel,
  alça, cós) = `pinca`; superfície = `apoio` (polegar deitado).
- **Escreva nas falanges todo dedo que precisa dobrar.** · *Por quê:* o polegar do `maos` fecha só a base e a ponta
  continua espetada. · *Medir:* a mão a 100%. · *Corrigir:* `pegada.com_mao(pers, pose, lado, pega,
  juntas={"polegar2.D": [30, 0, 0], "polegar3.D": [30, 0, 0]})`.
- **Abra e feche o leque da mão nova pelo lado (y) da base dos dedos.** · *Por quê:* o descanso dela já é um leque: zerar
  o y não junta os dedos. · *Medir:* razão abertura das pontas ÷ abertura dos nós no `pontos.json` (≤ 1,0 = juntos); mão
  aberta com cada dedo separado ≥ 2 px a 540. · *Corrigir:* juntar = o y contrário do `ABRE` (`indicador1` −5,
  `anelar1` +4, `minimo1` +8); abrir = `abre` > 0.
- **Use um formato de mão por gesto.** · *Por quê:* três formatos em 1 s (polegar, indicador, mão aberta) leram três
  gestos. · *Medir:* a folha de contato do gesto. · *Corrigir:* uma pegada do começo ao fim; troque só quando a ação troca.

## 2. Pegar pelo ponto que segura
- **Mire o ponto que segura (pinça ou punho), não a palma.** · *Por quê:* mirando a palma, a borda do papel e a boca do
  saco ficavam a 12-26 cm dos dedos e o objeto "pulava" para a mão. · *Medir:* `pegada.registrar_ponto(pers, xy, rumo,
  nome, lado, alvo_local, ponto=pegada.pinca_mundo, pega="pinca")` corrige a mira em voltas até 5 mm (cabo:
  `ponto=pegada.punho_mundo`; duas mãos: `registrar_duas_pincas`). · *Corrigir:* o objeto segue esse ponto (seção 8).
- **Leia o erro que vale, `[pegada] erro final`: acima de 3 cm o render não sai.** · *Por quê:* a linha `[poses] (mira)`
  passa do alvo de propósito; a mão de `alcance_extra` não tem correção e o AVISO dela é real. · *Medir:* `[pegada]
  AVISO` no log da preparação. · *Corrigir:* vale para pega, apoio, tapa e ferramenta erguida; mão no ar (braços abertos,
  mão erguida) leva `"gesto": True` e sai como `[poses] (gesto)`, sem o limite de contato.
- **Trate erro grande de alcance como marca longe: mude a marca no chão, não a pose.** · *Por quê:* 2-6 cm de erro é
  normal do resolvedor; acima de ~8 cm o alvo está fora do braço e a mão para no ar. · *Medir:* o erro anotado; mão a
  > 3 cm do que "segura", na imagem, é reprovada. · *Corrigir:* alvo = ponto desejado − erro medido; aproxime a marca ou
  incline a coluna (`coluna1`/`coluna2` 12-13°); mão de apoio sem correção vai no máximo ~40 cm à frente na altura de um
  balcão.
- **Onde a pinça não chega, ponha o objeto num lugar que existe.** · *Por quê:* corrigir um erro de pinça > 1,5 cm
  movendo o objeto deixa-o colado no ar. · *Medir:* a distância pinça-objeto no quadro da pega. · *Corrigir:* um bolso de
  verdade, uma aba presa ao tronco, outra superfície ao alcance.
- **Escreva todo alvo no referencial do personagem.** · *Por quê:* "30 cm à frente" escrito no mundo, com ele virado 18°,
  caiu 30 cm para o lado; um olhar "para o próprio corpo" atrás dele dobrou a cabeça 60°. · *Medir:* o `[medir]` depois de
  resolver. · *Corrigir:* `pegada.local_de(xy, rumo, p)` e `pegada.mundo_de(xy, rumo, loc)`.
- **Não peça palma para cima ao alcance.** · *Por quê:* o giro do antebraço para em +90° e a palma vira para o próprio
  corpo. · *Medir:* a normal da palma (`pose_quadro.palma_mundo`). · *Corrigir:* objeto que tem de ler de frente vai
  pendurado na pinça, vertical no mundo, ou o giro vai escrito nas juntas e conferido pela normal.
- **Faça quem pega olhar o que pega, com a cabeça.** · *Por quê:* só com o olho ele parece encarar a lente; com a cabeça
  toda, o rosto some. · *Medir:* cabeça + pescoço 20-30° nas poses de pega, nunca > 35° com rosto no plano. ·
  *Corrigir:* alvo do olhar 15-25 cm acima do objeto, o resto na pupila.

## 3. Medir toda pega (a conferência automática não vê)
- **Imprima na preparação a distância pinça/palma × ponto de pega e a pele dentro de cada objeto solto, em todos os
  quadros.** · *Por quê:* objeto de cena fica fora da colisão (senão a mão "atravessa" o que ela mesma segura), então a
  conferência não acusa o polegar dentro do copo nem a mão 11 cm acima dele; um zero pode ser falta de medida. ·
  *Medir:* `revisar_animacao.pele_contra_objetos` (peças da mão nova contra os objetos perto, de 2 em 2 quadros: > 6 mm
  problema, > 12 mm alto) e uma função `<grupo>_medir` no motor (molde: as `*_medir` do `testes_filme.py`). ·
  *Corrigir:* preparação sem essas linhas não vai para revisão.
- **Meça na pele, não no osso.** · *Por quê:* a ponta do osso fica 8-10 mm dentro da pele (a do polegar, ~1 cm): "5 mm do
  osso" ainda fura uma folha. · *Medir:* a malha da mão; folha fina com limite de 1 mm; mão apoiada com polegar e base
  da palma ≥ −0,5 cm e as quatro pontas ≤ 1,5 cm. · *Corrigir:* o alvo, até a pele bater.
- **Meça na cena e na pose que vai para a tela.** · *Por quê:* a mesma pose deu a mão 5 cm mais alta na cena do que no
  teste isolado; dedos dobrados depois (`com_mao(..., juntas=...)`) mudam o contato. · *Medir:* a pele mais baixa da mão
  no quadro (±5 mm da superfície); `pegada.medir_pose` de novo na pose final. · *Corrigir:* o AVISO que a medida final
  desmente não bloqueia.
- **Meça as oito pontas de cada mão, polegar incluído, contra os móveis em todos os quadros, transições incluídas.** ·
  *Por quê:* a conferência de cenário mede um ponto só da mão e o `[medir]`, só a pose: um fim "parado" atrás da mesa
  pôs as pontas 9-14 cm dentro dela sem aviso. · *Medir:* o `pontos.json` da MESMA preparação dos quadros (`PONTOS=
  "maos,..."`, `PONTOS_TRECHO` é [a, b) como o `range`; compare o horário com o do `quadros.json`); pontas ≥ −0,5 cm da
  superfície pelo osso. · *Corrigir:* quem termina a < 25 cm de uma beira termina com as mãos apoiadas (chapadas) ou no
  corpo, nunca penduradas.

## 4. Pousar, soltar e voltar: o caminho da mão
- **Para pousar, pare a mão espalmada alguns cm acima, desça reto, fique, suba reto e só então saia.** · *Por quê:*
  vindo de longe, o atraso do cotovelo (+2 q) e do punho (+4 q) passa a mão 2 cm abaixo do pouso: fura o tampo na
  chegada e na saída. · *Medir:* a pele mais baixa quadro a quadro. · *Corrigir:* pose de pairar ~6 cm acima; nas chaves
  do toque `mola=False, antecipa=False` (`mola=False` sozinho não desliga a antecipação: a mão recuava 2 cm antes de subir).
- **Para sair, suba reto bem acima (~14 cm) antes de recuar, com `atraso=False`.** · *Por quê:* com o ombro na frente e o
  cotovelo 2 quadros atrás, o antebraço ainda esticado aponta para baixo e a mão mergulha ~5 cm ("arrasta a mão por
  cima"). · *Medir:* a pele mais baixa no recuo. · *Corrigir:* a mola fica no recuo (sem ela, lento, e os dedos passam
  pelo vizinho); recue espalmada até passar a beira do móvel e só então vire a mão (girando em cima do tampo, os dedos
  entram 2 cm).
- **Meça a folga para o objeto vizinho também nos quadros da subida.** · *Por quê:* logo depois do pouso o punho ainda está
  no ângulo do pouso e os dedos apontam mais à frente: a lateral do polegar entrou 1 cm no vizinho. · *Medir:* pele ×
  vizinho do pouso até a saída. · *Corrigir:* afaste o ponto do pouso (2 cm bastaram).
- **Para largar, a mão abre parada, sobe reta pelo eixo do que segurava e só depois vai embora.** · *Por quê:* saindo
  fechada, no close a mão vira bloco rosa sem dedos, o pulso estica e os dedos cortam o cabo; subindo aberta, lê aceno.
  · *Medir:* abrir para `relaxada` em 6-7 quadros sem mola (`pegada.com_mao(pers, pose, lado, "relaxada")`; para
  `aberta`, ~90° de curso, dá 10-12°/q² mesmo em 6); subir ~1-1,4 cm por quadro, `atraso=False`, até a palma passar a
  ponta. · *Corrigir:* folha pousada: a mão sobe 3-4 cm antes de abrir e os dedos livres ficam acima do tampo pela pele.
- **Descanse a mão que largou longe do objeto inteiro.** · *Por quê:* longe só da peça que segurava, o polegar ficou dentro
  do compartimento ao lado. · *Medir:* pele × paredes, divisórias e tampa. · *Corrigir:* descanso ao lado do corpo ou fora
  do quadro.
- **Volte para a próxima pega por um caminho de ≥ 12 quadros.** · *Por quê:* em 8 quadros a mão entrou pela borda em 2 e
  mergulhou ao lado da pilha. · *Medir:* `pulo_junta` e a saída de quadro na conferência. · *Corrigir:* `atraso=False`,
  `mola=False`, passando por uma pose 4-6 cm acima da beira que vai pegar.
- **Até um objeto dentro de recipiente, suba acima da boca antes de ir para o lado e paire ≥ 3 cm acima dele.** · *Por
  quê:* o polegar mergulhou no copo entre duas medidas. · *Medir:* quadro a quadro, contra o cilindro do recipiente (não a
  caixa do conteúdo). · *Corrigir:* uma chave acima da boca.
- **Faça de toda chave o corpo inteiro e não sobreponha transições.** · *Por quê:* uma chave "parado" no meio da ação de um
  braço puxou a pinça 17 cm para baixo. · *Medir:* o `quadros.json` do braço que trabalha. · *Corrigir:* a pose de cada
  braço leva o estado do outro; o braço que larga uma pose tem chave própria, começa antes da do outro e dura ≥ 14-16 q
  até o descanso ao lado do corpo (a frente da barriga não se alcança: erro de 11-13 cm); a mão que sai de um apoio
  (queixo, cintura) sai devagar (~22 q), depois da virada do corpo.
- **Comece o plano com a mão pronta ou apoiada, nunca no meio de uma subida.** · *Por quê:* troca de pose com `dur=1` no
  corte espalhou em 4 quadros e o objeto pulou para a mão; um plano que abria no meio de uma subida passou a mão pelo
  rosto. · *Medir:* os 8 primeiros quadros do plano. · *Corrigir:* a ação começa devagar (≥ 8 q); plano que abre com a mão
  perto do objeto começa com ela apoiada no móvel ao lado.

## 5. Mão chapada numa mesa (apoio e tapa)
- **Confira a mão chapada pela medida, não pelo peso no código.** · *Por quê:* "peso 0,9" na normal não garante: as mãos
  "na mesa" ficavam em pé nas pontas dos dedos, com a palma para a câmera. · *Medir:* `[medir]` (`pegada.medir_pose(pers,
  pose, lado, tampo)`): normal da palma z ≤ −0,9, pontas ≤ 1,5 cm do tampo, polegar à parte. · *Corrigir:* as receitas
  abaixo.
- **Ponha o alvo da palma 2,5-3,5 cm acima da superfície, com a normal reta para baixo.** · *Por quê:* com 1,6 cm o pulso e
  as pontas entraram 1-2 cm; a 1,5 cm com a normal inclinada, as pontas entraram 2 cm. · *Medir:* o `[medir]`. ·
  *Corrigir:* suba o alvo e endireite a normal (`normal_local=[0, 0, -1]`).
- **Numa mesa baixa (~0,8 m, de pé), use a busca `pegada.chapar`.** · *Por quê:* o resolvedor não estende o punho nem gira o
  braço sozinho: a palma parava a ~55° do chapado (z −0,6). · *Medir:* `chapar(pers, xy, rumo, nome, tampo, {lado:
  x_local})` testa inclinação do tronco, distância e sementes (punho −50°, braço girado −55 a −85°) e imprime `[medir]`
  (caso real: z −0,96); `CHAPAR_DBG=1` mostra cada tentativa. · *Corrigir:* se falhar numa mão, alvo direto com a palma
  para baixo (peso 0,9), `aberta` com força 0,15, e `medir_pose`.
- **Não ancore a mão de apoio pela ponta dos dedos.** · *Por quê:* o resolvedor deita a mão de LADO para levar a ponta ao
  alvo e o braço entra no corpo. · *Medir:* a normal z e o `proprio` da conferência. · *Corrigir:* deitar a palma longe do
  corpo numa mesa baixa pede o tronco inclinado (~27°); sem isso, alvo mais perto do corpo.
- **Com a palma grossa, dobre a base dos dedos até as pontas encostarem.** · *Por quê:* com a palma no tampo, dedos retos
  ficam no ar. · *Medir:* pontas ≤ 1,5 cm pela pele. · *Corrigir:* base 30/26/20/12° (indicador → mínimo) e 8° na do meio,
  por `com_mao(..., juntas=...)`; refaça o `[medir]`.
- **Gire o antebraço quando o polegar entra no tampo e o indicador fica no ar.** · *Por quê:* é mão rolada: a palma
  inclinada no eixo do braço, um lado afunda e o outro boia. · *Medir:* polegar e indicador no `[medir]`. · *Corrigir:* o
  giro do antebraço, não o punho.
- **Deixe as mãos no balcão perto do corpo (±15 cm do meio), cotovelos para baixo.** · *Por quê:* a ±24 cm leram "boneco
  de braços abertos, cotovelos para fora". · *Medir:* o x local de cada palma. · *Corrigir:* aproxime os alvos.
- **Confira a mão chapada a 100% em todos os quadros do apoio.** · *Por quê:* o polegar aberto 16° com o punho estendido
  abriu um buraco preto no dorso da mão nova. · *Medir:* o quadro a 100%. · *Corrigir:* polegar1 com ~8° de abertura
  (`juntas_extra={"polegar1.D": [0, 8, 0]}` na busca).
- **Apoie a mão que não segura nada.** · *Por quê:* pendurada atrás de um balcão, os dedos entraram 1-5 cm na madeira. ·
  *Medir:* pontas × móvel. · *Corrigir:* no tampo (chapada) ou na cintura.

## 6. Mão de apoio parada e palmas presas
- **Resolva a mão de apoio uma vez e congele-a nas poses seguintes.** · *Por quê:* resolvida de novo em cada pose, sai com
  outro erro em cada uma e escorrega 2-6 cm entre elas. · *Medir:* a palma anda ≤ 1 cm do contato até o fim, quadro a
  quadro e acumulado (`pontos.json`). · *Corrigir:* `pegada.congelar_mao(pers, pose_nova, pose_do_pouso, lado)` (braço,
  pegada e dedos de onde pousou; sai do alcance) ou `pegada.bracos_de(pers, pose)` em `juntas=`.
- **Com as mãos plantadas, não gire o peito nem deixe o corpo respirar por cima delas.** · *Por quê:* giro do peito,
  respiração e balanço de vida escorregaram as palmas 1,6-2,6 cm; até a rampa de saída de um olhar derivou 0,1 cm por
  quadro. · *Medir:* o peito constante no `quadros.json`. · *Corrigir:* todo `olhar` desde o pouso com `peito=0`;
  `sem_vida(de, ate)` no trecho.
- **Para o corpo mudar com as mãos plantadas, prenda cada palma em posição e orientação; não refaça a busca.** · *Por
  quê:* baixar os ombros 12° e refazer `chapar` moveu as mãos 2,2 cm (a busca erra 2-3 cm); palma presa só por um ponto
  gira em volta dele. · *Medir:* o ângulo resolvido no `quadros.json`, não na semente (pedi −55°, saiu −61°/−67°). ·
  *Corrigir:* `pegada.palmas_local(pers, pose, xy, rumo)` + `registrar_ponto(..., ponto=pegada.palma_ponto,
  normal_local=[0, 0, -1], peso_normal=1.0)` partindo dos ângulos de antes (erro 0,2-0,3 cm, normal ≤ −0,98); ou a emoção
  vai para o rosto.

## 7. Mão no próprio corpo
- **Tire o alvo da mão no corpo da superfície da roupa medida.** · *Por quê:* escolhido no olho, o alvo ficou atrás da aba
  do casaco (a frente fica 24-28 cm à frente do quadril, não 13-16) e a mão sumiu: sobrou um toco rosa. · *Medir:*
  `pegada.superficie_frente(pers, xy, rumo, [(x, z), ...], pose=...)` (raios de frente contra a roupa). · *Corrigir:*
  palma 1-1,5 cm fora da roupa e uma pose de passagem ~8 cm à frente dela; o caminho medido contra a roupa.
- **Ponha a mão na cintura no alto do quadril: 9 cm abaixo do cinto, 3 cm para fora, cotovelo aberto ~45°.** · *Por quê:*
  mais baixa, a ponta da roupa solta fura o antebraço e o avesso aparece no pulso; em corpo largo os dedos entram no
  quadril. · *Medir:* pela câmera do plano. · *Corrigir:* a pose `maos_na_cintura` do `poses_prontas`; corpo largo,
  `AJUSTES` (punho fechado, mais para fora e para trás).
- **Dê folga de braço ao objeto preso no corpo (bolsa, fita, relógio).** · *Por quê:* o antebraço que cruza a barriga e o
  braço caído atravessaram o objeto (apareceu só com a câmera baixa). · *Medir:* pele × objeto do corpo em todas as poses.
  · *Corrigir:* o antebraço passa 3-4 cm à frente dele; braço caído mais aberto (caso real: 9°).

## 8. Objeto preso ao osso
- **Faça o objeto seguir a mão medida em todo quadro, nunca uma animação à parte.** · *Por quê:* animado à parte, ele
  flutua, atrasa ou pula na troca de mão. · *Medir:* `loc = pegada.prender(obj, arm, osso)` no quadro de referência (o da
  pega, já PREPARADO, com respiração e troca de peso) e `pegada.seguir(obj, arm, osso, loc)` em todo quadro (o mesmo
  cache em todos os pedaços do render paralelo). · *Corrigir:* peça presa ao corpo (bolsa, crachá) segue o osso do tronco
  do mesmo jeito (presa uma vez, ficou "um retângulo solto no ar").
- **Cruze o cabo da ferramenta na diagonal da palma e passe-o pelo furo do punho.** · *Por quê:* pelo eixo do punho o cabo
  ficou em pé e a face parou 9 cm acima do alvo; no close, o cabo apareceu por cima dos dedos. · *Medir:*
  `pegada.furo_punho` (entre a palma e o meio dos dedos dobrados); o punho cobre ~8 cm do cabo. · *Corrigir:* cabo
  vertical = palma de lado (`normal_local≈[1, 0, -0.1]`, peso 0,8) e o cabo 3-4 cm acima do punho; câmera que vê o dorso
  de cima = o cabo termina dentro do punho (senão lê pino atravessando a mão).
- **Mire a batida onde a face da ferramenta cai, medida no quadro preparado, e encoste no quadro do som.** · *Por quê:* a
  previsão do roteiro errou 3,4 cm e o close mirou o lado errado. · *Medir:* a face (não o punho) a ≤ 3 mm do alvo no
  quadro do som, também na batidinha. · *Corrigir:* a câmera do inserto mira o ponto medido.
- **Não deixe uma haste passar do punho na direção do rosto.** · *Por quê:* um palito de 19 cm subiu 8 cm acima do punho e
  espetou o olho; dentro de um bloco, a ponta apareceu como entalhe. · *Medir:* a ponta ~1,5 cm acima da palma. ·
  *Corrigir:* encurte pela distância pé-palma; a haste termina dentro do bloco; ferramenta fina é clara e aparece ≥ 6 cm
  além dos dedos (assim escrever não lê "apontar").
- **Ponha o eixo da peça segura pelas duas mãos na linha entre as pinças, com a largura pela distância entre elas.** ·
  *Por quê:* com a orientação congelada, o corpo girou ~45° e uma mão atravessou a peça pelo meio. · *Medir:* pele × peça
  = 0 fora dos punhos (`registrar_duas_pincas`). · *Corrigir:* a borda pegada fica dentro do punho fechado (0,5 cm acima
  do ponto da palma, 2 cm à frente), com os dedos fechando por cima dela.
- **Mova a mão com o objeto.** · *Por quê:* a folha que abre sozinha nas mãos paradas lê truque; durante o gesto, um dedo
  atravessou a folha. · *Medir:* pele × objeto no gesto. · *Corrigir:* os punhos giram ~14° para fora e voltam (a sacudida
  que abre); o objeto 1-2 cm à frente dos dedos enquanto dura o gesto.
- **Faça tampa, peça puxada e pena seguirem a pinça.** · *Por quê:* o que não acompanha a mão lê animação solta. ·
  *Medir:* tampa = ângulo da pinça em volta da dobradiça (atan2 no referencial dela), limitado à abertura; peça puxada
  anda o que a pinça anda, sem girar com o punho; o bico da pena encosta no papel (escorrega até 1,5 cm nos dedos). ·
  *Corrigir:* a mão solta a tampa no fim do curso (o de dentro à vista ≥ 20 q); a peça puxada solta da mão ao sair do
  quadro (cruza a borda em ≥ 5 q) e nunca volta com ela; a tinta aparece só onde o bico passou.

## 9. Objeto que conta a história sozinho
- **Mostre o objeto antes de usá-lo e nunca o faça sumir.** · *Por quê:* na leitura cega o objeto "surgia e sumia" e as
  moedas "apareciam do nada". · *Medir:* a folha de cada plano, na ordem da montagem. · *Corrigir:* no bolso ou na mesa
  desde o primeiro plano; o plano seguinte abre com ele na mão ou largado à vista; mão vazia na pose de segurar é defeito;
  quem fica com ele "até o fim" larga à vista ou o leva escondido (atrás do corpo).
- **Deixe o objeto largado onde a mão o pôs, também no plano seguinte.** · *Por quê:* afundar 1,5 cm e pular ~80 px para a
  "marca" lê erro. · *Medir:* a posição de pouso sai da palma no quadro do pouso, com a base na superfície. · *Corrigir:* o
  inserto acompanha esse ponto.
- **Use o mesmo objeto do ar ao tampo.** · *Por quê:* trocado por um menor no impacto, ele sumiu no tampo e a mão bateu
  no balcão vazio. · *Medir:* o tamanho antes e depois. · *Corrigir:* achata ~18% e espalha; as palmas param no topo dele.
- **Pouse em vários quadros e sempre por cima da superfície.** · *Por quê:* um salto de 68 px num quadro lê pulo; a parte
  mole atravessando o tampo lê erro. · *Medir:* ≤ 1 cm por quadro na descida; nada abaixo da superfície. · *Corrigir:*
  objeto mole deita em 4-6 q; inclinado sobe raio × seno(inclinação); pousado num móvel sobe 2 mm (senão perde o contorno
  da base); de um ponto a outro da superfície vai em arco (sobe 3-5 cm) e desce reto nos últimos 3-4 q (rente, lê arrastado).
- **Não mude a forma nem o tamanho do pano na mão num quadro só.** · *Por quê:* crescendo como cartão ou tombando chato
  como placa, leu "painel duro, papelão". · *Medir:* salto > 15% num quadro bloqueia o render. · *Corrigir:* malha fina e
  abaulada (~1 cm), pêndulo ≤ 8°, abre parado e caindo com repique em 6 q, dobra por deformação com origem na borda
  pegada, embola subindo as pontas, desembrulha em ~10 q.
- **Faça o objeto ler como o que é: 2-3 tons chapados, traço desenhado, a forma do que é.** · *Por quê:* grade em pano em
  pé virou veio de madeira, fiapos viraram palitos, moeda de prata com estrela leu botão. · *Medir:* a leitura cega: "o
  que é isto?". · *Corrigir:* pano embolado = volume redondo; pano em pé com a grade no plano "XZ"
  (`mat_chapado(..., linhas=(..., "XZ"))`); `linhas` em objeto pequeno lê madeira; pano estendido mostra borda, dobra ou
  franja (câmera ≥ 45°); dinheiro com a cor esperada (ouro); peça chata de frente para a câmera; mole é uma gota só;
  duas faces à vista, duas cores; nada de textura procedural.
- **Faça a ferramenta contrastar com o fundo, mostrar que está ligada e ter uma ação que a liga.** · *Por quê:* a máquina
  azul na parede azul leu "não sei o que é nem se está ligada". · *Medir:* valor e cor contra o fundo, no quadro. ·
  *Corrigir:* claro sobre escuro; luz que acende; alavanca ou botão; efeito em arcos curtos de 5-13 cm que viajam do
  emissor ao alvo, de frente para a câmera; o inserto da interação de lado para o eixo da ação, fundo mais escuro.
- **Mostre o conteúdo do recipiente com uma cor só, do líquido ao sólido.** · *Por quê:* vidro opaco escondeu o líquido; um
  suco rosa que virava sólido vermelho confundiu; conteúdo saindo pela parede leu erro. · *Medir:* o conteúdo visível em
  todos os quadros. · *Corrigir:* vidro transparente (alfa ~0,2, sem sombra); o recipiente esvazia quando o sólido sai;
  o conteúdo nasce no eixo e sobe reto até o fundo passar a borda; mexer = a mão no corpo do copo, a boca livre e a
  haste à vista 5-6 cm.
- **Entregue coisa pequena de mão aberta.** · *Por quê:* punho fechado visto de cima vira bolha rosa com um buraco escuro;
  moeda que surge na ponta dos dedos "aparece do nada". · *Medir:* raios da câmera até a borda de cada peça nos quadros
  em que a mão está deitada. · *Corrigir:* a mão espalmada pousa, recua e o objeto aparece embaixo (inteiro sob a palma,
  grupo mais estreito que a mão); moedas em leque na ponta dos dedos para a câmera de cima; aparece nos dedos antes de
  cair, cai, quica e fica.
- **Mostre o objeto na frente do peito, abaixo do queixo, nunca entre a lente e o rosto.** · *Por quê:* colado na bochecha
  leu compressa ou telefone; pendurado pela pinça na altura do olho, "rato pelo rabo"; na frente da boca, tampou a fala.
  · *Medir:* objeto, mão e rosto a ≥ 8% da borda e o objeto ≥ 3% da largura fora da caixa olhos-boca
  (`ferramentas/conferir_camera.py`). · *Corrigir:* ao lado do rosto na altura do ombro, ou mais baixo; segure como se
  usa (um picolé de gelo para cima, na mão fechada).

## 10. Papel que traz notícia
- **Ponha escrita no papel que traz a notícia.** · *Por quê:* em branco, "nada no papel diz se a notícia é boa ou ruim". ·
  *Medir:* a folha a 540 px. · *Corrigir:* linhas de rabisco ilegível em cor de tinta no lado de dentro, presas a cada
  metade da folha, sem traço; texto para ler de verdade em linhas curtas (até ~12,5 cm) e letra grande.
- **Deixe o papel quase chapado e desenhe o vinco.** · *Por quê:* a sombra da mão na folha leu "sujeira, papel molhado,
  lágrima?"; chapado, o vinco que era só sombra some. · *Medir:* o papel na sombra fica um tom abaixo da luz. ·
  *Corrigir:* sombra clara no material; o vinco pintado na textura.
- **Segure a folha com o polegar do lado de quem lê, medido quadro a quadro.** · *Por quê:* empurrar a folha para o lado
  dos olhos fez o polegar atravessar o papel por 13 quadros (ponto rosa na folha). · *Medir:* a distância com sinal da
  ponta do polegar (pele) ao plano da folha, ≥ 5 mm do lado do leitor em toda a leitura. · *Corrigir:* a folha recua uns
  milímetros para o lado da câmera, com os dedos da frente por cima dela.

## 11. Batida e tapa que leem num quadro parado
- **Faça a mão erguida antes do tapa ser a mão do tapa, só mais alta.** · *Por quê:* com uma `forca` própria, médio e
  anelar dobraram (dois círculos de ponta de dedo para a câmera) e indicador e polegar ficaram esticados: "arminha". ·
  *Medir:* a mão a 100% na subida. · *Corrigir:* a mesma pegada (dedos retos), palma para baixo, punho neutro; a pose de
  passagem também escrita (nada de dedo espetado no meio da subida).
- **Suba alto, pare, bata em cima do objeto, no quadro do som.** · *Por quê:* sem altura nem pausa, a batida não lê sem
  som. · *Medir:* nós ≥ 20 cm do tampo e pontas ≥ 3 cm acima, pelas pontas medidas (o alvo do gesto erra 6-7 cm); pausa
  de 3 q; passagem com a palma chapada 3-5 cm acima 2 q antes; contato no quadro do som. · *Corrigir:* chaves com
  `mola=False, atraso=False, antecipa=False` (com atraso, o punho chegou 3 q depois e o polegar espetou).
- **Faça o objeto reagir, e de um jeito que fica no quadro parado.** · *Por quê:* na folha de 1 quadro a cada 6 a batida
  caiu entre dois quadros e a mão erguida leu "fazer o quê"; um objeto que sobe 12 px sem sombra de contato não parece ter
  pulado. · *Medir:* o sinal contra a mesa (vão, sombra, inclinação), não contra a borda do quadro. · *Corrigir:* o
  objeto pula 1,2-1,6 cm e quica, inclina 6-10° para longe da batida e escorrega ~3 mm no pouso; a sombra de contato fica
  na mesa e encolhe com a altura; e um sinal junto da mão (o canto do papel sobe).
- **Faça a sombra de contato um tom abaixo da superfície, de borda macia e sem traço.** · *Por quê:* um disco
  marrom-escuro de borda dura leu "octógono descolado"; o pulo só a 25 cm da mão leu "objeto solto". · *Medir:* o quadro
  a 4x. · *Corrigir:* a cor da superfície um tom abaixo, alfa radial.

## 12. Gestos que leram outra coisa
- **Não deixe dedos juntos convergindo, parados ao lado do corpo: apontam.** · *Por quê:* a mão que ia bater leu "aponta a
  folha". · *Medir:* na imagem, o médio ≤ ~35° da horizontal e os dedos a ≤ ~120° da lente (não para o fundo). ·
  *Corrigir:* palma para baixo, dedos retos e distinguíveis (≥ 2 px de vão a 540), a mão à frente do corpo e não ao lado
  do quadril.
- **Meça o polegar ao lado E ao longo do indicador.** · *Por quê:* a 4 px da reta do indicador, mas 2,1 vezes mais longe
  que a ponta dele, o polegar emendou num dedo comprido: "aponta para a própria barriga, eu?". · *Medir:* no
  `pontos.json` projetado, a ponta do polegar antes da ponta do indicador (t ≤ 0,9 na reta nó→ponta), ≥ 6 px da reta, do
  lado da palma. · *Corrigir:* polegar2 e polegar3 dobrados 25-35° e a abertura do polegar1 perto de 0.
- **Tire o antebraço e a mão da frente do tronco.** · *Por quê:* o antebraço que cruza o corpo vira seta para ele mesmo
  ("eu?"), e a mão parada encostada na roupa leu "mão na barriga, no coração, passar mal". · *Medir:* o punho ≥ 15 cm à
  frente da roupa e, projetado na câmera, fora do contorno do tronco. · *Corrigir:* braço para a frente, cotovelo baixo e
  perto do corpo (≥ 25% da borda; aberto de lado, a manga vira asa); saindo do queixo, passe por um meio-termo à frente
  do peito (braço ~38° à frente, antebraço ~88°).
- **Nunca aponte os dedos para a lente.** · *Por quê:* de frente, dois dedos esticados e duas pontas viradas para a câmera
  leram "arminha" três vezes; manda a direção dos dedos, não o nome da pegada (o punho estendido −50° herdado da semente
  de `chapar` venceu a pegada `apoio`). · *Medir:* os dedos a ≥ 45-50° da direção da lente; os quatro lado a lado a 100%.
  · *Corrigir:* punho fletido (dedos caindo para a mesa) ou dedos de lado; escreva o punho como ele chega.
- **Não deixe os dedos caírem na imagem.** · *Por quê:* com a câmera 16° acima, punho neutro e dedos um pouco para baixo
  encurtam e caem a 57° na imagem: "mão mole, abano de pouco caso". · *Medir:* a direção dos dedos NA IMAGEM: médio ≤
  ~35° da horizontal. · *Corrigir:* punho ~10° estendido e desviado para o alvo (confira o valor que chegou no
  `quadros.json`); dedos juntos.
- **Não pare a mão em leque ao lado do quadril com os olhos fechados: dá de ombros.** · *Por quê:* com razão pontas/nós de
  1,19 e vão de 2-4x, leu "palma para cima, fazer o quê?". · *Medir:* a razão no `pontos.json` e o rosto no mesmo quadro.
  · *Corrigir:* feche o leque (seção 1); a intenção vem da descida e da reação do objeto (seção 11); com o alvo fora do
  alcance da pupila, olho aberto na pausa lê "olha alguém fora de quadro".
- **Afaste as mãos do rosto e confira o caminho quadro a quadro.** · *Por quê:* antebraço na frente do rosto leu "enxuga o
  olho"; mão na bochecha, "coça a orelha"; mão passando pelo queixo, "mão na boca". · *Medir:* na câmera do plano, o
  antebraço não cruza olhos e boca; mãos ~10 cm abaixo do queixo. · *Corrigir:* mostrar com força é empurrar para a
  frente, não subir.
- **Chame com o antebraço voltando para o peito, palma para cima, dedos E polegar dobrando juntos.** · *Por quê:* braço
  aberto até a horizontal leu "tchau"; mão parada na frente do peito, "mão no coração"; polegar parado ou esticado, e
  dedos dobrando com a palma de frente, "joinha"; com o ombro chegando antes do cotovelo, a mão passou no queixo. ·
  *Medir:* a mão a 100% (polegar dobrado ≥ 0,6). · *Corrigir:* na altura do peito, sem mola nem atraso nas chaves que se
  alternam; ou vire o gesto "para dentro" (polegar por cima do ombro e a cabeça para a porta).
- **Confira cada quadro da folha cega sozinho e cada mão a 100% na câmera em que aparece.** · *Por quê:* três quadros
  seguidos com o mesmo sinal (olhar de lado, sorriso torto, dedo apontando) deram o tom do fim inteiro. · *Medir:* "o que
  este quadro diz?", a 540 px. · *Corrigir:* se a mão vista de trás lê errado ("joinha"), tire-a do quadro (apoiada,
  solta) em vez de brigar com o ângulo.

Leituras rápidas que já custaram uma rodada:

| O que se fez | Leu como | Corrigir |
|---|---|---|
| mão no bolso sem encostar no peito | olhar o relógio | a mão encosta no peito |
| mão aberta subindo depois de soltar | aceno | sobe meio fechada, por cima do móvel |
| mão saindo do apoio em 4 quadros | tapa no ar | ~22 quadros, depois da virada do corpo |
| uma mão só na cintura | cheio de si | contente = corpo aberto e simétrico |
| mãos uma sobre a outra no peito | esfregar as mãos, mão no coração | a mão fica onde a ação terminou; a emoção vai ao rosto |
| objeto pendurado no peito | gravata | larga à vista ou some atrás do corpo |

## 13. Mão no quadro
- **Deixe a mão do inserto inteira dentro ou fora do quadro.** · *Por quê:* dedos na borda, um polígono rosa facetado ou a
  palma do outro enchendo o canto leem defeito. · *Medir:* as cinco pontas e o punho projetados em todos os quadros, ≥ 8%
  da borda na imagem (pela conta dos ossos peça ≥ 10%: o osso dá ~1,5% de folga a mais que a pele). · *Corrigir:* a ação
  da mão termina antes do corte, ou ela sai junto com o antebraço e a manga (sobe ≥ 25 cm), cruzando a borda em ≥ 5 q sem
  mola e sem parar nela (a chave seguinte emenda antes de a anterior acabar).
- **Ponha a câmera da pega do lado oposto ao braço que pega.** · *Por quê:* do lado do braço, na altura da mão, o braço tapou
  o rosto inteiro; no inserto, a manga cobriu a moeda. · *Medir:* a projeção de ombro, cotovelo e mão contra o rosto ou o
  objeto (`revisar_animacao.assunto_coberto` nos trechos de `ctx["assuntos"]`: alto acima de 1/3 coberto). · *Corrigir:*
  do outro lado, até ~10 cm acima do olho, com a mão abaixo do rosto.
- **Conte o "sozinho" do objeto revelado a partir da última ponta da mão fora do quadro, e não varra o quadro.** · *Por
  quê:* a moeda ficou descoberta 20 quadros, mas sozinha só 12; a saída cruzou ~70% da largura em 6 quadros. · *Medir:* na
  imagem; por cima do revelado, a mão anda ≤ ~1/8 do quadro por quadro. · *Corrigir:* o revelado fica ~20 q sozinho;
  saída mais lenta começa mais cedo.
- **Nunca esconda atrás da cabeça a mão que segura, nem a ponha perto da lente.** · *Por quê:* dedos saindo do cabelo lêem
  defeito; perto da lente, a mão vira um borrão rosa que cobre meio quadro. · *Medir:* a ordem de profundidade na câmera
  do plano. · *Corrigir:* inserto de cima com lente longa (~70 mm) fechada no objeto, e a mão sai logo depois do gesto.

## Conferir antes de entregar
- [ ] Toda mão em ação tem pegada de nome; nada de garra, "joinha" ou polegar espetado a 100%.
- [ ] Toda pega e todo pouso com `[pegada] erro final` ≤ 3 cm e `pele_contra_objetos` limpo em todos os quadros.
- [ ] As oito pontas de cada mão contra os móveis em todos os quadros, pelo `pontos.json` da mesma preparação.
- [ ] Mão chapada: normal z ≤ −0,9, pontas ≤ 1,5 cm, polegar e base da palma ≥ −0,5 cm, conferida a 100%.
- [ ] Mão de apoio parada anda ≤ 1 cm do pouso ao fim; peito parado enquanto ela está plantada.
- [ ] Pouso e saída sem mergulho: pairar, descer reto, subir reto ~14 cm, recuar, só então virar a mão.
- [ ] Objeto preso ao osso em todo quadro, visto antes de usar, largado à vista e igual no plano seguinte.
- [ ] Objeto lê como o que é (leitura cega); papel de notícia com escrita e vinco, sem sombra de mão.
- [ ] Batida: subida alta, pausa de 3 q, contato no quadro do som, objeto que reage com sombra que fica na mesa.
- [ ] Mão erguida: médio ≤ 35° da horizontal, ≥ 45° da lente, polegar antes da ponta do indicador e ≥ 6 px da reta.
- [ ] Nenhum gesto lê outra coisa na folha cega a 540 px (apontar, mão no corpo, arminha, abano, fazer o quê).
- [ ] Mão de inserto inteira dentro (≥ 8%) ou fora; câmera de pega do lado oposto ao braço que pega.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **464. Objeto erguido junto do rosto: a pinça ≥ 10 cm para o lado da cara e abaixo dos olhos.** · *Por quê:* com a
  pinça a 1,07 m e 3 cm à frente do corpo, o palito do picolé passou entre o nariz e o olho e o gelo tapou a testa (T6).
  · *Corrigir:* pinça em (0,29; −0,10; 0,98) local, sem subir o queixo; palito, gelo e punho fora da caixa olhos-boca.
  Em criança, vale a 471.
- **466. Objeto que vai à boca de lado: a cabeça desce sobre a mão e o objeto entra no rosto.** · *Por quê:* na mordida
  do picolé, a cabeça inclinou por cima do punho e o gelo ficou dentro do rosto; de lado só se via o punho no queixo.
  · *Corrigir:* ação de boca com objeto só de frente, com o objeto medido fora da cabeça; senão, outra ação.
- **471. (corrige a 464) Criança erguendo objeto junto do rosto: na dúvida, não erga.** · *Por quê:* em três tentativas
  (da esquerda dele, de frente, pinça a 29 cm para o lado), o braço curto do Frank não chegou e o gelo caiu na frente do
  olho; a câmera do lado da mão piora. · *Corrigir:* o fecho ficou com o picolé na altura do peito, girando, e o olhar
  subindo contente 37° fora da lente.
- **472. Brilho de vidro não pode formar sinal.** · *Por quê:* o risco comprido com um ponto embaixo leu "!" na leitura
  cega. · *Corrigir:* o segundo brilho vai para o lado, pequeno e redondo.
- **485. Limite que move o objeto calculado pela mão leva o objeto para dentro da mão.** · *Por quê:* o meio do balão,
  preso na beira da bancada, voltou 1,6-1,8 cm para dentro da mão do esbarrão. · *Corrigir:* todo limite que age imprime
  AVISO, e quem muda é a pose, não o objeto.
- **486. Dois objetos soltos no mesmo móvel: distância 3D ≥ soma dos raios + 2 cm em todo o caminho do que se move.**
  · *Por quê:* o vidro de reagente ficou dentro do balão e o balão rolou através dele (os dois em `_sem_colisao`,
  ninguém mediu). · *Corrigir:* meça a distância em todo quadro e separe as silhuetas ≥ 1% da largura em cada câmera que
  mostra os dois.
- **487. Esbarrão lê pela saída.** · *Por quê:* mão que fica em cima do objeto lê "empurrou de propósito". · *Corrigir:*
  a mão toca 1-2 quadros e recua ≥ 1 cm/q, e o objeto já anda no quadro do toque; meça pele × objeto da aproximação ao
  fim da reação (não só no toque ±1) e filme o empurrão de lado (≥ 60° da lente).
- **488. Vidro transparente na frente de pele lê "pele dentro do vidro".** · *Por quê:* balão pendurado numa mão erguida
  com o cotovelo embaixo sempre cruza o antebraço na tela. · *Corrigir:* na câmera do plano, o vidro não cruza a
  silhueta do antebraço nem da mão (fora os dedos que pegam): braço estendido, antebraço acima do objeto.
- **492. Trinca feita de bastões 3D num macro vira palito ou grampo.** · *Por quê:* a 30 cm, os bastões saíram da
  silhueta do vidro. · *Corrigir:* no macro, trincas finas em zigue-zague com ramos, rentes à casca; as do lado de trás
  ficam escondidas (normal contra a câmera) ou desenhadas na textura.
- **496. Peça chata segura pelas duas pinças que vira depois de registrada põe a borda dentro da mão.** · *Por quê:* a
  chapa girou 72° em volta da linha das pinças com as mãos resolvidas para ela deitada: os punhos acabaram ao lado do
  vidro, nenhum dedo sobre ele. · *Corrigir:* registre a pose de pé com a mão virada como a chapa vai estar (normais sem
  a componente vertical), pinça 2-2,5 cm para dentro da borda, e a inclinação por um horário escrito.
- **500. Objeto transparente mostra os dedos que entram nele.** · *Por quê:* as pontas ficaram claras através do vidro e
  as trincas passaram por cima delas. · *Corrigir:* com vidro, meça pele × objeto em todos os quadros do contato, pela
  pele (pontas e polegar); a mão que testa fica espalmada e reta (a pegada "apoio" curva os dedos para dentro).
- **502. Ferramenta presa ao osso da mão gira com o punho: confira a pega na imagem em todo o caminho.** · *Por quê:* o
  martelo virou ~150° em 6-8 quadros e o cabo passou por fora do punho. · *Corrigir:* o cabo vai pelo furo do punho
  (`pegada.furo_punho`), o objeto deitado é posto como a mão o pega, e uma pose de passagem leva o giro a ≥ 14 quadros.
- **510. Ferramenta de cabo bate com o cabo nivelado (±5°) e o punho na altura do meio da cabeça.** · *Por quê:* com o
  punho 8 cm abaixo, o cabo atravessou a beira da chapa e os dedos entraram 2 cm no tampo; o `alcance` não resolve (nove
  palmas deram o cabo de 42° a 56°). · *Corrigir:* `_golpe_nivelado` (`opus_filme.py`) otimiza a cinemática do braço
  (`PQ._fk_braco`) com face no ponto, cabo deitado e furo do punho acima da peça, partindo de uma pose já resolvida.
- **511. Ponto de apoio escolhido "fora do quadro" só vale para aquela câmera.** · *Por quê:* com o inserto novo, o
  `apoio_E2` caiu metade dentro e a mão ficou 1,1 s com dois dedos na borda. · *Corrigir:* mudou a câmera, refaça a
  conta; chapa nos calços fica 6 cm acima do tampo, então a mão vai inteira para o tampo ao lado da peça, dentro do
  alcance, ou inteira para cima dela.
- **513. Mão espalmada que testa um vidro sobe de 3 em 3 mm até ficar com 0 vértices dentro dele.** · *Por quê:* a mão
  rola para o lado do mínimo, e as pontas do anelar e do mínimo entravam com a palma a 3,5 cm da face (precisou de
  +1,8 cm). · *Corrigir:* meça a pele do corpo e a malha da mão nova contra cada camada de vidro.
- **515. Chave de saída com ferramenta leva `antecipa=False`.** · *Por quê:* a antecipação padrão de um braço que sobe
  mais de 25° desce até −8,4% nos 4 quadros anteriores e volta de uma vez; com 56° de braço e martelo, deu 112 px num
  quadro (T11, q169→q170). · *Corrigir:* `antecipa=False` na chave de saída (`mola=False` não desliga a antecipação).
- **517. Duas chaves sobrepostas não fazem a mão pairar.** · *Por quê:* a chave do contato começou antes de a da pairada
  terminar, e a mão foi direto do apoio ao contato, arrastando pela beira (T11, q175-q181). · *Corrigir:* a descida
  começa depois que a pose de pairar assentou; para cada mão fazer uma coisa na mesma chave, `_troca_braco` (`opus_filme.py`).
- **518. Pega de ferramenta vista pelas costas da mão: o polegar fica fechado ou deitado no cabo.** · *Por quê:* com o
  polegar em pé, a 50% a mão leu aberta, com o martelo pendurado (T11, q160-q164). · *Corrigir:* polegar fechado ou
  deitado, e a pega conferida a 50% (o tamanho do celular), não só a 100%.
- **519. Saída de ferramenta pela borda é translação, sem girar o antebraço.** · *Por quê:* um giro de 79° na saída
  mostrou a face clara da cabeça do martelo num quadro só (piscada no q173) e a trouxe para a lente. · *Corrigir:* a mão
  sai em linha, com o antebraço no mesmo giro.
- **521. A pose de estacionar a ferramenta não chega mais perto do corpo que a do golpe.** · *Por quê:* com +6 cm para o
  lado do peito e a mão na altura dele, o antebraço entrou 7 cm no colete; atrás do martelo isso é uma cunha rosa sem
  contorno, que aparece quando a peça muda de lugar. · *Corrigir:* estacione no máximo tão perto do corpo quanto o golpe.
- **522. Acerte o polegar no próprio plano, não com um valor escolhido às cegas.** · *Por quê:* `polegar1` de (44, −32)
  para (60, −45) só curvou a ponta, e −45 passa do limite do rig (−35); polegar em pé numa mão erguida lê "joinha" a 50%.
  · *Corrigir:* teste candidatos lado a lado com `POLEGAR_TESTE="f,l,g;f;f"` (`opus_filme.py`, troca só o polegar no
  render); neste rig, dobrado por baixo do cabo, (70, −35, −30; 80; 80) foi o que leu punho fechado.
- **525. Afastar a ferramenta da borda pode encostar o punho no outro braço.** · *Por quê:* com o martelo estacionado
  longe da borda, o punho direito encostou na manga esquerda e três contornos se encontraram num ponto (T11, q176-q205).
  · *Corrigir:* a conferência não mede uma mão contra o outro braço do mesmo personagem: olhe pela imagem.
- **535. (estilo) Os pedaços de uma racha se encostam e a racha afina.** · *Por quê:* cada pedaço do anel sorteava os
  próprios raios (`r0`, `r1` em `opus_objetos.chapa`) e virou tracinho solto, cilindro de 5-6 px de ponta romba com ~3 px
  de traço em volta. · *Corrigir:* um cone por pedaço (~5 px no miolo, ~1,5 px na ponta), pontos do anel sorteados uma
  vez por vértice e compartilhados, racha sem tinta; nenhuma ponta a mais de ~2 px de outra, fora as de fora.
