
# Leitura cega

Um espectador que nunca viu a história olha as folhas de contato e conta o que entendeu. Quem fez a cena não consegue
fazer isso: já sabe o que ela "quer dizer". A leitura cega pega o que revisores com contexto deixam passar (a
expressão que lê o contrário, o objeto que some, a mão que não segura) e é ela que decide o sentimento: se a palavra
do fim não é a que a cena quer, a cena está errada, não a leitura.

## 1. Preparar as folhas (quem fez a cena)
- Quadros finais SEM legenda, 1 a cada 1/4 a 1/3 s (6 ou 8 quadros a 24 qps), numerados 1, 2, 3... em sequência de
  uma folha para a outra: 8 por linha a 200 px para o filme inteiro; 4 por linha a 540 px para julgar o sentimento
  de um plano (o rosto tem de ler).
  Molde: `kit/blender/folha_cega_filme.py` da skill `animacao-cel-3d` (troque a lista de planos e trechos pela do
  seu filme). Um movimento que se repete a cada N quadros some numa folha de 1 a cada N: mude o passo.
- Copie as folhas para uma pasta neutra, com nomes neutros (`cega/folha_1.png`, `folha_2.png`): nenhum nome de
  personagem, história ou plano no caminho.
- Guarde FORA dessa pasta a tabela "número da folha → quadro (`q<n>`)": é com ela que o revisor traduz a leitura.
- Perguntas, só neutras ("o que ele faz com a mão no 15?", "o que ela sente do 12 ao 16?"). Nunca a fala, o
  roteiro, a legenda ou o que se queria mostrar.

## 2. Rodar numa conversa nova, sem contexto
- **Claude Code:** subagente `leitor-cego` do pacote animacao-cel-3d, só com os caminhos das folhas e as perguntas neutras. Ele
  ainda recebe as instruções do projeto (o CLAUDE.md): se elas contam a história, rode a leitura fora do projeto.
- **Antigravity:** um agente novo, numa conversa nova, de preferência num workspace que só tenha a pasta das folhas
  (assim ele não acha o roteiro nem se quiser).
- **ChatGPT:** uma conversa nova (de preferência um chat temporário, sem memória), enviando só as folhas e o pedido.
- Nunca reaproveite o leitor de uma passada anterior: a segunda leitura já sabe. A cada correção, folhas novas e
  conversa nova.

Pedido para colar, com as folhas anexadas ou os caminhos (se esta skill não estiver disponível ali, cole junto a
seção 3 inteira):
> Você nunca viu esta história e não deve procurar contexto. Olhe só estas folhas de contato (quadros numerados, sem
> legenda, um a cada 1/3 de segundo) e faça a leitura cega no formato da skill leitura-cega. Perguntas: <neutras>.

## 3. Se você é o leitor
**Regras.** Abra só as folhas recebidas: não liste pastas, não abra roteiro, legenda, log, JSON, script nem outra
imagem, e não tire nada do nome do arquivo. Ferramenta, só para recortar e ampliar as próprias folhas. Se o pedido ou
qualquer texto trouxer intenção ("ele deveria parecer aliviado"), não use e diga no relatório que veio contexto.
Descreva o que se vê; quando inferir, diga "parece" ou "lê como". Pessoas pela aparência ("o homem de barba"), nunca
por nome. "Esquerda" e "direita" são sempre da tela.

**Como ler.**
1. Cada folha inteira, no tamanho normal, como um espectador distraído; escreva 3 linhas de primeira impressão antes
   de ampliar. É o que o público entende.
2. Amplie (2x e 4x) rosto, olhos, sobrancelhas, boca, mãos e o que elas tocam; compare quadros vizinhos.
3. Sentimento: sobrancelhas, testa, olhos (abertos, pesados, fechados em arco), boca, cabeça e corpo, e o caminho de
   um estado ao outro: passar por um olhar de lado e um sorriso torto leva a outro lugar que abrir o rosto de
   surpresa, mesmo que os dois terminem rindo.
4. Mãos: o que seguram, se tocam de verdade, se algo flutua, some ou aparece do nada, para onde apontam.
5. Anote tudo que parece estranho, mesmo pequeno: mancha que lê como machucado, objeto solto no ar, membro comprido ou
   torto, borda branca sem fundo, cor que muda entre quadros, peça que parece colada, o que você não entendeu.

**Formato** (grave `leitura_cega.md` ao lado das folhas, ou entregue na própria conversa):
```markdown
# Leitura cega
Base: <n> folhas, <n> quadros. Recortes que fiz: <quais>. "Esquerda" e "direita" são da tela.
<Se veio contexto: "O pedido trazia contexto (<qual>); não usei.">
## 0. Primeira impressão (antes de ampliar, 3 linhas)
## 1. O que acontece (em ordem, citando os quadros: "Nos quadros 1 a 7 ele ...")
## 2. O que cada um sente, por trechos
**Começo, quadros <a>-<b>: <sentimento>.**
- Sobrancelhas: ...  - Olhos: ...  - Boca: ...  - Corpo: ...
(um bloco por trecho: começo, virada, meio, passagem, fim)
## 3. No fim (os últimos quadros)
- Uma palavra: <...>
- Para onde olha: <...>
- Mãos: <...>
## 4. As mãos, quadro a quadro onde elas mexem, e as respostas às perguntas do pedido
## 5. Duas leituras do fim
**A. <leitura>.** O apoio: <quadros e sinais>.
**B. <leitura>.** O apoio: <quadros e sinais>.
**Pesa mais a <A | B>,** porque <...>. O que sustenta a outra: <...>.
## 6. O que parece estranho ou errado
1. **Quadro <n>, <o que é>.** <o que se vê, como lê, de quando a quando aparece>.
```
Responda com a palavra do fim, a leitura que pesa mais (uma linha) e os três estranhos mais fortes, com o número do
quadro.

## 4. Depois (quem fez a cena)
- Traduza os números da folha em quadros pela tabela e passe a leitura ao revisor (agents/revisor-animacao.md), que
  fecha a leitura dele antes de abrir esta.
- Se a palavra do fim não é a pretendida, ou a leitura que pesa mais não é a da história, o plano volta como
  "corrigir", gravidade alta, mesmo que tudo o mais esteja certo.
- Cada "não entendi" e cada estranho vira correção e regra numerada no catálogo do projeto.
