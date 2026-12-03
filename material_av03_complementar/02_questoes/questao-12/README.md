# Questão 12 — Métricas de regressão e validação cruzada

**Aula/tema:** Avaliação e validação  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) MAE/RMSE dos cinco erros

Erros: −0,161; 0,001; 0,028; −0,274; 0,012. MAE=(0,161+0,001+0,028+0,274+0,012)/5=**0,0952 cm**. RMSE=√[(0,025921+0,000001+0,000784+0,075076+0,000144)/5]=**0,1428 cm** (aprox.). RMSE excede MAE porque eleva erros ao quadrado e dá peso maior ao erro de magnitude 0,274.

### b) R²

R²=1−SSE/SST, em que SSE é soma dos quadrados dos resíduos e SST é soma dos quadrados das diferenças dos valores reais para sua média. 0,982 indica que o modelo explica cerca de 98,2% da variação observada na validação em relação ao baseline da média; não significa 98,2% de acertos.

### c) Variação em 30 casos

Amplitude 1,000−0,833=0,167; ×30≈**5 flores** (25 acertos versus 30, se acurácias arredondadas correspondem a contagens). Uma divisão única pode variar materialmente; reporte repetição/CV e dispersão.

### d) Cinco dobras

120/5=**24 flores por dobra**. A validação única deu 0,967 ao k-NN, mas na CV a logística teve média 0,958 (DP 0,029) e k-NN 0,925 (DP 0,019); o ranking da divisão única não é estável nem representativo por si só. A CV estima desempenho em várias partições.

## Gráfico da questão

![Gráfico da questão 12](../../03_graficos/grafico-questao-12.png)

Erros usados no cálculo e estatísticas de desempenho das 100 divisões.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
