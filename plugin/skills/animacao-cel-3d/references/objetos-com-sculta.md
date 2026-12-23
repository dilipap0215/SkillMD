# Objetos de cena com o Sculta

O Blender continua fazendo o personagem, a cena e o render. O que sai dele é a modelagem dos **objetos rígidos de
cena** (vidraria, ferramenta, frasco, caixa, móvel simples): em vez de empilhar cilindros por código, eles são
descritos em poucas linhas de texto no Sculta, saem como `.glb` estanque e entram no Blender já no estilo da casa
(`kit/blender/objeto_glb.py`). Exemplo pronto: `exemplos/objetos_sculta/` (três objetos do vidro, lado a lado com os
mesmos feitos no Blender).

## O que é e o que não é

O **Sculta** (antes chamado Forma, de `wrong-nebula/sculta` no GitHub, licença GPL-3.0) é um motor de modelagem 3D em
Rust puro, sem tela, feito para agentes de IA: uma linguagem de "cano" (`box(...) | bevel(...) | cut(...)`), uma
linha de comando, um servidor MCP e um pacote npm de 1,6 MB (`sculta-3d`). Ele substitui o Blender "sem cabeça" só na
modelagem, nas booleanas e na prévia de estúdio.

Ele **não faz** personagem, rig, animação, pele chapada nem traço. O mesmo autor tem o **BoneDry** (rig e animação
procedurais) e o **Jolteon** (render físico). Os dois foram avaliados em 10/12/2026 e ficaram de fora:
- não estão no npm: precisam do Rust instalado e de compilar o código do GitHub;
- o render do Jolteon é PBR: não tem a borda dura do cel nem o contorno de tinta;
- o rig do BoneDry é o dele, procedural: não lê os nossos personagens com o rosto em camadas.

As ideias do BoneDry que serviam viraram código no nosso kit (a mola exata e a inércia quíntica, em
`kit/blender/mola_exata.py`; ver `atuacao-e-olhar.md`, regras 538–541 e 546–548).

## Instalar (uma vez)

Para objetos novos, use Node e npm com o arquivo de versões e integridade incluído. Os três objetos prontos dispensam essa etapa. Prepare uma pasta nova com `python3 SKILL_DIR/scripts/laboratorio.py suez PASTA --preparar`. Entre nessa pasta. Se a instalação local da dependência for autorizada, rode:

```bash
npm ci --prefix ferramentas --ignore-scripts --no-fund --no-audit
SCULTA="$PWD/ferramentas/node_modules/.bin/sculta"
"$SCULTA" spec
```

## Do texto ao filme

1. **Escreva o objeto** num `.sculta`, em metros, com Z para cima. Cada parte com um material de nome curto
   (`mat("vidro", ...)`, `mat("rolha", ...)`): esse nome é a chave das cores no Blender.
   ```
   units("m")
   vidro = revolve([(0,0),(0.026,0),(0.026,0.070),(0.018,0.084),(0.011,0.091),(0.011,0.102),(0,0.102)], segs=48) | mat("vidro", color=(0.66,0.38,0.16), alpha=0.78) | smooth(40)
   rolha = cone(0.0115, 0.0132, 0.018, z0=0.099) | bevel(top_rim, 0.002) | mat("rolha", color=(0.35,0.29,0.31))
   ```
2. **Gere o `.glb` e a prévia de quatro vistas**, e olhe a prévia antes de ir ao Blender (0,1–0,2 s por objeto):
   ```bash
   "$SCULTA" eval --strict --scene --out objetos/reagente.glb --render objetos/reagente.png objetos/reagente.sculta
   ```
   `--strict` recusa malha aberta ou booleana suja; `--scene` exporta todas as partes (sem ele, só a última).
3. **Traga para a cena** na função `objetos` do grupo:
   ```python
   import objeto_glb as OG
   r = OG.importar(os.path.join(AQUI, "objetos", "reagente.glb"), col, "reagente",
                   cores={"vidro": ("vidro", "#a8622a", 0.78), "rolha": ("#5a4a50", "#c8a07a")})
   r["pai"].location = (x, y, z)            # a origem do pai fica na base do objeto
   ```
   Em `cores`, cada material vira o chapado da casa, `(sombra, luz)`, ou o vidro transparente,
   `("vidro", cor, alfa)`. Material sem entrada usa a cor-base do `.glb`. O traço (Freestyle) pega o objeto como
   qualquer outro, e `OO.mostrar` e o `por_quadro` funcionam com o pai.
4. **Compare** com o que havia (`comparar_objetos.py` faz isso para os três do exemplo) e siga o fluxo de sempre:
   o objeto que a mão segura continua seguindo a mão medida (`maos-e-objetos.md`).

Medido em 10/12/2026 (Mac M-series): `spec` em 0,29 s com 68 MB; cada objeto em 0,12–0,14 s; a cena de comparação
(seis objetos, importação e render a 1600 × 1100) em 3,4 s no Blender.

## O que ficou melhor

- **Silhueta**: o frasco âmbar sai com ombro arredondado (perfil de revolução), em vez dos três degraus de
  cilindro do kit. Na prévia de 4 vistas a diferença aparece antes de abrir o Blender.
- **Chanfro**: a cabeça do martelo tem a quina quebrada; com o traço, a forma lê como ferro forjado e não como caixa.
- **Casca de verdade**: o balão sai oco, com gargalo aberto (`shell(..., open_top=true)`), pronto para ter líquido
  ou película dentro.

## Regras (rodada dos objetos, 10/12/2026)

- **542. Objeto rígido de cena se modela no Sculta, não empilhando cilindros no Blender.** · *Por quê:* o frasco de
  reagente do vidro eram cinco cilindros, e o ombro lia como degraus. · *Corrigir:* perfil de revolução no `.sculta`,
  `.glb` com `--strict --scene`, e `objeto_glb.importar` com as cores da casa. Personagem, pano e o que dobra continuam
  no Blender.
- **543. `cone` e `cyl` do Sculta nascem centrados na altura.** · *Por quê:* o cabo do martelo (0,29 m) ficou de
  −0,145 a +0,145, e a cabeça em 0,30 flutuava solta. · *Corrigir:* `| align_z0(0)` (ou `z0=` na primitiva) e o cabo
  1 cm mais comprido que o encaixe, para entrar na cabeça.
- **544. `loft` de quatro pontos com `subsurf` vira fuso.** · *Por quê:* o cabo retangular afinou até virar ponta nas
  duas pontas. · *Corrigir:* cabo cônico (`cone(r0, r1, h) | scale(1, 0.72, 1)`) e chanfro só na ponta de baixo.
- **545. Vidro com casca tem duas faces: metade do alfa.** · *Por quê:* o balão com `shell` e alfa 0,30 cobria o
  dobro do balão do kit (a luz atravessa a face de fora e a de dentro). · *Corrigir:* alfa 0,15 em `cores`.

Notas da linguagem (versão 0.4.6): não há soma de listas (`[a] + lista`), então gere os pontos do perfil com Python e
cole; `bevel(..., segs=2)` só vale em prisma e borda (fora disso vira chanfro de 1 segmento, e ele avisa).
