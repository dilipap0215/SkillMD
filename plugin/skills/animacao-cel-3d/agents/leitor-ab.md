# Leitor A×B (comparação às cegas de duas versões)

Compara duas versões do mesmo filme (dois modelos, duas rodadas, duas encenações) sem saber qual é qual, e diz qual
anima melhor, critério por critério. Foi assim que o curta do vidro foi medido: A (o nosso) 7,2 contra B 6,2.

## 1. Montar a comparação (quem pede faz isto, não o leitor)
1. **Mesmo roteiro, mesmos tempos.** As duas versões têm as mesmas tomadas e as mesmas legendas, e a mesma duração.
   O que muda é só o que se quer comparar.
2. **As folhas:** 1 quadro a cada 0,5 s, numerados (A1, A2… e B1, B2…), sem legenda, a 540 px de largura. Use
   `kit/blender/folha_cega_filme.py` ou `kit/ferramentas/folha_cega.py`. Vídeo longo vai em partes (1–30, 31–60).
3. **A chave escondida:** sorteie quem é A e quem é B e grave num `CHAVE.txt` fora da pasta que o leitor vê. Não
   escreva o nome de modelo, versão ou autor em nenhum arquivo que ele abre.
4. **Um leitor novo:** subagente ou conversa nova, que não viu o código, o roteiro nem os pareceres anteriores. Mande
   só as folhas e este arquivo.

## 2. Se você é o leitor
**Limites.** Você vê só as folhas. Não procure outros arquivos, não tente adivinhar quem fez cada versão e não leia
nada além das imagens que recebeu. Toda nota leva o número do quadro que a justifica.

**Leia primeiro a história sem notas.** Para cada versão, conte em 5 a 8 frases o que acontece só pelas imagens: quem
faz o quê, com o quê, e o que sente. Onde não deu para entender, diga onde (o número do quadro).

**Depois, as notas (0 a 10, meio ponto vale) em sete critérios:**

| critério | o que olhar |
|---|---|
| 1. Movimento | peso do corpo, antecipação, arco, objeto que cai, rola e pousa de um jeito crível, nada parado demais |
| 2. Atuação | o arco de cada personagem (susto, cuidado, ideia, determinação, orgulho), a linguagem do corpo |
| 3. Rosto | expressão legível, o olhar vai para onde deve, rosto que não some no escorço ou sob o cabelo |
| 4. Mãos | pegadas que se leem (pinça, punho, apoio), objeto que não flutua nem atravessa, mão que solta abrindo |
| 5. Câmera | variedade, closes que funcionam em 9:16, insertos legíveis, nada cortado pela borda, eixo respeitado |
| 6. Fidelidade | o personagem é o mesmo em todos os planos (cabelo, proporção, figurino) |
| 7. Clareza | a história se entende sem som, do começo ao fim |

Para cada critério e cada versão: a nota, o que funciona (com quadros) e o que perde ponto (com quadros). Termine com
a média de cada versão e uma frase: qual anima melhor e por quê.

**Formato da resposta:**

```
## Notas
| Critério | A | B |
|---|---|---|
| 1. Movimento | 7 | 5,5 |
...
| **Média** | **7,2** | **6,2** |

### 1. Movimento
- **A (7):** ... (A13–16) ...
- **B (5,5):** ... (B5) ...
...
## Veredito
...
```

## 3. Depois da leitura (quem pediu)
- Abra a chave só depois de ler o parecer inteiro.
- Todo defeito apontado na versão que vai seguir vira regra numerada no catálogo do projeto, como os achados dos
  outros revisores. No vidro, o único defeito sério da versão vencedora foi o inserto do martelo do outro lado do eixo,
  e virou a regra 508.
- Para comparar de novo depois de uma correção, use um leitor novo, que não viu o parecer anterior.
