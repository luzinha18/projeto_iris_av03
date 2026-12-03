# Questão 05 — Escala, codificação, divisão e pipeline

**Aula/tema:** Preparação  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Estratificação

A divisão mantém aproximadamente as proporções das classes em cada subconjunto. Como Iris tem três classes equilibradas (50 de cada), isso garante treino, validação e teste representativos e comparáveis.

### b) Escalas

z(comp_sepala=6,7) = (6,7 − 5,837)/0,861 = **1,003** aproximadamente (cerca de 1 desvio acima da média). Min–Max(comp_petala=4,0) = (4,0 − 1,10)/(6,90 − 1,10) = 2,90/5,80 = **0,50**.

### c) Ajustar só no treino

Média/desvio/mínimo/máximo do conjunto completo incorporariam informação da validação/teste. Em um Pipeline, o transformador aprende esses parâmetros no treino durante fit e apenas aplica transform aos outros conjuntos; em validação cruzada, o pipeline é ajustado dentro de cada dobra.

### d) One-hot

Com 3 espécies e drop="first", são geradas **2 colunas**. Codificar como 0, 1 e 2 impõe uma ordem e distâncias numéricas artificiais entre categorias nominais.

## Gráfico da questão

![Gráfico da questão 05](../../03_graficos/grafico-questao-05.png)

Divisão estratificada informada no PDF e demonstração numérica das transformações.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
