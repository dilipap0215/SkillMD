# Animação cel 3D em código

**Versão 1.2.0 · Animação vertical em código, do estudo da câmera à cena editável.**

O exemplo do **Caramelo** gera um cavalo articulado, quatro atores, casas, telhados, água e embarcações. A câmera parte do bairro alagado e encontra o cavalo no telhado. O projeto inclui 26 planos e um teste de distância entre remo, cabeça e bote.

[Guia do laboratório](plugin/skills/animacao-cel-3d/references/laboratorio.md) · [Direção e análises](plugin/skills/animacao-cel-3d/references/direcao-de-curtas.md) · [Roteiro do Caramelo](plugin/skills/animacao-cel-3d/exemplos/resgate/Roteiro.md) · [Mudanças](CHANGELOG.md)

[Baixe a versão 1.2.0](https://github.com/99phx/estilo-zelva/releases/tag/v1.2.0). O ZIP da skill inclui o gerador da biblioteca. A extensão independente Farol traz sua [própria licença GPL-3.0-or-later](plugin/skills/animacao-cel-3d/exemplos/resgate/farol/COPYING).

## Criar um vídeo a partir de um tema

Siga o fluxo [Do tema ao vídeo](plugin/skills/animacao-cel-3d/SKILL.md#do-tema-ao-vídeo) nesta versão do repositório. Você recebe o roteiro para aprovar, escolhe a direção cinematográfica e envia a narração ou escolhe seguir sem voz. A produção começa depois dessas três etapas.

> Use @animacao-cel-3d para um vídeo de 30 segundos sobre por que sonhamos. Comece pelo roteiro e aguarde minha aprovação.

## Instalação da versão original no Codex

As instruções de instalação abaixo são do projeto original. Para o fluxo deste repositório, use a pasta [animacao-cel-3d](plugin/skills/animacao-cel-3d/) da branch `main`.

```sh
codex plugin marketplace add 99phx/estilo-zelva
codex plugin add animacao-cel-3d@estilo-zelva
```

Exemplo de pedido para uma nova conversa

> Use $animacao-cel-3d para planejar uma história real. Apresente primeiro o roteiro. Depois da aprovação, proponha três enquadramentos e aguarde minha escolha antes de pedir a narração.

## Gerar a cena sem serviços externos

Com Python 3.9+ e Blender 5.2 instalados, rode em uma pasta de trabalho. Se preciso, defina BLENDER com o caminho do executável. Escolha um destino novo.

```sh
git clone https://github.com/dilipap0215/SkillMD.git
cd SkillMD
python3 plugin/skills/animacao-cel-3d/scripts/laboratorio.py caramelo ../meu-caramelo
```

Abra `../meu-caramelo/cenas/Caramelo-V4.blend`. A cena é editável e silenciosa. Para adicionar atores em outro projeto, instale o `Farol-Elenco.zip` gerado na mesma entrega e escolha a biblioteca `elenco`. O modo `elenco` prepara só essa biblioteca. O modo `hibrido` gera também a cópia otimizada. O modo `suez` gera uma prova experimental em relevo. Os dois últimos usam Node.js e npm.

A skill inclui medições de 16.301 quadros de sete referências, marcações de rosto e articulações e um comparador para vídeos locais. Os estudos incluem dados e links. Os vídeos originais permanecem fora do pacote.

## Kit clássico

Os personagens são 3D, mas parecem desenhados: pele chapada, rosto 2D em camadas (olhos, pupilas, pálpebras,
sobrancelhas e bocas que trocam de expressão), traço preto, uma luz quente de borda dura num ambiente frio, câmera
sempre andando e legenda amarela. A atuação, as pegadas, a câmera e a montagem são escritas em Python. Depois de cada
correção, o mesmo comando gera a cena de novo. Não há gerador de vídeo em nenhuma etapa.

O pacote é uma skill completa: o método com os portões, o kit de código, as regras (cada uma com número, o caso em que
nasceu, a medida e a correção), os revisores e um curta inteiro como exemplo.

## O exemplo: "O vidro que não estilhaça"

O exemplo é um curta de 30 s com 2 personagens e 14 tomadas, em duas cenas: o químico que derruba um frasco que racha
e não solta um caco, e o teste com o martelo na frente do colega cético. Ele foi refeito do zero para comparar dois
modelos de IA na mesma tarefa, com o mesmo roteiro, os mesmos tempos e os mesmos prompts. Numa leitura cega A×B, com sete
critérios, este ganhou por 7,2 a 6,2. Ganhou em movimento, atuação, rosto, mãos, câmera e clareza.

O código, os dois personagens prontos e as camadas do rosto vêm no pacote. O exemplo roda sem nenhum custo.

## O que vem no pacote

| parte | o que é |
|---|---|
| `plugin/skills/animacao-cel-3d/SKILL.md` | o método: o fluxo em 10 fases com o portão de cada uma, as quatro revisões, o que nunca esquecer, custos e tempo |
| `references/` | as regras por tema: história, personagem, rosto, atuação, mãos e objetos, câmera e luz, cena, revisão, montagem, mais o molde do filme e os comandos de cada etapa |
| `agents/` | os revisores, prontos para colar num subagente ou numa conversa nova: revisor de animação, leitor cego, juiz de estilo e leitor A×B |
| `kit/` | 61 módulos Python para o Blender (personagem, movimento com mola exata e passe sem pulo, pegadas, rosto 2D, câmera, conferência automática, régua de suavidade, cenário, objetos, montagem), as ferramentas de medida, os prompts de elenco e o som sintetizado |
| `exemplos/vidro/` | o curta inteiro: motor, tomadas, cenário, objetos, montagem, os dois personagens (`dados/`) e a nota da comparação |
| `exemplos/objetos_sculta/` | três objetos de cena modelados por texto no Sculta (`.sculta` e `.glb`) e a comparação com os mesmos feitos no Blender |
| `plugin/agents/` | os mesmos revisores como subagentes do Claude Code |
| `adaptadores/` | instalação no Antigravity e empacotamento para o ChatGPT |

## Dependências do kit clássico

- **Blender 4.2 ou mais novo** (testado no 5.2), **Python 3.9+** com `numpy`, `pillow`, `opencv-python` e `scipy`, e
  **ffmpeg**.
- Para personagens novos, **um gerador de imagem** (folha de elenco e pose A) e **um serviço de imagem para 3D com rig
  automático**. O exemplo usou o Seedream e o Tripo: cerca de 61 créditos do Higgsfield para dois personagens. É a única
  parte paga, e o exemplo não precisa dela.
- Máquina: a preparação de uma cena de 15 s leva ~6 min a 25% sem a conferência longa. O render a 40% roda em 4
  Blenders ao mesmo tempo.

## Instalar

### Claude Code
```bash
claude plugin marketplace add 99phx/estilo-zelva
claude plugin install animacao-cel-3d@animacao-cel-3d
```
Dentro do Claude Code: `/plugin marketplace add 99phx/estilo-zelva` e `/plugin install animacao-cel-3d@animacao-cel-3d`.

### Só a skill (Claude Code, Claude.ai, qualquer agente que leia SKILL.md)
```bash
git clone https://github.com/99phx/estilo-zelva.git
```
Copie `plugin/skills/animacao-cel-3d/` para a sua pasta de skills (no Claude Code: `~/.claude/skills/`).

### Google Antigravity
```bash
bash adaptadores/antigravity/instalar.sh /caminho/do/seu/workspace      # Windows: adaptadores/antigravity/instalar.ps1
```

### ChatGPT
```bash
python3 adaptadores/chatgpt/empacotar.py      # gera dist/chatgpt/animacao-cel-3d.zip
```
Em **Skills → Create → Upload from your computer**, suba o zip. O ChatGPT planeja, escreve os prompts e revisa os quadros
que você envia; o Blender roda na sua máquina.

## Começar

```bash
python3 plugin/skills/animacao-cel-3d/scripts/novo_projeto.py ~/meu-curta --exemplo vidro,objetos_sculta
```

Depois peça ao agente: *"use a skill animacao-cel-3d e rode o exemplo do vidro"*. Ou peça: *"use a skill
animacao-cel-3d e vamos fazer um curta sobre…"*.

A regra do método é piloto primeiro: os primeiros 10–15 s passam pelos quatro portões e pelo "pode" de quem encomendou,
e só depois vem o resto.

## De onde vem o nível

Não é um gerador: é um método com portões.

1. **Uma ação por tomada**, no máximo dois personagens, história em ordem.
2. **Medir antes de olhar.** Toda pega, contato, borda de quadro e olhar é medido na preparação, antes do render.
3. **Quatro revisões por rodada:**
   - a conferência automática;
   - o revisor de animação;
   - a leitura cega, em que um agente sem contexto vê só as folhas e decide se a ação se entende sem som;
   - o juiz de estilo, contra a SUA referência.
4. **Todo achado vira regra numerada, na hora.** As regras deste pacote saíram de 537 achados de revisão em filmes reais.

## Limites honestos

- O kit veio de filmes reais, e alguns moldes ainda citam personagens deles. Os seus entram em `blender/elenco.json`.
- No exemplo, o cabelo do protagonista muda de forma conforme o ângulo. Foi o único critério em que ele perdeu na leitura
  A×B. Também ficou um defeito antigo: no fim da tomada 4, a mão direita entra na bancada.
- Não há voz: a narração do exemplo é só legenda.
- O Sculta (opcional, para objetos de cena) precisa do Node 18+; ele modela, mas não anima nem renderiza no estilo.
- Nenhum quadro de referência de estilo vem no pacote: cada um usa a sua.

## Licença

Veja `LICENSE`.
