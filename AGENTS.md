# Animação cel 3D em código: instruções para agentes

Este repositório ensina a fazer curtas verticais de desenho animado de cel em 3D, feitos só por código no Blender, com
qualquer personagem. Vale para qualquer agente que leia `AGENTS.md` (Antigravity, Codex, Cursor e outros).

## Quando o usuário trouxer um tema

Use a versão atual de `main` em `dilipap0215/SkillMD` e siga [Do tema ao vídeo](plugin/skills/animacao-cel-3d/SKILL.md#do-tema-ao-vídeo). Se o repositório estiver indisponível, avise antes de recorrer a qualquer alternativa. Não use a cópia instalada internamente.

Primeiro apresente o roteiro e aguarde aprovação. Depois pergunte sobre a direção cinematográfica e aguarde a escolha. Só então peça a gravação da narração ou a confirmação de que será sem voz. Espere pelo áudio prometido. Comece a produção, inclusive um teste ou piloto, somente após essas decisões.

## Projetos com referência visual ou biblioteca Farol

Comece por `plugin/skills/animacao-cel-3d/SKILL.md`. Para uma nova história,
consulte `references/direcao-de-curtas.md` dentro da skill. Para Caramelo, Farol,
Suez e o teste híbrido, siga `references/laboratorio.md`. Esses exemplos usam
`scripts/laboratorio.py` e um destino novo. O teste só com Sculta usa relevo
e dispensa Blender. Compare com a referência original e registre as limitações
da versão antes de multiplicar os planos.

## Como usar o kit clássico
1. Leia a skill: `plugin/skills/animacao-cel-3d/SKILL.md`. Ela traz o fluxo em fases, o portão de cada fase, as quatro
   revisões e o que nunca esquecer.
2. Antes de mexer no código de uma fase, leia as regras do tema em `plugin/skills/animacao-cel-3d/references/`.
3. Um projeto novo nasce com `python3 plugin/skills/animacao-cel-3d/scripts/novo_projeto.py <pasta> [--exemplo vidro]`.
4. Para escrever um filme novo, siga `references/molde-do-filme.md` a partir do exemplo `exemplos/vidro/`.

## Regras de ouro
- Uma ação por tomada, no máximo dois personagens, história em ordem, piloto de 10–15 s primeiro.
- Medir antes de olhar: linhas `[medir]` da preparação, `ferramentas/conferir_camera.py`, `ferramentas/rosto_ang.py`.
- O objeto na mão segue a mão medida, preso ao osso, nunca animado à parte.
- O inserto fica do mesmo lado do eixo do plano anterior.
- Depois de renderizar, rode os revisores de `agents/`: o revisor de animação, o leitor cego e o juiz de estilo. Cada um
  roda numa conversa nova, sem contexto. A leitura cega decide se a ação se entende sem som.
- Nunca renderize uma pasta que um revisor está lendo. A preparação e os quadros têm de ser do mesmo momento.
- Todo achado vira regra numerada em `regras/catalogo.md` do projeto, na hora.
- O elenco é inventado: nunca uma pessoa viva sem consentimento. Sem marca real nos prompts. Nada pago sem quem
  encomendou saber o custo. Nada de voz sintética.
