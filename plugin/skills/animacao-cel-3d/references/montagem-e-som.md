# Montagem e som: regras medidas

Para que serve: juntar os grupos renderizados num vídeo vertical 1080×1920 a 24 q/s, com acabamento por quadro,
legenda, cartelas, transições, som e loudness, e montar a prévia. Leia antes de escrever a linha do tempo (tomadas,
legendas e sons de cada grupo), antes de cada montagem e quando a prévia parecer amadora na passagem, na legenda ou no
som. Moldes em `kit/blender/`: `testes_montar.py` (estilo da referência: filete, desfoque, chicote, brilho, grão, legenda
amarela) e `levi_montar.py` (filme longo: cartela de lugar, preto final, ganho fixo). Câmera e luz: `camera-e-luz.md`.

## 1. Linha do tempo e ritmo

- **M1. Escreva a linha do tempo por grupo, em quadros do grupo.** · *Por quê:* cada cena é preparada e renderizada
  sozinha; contar quadros globais à mão desalinha legenda e som quando um grupo muda de tamanho. · *Medir:* a montagem
  calcula o início global de cada grupo (`levi_montar.linha_do_tempo`) e confere a velocidade das legendas
  (`conferir_legendas`). · *Corrigir:* por grupo, `n`, `uso` (o trecho que entra no filme; antes dele fica o embalo: quem
  já vem andando, a porta que já abriu), `tomadas` [(nome, a, b, k)], `legendas` [(a, b, texto)], `sons` [(tipo, a[, b])],
  `borrao` {q: px}, `desfoque` [(a, b, modo, raio)] e `cartelas` (molde `testes_linha.py`).
- **M2. Corte no ritmo da referência.** · *Por quê:* plano longo e parado cansa; plano curto sem motivo parece erro. ·
  *Medir:* 38 planos em 85 s: mediana 1,5 s, média 2,3 s; 10% abaixo de 0,35 s (reação, flash) e 10% acima de 5 s (câmera
  andando que revela); uma ação nova a cada ~1 s; movimento em ≥ 95% dos quadros. · *Corrigir:* divida o plano longo em
  tomadas; plano curto só para reação ou revelação.
- **M3. Cada oração tem um plano que a mostra.** · *Por quê:* narração sem imagem fica no ar. · *Medir:* ~3,5 palavras
  por segundo com respiro (10 s ≈ 20-22 palavras; 60 s ≈ 200); cada oração com sujeito, expressão, ação e movimento de
  câmera. · *Corrigir:* reescreva a frase que não dá para encenar; frase sem imagem própria ganha ao menos um som.
- **M4. Abra já com imagem em movimento.** · *Por quê:* meio segundo de preto no começo "parece que não carregou" no feed;
  olhar que começa no quadro 0 dá um tique de cabeça. · *Medir:* o primeiro quadro tem imagem e alguém já se mexe. ·
  *Corrigir:* embalo antes do `uso`; o primeiro olhar começa antes do quadro 0.
- **M5. O que precisa ser lido ganha tempo limpo antes do corte.** · *Por quê:* selo, letreiro ou objeto revelado que some
  no corte não lê. · *Medir:* resultado para ler ~10 quadros limpos antes do corte; o revelado ~20 quadros sozinho,
  contados da última ponta da mão fora do quadro. · *Corrigir:* comece a ação mais cedo ou corte mais tarde; a ação de um
  plano acontece dentro dele e o gesto começa depois do corte que o mostra.

## 2. Ordem dos efeitos por quadro

Sempre nesta ordem (`testes_montar.legendar`), sobre o quadro cru de cada grupo:

1. **Filete** na borda da mancha de luz: `filete(arr, luz)`, pela máscara `luz/lNNN.png`; cor (224, 96, 62), 5 px a
   1080, força 0,85; não pinta por cima de traço.
2. **Desfoque de profundidade**: `desfoque(arr, mascara, modo, raio)`; "fundo" dilata a máscara 7 px e borra fora dela
   sem vazar a cor de quem está na frente; "frente" dilata 13 px e espalha por cima do fundo.
3. **Borrão do chicote**: `borrao_vertical(arr, px)`, um filtro contínuo (`cv2.blur(arr, (1, n))`).
4. **Brilho** das luzes: `brilho(arr, limiar=0.78, raio=40, forca=0.35)`, pela luminância, somado em modo tela.
5. **Tom da hora**, se houver (entardecer: o azul cai até 26%, o vermelho sobe 5%, 10% de laranja por cima;
   `levi_montar._entardecer`, em rampa suave).
6. **Grão**: `grao(arr, q, sigma=3.0)`, semente pelo número global do quadro.
7. **Legenda e cartelas**, por último.

- **M6. Não mude a ordem.** · *Por quê:* o filete precisa da máscara alinhada ao quadro cru; brilho antes do desfoque borra
  duas vezes; grão por cima da legenda suja a letra. · *Medir:* um quadro de cada modo de desfoque e um do chicote, a 100%.
  · *Corrigir:* refaça a montagem inteira na ordem acima.
- **M7. Máscara da mesma preparação e do mesmo tamanho do quadro.** · *Por quê:* máscara velha ou de outro tamanho
  desloca o filete e o foco. · *Medir:* tamanho igual ao quadro (a de luz se redimensiona com `INTER_NEAREST`); o render
  `mascara` só cobre os quadros das faixas `desfoque`. · *Corrigir:* preparou de novo, renderize de novo as máscaras
  (`mascara 0:N 100` e `luz 0:N 100` no mesmo motor).

## 3. Legenda

- **M8. Legenda no estilo da referência.** · *Por quê:* é o que mais denuncia outro estilo (caixa escura e letra comum
  foram a maior diferença apontada pelo juiz). · *Medir:* lado a lado com um quadro legendado da referência. ·
  *Corrigir:* `testes_montar.legenda`: Futura Bold (`Futura.ttc`, índice 2: geométrica, "a" de um andar), caixa alta de
  ~45 px a 1080 (corpo 0,037 × altura do quadro), amarela (214, 190, 20), contorno escuro (26, 20, 10) de ~4 px, sombra
  dura sem desfoque (18, 14, 8) de ~4-5 px para baixo e para a direita, letras a -3% do corpo, espaço entre palavras de
  0,22 do corpo, centrada a 80% da altura (o amarelo da referência vai de 79% a 82%), largura até 86%, entrando de 92%
  a 100% do tamanho nos 2 primeiros quadros.
- **M9. 2 a 4 palavras por vez, no ritmo da fala, até 17 caracteres por segundo.** · *Por quê:* frase inteira na tela vira
  leitura e tira o olho da cena. · *Medir:* ~1 s por pedaço (só legenda: ~1,1 s); `len(texto) / segundos` ≤ 17 (a montagem
  avisa "legenda rápida"). · *Corrigir:* divida a frase; frase longa demais vira duas legendas divididas pelo número de
  letras (16-17 c/s em cada).
- **M10. Quebra equilibrada e troca no corte.** · *Por quê:* palavra sozinha na 2ª linha e legenda que troca 3 quadros
  depois do corte parecem descuido. · *Medir:* troca no quadro do corte (±2) ou a ≥ 8 quadros dele. · *Corrigir:* `\n`
  força a quebra; quando os 17 c/s brigam com o corte, mude a divisão da frase, não o corte.
- **M11. Nunca sobre rosto, gesto ou o que se lê.** · *Por quê:* a legenda tampou a boca e o objeto da ação. · *Medir:* a
  faixa (74-84% da altura no estilo da referência) projetada em toda câmera (`camera-e-luz.md`, C19) e desenhada
  por cima da prévia de conferência. · *Corrigir:* muda a câmera, não a legenda; legenda no alto só quando embaixo há o
  que ler (selo, carta).
- **M12. Se a interface da plataforma cobre a parte de baixo, use a caixa a 66%, sempre no mesmo lugar.** · *Por quê:*
  nome, descrição e botões tampam o terço de baixo no celular. · *Medir:* faixa de 63-69% (uma linha), 61-71% (duas),
  59-73% (três). · *Corrigir:* caixa escura translúcida (14, 10, 14, alfa ~118) com o centro a 66% da altura e a 47% da
  largura (os botões ficam à direita), largura até 76%, texto claro com contorno fino (`levi_montar.legendar`).
- **M13. Só entra na legenda o que a checagem confirmou.** · *Por quê:* a legenda é a narração: erro de fato fica escrito
  na tela. · *Corrigir:* relato do próprio personagem vai com "contava que"; nada de marca registrada.

## 4. Transições casadas

- **M14. Entre lugares e tempos, chicote de câmera com borrão; nunca clarão nem fade.** · *Por quê:* a referência não tem
  clarão nem fade (o clarão quente na passagem da noite para a manhã foi reprovado). · *Medir:* 4 quadros saindo e 4
  entrando. · *Corrigir:* `_chicote(cams, a, b, graus)` sobe a mira 3 → 8 → 16 → 26° no fim do plano e desce 26 → 16 →
  8 → 3° no começo do seguinte; `borrao` 12 → 34 → 70 → 110 px e de volta, num filtro só (12 cópias somadas fazem degrau);
  sopro de ~0,35 s com o filtro subindo, a -20 dB; giro final em ~25° (mais que isso passa do céu). Alternativa: troca de foco.
- **M15. Dentro da cena, case o corte: o mesmo som, o mesmo gesto, a mesma cor.** · *Por quê:* corte seco sem motivo
  quebra a história. · *Medir:* no primeiro quadro do uso, mesmo tamanho (±25%) e mesmo lugar (±8%)
  (`camera-e-luz.md`, C28); a cor do que se repete medida nos dois lados. · *Corrigir:* corte na ação (o gesto
  começa num plano e termina no outro); o ambiente cruza o corte em 3 quadros.
- **M16. Nada some, troca de pose ou pula no corte.** · *Por quê:* objeto que some e pose que estala no primeiro quadro
  leem erro de continuidade. · *Medir:* o último quadro de cada plano ao lado do primeiro do seguinte. · *Corrigir:* o
  plano seguinte abre com o objeto na mão (ou ele foi largado antes, à vista); o primeiro quadro já mostra a pose pronta
  e a ação começa devagar (≥ 8 q); personagem só some depois de sair do quadro ou no corte; caminhada longa vira elipse
  no corte (a raiz pula no primeiro quadro do plano seguinte).
- **M17. Clarão que pertence à cena (lâmpada, faísca) tem o pico no primeiro quadro do plano seguinte.** · *Por quê:* fora
  do corte ele lê defeito de luz. · *Corrigir:* mistura com creme (255, 251, 236) em 0,35 → 0,75 → 0,9 (no corte) → 0,55 → 0,2.

## 5. Cartelas

- **M18. Cartela de lugar no alto, só sobre cenário parado.** · *Por quê:* escrita sobre um letreiro que ainda desce, as
  duas leem juntas. · *Medir:* ≥ 5% de qualquer letreiro, com o cenário já parado. · *Corrigir:* a ~11% da altura,
  serifada bold, creme (244, 232, 205) com contorno escuro e um filete (224, 96, 62) embaixo; entra e sai em 8 quadros.
- **M19. Cartela final sobre preto, com o acorde.** · *Por quê:* o último plano precisa de respiro; texto por cima da cena
  compete com ele. · *Corrigir:* ~72 quadros (3 s) de preto; nome a 47% e datas a 52,5% da altura; entra depois de 8
  quadros, em 12, e sai nos últimos 10; o acorde final soa no primeiro quadro do preto.

## 6. Som

- **M20. Confirme a narração antes de produzir.** Depois de aprovar o roteiro e definir a direção cinematográfica, peça a gravação ou a confirmação de que será sem voz. Se o usuário prometeu o áudio, aguarde. Meça a duração e as pausas da gravação antes de marcar os cortes, as legendas e os efeitos. Preserve as palavras e a velocidade da fala. Se o vídeo for sem voz, use o ritmo aprovado.
- **M21. Um efeito por evento, só onde a imagem mostra a ação.** · *Por quê:* som sem ação na tela confunde; ação sem som
  some. · *Medir:* ~8 efeitos a cada 10 s, todos abaixo da voz, cada um no quadro do impacto (a batida encosta no quadro
  do som, ≤ 3 mm). · *Corrigir:* efeitos sintetizados em código (`som.py`: `Mixagem(dur).por(t, som, ganho_db)`, `baque`,
  `toc`, `moeda`, `whoosh`, `rangido`, `sininho`, `passaros`, `sala`, `cidade`; mono, 48 kHz) ou o banco gravado do autor:
  sopro no chicote, baque no impacto, sininho na revelação, acorde curto no susto.
- **M22. Passo só quando a raiz anda.** · *Por quê:* passinho de giro no lugar com som de passo lê alguém andando parado. ·
  *Medir:* troca do pé de apoio com a raiz a > 1,2 cm por quadro (`levi_montar.passos_do_grupo`, pelo `quadros.json`). ·
  *Corrigir:* passo a -27 dB, só nesses quadros.
- **M23. Tom de sala baixo e sem grave.** · *Por quê:* sem voz, o tom de sala alto vira um ronco que engole os efeitos. ·
  *Medir:* passa-alta em 120 Hz. · *Corrigir:* -31 dB por lugar, com 3 quadros de cruzamento entre lugares.
- **M24. Trilha discreta, abaixo da voz; ela pode parar.** · *Por quê:* trilha alta compete com a narração; a piada fica
  seca quando a trilha para. · *Corrigir:* trilha por baixo; para no momento seco e volta sob a última frase ou na cartela.
- **M25. A batida tem de ler sem som.** · *Por quê:* no celular mudo, e na folha da leitura cega, a batida some. ·
  *Corrigir:* um objeto reage ao golpe (pula com a sombra parada, inclina 6-10°, escorrega ~3 mm) e algo se mexe junto
  da mão (o canto do papel sobe).

Níveis de partida na `Mixagem` (dB, sons normalizados a pico 0,9):

| som | dB |
|---|---|
| batida forte (martelo, carimbo, alavanca) | -12 a -14 |
| revelação (sininho, brilho), acorde final, tapa | -15 a -16 |
| impacto médio (gelo estalando, moeda girando) | -18 a -19 |
| sopro do chicote, toque leve, papel, pano, pena | -20 a -24 |
| passos | -27 |
| ambiente (rua, pássaros, grilos, zumbido, máquinas, sala) | -27 a -33 |

## 7. Loudness

- **M26. Com narração: -14 LUFS integrado e pico ≤ -1,5 dBTP.** · *Por quê:* é o volume de referência das plataformas;
  mais baixo some no feed. · *Medir:* 1ª passada `loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json`. · *Corrigir:* 2ª
  passada com `measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh`, `offset` e `linear=true`; confira
  `"normalization_type" : "linear"` no JSON.
- **M27. Sem voz: ganho fixo, nunca loudnorm em modo dinâmico.** · *Por quê:* no modo dinâmico o fundo sobe e desce
  sozinho (o ambiente subia nos 5 s de abertura e baixava); forçar -14 sem voz levanta o tom de sala até virar ronco. ·
  *Medir:* o pico verdadeiro antes. · *Corrigir:* `acompressor=threshold=-22dB:ratio=3.5:attack=4:release=150`, depois
  `alimiter=limit=<L>:attack=1:release=60:level=disabled` com L = 10^((pico − 6)/20) (sem `level=disabled` o alimiter
  renormaliza e desfaz o limite) e `volume=` até -2,0 dBTP no PCM (o AAC sobe ~0,5 dB e sai ~-1,5): plano, ~-18 LUFS
  (`levi_montar.normalizar_e_juntar`).
- **M28. Vídeos de uma mesma série saem no mesmo LUFS.** · *Por quê:* ajustar só pelo pico deixou dois testes em -23,5 e
  -20,9 LUFS. · *Medir:* na saída, não no WAV: `ffmpeg -hide_banner -i final.mp4 -af loudnorm=print_format=json -f null -`
  (`input_i`, `input_tp`). · *Corrigir:* sem voz, loudnorm de duas passadas com `linear=true` (-16 LUFS e -1,5 dBTP nos
  testes de 10 s) só se a 2ª disser `linear`; se disser `dynamic`, volte ao ganho fixo e aprofunde o limitador.

## 8. Prévia e render final

- **M29. Prévia a 50%; render a 100% só depois do "pode".** · *Por quê:* o render cheio custa ~4× e a maior parte dos
  problemas já aparece na prévia. · *Medir:* conferência rápida com 6-10 quadros a 40% e a faixa da legenda desenhada por
  cima (`SAIDA_RENDER=<pasta>` para não sobrescrever). · *Corrigir:* `render a:b 50` para a prévia; `render a:b 100` com
  as máscaras para o final.
- **M30. Traço e efeitos escalam com o tamanho: a prévia é o mesmo desenho reduzido.** · *Por quê:* traço em px fixos saiu
  pela metade no render cheio (3 px em vez de 6). · *Medir:* contorno de 3-4 px na prévia a 50% e de 6-8 px a 100%. ·
  *Corrigir:* `CB.P.PCT = PCT` no motor; raios e espessuras da montagem escritos "a 1080" e multiplicados por largura/1080.
- **M31. Render em pedaços paralelos; máscaras só onde precisa.** · *Por quê:* um processo só deixa a máquina ociosa;
  máscara em todo quadro é desperdício. · *Corrigir:* `bash render_cena.sh <motor.py> <grupo> <n_quadros> 4` (prepara a
  100% com a conferência e renderiza em 4 pedaços); depois `mascara 0:N 100` e `luz 0:N 100` do mesmo motor.
- **M32. Versão nova em pasta nova; refaça o que veio antes de uma correção comum.** · *Por quê:* render por cima da pasta
  que um revisor lê mistura versões; quadro feito antes de mudar a mão, o rosto ou o traço é de outro personagem. ·
  *Corrigir:* pastas por versão; refazer os grupos afetados (`revisao.md`, R10-R11).

## 9. Prévia em mp4 com ffmpeg

```bash
# quadros numerados (todos os grupos em ordem, numeração global) -> H.264 a 24 q/s
ffmpeg -y -framerate 24 -i montagem/q%04d.png -c:v libx264 -pix_fmt yuv420p -crf 21 -preset slow -tune grain sem_som.mp4
# som por baixo sem recomprimir o vídeo (<L> e <G> saem da medida, M27)
ffmpeg -y -i sem_som.mp4 -i som.wav -c:v copy \
  -af "acompressor=threshold=-22dB:ratio=3.5:attack=4:release=150,alimiter=limit=<L>:attack=1:release=60:level=disabled,volume=<G>dB" \
  -ar 48000 -c:a aac -b:a 192k -shortest final.mp4
# prévia a 50% para mandar ou revisar
ffmpeg -y -i final.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -crf 23 -pix_fmt yuv420p -c:a copy previa_50.mp4
# loudness e pico da saída
ffmpeg -hide_banner -i final.mp4 -af loudnorm=print_format=json -f null - 2>&1 | grep -E '"input_(i|tp)"'
```

- `-pix_fmt yuv420p` sempre: de PNG, o libx264 sai em 4:4:4 e muitos celulares não tocam.
- `-crf 21` com grão (`-crf 17` com grão deu ~60 MB em 10 s); sem grão, `-crf 18`.
- Uma sequência só de quadros e um encode. mp4 por plano só se juntam com `ffmpeg -f concat -safe 0 -i lista.txt -c copy`
  quando todos têm os mesmos parâmetros.
- Grave o WAV com a duração exata do vídeo (`Mixagem.salvar(wav, dur)`); `-shortest` termina no fim do mais curto.

## Conferir antes de entregar

- [ ] Linha do tempo por grupo (`uso`, tomadas, legendas, sons, borrão, desfoque); planos na mediana de ~1,5 s.
- [ ] Efeitos na ordem filete → desfoque → borrão → brilho → tom → grão → legenda; máscaras da mesma preparação.
- [ ] Legenda Futura Bold amarela com sombra dura, 2-4 palavras, ≤ 17 c/s, troca no corte (±2) ou a ≥ 8 quadros dele.
- [ ] Nenhuma legenda sobre rosto, boca, gesto ou texto da cena (faixa projetada em toda câmera).
- [ ] Passagens de lugar ou tempo por chicote (4 + 4 quadros, borrão contínuo, sopro); nenhum clarão nem fade.
- [ ] Nada some, troca de pose ou pula no corte; cortes casados medidos no primeiro quadro.
- [ ] Um som por ação visível, no quadro do impacto; passo só com a raiz andando; tom de sala sem grave.
- [ ] Narração recebida e sincronizada ou vídeo sem voz confirmado pelo usuário. Nenhuma voz gerada automaticamente.
- [ ] Loudness medido na saída: -14 LUFS com voz; sem voz, ganho fixo plano; pico ≤ -1,5 dBTP.
- [ ] Abre com imagem em movimento; cartela final sobre preto, com o acorde.
- [ ] Prévia a 50% conferida antes do render a 100%; contorno de 6-8 px no quadro final.
- [ ] mp4 em H.264 `yuv420p`, 1080×1920, 24 q/s, AAC 48 kHz.

## Rodada do vidro (regras 462–537)

Da recriação de 06/12 (vidro, picolé, micro-ondas e *O rebite*) e do curta *O vidro que não estilhaça*, cujo código
está em `exemplos/vidro/` (os `opus_*.py` citados). T = tomada, q = quadro. Índice de todas: `regras-indice.md`.

- **467. Legenda com o pulinho não pode mudar de leiaute.** · *Por quê:* "Em 1947, o primeiro forno" cabia numa linha a
  92% e quebrava em duas a 100%, e pulava nos quadros 258-260. · *Corrigir:* divida em pedaços que caibam numa linha no
  tamanho cheio.
- **480. O pico verdadeiro se mede no arquivo final, depois do AAC.** · *Por quê:* o tilintar das moedas a −33 dB passou
  do teto (−1,3 dBTP) depois da codificação, com o loudnorm em −1,5. · *Corrigir:* transiente agudo (moeda, vidro, sino)
  entra uns 4 dB mais baixo (moedas a −37); meça sempre com `ebur128=peak=true` no mp4 pronto.
- **481. Legenda não passa nas mãos que contam a ação.** · *Por quê:* no close do Frank rindo com o chapéu nas duas mãos,
  a legenda a 0,80 cobria as pontas dos dedos (o vão entre as mãos era mais estreito que a frase). · *Corrigir:* meça o
  alto das mãos ao longo do plano e ponha o `leg_y` acima delas e abaixo do queixo (no caso, 0,67).
