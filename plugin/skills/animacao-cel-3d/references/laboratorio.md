# Laboratório de animação

Rode os comandos na pasta que contém SKILL.md. Cada chamada trabalha em uma pasta nova à sua escolha, fora da instalação. O exemplo gera fontes editáveis e cenas silenciosas. Reserve o render completo para depois da avaliação visual.

| Objetivo | Comando | Saída |
|---|---|---|
| Preparar o elenco | `python3 scripts/laboratorio.py elenco ~/farol-01` | Quatro humanos, catálogo, poses e extensão para Blender |
| Recriar a V4 | `python3 scripts/laboratorio.py caramelo ~/caramelo-01` | Elenco, cavalo, três perfis, 26 planos e relatório de contato |
| Comparar geometrias | `python3 scripts/laboratorio.py hibrido ~/comparacao-01` | V4 e cópia simplificada, com contagens em dados/malhas.json |
| Provar o perfil em relevo | `python3 scripts/laboratorio.py suez ~/suez-01` | 72 PNGs e três arquivos .sculta |

Acrescente `--preparar` para apenas copiar o código e empacotar a extensão quando aplicável. Os três primeiros modos usam Blender 5.2, testados no 5.2.2. Defina a variável BLENDER se o executável estiver fora do PATH ou das pastas padrão. Os dois últimos modos instalam apenas sculta-3d 0.4.6 com npm ci local e scripts de instalação desativados. Requerem Node e npm, testados com Node 24. A primeira instalação pode precisar da rede.

## Farol

Na pasta criada, instale Farol-Elenco.zip pelo menu de extensões do Blender e aponte a aba Farol para a pasta elenco. Siga o [manual da extensão](../exemplos/resgate/farol/LEIA-ME.md). A extensão tem licença própria GPL-3.0-or-later. É opcional para abrir cenas geradas. Os quatro atores têm 52 ossos por pessoa, 23 poses, 12 expressões e 8 gestos de mão. Os controles humanos e o cavalo usam estruturas diferentes.

Ajuste proporções nos geradores em fonte e revise o perfil em fonte/rostos.py. O arquivo fonte/poses.json inclui as compensações de apoio por ator. Ao mudar o corpo, confira a altura das solas e as dobras antes de reutilizá-las. Os arquivos gerados em elenco são cópias com hash no catálogo. Insira uma nova cópia para testar uma mudança. A conferência do complemento permite atuação e sinaliza mudanças de escala, malha ou materiais monitorados.

## Caramelo

Veja [roteiro, fontes e simplificações](../exemplos/resgate/Roteiro.md). A V4 abre com o bairro e se aproxima do cavalo, mostra a ruptura em F112–139, o telhado molhado, a aproximação da equipe, a travessia e a recuperação. Use a cena `cenas/Caramelo-V4.blend` e os marcadores de corte. São 1.040 quadros de 0 até 1039 a 24 fps, 720 × 1280. O texto do roteiro orienta a montagem. A cena não inclui voz, legenda ou pós-produção.

- **Cavalo** — fonte/cavalo.py cria o volume por seções. Verifique largura do focinho, asa nasal, lábio e mandíbula nos perfis de 0°, −36° e −90°. O objeto raiz controla a posição, com pescoço, cabeça e respiração independentes.
- **Câmera** — fonte/voo.py resolve a abertura. Em fonte/planos.py cada intervalo começa no primeiro índice e termina antes do segundo. Os planos de escala podem durar mais que os insertos.
- **Água** — fonte/rio.py, dique.py e arte.py separam o reflexo do rio, a torrente com terra, o contato com o telhado e o acabamento de cor. Confira a mesma região em quadros vizinhos para pegar cintilação.
- **Remo** — fonte/remo.py mantém pá, empunhadura e haste juntas. fonte/filme.py resolve os punhos. Em cenas/folgas.json, os 76 registros cobrem F332–407. As distâncias em metros aproximam haste e punho contra vértices da cabeça e haste contra um cilindro lateral. O teste não cobre todo dedo, tecido ou colisão da pá.

Para conferir a biblioteca e renderizar as provas pequenas em uma cópia gerada, entre na pasta do projeto e rode em segundo plano com o Blender no PATH. Em macOS, também pode substituir `blender` pelo caminho do executável.

```sh
blender -b --factory-startup --python-exit-code 3 -P fonte/conferir.py
```

O script insere cada ator, aplica Remar e aciona a conferência. Grava F0, F120 e F369 em provas para cada versão da cena disponível. Usa CPU a 30% da resolução com três amostras. Serve para verificar a leitura e a composição. A prova tem mais ruído que o render final.

## Híbrido

O Sculta reduz geometrias repetidas selecionadas, como copas, pedras e ferragens. O Blender recupera posição, materiais e hierarquia. O exemplo mantém a V4 ao lado de Hibrido.blend. Preserve os originais para primeiros planos críticos. Inspecione bordas e movimento ao testar outra redução.

No ensaio anterior a geometria-base passou de 2.668.779 para 1.688.453 triângulos. A amostra usou 40 quadros dos 26 planos e oito de aquecimento em cada uma de seis sessões alternadas. Blender 5.2.2, Cycles, Metal, M5 Pro, cinco amostras. As medianas foram 24,01 s e 19,49 s de render, 10,43 e 10,00 GiB de pico físico, 2,87 e 2,54 GiB de pico RSS. A preparação extra levou cerca de 5,33 s. Compare separadamente a primeira passagem e as revisões. Não extrapole a amostra para todo o filme.

[Dados por sessão](sessoes.csv) em segundos e MiB. [Medições por quadro](desempenho.csv) com SSIM de luminância e diferença de pixels. Os CSV usam ponto e vírgula e vírgula decimal. A medição histórica não é executada pelo gerador.

## Suez

O teste de 3 segundos usa perfil em relevo e deslocamento de camadas. O trabalhador é fictício. Para recortar a área vertical dos PNGs e codificar um teste silencioso com FFmpeg, entre na pasta de saída de Suez.

```sh
ffmpeg -n -framerate 24 -i build/f%04d.png -vf crop=720:1280:664:395 -an -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart abertura.mp4
```

O Sculta gera toda a arte. O Node controla as poses e o codificador só monta o arquivo. O teste não reproduz a cena volumétrica do Caramelo.
