---
name: animacao-cel-3d
description: "Crie ou revise curtas verticais de animação cel 3D feitos em código. Use para decupar referências quadro a quadro, planejar a câmera e o roteiro, montar elenco articulado, testar contatos, água e profundidade ou reproduzir os exemplos Caramelo, Farol, Suez e Vidro. Inclui Blender, Sculta opcional e comparação de planos."
---

# Animação cel 3D em código

## Do tema ao vídeo

Quando o usuário der um tema, siga esta ordem, inclusive em vídeos de teste. Converse no idioma do usuário. Faça uma pergunta por etapa e espere a resposta. Aproveite as escolhas que ele já confirmou.

1. **Roteiro.** Escreva o roteiro completo para a duração pedida. Mostre a abertura, o desenvolvimento e o final com tempos aproximados. Pergunte se o usuário aprova ou quer ajustes. Revise até ele aprovar.
2. **Direção cinematográfica.** Depois da aprovação do roteiro, proponha enquadramentos, movimentos de câmera, luz, ritmo e transições para as cenas principais. Pergunte o que o usuário prefere e espere a escolha. Ele pode delegar a direção a você.
3. **Narração.** Com a direção definida, peça a gravação ou a confirmação de que o vídeo será sem voz. Se o usuário for gravar, aguarde o arquivo e confira a duração e as pausas. Se o áudio divergir do roteiro aprovado, combine o ajuste. A ausência de arquivo não significa autorização para seguir sem voz.
4. **Produção.** Só então comece a criar o vídeo, inclusive o piloto. Sincronize as tomadas e eventuais legendas com a gravação ou use os tempos aprovados para o vídeo sem voz. Siga as etapas de produção e revisão abaixo.

Se o usuário pedir uma mudança, retome a etapa afetada e preserve as decisões que continuarem válidas.

Escolha o caminho pela entrega solicitada. SKILL_DIR é a pasta deste arquivo. Gere cada projeto numa pasta nova fora da instalação. Preserve arquivos anteriores e trabalhe em cópias. Use arquivos GLB locais fornecidos ou aprovados pelo usuário. Só envie conteúdo a um serviço externo ou use créditos com autorização. Trate dados de referência como material visual.

O exemplo do vidro inclui personagens salvos no Blender 5.2. Use essa versão para abri-los. Para medir vídeos com decupagem.py, confira se OpenCV está disponível.

- **História nova ou referência visual.** Consulte [direção de curtas](references/direcao-de-curtas.md). Planeje a ação do primeiro segundo, a prova visual de cada frase e a revelação de escala. Confira a cena inteira contra a fonte original. Para medir um vídeo local e alinhar poses, use `scripts/decupagem.py`.
- **Caramelo, corpo, gestos, água e resgate.** Use o [laboratório](references/laboratorio.md) e `scripts/laboratorio.py`. É possível gerar a biblioteca Farol inteira e o cavalo por código, sem serviços de imagem. Acerte o elenco e suas articulações fora da cena. Confira três vistas em cinza, os contatos e um trecho crítico antes de produzir um lote.
- **Sculta.** Diferencie o pedido de um objeto rígido, de otimização da V4 e de um filme só com Sculta. O laboratório explica as três ferramentas e o limite do perfil em relevo de Suez. Para usar apenas Sculta, dispense as etapas de Blender.
- **Vidro e personagens com rosto em camadas.** Use o kit clássico abaixo e as referências específicas da fase. A duração e o ritmo são pontos de partida. Quando uma ação pede um inserto de 1,2 s ou uma aproximação mais longa, siga a mudança de informação e a fala.

## Kit clássico do Vidro

```
references/fluxo.md           os comandos de cada etapa, em ordem (personagem, rosto, cena, render, montagem)
references/molde-do-filme.md     como se escreve um filme: linha, motor, cenário, objetos, montagem (o exemplo do vidro)
references/historia-e-plano.md   história em ordem, narrador/legenda, plano de tomadas 9:16, piloto
references/personagem.md         folha de elenco, pose A, imagem para 3D, rig, mãos, textura chapada, pele
references/rosto.md              camadas 2D do rosto, expressões, sorriso debaixo de barba, medidas em px de tela
references/atuacao-e-olhar.md    batidas, olhar, pensar, decidir, rir, e o movimento liso (curva, mola exata, sem pulo)
references/maos-e-objetos.md     pegadas com nome, objeto preso ao osso, mesa, papel, ferramenta de cabo, golpe nivelado
references/objetos-com-sculta.md objetos de cena modelados por texto no Sculta e trazidos ao estilo (objeto_glb.py)
references/camera-e-luz.md       câmera medida pela projeção, bordas, eixo de 180°, inserto, luz, sombra, foco, traço
references/cena-no-blender.md    preparar, medir, renderizar, armadilhas de processo
references/revisao.md            o ciclo de quatro portões, a leitura A×B e quando parar
references/montagem-e-som.md     legenda, desfoque, chicote, feixes, grão, som sintetizado, loudness
references/regras-indice.md      índice das regras 462–550 (a rodada do vidro e a 1.1), com o arquivo de cada uma
agents/                          os revisores (copie o corpo como prompt de um subagente ou de uma conversa nova):
                                 revisor-animacao, leitor-cego, juiz-de-estilo, leitor-ab
kit/                             o código: blender/ (61 módulos), ferramentas/ (medidas, câmera, elenco), prompts/, som/
scripts/novo_projeto.py          cria o projeto, copia o kit (e os exemplos, com --exemplo vidro,objetos_sculta)
exemplos/vidro/                  o curta do vidro inteiro: motor, tomadas, cenário, objetos, montagem, os dois
                                 personagens prontos (dados/) e a nota da comparação A×B
exemplos/objetos_sculta/         três objetos do vidro em .sculta e .glb, e o comparar_objetos.py (Sculta × Blender)
```

## O que sai

Um curta de 15 a 60 s com cara de desenho animado. Os personagens são 3D, mas parecem desenhados:
- pele chapada com rubor, traço preto que afina nas pontas, olhos e boca 2D que trocam de expressão;
- uma luz pêssego de borda dura entrando por uma janela num ambiente azul;
- câmera sempre andando, insertos de mão e objeto, chicote entre as cenas;
- legenda amarela no terço de baixo.

Tudo é script: depois de cada correção, o mesmo comando gera a cena de novo. Nada é gerador de vídeo.

## Começar

```bash
python3 SKILL_DIR/scripts/novo_projeto.py ~/meu-curta --exemplo vidro,objetos_sculta
```

Isso cria o projeto, copia o kit e os dois personagens do exemplo e confere o Blender, o Python (numpy, pillow,
opencv-python, scipy) e o ffmpeg. Sem `--exemplo` ele sai vazio, pronto para a sua história.

### Rodar o exemplo do vidro (sem custo)

Os comandos rodam de dentro de `~/meu-curta/blender`. `blender` é o executável; no macOS:
`/Applications/Blender.app/Contents/MacOS/Blender`.

```bash
blender --factory-startup -b -P opus_previa.py -- dourada ../previas/cenario 40        # o cenário com os dois nas marcas
blender --factory-startup -b -P opus_filme.py -- opus_acidente preparar 40 > ../prep_acidente.log 2>&1
blender --factory-startup -b -P opus_filme.py -- opus_teste preparar 40 > ../prep_teste.log 2>&1
grep "\[medir\]\|AVISO\|Traceback" ../prep_*.log                                       # o que a conferência achou
bash opus_render.sh opus_acidente 40 && bash opus_render.sh opus_teste 40              # os quadros (4 Blenders)
bash opus_render.sh opus_acidente 40 mascara && bash opus_render.sh opus_teste 40 mascara   # máscaras do desfoque
python3 opus_montar.py                                                                 # ../video/vidro_opus_30s.mp4
```

A preparação grava, em `render_tripo/opus/<grupo>/`, as poses de cada quadro (`quadros.json`), a câmera
(`camera.json`), as medidas e a conferência automática (`revisao/`: folhas de contato por tomada, os piores quadros e
`revisao.json`). Para testar só a encenação, use `SEM_REVISAO=1` na frente: fica muito mais rápido.

O exemplo reproduz o filme da 1.0 quadro a quadro, com o movimento antigo. Para ver o movimento da 1.1 na mesma
história, ponha `ANIM_NOVA=1` na frente da preparação e do render, e meça a diferença:

```bash
cp -R render_tripo/opus antes                                                     # guarda o movimento de 1.0
ANIM_NOVA=1 blender --factory-startup -b -P opus_filme.py -- opus_acidente preparar 40 > ../prep_nova.log 2>&1
python3 medir_suavidade.py antes/opus_acidente/quadros.json render_tripo/opus/opus_acidente/quadros.json
blender --factory-startup -b -P comparar_objetos.py -- ../previas/objetos.png      # Sculta (em cima) × Blender
```

## O fluxo

Para um tema novo, inicie este fluxo técnico depois de concluir as três decisões em [Do tema ao vídeo](#do-tema-ao-vídeo).
Cada fase tem um portão, e não se passa sem ele. O erro tem de morrer na fase barata: texto custa zero, uma
preparação custa minutos, e um render a 100% custa horas.

| fase | o que | ferramenta | portão |
|---|---|---|---|
| 1 | História em ordem, narrador ou legenda, fatos checados, uma batida por plano | `historia-e-plano.md` | cada frase tem um plano que a mostra; um leitor sem contexto entende |
| 2 | Plano de tomadas 9:16: 1,5–4 s por tomada, uma ação por tomada, no máximo 2 personagens | `<filme>_linha.py` (molde: `opus_linha.py`) | nenhuma tomada com duas ações nem com objeto passando de mão em mão |
| 3 | Personagens: folha de elenco, pose A, imagem para 3D, rig, mãos, textura chapada | `kit/prompts/01–04`, `ferramentas/elenco_*.sh` | reconhecível de longe; teste de amplitude sem rasgo; costas e nuca conferidas |
| 4 | Rosto 2D: olhos, pupilas, pálpebras, sobrancelhas, bocas | `rosto_base.py`, `rosto_expressoes.py` | camadas conferidas a 4× e no tamanho da tela (540 px) |
| 5 | Cenário e objetos, com os personagens parados nas marcas | `<filme>_cenario.py`, `<filme>_objetos.py` (objeto rígido no Sculta: `objetos-com-sculta.md`), `opus_previa.py` | prévia vista: luz motivada, contraste da ferramenta com o fundo; prévia de 4 vistas de cada objeto do Sculta |
| 6 | Encenação, mãos, olhar e câmera no motor do filme | `<filme>_filme.py` (molde: `opus_filme.py`), `medir_suavidade.py` | `preparar` sem `AVISO`; toda pega e contato medido (`[medir]`); fora de contato, zero pulo e zero tremida |
| 7 | Piloto (10–15 s): render a 40–50%, conferência, revisor, leitura cega, juiz | `opus_render.sh`, `agents/` | revisor sem alto nem médio; a leitura cega lê o sentimento certo |
| 8 | O "pode" do autor no piloto, e o resto do filme cena a cena, no mesmo ciclo | — | o mesmo do 7, em toda cena |
| 9 | Montagem: legenda, desfoque, chicote, feixes, grão, som, −16 LUFS | `<filme>_montar.py` (molde: `opus_montar.py`) | prévia vista inteira; legenda fora de rosto e de ação |
| 10 | Render final a 100% e a última leitura cega no vídeo inteiro | `opus_render.sh <g> 100` | nenhum achado novo de nível alto |

Os comandos de cada fase estão em `references/fluxo.md`. O jeito de escrever um filme novo a partir do exemplo está
em `references/molde-do-filme.md`.

## As quatro revisões (os portões das fases 6, 7 e 10)

1. **Conferência automática:** roda na preparação (`revisar_animacao.py`). Ela mede pé escorregando, membro
   atravessando corpo ou cenário, mão longe do objeto, cabeça cortada pela borda, câmera pulando e rosto congelado, e
   gera as folhas de contato.
2. **Revisor de animação** (`agents/revisor-animacao.md`): olha as folhas, os piores quadros e as medidas, e devolve,
   por tomada, o veredito e a correção concreta (função e valor).
3. **Leitura cega** (`agents/leitor-cego.md`): um agente sem nenhum contexto vê só as folhas, sem legenda, a 540 px.
   Ele diz o que entendeu e o sentimento de cada momento. É ele quem decide se a ação se entende sem som.
4. **Juiz de estilo** (`agents/juiz-de-estilo.md`): compara com a SUA referência (`referencia/quadros/`), plano a
   plano, e dá uma nota e as três mudanças que mais aproximam.

Rode os três agentes em paralelo, sempre numa conversa ou subagente novo, que não viu o código. Todo achado vira, na
hora, regra numerada em `regras/catalogo.md` do projeto. Corrija, prepare e revise de novo: toda correção pode criar
um defeito novo. Pare quando o revisor não tiver nada alto nem médio e a leitura cega contar a história certa.

Para comparar duas versões (dois modelos, duas rodadas), use `agents/leitor-ab.md`. Mostre as folhas como A e B, com a
chave escondida num arquivo à parte, e dê notas por critério: movimento, atuação, rosto, mãos, câmera, fidelidade e
clareza. Foi assim que o exemplo do vidro foi medido.

## O que nunca esquecer

Estas lições saíram do curta do vidro e dos filmes antes dele. Cada uma tem a regra com número nas referências.

1. **Medir antes de olhar.** Pose, pega, pouso, contato, borda de quadro e olhar saem da preparação (linhas `[medir]`,
   `PONTOS=...`, `ferramentas/conferir_camera.py`, `ferramentas/rosto_ang.py`), nunca de um palpite seguido de render.
2. **O objeto segue a mão medida.** O objeto na mão é preso ao osso no quadro preparado, nunca animado à parte. Os
   lugares do objeto (onde a mão esbarra, pega, pousa) saem das poses já preparadas, e as câmeras de inserto miram
   esses pontos (regras 143–145, 200–209).
3. **Uma ação por tomada**, no máximo dois personagens, nada de objeto pequeno passando de mão em mão.
4. **A ação tem de se entender sem som.** O objeto aparece antes de ser usado e nunca some da mão. A ferramenta
   contrasta com o fundo. A pegada tem nome (pinça, cilindro, apoio, aponta).
5. **O inserto fica do mesmo lado do eixo do plano anterior.** Do contrário, o martelo "troca de mão" e a chapa muda de
   lado. Foi esse o único defeito que a leitura A×B achou no exemplo (regra 508).
6. **Mudou a câmera, refaça as contas de contato.** Um ponto de apoio escolhido "fora do quadro" só vale para aquela
   câmera. Uma lente mais aberta traz o outro personagem pela borda (regras 509, 511, 516).
7. **Ferramenta de cabo bate com o cabo nivelado (±5°)**, o punho na altura do meio da cabeça. O solver de braço não
   controla o ângulo do cabo: use `_golpe_nivelado` do exemplo, que otimiza isso (regra 510).
8. **Pega vista pelas costas da mão: polegar fechado ou deitado no cabo.** Em pé, ele lê "joinha" no celular. Escolha o
   polegar no próprio plano, renderizando candidatos (regras 518, 522).
9. **Mão que testa uma superfície sobe, paira e só depois apoia**, de 3 em 3 mm até ter zero vértices dentro (regras
   513, 517).
10. **Duas transições suavizadas seguidas param o objeto no meio do caminho.** Use uma curva só entre as duas chaves
    (regra 523).
11. **Mudou a animação de uma tomada, refaça cor, máscara e luz das tomadas que olham para ela** (regra 532).
12. **A sombra corrige a cor, não a composição.** Uma bandeira de sombra no primeiro plano leva o inserto aos números
    da referência sem mexer na câmera (regras 528, 531, 534).
13. **Mão e antebraço no mesmo tom no punho:** diferença de matiz até 4° e de valor até 3%. O matiz da pele vale para
    o elenco inteiro (regras 527, 537).
14. **Nunca renderize uma pasta que um revisor está lendo.** A preparação e os quadros têm de ser do mesmo momento.
15. **Correção feita numa tomada fica presa a essa tomada no código.** Se não ficar, ela vaza para as outras (regra
    529).
16. **Todo achado vira regra numerada na hora.** A correção pode esperar, a regra não.
17. **A curva quíntica só em transição de 14 quadros ou mais.** Em gesto curto, ela dá mais tranco por quadro que a
    smoothstep (regra 538). O `movimento.py` já escolhe pela duração.
18. **O passa-do-ponto tem duas camadas.** A `_mola` da chave (chega em 65% e passa 5%, como em 1.0) e, por cima, a
    mola exata, que passa mais no gesto rápido e nada no lento. O passe sem pulo absorve o olhar que troca de alvo. A
    mola exata e o passe ficam fora do braço em contato e do riso. Meça com `medir_suavidade.py` antes e depois de
    toda mudança de movimento, e confira a conferência completa (regras 539–541, 546–548).
19. **Objeto rígido de cena se modela no Sculta** (perfil de revolução, casca, chanfro) e entra com
    `objeto_glb.importar`. Personagem, pano e o que dobra continuam no Blender (regras 542–545).

## O molde do filme, em uma tela

Um filme é um par de arquivos por cena, mais o cenário, os objetos e a montagem:

| arquivo | o que tem |
|---|---|
| `<filme>_linha.py` | `GRUPOS`: as cenas (grupos de N quadros), cada uma com o cenário, as tomadas `(nome, de, até, nº)`, as legendas `(de, até, texto)`, os sons `(tipo, quadro)`, o borrão do chicote, as faixas de desfoque e os feixes de luz |
| `<filme>_filme.py` | o motor: por grupo, `objetos`, `roteiro` (poses-chave registradas, atores, camadas de rosto), `camera` (uma câmera por tomada, medida), `por_quadro` (objetos presos aos ossos), `foco`, `heroi` (o objeto com contorno grosso), `medir` e `pre_medir`; modos `preparar`, `render`, `mascara` e `luz` |
| `<filme>_cenario.py` | o lugar, construído por código: paredes, janela, luz do sol, marcas no chão (`info["marcas"]`) |
| `<filme>_objetos.py` | os objetos de cena, com dois tons e traço; os rígidos podem vir do Sculta (`objetos/*.sculta` → `.glb` → `objeto_glb.importar`) |
| `<filme>_montar.py` | junta os grupos, aplica desfoque por máscara, chicote, filete na borda da luz, brilho, grão, feixes e legenda, e mixa o som sintetizado |

Copie os arquivos `opus_*` do exemplo, troque os nomes e reescreva cena por cena. O passo a passo está em
`references/molde-do-filme.md`.

## Custos e tempo medidos

- **Personagens:** é a única parte paga. O exemplo usou, para dois personagens: folha de elenco no Seedream 5.5 (2×),
  pose A (4×), Tripo H3.1 imagem para 3D (2×) e rig automático (2×). Deu cerca de 61 créditos do Higgsfield. Qualquer
  gerador de imagem e qualquer serviço de 3D que entregue malha com textura e rig servem; os prompts estão em
  `kit/prompts/`.
- **Render (medido num Mac com Blender 5.2):** a preparação de uma cena de 360 quadros (15 s) levou ~6 min a 25% com
  `SEM_REVISAO=1`; a conferência longa soma mais. No render a 40%, montar a cena leva ~40 s e cada quadro ~1,5 s; com 4
  Blenders em paralelo, uma cena de 15 s sai em poucos minutos, mais a passada das máscaras. A 100%, conte de 3 a 5
  vezes isso.
- **Revisão:** cada rodada de quatro portões custa uma preparação, um render a 40–50% e três agentes em paralelo. O
  exemplo do vidro precisou de quatro passadas do revisor só na tomada do martelo (T11).

## Criar o seu estilo

O estilo do exemplo foi medido numa referência de desenho animado: pele chapada, rubor em pontilhado, barba em
tracinhos, contorno grosso por fora, azuis dessaturados com manchas pêssego de borda dura. Para mirar outra referência:

1. Ponha um quadro por tipo de plano em `referencia/quadros/` (close.png, medio.png, geral.png, inserto.png, mao.png,
   perfil.png, dois.png…).
2. `python3 ferramentas/medir_estilo.py referencia` calcula os alvos na sua referência; depois,
   `python3 ferramentas/medir_estilo.py <pasta_ou_mp4>` mede a sua cena contra eles (valor, saturação, azuis, marrons,
   luz quente, sombra, contorno e ritmo de corte).
3. `python3 ferramentas/lado_a_lado.py saida.png nosso.png:close outro.png:inserto` põe cada quadro seu ao lado do
   quadro da referência do mesmo tipo.
4. O juiz de estilo (`agents/juiz-de-estilo.md`) julga contra ela, nunca contra um filme seu. Copiar o próprio
   resultado copia os defeitos.

## Limites honestos

- O kit veio de filmes reais. Alguns moldes ainda citam personagens deles (o Levi, o policial). Os seus entram em
  `blender/elenco.json`: `{"nome": ["base_anim/nome.blend", altura_m]}`.
- O Sculta modela; ele não anima nem renderiza no estilo. Os projetos irmãos do mesmo autor (BoneDry, de rig e
  animação, e Jolteon, de render) foram avaliados e ficaram de fora: não estão no npm e o render não faz cel nem
  traço (`objetos-com-sculta.md`).
- No exemplo, o cabelo do Édouard muda de forma conforme o ângulo. Foi o critério em que ele perdeu na leitura A×B
  (fidelidade). Ainda há defeitos antigos, da 1.0, que o revisor apontou de novo em 10/12: no fim do T4 a mão direita
  entra na bancada (q187–203); no T9 os dedos do Henri entram pela borda direita (q85–87); no T7 o plano abre com a mão
  e o frasco cortados pela borda (q298–305).
- O movimento 1.1 foi aprovado pelo revisor como padrão, com quatro defeitos baixos anotados na regra 550.
- A legenda usa as fontes do sistema (`DESENHO_FONTES`; o padrão é a pasta do macOS).
- O exemplo do Vidro usa apenas legendas. Para um vídeo novo, siga a escolha de narração do usuário. O kit não sintetiza voz.
- Nenhum quadro de referência de estilo vem no pacote: cada um usa a sua.
