# Farol • Elenco

Extensão local 1.2 para o Blender 5.2. A biblioteca fica em uma pasta separada. Cada inserção leva uma cópia editável do personagem para a cena e mantém as proporções de origem.

## Instalação

1. Use o modo `elenco` do laboratório para gerar os personagens. Preserve o arquivo **Farol-Elenco.zip** fechado.
2. No Blender, abra **Edit → Preferences → Get Extensions**. Abra o menu da seta no canto superior direito e escolha **Install from Disk**. Selecione **Farol-Elenco.zip** e habilite a extensão.
3. Na janela 3D, pressione **N** e abra a aba **Farol**. Escolha a pasta **elenco** que contém `catalogo.json`, `poses.json` e os arquivos de personagens. Se preferir, aponte para a pasta Farol que contém elenco.
4. Para usar a mesma biblioteca em cenas novas, cadastre a **Pasta padrão do elenco** nas preferências do complemento. O caminho escolhido na cena tem prioridade.
5. Se quiser mover o projeto entre máquinas, salve a cena em uma pasta ao lado de **elenco**. Use `//../elenco` em **Biblioteca** e salve novamente. O Blender resolve esse caminho a partir da pasta da cena.

## Gestos das mãos

Escolha a pose do corpo primeiro. Em **Gestos das mãos**, selecione **Esquerda**, **Direita** ou **Ambas** do ponto de vista do personagem. Clique em **Aberta**, **Relaxada**, **Punho**, **Pegar**, **Apontar**, **Bater**, **Pinça** ou **Dois dedos**. Por exemplo, aplique **Apontar** à esquerda e **Punho** à direita.

Cada gesto gira 15 ossos por mão e preserva o pulso, o braço, a expressão e a outra mão. Com **Gravar ao aplicar** ligado, o gesto grava apenas as rotações dos dedos escolhidos. Uma nova pose de corpo inclui seus próprios gestos. Reaplique os ajustes das mãos depois de trocar a pose.

Os oito gestos vêm no próprio plugin. Para segurar um objeto, ajuste a posição da mão e confira o contato dos dedos.

## Primeiro plano

1. Posicione o cursor 3D e clique no nome de um ator em modo Objeto. O Blender seleciona o esqueleto da nova cópia.
2. Abra **Poses** e **Expressões** para combinar uma ação corporal e uma reação. Os dois grupos funcionam de maneira independente. Em **Ajuste facial**, edite as pálpebras, o olhar e os outros controles.
3. Mova e gire o esqueleto pela raiz. Para editar um osso, marque **Esqueleto à frente** e use o modo Pose. **Prévia de material** muda a exibição da janela atual. Confira a luz e a cor no render da cena antes de aprovar.
4. No primeiro quadro, clique em **Gravar quadro**. Avance na linha do tempo. Ative **Gravar ao aplicar** e escolha outra pose ou expressão. Esta opção grava somente o grupo que você alterou. Para gravar também a posição e a rotação da raiz, use **Gravar quadro**.
5. Para voltar a uma cópia, selecione uma peça ou escolha o esqueleto em **Na cena**. Para ter o mesmo ator duas vezes, insira-o novamente pelo painel. A duplicação manual pode preservar identificadores e dados compartilhados.
6. Use **Conferir ator** antes de renderizar. Se encontrar uma alteração indesejada, desfaça a edição ou compare com uma nova inserção. A conferência preserva os arquivos e as alterações existentes.

## O que a conferência cobre

- Confere a versão e o SHA-256 do arquivo da biblioteca. Quando o catálogo traz um hash, o complemento também o exige antes da inserção.
- Compara escala global da raiz, hierarquia, posição de repouso e escalas dos ossos, coordenadas das malhas, escala das peças, cores básicas dos materiais e cores de entradas diretas dos nós com o instante de inserção.
- Permite movimento do ator, articulações e expressões. O teste não avalia o enquadramento, o resultado da iluminação, todos os parâmetros de textura ou possíveis interseções entre roupas e membros.
- A biblioteca original fica intacta. Alterações nos arquivos da biblioteca não substituem os personagens já gravados nas cenas.

## Formato dos dados

O catálogo usa os campos `versao` e `atores`. Cada ator indica `id`, `nome`, `altura` em metros, `arquivo`, `colecao` e, opcionalmente, `sha256`.

Em `poses.json`, cada pose guarda rotações locais absolutas em quaternion W, X, Y, Z. Ossos omitidos voltam à rotação de repouso. Em `deslocamentos`, os vetores locais X, Y, Z são relativos à posição inicial e multiplicados pela altura nominal dividida por 1,80. Cada expressão parte dos valores iniciais da face antes de aplicar seu conjunto de controles.

## Testes técnicos

A partir da pasta Farol e com o Blender no PATH, execute em segundo plano.

```sh
blender -b --factory-startup --python-exit-code 3 -P fonte/conferir.py
```

O teste insere os quatro atores, aplica a pose Remar e confere cada cópia. Quando as cenas da V4 estão disponíveis, também grava provas em baixa resolução.

A extensão não requer conexão nem pacotes externos. A licença GPL-3.0-or-later indicada no manifesto cobre o código do complemento. Os arquivos do elenco são fornecidos separadamente.

## Biblioteca de corpo 1.2

O painel aceita a biblioteca anterior. Quando o ator e os dados de apoio têm a mesma versão, a altura da pelve vem de apoio_por_ator em poses.json. A compensação aproxima o ponto de apoio mais baixo do plano local do personagem. Os giros continuam iguais nas quatro estaturas. Trocar de pasta não modifica cópias existentes. Insira um novo personagem a partir do catálogo 1.2 para testar as alterações. A calibração é estática e não substitui a revisão dos contatos durante movimento.
