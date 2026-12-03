# Questão 09 — Random Forest

**Aula/tema:** Ensembles  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Construção e estabilidade

Cada árvore recebe amostra bootstrap das linhas e, em cada divisão, considera subconjunto aleatório de atributos: duas fontes de aleatoriedade. Predições são agregadas por voto/média; árvores menos correlacionadas reduzem variância. As árvores isoladas variaram de 0,767 a 0,967 (média 0,911); a floresta alcançou 0,933 na validação e 0,978 OOB, ilustrando estabilidade neste experimento.

### b) OOB

Para cada árvore, OOB são linhas que ficaram fora de sua amostra bootstrap; agregando suas previsões obtém-se uma estimativa interna sem reservar validação separada. A fração fora é aproximadamente **e⁻¹ ≈ 36,8%** (cerca de 37%).

### c) Regressão

Com R² praticamente empatado (floresta 0,983 vs linear 0,982), escolheria a **regressão linear** se simplicidade e interpretação forem prioritárias; diferença pequena deve ser julgada por incerteza e validação. Florestas de regressão fazem previsões médias de folhas, tendem a ser descontínuas e não extrapolam bem além da faixa observada.

### d) Desvio de importância

Desvio 0,356 alto em relação à média 0,440 mostra que a importância de larg_petala varia consideravelmente entre árvores; atributos correlacionados podem ser escolhidos de forma intercambiável. A média isolada não conta toda a estabilidade.

## Gráfico da questão

![Gráfico da questão 09](../../03_graficos/grafico-questao-09.png)

Comparação entre desempenho individual e conjunto e importâncias com dispersão.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
