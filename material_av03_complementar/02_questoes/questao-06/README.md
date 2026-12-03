# Questão 06 — Regressão linear: comprimento da pétala

**Aula/tema:** Regressão  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Previsões e inclinação

ŷ = 1,0657 + 2,2450×larg_petala. Para 1,0 cm: **3,3107 cm**; para 2,0 cm: **5,5557 cm**. b1 indica aumento previsto médio de 2,245 cm no comprimento da pétala para cada aumento de 1 cm na largura, dentro deste modelo simples.

### b) Queda de MAE e metas

Redução = (0,431−0,174)/0,431×100 = **59,63%** (aprox. 59,6%). Os modelos 1, 2 e 3 superam o baseline de R² (0,907; 0,974; 0,982 > −0,002) e todos atingem a meta R² ≥ 0,90; o baseline não.

### c) Resíduos

Média 0,060 cm, próxima de zero, sugere pouco viés médio global, mas não prova que os erros sejam pequenos ou uniformes. Curvatura nos resíduos indica estrutura não linear não capturada pelo modelo ou especificação inadequada.

### d) Coeficiente de espécie

Mantidas constantes as medidas incluídas, especie_virginica = 1,886 representa diferença prevista de 1,886 cm em relação à categoria de referência usada na codificação. É uma associação condicional do modelo, não efeito causal; a referência precisa ser confirmada no notebook original.

## Gráfico da questão

![Gráfico da questão 06](../../03_graficos/grafico-questao-06.png)

MAE, RMSE e R² dos modelos e baseline da Tabela 6.5.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
