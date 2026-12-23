# Da referência ao piloto

Para um tema novo, proponha a direção depois da aprovação do roteiro. Espere a escolha de câmera, luz e transições antes de pedir a narração. Só produza o piloto após receber o áudio ou a confirmação de que será sem voz. Veja [Do tema ao vídeo](../SKILL.md#do-tema-ao-vídeo).

Use estas decisões para histórias autorais com uma referência visual, sobretudo quando uma versão perdeu a semelhança. As métricas são pistas para revisão. O veredito do diretor fica separado.

## Antes de modelar

1. Escreva o problema em uma frase concreta. O primeiro gesto precisa levantar uma pergunta e o último plano precisa mostrar a resposta. Numa reconstituição, guarde as fontes, identifique quem foi condensado, o que foi encenado e quais espaços são ilustrativos.
2. Vincule cada frase a uma prova visível. Em Caramelo, no segundo 5, o espectador tem de ver a ruptura do dique. Um terceiro ângulo do cavalo deixaria a causa fora da tela. Use 1,2 s como ponto de revisão para uma mudança de ação quando a fala pedir. A descida de 88 quadros da abertura dura mais porque conta a distância numa tomada contínua.
3. Registre por plano o intervalo de quadros, a fala ou ação, a nova informação, a posição inicial e final da câmera, o eixo, os apoios e a prova mínima. Reserve uma linha para decisão e outra para pendências. Uma revisão começa pela fonte original. As versões do projeto servem para localizar regressões.
4. Defina as proporções do elenco antes de montar a tomada. Use substitutos em cinza para acertar espaço e câmera. Termine a biblioteca fora da cena e confira as mesmas poses em todos os atores antes de inserir as cópias definitivas.

## Decupagem local

A partir da pasta da skill, com Python 3, NumPy e OpenCV, use arquivos verticais 9:16. Para um vídeo só, omita as duas opções finais.

```sh
python3 scripts/decupagem.py original.mp4 revisao-01 --piloto teste.mp4 --pares 72:72,96:96,165:165
```

O script percorre o vídeo sem áudio. Grava um CSV por entrada e pares PNG de 270 × 480 por lado, original à esquerda. O índice começa em zero. Compare a mesma ação, ajustando os pares se a cadência mudar. Segundos nominais usam índice dividido pela taxa informada. Em arquivos de cadência variável consulte os timestamps originais antes de montar. Confira se a contagem decodificada bate com a esperada.

Para reduzir a interferência das legendas, a medida usa as 226 linhas superiores da imagem reduzida para 180 × 320. Acompanha até 100 pontos de contraste com Lucas–Kanade e estima movimento por similaridade com RANSAC. Deslocamentos estão em pixels reduzidos, escala em porcentagem por par e rotação em graus. Campos vazios indicam falta de suporte, inclusive menos de oito pontos coerentes ou consenso inferior a 36%. Um personagem em primeiro plano pode dominar a medida. Uma mudança na luminância pode ser um clarão. Verifique visualmente a vizinhança antes de declarar um corte ou movimento de câmera. Cor mediana descreve a região inteira e não substitui a amostra de um material.

## O que consultar por história

A análise de [Maré](https://www.youtube.com/shorts/mB3BM7ST_oQ) está em [98 intervalos](mare.csv) e [2.359 quadros](medidas/mare.csv). Os seis estudos seguintes têm [70 trechos de ação](decupagem.csv) e 13.942 quadros medidos. O CSV de trechos usa ponto e vírgula e traz links para as fontes. As medições são quadro a quadro. A inspeção visual dos seis vídeos foi amostral e sem áudio. Os trechos podem conter vários cortes. Esses dados não medem retenção.

| Estudo e medições | Momento | Decisão que pode ser reaproveitada |
|---|---|---|
| [Texugo](medidas/1.csv) | 2–5 s | Mostrar a direção do olhar e só então revelar o tamanho do adversário. |
| [Caubói](medidas/2.csv) | 0–6 e 58–66 s | Retomar um gesto com uma informação nova que muda sua interpretação. |
| [Pasta de dentes](medidas/3.csv) | 3–10 s | Passar do objeto à causa do acidente e depois à escala do isolamento. |
| [Mina](medidas/4.csv) | 3–8 e 24–31 s | Ensinar o caminho de ida e usar a volta para conectar o sinal à resposta. |
| [Maquinista](medidas/5.csv) | 68–77 s | Mostrar o esforço da mão, o mecanismo e o resultado no espaço. |
| [Jardim](medidas/6.csv) | 39–46 e 70–77 s | Repetir um gesto já aprendido pelo público para dispensar explicação. |

## Nove provas de produção

1. **Escala.** Um cenário único, três vistas em cinza. Em Maré, tome o comprimento da prancha como unidade. Marque horizonte, extremos dos cascos, cabeças e pás em F72. Resolva o eixo em F96 e valide F165 sem redimensionar o cenário.
2. **Trajetória.** Toque a passagem pelos três ângulos. Se o fundo inteiro desliza junto, isole a câmera. Se só um casco muda, verifique posição e comprimento. Na Cortina Amarela, a distância entre ônibus, janela e calçada deve sobreviver ao corte. Um plano exterior pode esclarecer melhor o percurso.
3. **Corpo.** Use a mesma pose em frente, perfil e três quartos. Confira nuca, mangas, punhos, comprimento dos membros, dedos e sola em contato. Em [70 marcos de oito poses](articulacoes.csv), a média do erro projetado caiu de 1,41% para 0,88% da altura na revisão Farol. É uma comparação de projeções com centros estimados em sete quadros de três vídeos. Ainda é preciso conferir a deformação em movimento.
4. **Profundidade.** Separe fundo, superfície e contato. Faça as cristas diminuírem à distância, dê deriva própria a cada barco e confira sombra e reflexo. Registre a unidade do passe Z. Em Maré usamos PNG linear de 16 bits, zero para fundo e valor dividido por 10.000 para metros da cena. A profundidade foi estimada a partir das vistas.
5. **Materiais.** Fixe gerenciamento de cor e exposição antes de comparar. Examine áreas de pele, cabelo, água e roupa separadamente. Uma oscilação global sugere iluminação ou transformação de cor. Uma peça que pisca pede inspeção de sobreposição, normais e material.
6. **Atuação.** Use [145 pontos em sete vistas](rosto/marcos.csv) e [o contorno inferior da mandíbula](rosto/mandibula.csv) como exemplo de medição. Separe distância focal, largura e projeção do nariz. Confira F0, F216, F230, F254, F258, F1141 e F1350. Observe a orelha em relação ao olho e o perfil sem pintura. Os arquivos de [cor](rosto/cores.csv) e [movimento](rosto/movimento.csv) cobrem uma montagem de 240 quadros de seis momentos. Use o índice de origem para voltar ao vídeo. Anime olhar, cabeça e reação corporal com defasagem motivada.
7. **Contato.** Um objeto rígido define uma trajetória e os punhos a seguem. Confira o arco inteiro e as trocas de apoio em câmera lateral e frontal. Veja o teste do remo em [laboratório](laboratorio.md).
8. **Piloto.** Teste primeiro o gesto mais difícil, depois a abertura contínua. Veja uma vez sem som ou legenda. Uma pessoa deve conseguir apontar o problema e o que acabou de mudar. Em Três Batidas, o gesto recorrente dependia da clareza da mão e da pausa. Na Cortina, insistir no tecido atrasava a revelação.
9. **Entrega.** Preserve uma versão sem texto. Confira legenda curta e legível no celular, sem esconder olhos, apoios e ação. Reabra o MP4, examine cada transição e registre limitações. Mude apenas o que falhou e refaça as provas dependentes. Uma troca de lente afeta poses em tela. Uma legenda maior pede nova composição, sem refazer o esqueleto.

## Suez e o limite do Sculta

A primeira versão foi rejeitada por parecer uma vista de mapa com tarjas. O teste seguinte parte do perfil de um trabalhador fictício, faz a pupila subir e revela o casco mantendo uma pessoa em quadro. A arte foi feita com extrusões em planos. Funciona nesse ângulo e perde volume em uma órbita. O fundo ficou mais nítido e a água mais recortada que na referência. O teste permanece uma alternativa experimental. Não assumir aprovação do estilo. Para uma câmera livre, prefira malhas volumétricas se o pedido permitir. Quando o pedido exigir só Sculta, explicite a restrição antes de escalar a produção.
