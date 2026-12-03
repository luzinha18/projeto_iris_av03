# Questão 11 — Métricas de classificação: matriz de confusão, AUC e custo

**Aula/tema:** Avaliação  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Classe versicolor

Tratando versicolor como positiva: VP=**9**, FN=**1**, FP=**1** (uma setosa/virginica prevista versicolor; na matriz, 1 virginica), VN=**19**. Precisão=9/(9+1)=**0,90**; recall=9/(9+1)=**0,90**; F1=**0,90**.

### b) Acurácia e médias

Acurácia global=(10+9+9)/30=**28/30=0,933**. Macro calcula a média simples das métricas por classe; ponderada atribui peso proporcional ao número de exemplos de cada classe. Aqui as três classes têm suporte igual, então macro e ponderada coincidem.

### c) AUC

AUC resume a capacidade de ordenar positivos acima de negativos ao longo de vários limiares (área sob a curva ROC). Não depende de um único limiar fixo porque integra o desempenho em todos os limiares considerados.

### d) Custo

Limiar 0,50: 2 FN×5 + 1 FP×1 = **11**. Limiar 0,70: 6 FN×5 + 0 FP×1 = **30**. Para custos 1 (FP) e 5 (FN), limiar decisório teórico de probabilidades calibradas = C_FP/(C_FP+C_FN)=1/(1+5)=**0,167**. Isso é diferente da fórmula FP/(FP+FN) se FP/FN forem contagens observadas; a expressão do enunciado provavelmente refere-se aos custos.

## Gráfico da questão

![Gráfico da questão 11](../../03_graficos/grafico-questao-11.png)

Matriz de confusão da validação conforme Tabela 11.1.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
