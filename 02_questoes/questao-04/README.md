# Questão 04 — Qualidade dos dados: faltantes, duplicadas e outliers

**Aula/tema:** Qualidade de dados  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Limites do IQR

IQR = Q3 − Q1 = 3,30 − 2,80 = **0,50 cm**. Limite inferior = 2,80 − 1,5×0,50 = **2,05 cm**; superior = 3,30 + 0,75 = **4,05 cm**. 4,4 cm está acima e 2,0 cm abaixo: ambos são **candidatos** a outlier.

### b) Manter outliers e duplicatas

Valores extremos plausíveis não devem ser removidos apenas por regra estatística: podem representar variação real; manter e documentar evita apagar sinal válido. Linhas idênticas podem ser observações legítimas, não duplicação acidental comprovada; sem proveniência, excluir pode alterar a população. Investigar origem e executar análise de sensibilidade é prudente.

### c) Ordenação dos RMSE

Menor → maior: **k-NN (0,211), regressão iterativa (0,261), média por espécie (0,322), média da coluna (0,946), mediana da coluna (1,010)**. Neste experimento, imputações que usam relações entre atributos recuperaram melhor as células; estatísticas globais ignoram essas relações. Ajustar imputadores/vizinhos somente no treino evita que a validação/teste influencie a preparação (vazamento).

### d) 14 ausências

Havia 12 células apagadas; ao detectar/converter o valor impossível e a vírgula deslocada como inválidos, mais 2 células viraram ausentes: total **14**.

## Gráfico da questão

![Gráfico da questão 04](../../03_graficos/grafico-questao-04.png)

RMSE das cinco estratégias e limites IQR calculados com Q1 e Q3 fornecidos.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
