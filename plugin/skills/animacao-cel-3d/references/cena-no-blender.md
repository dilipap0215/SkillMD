# Regras da cena no Blender

Para que serve: a estrutura de um script de filme no kit e as armadilhas de processo que custaram rodadas a um projeto
real. Leia antes de montar a primeira cena e quando algo "não muda" depois de uma correção.

## A estrutura
- **Um grupo = uma cena num cenário**, com o número de quadros (`n`), o elenco e as funções `objetos`, `roteiro`,
  `camera`, `por_quadro` (objetos que mudam a cada quadro) e `medir` (as medidas que a conferência não faz).
- **Convenção do referencial do personagem:** +X é a esquerda dele, −Y a frente, Z a altura do chão. Ponto "na frente
  dele" escrito à mão passa por `local_para_mundo`; nunca some coordenadas do mundo a mão.
- **Chão em z = 0** onde os personagens pisam (os pés travam em z = 0). Desnível vai para baixo.
- **Uma luz motivada.** Céu e lâmpada acesa com emissão; efeitos, céu e névoa na coleção "efeitos" (sem traço).

## O roteiro
- `chave(q, pose, dur)`: `dur` é quantos quadros a transição leva até a chave; `mola=False, atraso=False,
  antecipa=False` quando a chave tem de cair exatamente (um contato, um golpe).
- `camada(q, fn, ate)`: soma, por quadro, ângulos de juntas ou valores do rosto (expressão, piscada, balanço). As camadas
  de rosto valem de `q` a `ate` inclusive.
- `olhar(q, alvo, cruza)`: a cabeça vira em `cruza` quadros; dois olhares que se sobrepõem somam o resto na pupila.
- `sem_piscar(a, b)`, `sem_vida(a, b)`: sem piscada; sem a respiração (com as mãos plantadas, a respiração escorrega as
  palmas).
- Toda chave é o corpo inteiro; nada de "parado" no meio da ação de um braço.

## Processo
- **O Blender só solta o que imprime quando termina**: mande para um log e leia depois.
- **Teste rápido:** `SEM_REVISAO=1 ... preparar 40` e quadros soltos com `SAIDA_RENDER=<pasta>` (não sobrescreve os do
  filme). O render de quadros soltos usa vírgulas (`render 120,150,180 50`); faixa usa dois pontos (`render 0:210 50`).
- **A preparação e os quadros são sempre do mesmo momento.** Mudou o roteiro? Prepare de novo antes de renderizar. Sem
  `PONTOS`, a preparação apaga o `pontos.json` velho (ele mediria a animação antiga).
- **Preserve os quadros anteriores.** Use uma pasta nova para cada versão do render.
- **Nunca renderize uma pasta que um revisor está lendo.**
- **Modificador pesado avaliado em todo quadro deixa a preparação lenta** (uma suavização de 20 passadas levou a
  preparação de 1,5 para 24 min): aplique na malha, uma vez, o que não muda com a pose.
- **Um ajuste só do grupo** (pintar a textura, mudar o UV, marcar faces) se faz na imagem e na malha em memória, dentro
  do `objetos` do grupo: o arquivo do personagem não muda e os outros planos ficam como estavam.
- **Uma correção de rosto ou de personagem que muda o arquivo vale para todos os planos dele**: refaça e confira cada um.

## Diagnóstico
- Defeito que você não sabe de onde vem: pinte as faces candidatas de uma cor viva (verde) só num render de teste e veja
  se o defeito vira verde.
- Pose que "não obedece": leia o `[poses] AVISO` (o alcance errou X cm) e o `[medir]` (normal da palma, pontas, polegar).
- Câmera: projete os pontos (`conferir_camera.py`) antes de renderizar; não ajuste a câmera olhando quadros.

## Conferir antes de entregar
- [ ] A preparação é a mais nova e os quadros foram renderizados depois dela.
- [ ] O log não tem `Traceback` nem `AVISO` acima de 8 cm.
- [ ] `[revisao]` sem quadro grave.
- [ ] `rosto_ang.py` e `conferir_camera.py` limpos.
- [ ] Nenhum quadro velho na pasta.
- [ ] Nenhum revisor lendo a pasta durante o render.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **470. Reconstrução por transcrição: repita também os `python3 - <<EOF`, os `sed -i` e os `cat >>`.** · *Por quê:* só
  com as escritas e edições de arquivo, o `suavizar.py` voltou sem `manter`/`regiao`, o `retimar.py` sem `por_chaves` e
  a montagem do micro-ondas incompleta; os preparos especiais caíam em silêncio. · *Corrigir:* refaça os comandos de
  shell na ordem e confira a contagem de quadros contra o vídeo original.
- **483. Boneco remontado: a busca de pose pode escolher outra solução; trave a aprovada.** · *Por quê:* depois da perda,
  `pegada.chapar(..., inclinacoes=((3, 2), (6, 5), (9, 8)))` passou a escolher (9, 8) e o nariz e o bigode do Jacob
  voltaram a entrar pela borda do inserto (q50-q105). · *Corrigir:* toda busca que escolhe entre opções grava no log o
  que escolheu; na remontagem, compare com o log aprovado e trave (`inclinacoes=((3, 2),)` resolveu sem mudar a mão).
- **514. Tamanho tirado de uma matriz relativa ao osso carrega a escala do esqueleto.** · *Por quê:* o raio da face do
  martelo calculado pela `rel` (osso → objeto) deu metros, e o alvo subiu 40 cm. · *Corrigir:* medidas de tamanho saem
  da matriz do objeto no mundo.
- **523. Duas transições suavizadas seguidas param o objeto no meio do caminho.** · *Por quê:* no T11, a cabeça do
  martelo foi de 39 para 14 px por quadro e voltou a 29 (q176). · *Corrigir:* se só uma mão precisa da chave do meio, a
  outra fica parada na primeira parte e anda numa transição só.
