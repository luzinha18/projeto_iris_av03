# Questão 01 — Programação tradicional × aprendizado de máquina

**Aula/tema:** Fundamentos  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Tipos de problema

(i) espécie da flor: **classificação**; (ii) comprimento da pétala: **regressão**; (iii) grupos naturais: **agrupamento**; (iv) resumir quatro medidas em duas coordenadas: **redução de dimensionalidade**.

### b) Comparação entre regra manual e árvore

Não é uma comparação justa o bastante para declarar superioridade: a regra manual foi construída observando gráficos e a árvore foi aprendida em uma metade específica; a diferença pode refletir partição, amostra e ajuste. A comparação deve usar o mesmo protocolo de validação/teste não usado na criação de cada regra. O próprio resultado (0,960 vs. 0,907) é evidência descritiva nessa metade B, não prova geral.

### c) Previsões da árvore

comp_petala = 1,8 → **setosa**; 4,6 → **versicolor**; 5,3 → **virginica**, aplicando os cortes 2,70 e 4,95 cm.

### d) Dados não vistos

Medir em dados não usados no ajuste estima a capacidade de generalizar e evita confundir memorização/ajuste com desempenho em flores novas.

## Gráfico da questão

![Gráfico da questão 01](../../03_graficos/grafico-questao-01.png)

Gráfico comparativo das acurácias fornecidas para as duas abordagens; não é uma reexecução do notebook.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
