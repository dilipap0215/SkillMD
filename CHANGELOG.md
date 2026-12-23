# Mudanças

## Alterações neste repositório

- Novos vídeos passam pela aprovação do roteiro, pela escolha da direção cinematográfica e pela confirmação da narração antes da produção. O checklist gerado em `PROJETO.md` registra cada decisão.

## 1.2.0 (14/12/2026)

- Plugin do Codex com a mesma skill do Claude Code. Mantidos os adaptadores e o exemplo do Vidro.
- Laboratório Farol e Caramelo com quatro atores, cavalo, 23 poses, 12 expressões, oito gestos, extensão opcional do Blender, 26 planos editáveis e conferência da remada.
- Duas aplicações do Sculta. Redução seletiva de geometria da V4 e abertura experimental de Suez em relevo.
- Direção de câmera, roteiro e análise de sete fontes. CSVs de movimento, cor, poses e comparação de desempenho. Novo comando de decupagem local.
- O arquivo de poses inclui os apoios individuais e a pose Remar. Os geradores escrevem em pastas novas.

## 1.1.0 (10/12/2026)
- **Movimento liso** (`kit/blender/movimento.py`, `mola_exata.py`; regras 538–541 e 546–548 em `atuacao-e-olhar.md`), ligado por
  padrão nos filmes novos:
  - a curva de cada transição escolhida pela duração: quíntica a partir de 14 quadros, smoothstep abaixo (a quíntica
    em gesto curto dá mais tranco por quadro; medido); pernas sempre na smoothstep; a chave com mola continua com a
    `_mola` de 1.0 (chega em 65% e passa 5%);
  - a antecipação que desce e volta antes do gesto, terminando parada no quadro em que ele começa (a de 1.0 voltava a
    zero num quadro só);
  - a correção do refinador espalhada num sino liso em vez de um triângulo;
  - o acompanhamento por mola resolvida pela fórmula exata (o mesmo resultado em qualquer fps): arrasto e
    passa-e-assenta só quando a junta acelera ou freia, fora do braço em contato;
  - o passe sem pulo: inércia quíntica onde uma junta ainda pula num quadro (o olhar que troca de alvo), com
    detecção na série original, trava e teto;
  - o movimento vibrado de propósito (riso, aceno, fala) fica fora da mola e do passe sem pulo.
- Testado no curta do vidro com `ANIM_NOVA=1`: conferência completa sem piora (pulo de junta 2 → 0 no acidente),
  tremidas 16 → 0, passa-do-ponto no nível de 1.0, e o revisor de animação aprovou o movimento novo como padrão em
  duas passadas (regras 538–550; os quatro defeitos baixos que ele deixou estão na 550).
- **Régua de suavidade** (`kit/blender/medir_suavidade.py`): pulos, trancos, tremidas e solavanco por junta, sem
  Blender; com dois arquivos, compara antes e depois. Entrou no ciclo de revisão e no molde do filme.
- **Objetos de cena no Sculta** (`references/objetos-com-sculta.md`, `kit/blender/objeto_glb.py`,
  `exemplos/objetos_sculta/`; regras 542–545): o objeto rígido é descrito em texto, sai como `.glb` estanque em ~0,1 s
  e entra no Blender no chapado da casa. O BoneDry e o Jolteon (do mesmo autor) foram avaliados e ficaram de fora.
- O exemplo do vidro continua reproduzindo o filme de 1.0 quadro a quadro; `ANIM_NOVA=1` liga o movimento novo nele.
- **Correção:** o exemplo da 1.0 não trazia as texturas chapadas dos dois personagens, e o render pelo pacote saía com
  a textura do gerador (pele pêssego, rubor em disco). Elas agora vão em `exemplos/vidro/dados/base_anim/desenho/`, e o
  `textura_chapada.py` avisa quando a chapada falta (regra 549).
- `novo_projeto.py --exemplo` aceita vários exemplos separados por vírgula.

## 1.0.0 (09/12/2026)
- Primeira versão: uma skill completa (`animacao-cel-3d`) no formato SKILL.md, com:
  - o fluxo em 10 fases e o portão de cada uma;
  - as quatro revisões e o que nunca esquecer;
  - os custos e o tempo medidos.
- O exemplo "O vidro que não estilhaça" (30 s, 2 personagens, 14 tomadas) roda do zero, com os dois personagens prontos.
  Ele ganhou de outro modelo numa leitura cega A×B, por 7,2 a 6,2.
- Regras por tema destiladas de 537 achados de revisão, com as regras 462–537 da rodada do vidro (inserto do mesmo lado
  do eixo, golpe com o cabo nivelado, polegar no cabo, mão que paira antes de apoiar, bandeira de sombra, tom da pele no
  punho…).
- O molde do filme (`references/molde-do-filme.md`) e o leitor A×B (`agents/leitor-ab.md`).
- Adaptadores para o Claude Code, o Google Antigravity e o ChatGPT.
