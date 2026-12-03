# Questão 01 — Aula 1: Fundamentos de Machine Learning

[⬅️ Índice de Questões](./README.md) | [🏠 Início AV03](../README.md) | [Próxima: Questão 02 ➡️](./questao_02.md)

---

### 📋 Contexto da Aula
Comparação entre o ciclo tradicional de programação (regras escritas manualmente) e o aprendizado de máquina (regras extraídas a partir de exemplos na base `iris.csv`, avaliadas na metade B com 75 flores).

---

### ✅ Respostas

#### **Letra a) Tipos de problema de Machine Learning**
* **(i) Identificar a espécie da flor:** **Classificação**, pois a variável de saída (*alvo*) é uma categoria discreta (`setosa`, `versicolor` ou `virginica`).
* **(ii) Prever o comprimento da pétala:** **Regressão**, pois a saída é uma grandeza numérica contínua medida em centímetros (`cm`).
* **(iii) Encontrar grupos naturais:** **Agrupamento (Clusterização)**, técnica de aprendizado não supervisionado que busca padrões sem rótulos prévios.
* **(iv) Resumir quatro medidas em duas dimensões:** **Redução de dimensionalidade**, usada para compactar variáveis preservando a estrutura dos dados para visualização.

#### **Letra b) Comparação entre regra manual (`0,960`) e árvore aprendida (`0,907`)**
Não é possível declarar a regra manual superior apenas pelo placar de `0,960` contra `0,907`:
1. A diferença foi observada em uma única divisão da amostra (`75` flores) e pode variar em outras amostras.
2. A regra manual foi escrita observando os gráficos da **base inteira** (incluindo a metade B de avaliação), gerando uma estimativa otimista por vazamento de informação.
3. É necessário comparar ambas em dados totalmente independentes, com validação repetida, considerando também complexidade e risco de sobreajuste.

#### **Letra c) Classificação passo a passo usando os cortes da árvore**
Aplicando as regras aprendidas (`comp_petala <= 2,70` e `comp_petala <= 4,95`):
* **Flor com `comp_petala = 1,8 cm`:** Como $1,8 \le 2,70 \rightarrow$ **`setosa`**.
* **Flor com `comp_petala = 4,6 cm`:** Como $2,70 < 4,6 \le 4,95 \rightarrow$ **`versicolor`**.
* **Flor com `comp_petala = 5,3 cm`:** Como $5,3 > 4,95 \rightarrow$ **`virginica`**.

#### **Letra d) Por que medir desempenho em dados não vistos?**
O desempenho deve ser medido em dados que **não** foram utilizados na criação da regra para estimar a real capacidade de **generalização** do modelo diante de flores novas, evitando uma avaliação artificialmente otimista causada pela memorização dos dados de treino.

---

### 📈 Gráfico da Questão 01

![Figura da Questão 01: Comparação das acurácias da regra manual e da árvore.](../graficos/fig_01_01_fundamentos_acuracia.png)

[Abrir a imagem em tamanho original](../graficos/fig_01_01_fundamentos_acuracia.png)

[⬅️ Índice de Questões](./README.md) | [🏠 Início AV03](../README.md) | [Próxima: Questão 02 ➡️](./questao_02.md)
