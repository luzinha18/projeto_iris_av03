# Questão 13 — Overfitting e regularização

**Aula/tema:** Generalização e regularização  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Profundidades

Profundidade 1: treino 0,633 − validação 0,617 = **0,016**; ambas baixas, diagnóstico de **underfitting**. Profundidade 6: 0,890 − 0,725 = **0,165**, gap grande e treino bem melhor: **overfitting**.

### b) Lasso

Na demonstração com 20 colunas de ruído, Lasso penaliza e zera coeficientes, selecionando 9 dos 23; teve R² validação 0,962 contra 0,941 na regressão simples e 0,888 no Ridge alpha=10. Isso pode ser adequado naquela simulação, mas não prova superioridade no problema real: resultado depende dos dados, escala, alpha e desenho da validação; deve-se comparar no mesmo protocolo.

### c) Regra de um desvio

O melhor SVM é 0,972±0,026; limite de um desvio abaixo da média melhor = 0,972−0,026=**0,946**. Logística 0,958 fica acima desse limite e é a mais simples (complexidade 1); pela regra de parcimônia, escolhe-se logística apesar da média menor.

### d) Teste final

Margem em relação à meta: 0,933−0,930=**0,003** (0,3 ponto percentual). Abrir o teste repetidamente permite ajustar escolhas ao resultado do teste e o transforma implicitamente em validação; uma única abertura preserva uma estimativa final menos enviesada. IC amplo (0,83–1,00) recomenda cautela.

## Gráfico da questão

![Gráfico da questão 13](../../03_graficos/grafico-questao-13.png)

Gap treino-validação e comparação dos modelos com ruído artificial.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
