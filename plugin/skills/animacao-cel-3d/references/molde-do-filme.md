# O molde do filme: como se escreve uma história nova

O exemplo `exemplos/vidro/` é um filme inteiro escrito neste molde, com 2 cenas de 360 quadros, 14 tomadas e 2
personagens. Para fazer o seu, copie os arquivos `opus_*`, troque os nomes e reescreva cena por cena. Este guia mostra
o que vai em cada arquivo e as peças do exemplo que valem para qualquer história.

## 1. Os arquivos

| arquivo do exemplo | o seu | o que tem |
|---|---|---|
| `opus_linha.py` | `<filme>_linha.py` | as cenas, as tomadas, as legendas, os sons e o acabamento por quadro |
| `opus_cenario.py` | `<filme>_cenario.py` | o lugar, construído por código, com as marcas no chão |
| `opus_objetos.py` | `<filme>_objetos.py` | os objetos de cena (dois tons, traço, pivô onde a mão pega) |
| `opus_filme.py` | `<filme>_filme.py` | o motor: encenação, câmera, objetos por quadro, medidas e render |
| `opus_montar.py` | `<filme>_montar.py` | junta as cenas, aplica o acabamento e mixa o som |
| `opus_render.sh` | igual | o render de uma cena em 4 Blenders paralelos |
| `opus_previa.py` | igual | o cenário com os personagens parados nas marcas (o portão da fase 5) |

Os personagens se registram em `blender/elenco.json`: `{"edouard": ["base_anim/edouard.blend", 1.82]}`. O exemplo usa
os nomes `opus_edouard` e `opus_henri`, que já estão no `personagem.py`.

## 2. A linha (`<filme>_linha.py`)

```python
FILME = {"grupos": ["cena1", "cena2"], "titulo": "..."}
GRUPOS = {
    "cena1": {
        "n": 360,                                    # quadros da cena (24 q/s)
        "cenario": ("laboratorio", {"hora": "tarde"}),  # função de <filme>_cenario.py e os argumentos
        "tomadas": [("T1 geral: ele anota e esbarra no frasco", 0, 56, 1), ...],   # (nome, de, até, número)
        "legendas": [(0, 24, "Um dia, Bénédictus"), ...],                          # (de, até, texto)
        "sons": [("sala", 0, 360), ("esbarra", 38), ...],                          # (tipo, quadro) ou (tipo, de, até)
        "borrao": {354: 16, 355: 42, ...},           # px de borrão do chicote por quadro (a passagem para a próxima cena)
        "desfoque": [(56, 84, "fundo", 14), ...],    # (de, até, modo, raio em px a 1080): usa as máscaras
        "feixes": [(0, 56, 0.13), ...],              # raios de sol 2D na poeira: (de, até, força 0..0,2)
    },
}
```

Regras da linha: uma ação por tomada; tomadas de 1,5 a 4 s; cada legenda cabe na tomada em que aparece; os sons caem no
quadro do contato (esbarrão, pega, pouso, golpe), medido na preparação, não chutado.

## 3. O cenário (`<filme>_cenario.py`)

Cada cenário é uma função `nome(cena, pct, **kw)` que devolve `(col, pers, cam, info)`:
- `col` é a coleção do cenário e `pers` a dos personagens. A tinta (o traço do Freestyle) trata as duas de jeitos
  diferentes.
- `cam` é a câmera.
- `info` traz as `marcas` (onde cada personagem fica, a altura da bancada…) e os `limites` (paredes, para a câmera não
  atravessar).

O exemplo tem uma luz de sol pêssego entrando por uma janela 3×3, num ambiente azul, com variantes `tarde` e `dourada`.
Teste com `opus_previa.py` antes de escrever qualquer movimento.

## 4. Os objetos (`<filme>_objetos.py`)

- Cada objeto tem dois tons (luz e sombra) e traço.
- O objeto tem um pivô no lugar onde a mão pega (o gargalo do frasco, o furo do cabo do martelo).
- O objeto que importa na tomada é o "herói". Ele leva o contorno grosso do personagem (6 px; `_tinta_heroi`).
- `OO.mostrar(obj, sim)` liga e desliga o objeto por quadro, e `OO.virar_para` aponta um objeto para um ponto.
- (1.1) Objeto rígido (vidraria, ferramenta, frasco, caixa) se modela no Sculta, por texto, e entra com
  `objeto_glb.importar(...)` já no chapado da casa: `objetos-com-sculta.md` e o exemplo `exemplos/objetos_sculta/`
  (regra 542). O pivô da pega continua sendo um vazio seu, filho do pai que o `importar` devolve.

## 5. O motor (`<filme>_filme.py`)

Cada cena é uma entrada em `ESPEC`:

```python
ESPEC = {"cena1": {"elenco": ["edouard"], "objetos": cena1_objetos, "roteiro": cena1_roteiro,
                   "camera": cena1_camera, "por_quadro": cena1_por_quadro, "foco": cena1_foco,
                   "heroi": cena1_heroi, "medir": cena1_medir, "pre_medir": _medidas_cena1}}
```

### roteiro(cmv, ctx): a encenação
1. **Registre as poses-chave** com o corpo inteiro: nada de "parado" no meio da ação de um braço.
   - `PGd.registrar(nome, juntas=..., maos={"E": {"pega": "aberta"}}, alcance={"E": {"local": [...]}})`
   - `PGd.registrar_ponto(pers, marca, rumo, nome, "D", ponto, pega="pinca")` põe a mão num ponto do mundo.
   - `PGd.registrar_duas_pincas(...)` segura um objeto pelas duas bordas.
   - `PGd.registrar_agachado(...)` agacha, com a raiz descendo.
   - As pegadas têm nome: `pinca`, `punho`, `cilindro`, `apoio`, `aponta`, `aberta`, `relaxada`.
2. **Ponha os atores nas marcas:** `ae = cmv.ator(pers, marca, rumo=0.0)`.
3. **Escreva as chaves:** `ae.chave(q, "pose", dur=12)`. Nos contatos use `antecipa=False, mola=False, atraso=False`
   (regra 515). Um braço que sobe mais de 25° antecipa por padrão.
4. **Pare a respiração e a troca de peso nos contatos:** `ae.sem_vida(de, ate)`. Sem isso, a mão escorrega de 2 a 7 cm
   e o objeto pula (regra 370).
5. **Olhar:** `ae.olhar(q, alvo, cruza=8, tronco=True)`. O alvo pode ser outro ator, um ponto ou uma função do quadro
   (o objeto que se move).
6. **Rosto:** `expressao(ae, q, ate=..., sobrancelha="contente", boca="sorriso", palpebra="aberta", olhar=(0, 14))`.
   Use só os nomes de camada que o personagem tem (`rosto/<nome>_camadas.json`). Um nome que não existe cai na boca do
   desenho (regra 498).
7. **Andar e virar:** `ae.andar_ate(...)` e `ae.virar(q, rumo, quadros=14)`.

### pre_medir(ctx, quadros): os lugares saem das poses
Depois da primeira passada, meça onde a mão realmente chegou e ponha o objeto ali: onde ela esbarra, pega, pousa. O
motor prepara de novo com esses lugares. É isso que faz o objeto seguir a mão, em vez de a mão correr atrás do objeto.

### camera(cmv, quadros, at, ctx): uma câmera por tomada, medida
- `pl = CP.Plano(cmv, quadros, limites=...)` e `pl.tomada(a, b, "unico"|"dois", [atores], tamanho="close", lente=...)`
  registram o que a conferência deve medir (cabeça cortada, borda, eixo).
- `CV.trilha(cams, a, b, [pos0, pos1], [olha0, olha1], lente=..., lente_fim=...)` faz a câmera andar dentro da tomada:
  ela nunca fica parada.
- `CV.balanco(cams, 0, N, graus=0.3, cm=1.0)` dá o balanço leve de câmera na mão.
- `_tremor(cams, q_golpe, q_golpe + 8)` é o tremor do impacto, e `_chicote(cams, a, b, graus)` a passagem para a próxima
  cena.
- Para closes, mire a partir da cabeça medida: `_cabeca(ctx, nome, q)` e `_frente(ctx, nome, q)`.
- **Inserto do mesmo lado do eixo do plano anterior** (regra 508). Mudou a câmera ou a lente? Confira de novo os
  contatos perto da câmera e quem entra pela borda (regras 509, 511, 516).

### por_quadro(q, ctx, at): o que muda em cada quadro
- Objeto na mão: a matriz vem do osso da mão (`PGd.osso_mundo`, `PGd.pinca_mundo`, `PGd.furo_punho`), nunca de uma
  animação à parte.
- Trincas, estrelas e gotas aparecem por quadro (`hide_render`).
- Quem entraria pela borda de um inserto sai do render naquele trecho. `visible_camera = False` não basta, porque o
  traço desenha o contorno.
- A bandeira de sombra (um plano que só faz sombra) liga só no inserto que precisa dela (regra 531).

### foco, heroi, medir
- `foco(q, ctx)`: os objetos nítidos daquele quadro (a máscara do desfoque).
- `heroi(ctx)`: os objetos que levam o contorno grosso.
- `medir(ctx, at)`: imprime as linhas `[medir]` (pele dentro do objeto, distância da mão ao alvo, ângulo do cabo). Use
  `_pele_dentro(malha, obj)` para contar os vértices da pele dentro da caixa de um objeto.

## 6. Os modos

```bash
blender --factory-startup -b -P <filme>_filme.py -- <cena> preparar 40      # poses, câmera, medidas e conferência
blender --factory-startup -b -P <filme>_filme.py -- <cena> render 0:120 40  # quadros (ou "40,80,120")
blender --factory-startup -b -P <filme>_filme.py -- <cena> mascara 0:360 40 # máscaras do desfoque (só as faixas)
blender --factory-startup -b -P <filme>_filme.py -- <cena> luz 0:360 40     # onde bate o sol (o filete na borda)
```

Variáveis de depuração do exemplo:
- `SEM_REVISAO=1` prepara sem a conferência longa.
- `SO_POSES=1` imprime os ângulos dos braços de cada chave.
- `CAM_FIXA="x,y,z;x,y,z;lente"` fixa uma câmera para testar.
- `SAIDA_RENDER=<pasta>` renderiza fora da pasta do filme.
- `POLEGAR_TESTE="f,l,g;f;f"` troca só o polegar, para comparar candidatos no próprio plano.
- `ANIM_NOVA=1` (só no exemplo do vidro): liga a transição quíntica longa, o acompanhamento por mola exata e o passe
  sem pulo, que o exemplo deixa desligados para reproduzir o filme de 1.0.

No seu filme, os três já vêm ligados no `movimento.py` (`MV.TRANSICAO = "quintica"`, `MV.ACOMPANHAMENTO = True`,
`MV.SEM_PULO = True`; regras 538–541 e 546–548 em `atuacao-e-olhar.md`). Desligue um deles só para comparar, e nunca no meio de
um filme: a mesma chave dá outro movimento.

## 7. Peças do exemplo que valem para qualquer história

| peça (em `opus_filme.py`) | para quê |
|---|---|
| `_golpe_nivelado` | ferramenta de cabo que bate com o cabo nivelado: um otimizador dos 7 ângulos do braço que mira a face da ferramenta no alvo, com o cabo deitado e o punho acima de uma altura (regra 510) |
| `_troca_braco` | junta numa chave um braço que faz uma coisa e o outro que faz outra |
| `_polegar_no_cabo` | o polegar deitado por baixo do cabo: o único que leu "punho fechado" vendo pelas costas da mão (regras 518, 522) |
| `_tremor`, `_chicote` | o tremor do impacto e a passagem de chicote entre cenas |
| `_pele_dentro` | conta a pele dentro de um objeto, a medida de toda mão que encosta em algo |
| `_cabeca`, `_frente` | mira de close a partir da cabeça medida |
| `opus_bancada_polegar.py` | a bancada: testa uma pegada fora da cena, com a mão sozinha |

## 8. A montagem (`<filme>_montar.py`)

Ela usa as peças de `testes_montar.py`:
- a legenda Futura Bold amarela com contorno, sombra dura e um pulinho, a 80% da altura;
- o desfoque de profundidade pela máscara;
- o borrão do chicote, o filete na borda da luz, o brilho das luzes e o grão.

O exemplo acrescenta os feixes de luz 2D e os sons da história, sintetizados em `som.py`, sem banco de sons nem voz.
A mixagem sai em −16 LUFS e −1,5 dBTP. A saída fica em `../video/`.

## 9. O caminho de uma cena nova, em ordem

1. Escreva as tomadas na linha.
2. Faça o cenário e rode a prévia com os personagens nas marcas.
3. Registre as poses e as chaves, e rode `SEM_REVISAO=1 ... preparar`. Leia os `[medir]` e os `AVISO`, e passe a
   régua de suavidade: `python3 medir_suavidade.py render_tripo/<pasta>/<cena>/quadros.json`. Fora de contato, a
   meta é zero pulo e zero tremida; pulo em contato pode ser de propósito, mas tem de ter motivo escrito.
4. Escreva o `pre_medir` e ponha os objetos nos lugares medidos. Prepare de novo.
5. Faça as câmeras. Renderize 3 a 5 quadros de teste com `SAIDA_RENDER`.
6. Rode a preparação completa (com a conferência) e o render a 40–50%.
7. Passe pelos quatro portões (`references/revisao.md`), corrija, registre as regras e repita.
