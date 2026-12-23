# O fluxo, comando por comando

Para um tema novo, siga [Do tema ao vídeo](../SKILL.md#do-tema-ao-vídeo). Apresente o roteiro e aguarde aprovação. Depois, pergunte sobre a direção cinematográfica e aguarde a escolha. Em seguida, peça a gravação ou a decisão de seguir sem voz. Aguarde o áudio prometido antes de produzir qualquer cena.

Todos os comandos rodam de dentro da pasta do projeto criada pelo `novo_projeto.py`. `blender` é o executável do Blender
(no macOS: `/Applications/Blender.app/Contents/MacOS/Blender`; defina `BLENDER` se não estiver no PATH).

## 0. Projeto
```bash
python3 <SKILL_DIR>/scripts/novo_projeto.py ~/meu-curta          # --exemplo vidro traz o curta pronto
cd ~/meu-curta
```

## 1. História e plano (references/historia-e-plano.md)
- Premissa, batidas em ordem, checagem de fatos (se for verdadeira), narração e legenda, plano de tomadas.
- `cp blender/opus_linha.py blender/<filme>_linha.py` (do exemplo; ou o molde antigo `testes_linha.py`) e escreva os grupos, as tomadas, as legendas e os sons.

## 2. Personagens (references/personagem.md)
```bash
# folha de elenco e pose A: gere com os prompts de prompts/01_elenco.md e prompts/02_pose_A.md
python3 ferramentas/recortar_elenco.py elenco/folha.png elenco/ nome1 nome2
# imagem para 3D (serviço externo) → GLB; reduzir e girar
bash ferramentas/elenco_tripo.sh nome1 modelo.glb
# rig automático (serviço externo) → GLB com rig; mãos
bash ferramentas/elenco_maos.sh nome1 modelo_rig.glb
# rig próprio, desenho projetado na textura, pesos, amplitude
bash ferramentas/elenco_base.sh nome1 elenco/apose_nome1.png
# textura chapada (e a nuca, se escura)
python3 ferramentas/chapar_textura.py nome1 --pele "#e98b96"
```
Registre em `blender/elenco.json`: `{"nome1": ["base_anim/nome1.blend", 1.72]}`.

## 3. Rosto (references/rosto.md)
```bash
cd blender
blender --factory-startup -b -P rosto_base.py -- nome1
# marque olhos, sobrancelhas, boca e pele em rosto_expressoes.MARCAS["nome1"]
python3 rosto_expressoes.py nome1      # olhe rosto/nome1_conferir.png
```

## 4. Cenário e cena (references/cena-no-blender.md e molde-do-filme.md)
```bash
cp opus_cenario.py <filme>_cenario.py   # do exemplo do vidro (--exemplo vidro)
cp opus_objetos.py <filme>_objetos.py
cp opus_filme.py <filme>_filme.py       # troque o elenco, os grupos, os roteiros e as câmeras
SEM_REVISAO=1 blender --factory-startup -b -P <filme>_filme.py -- g01 preparar 40 > ../logs_g01.txt 2>&1
```

## 5-7. Mãos, atuação, câmera (references/maos-e-objetos.md, atuacao-e-olhar.md, camera-e-luz.md)
```bash
PONTOS="maos,cabecas,cotovelos,<objeto>" PONTOS_TRECHO="0,<N>" \
  blender --factory-startup -b -P <filme>_filme.py -- g01 preparar 50 > ../prep_g01.txt 2>&1
grep "\[medir\]\|AVISO\|\[revisao\]\|Traceback" ../prep_g01.txt
python3 ../ferramentas/rosto_ang.py render_tripo/opus/g01 <ator>
python3 ../ferramentas/conferir_camera.py render_tripo/opus/g01 "<ator>:cabeca:dentro:0.10:0-<N>" \
  "<ator>:mao.D:dentro:0.08:0-<N>"
SAIDA_RENDER=/tmp/teste blender --factory-startup -b -P <filme>_filme.py -- g01 render 40,80,120 50
```
(A pasta de saída do molde do vidro é `render_tripo/opus/<grupo>`; mude `SAIDA` no seu `<filme>_filme.py` se quiser outra.)

## 8. Render e revisão (references/revisao.md e agents/)
```bash
# Use uma nova pasta de saída para cada versão e preserve os quadros anteriores.
blender --factory-startup -b -P <filme>_filme.py -- g01 render 0:<N> 50
```
Folhas da leitura cega (1 quadro a cada 6, sem legenda, 540 px), revisor e leitura cega em paralelo, juiz de estilo,
regras novas em `regras/catalogo.md`, correção, de novo.

## 9. Montagem (references/montagem-e-som.md)
```bash
ffmpeg -y -framerate 24 -start_number 0 -i render_tripo/opus/g01/q%03d.png -c:v libx264 -pix_fmt yuv420p \
  previas/g01_v1.mp4
cp opus_montar.py <filme>_montar.py     # legenda, desfoque, feixes, efeitos, som, vídeo final
```
