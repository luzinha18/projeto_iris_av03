# Questão 08 — k-NN e árvore de decisão

**Aula/tema:** Modelos supervisionados  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) k-NN e escala

k=1 pode memorizar cada ponto de treino (acurácia 1,000), mas generalizar pior (0,900 na validação), sinal de alta variância. k-NN depende de distâncias: medidas em escalas diferentes dominariam sem padronização. Árvore divide por limiares de uma variável por vez, sendo em geral invariável a mudanças monotônicas de escala.

### b) Gini

Gini raiz = 1−3(1/3)² = **2/3 ≈0,667**. Filho esquerdo (30 setosas puras): **0**. Filho direito (30+30 em duas classes): 1−2(1/2)²=**0,5**. Gini ponderado = (30/90)×0 + (60/90)×0,5 = **1/3 ≈0,333**.

### c) Aplicar regras

X: comp_petala 4,0>2,45; larg_petala 1,3≤1,65; comp_petala≤5,00 → **versicolor**. Y: 5,2>2,45; 1,5≤1,65; 5,2>5,00; comp_sepala 6,5>6,15 → **virginica**. Z: 5,0>2,45 e larg_petala 1,9>1,65 → **virginica**.

### d) Importâncias

A árvore usou sobretudo comp_petala (0,516) e larg_petala (0,468); comp_sepala teve contribuição pequena (0,017) e larg_sepala nula nesse ajuste. Importância não prova causalidade, nem garante estabilidade ou irrelevância universal da variável.

## Gráfico da questão

![Gráfico da questão 08](../../03_graficos/grafico-questao-08.png)

Acurácias treino/validação por k e decomposição do Gini na primeira divisão.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
