# Apresentação da avaliação AV03

## Identificação

Curso Técnico de Nível Médio em Inteligência Artificial · componente Machine Learning Aplicado (60 h) · Avaliação AV03. O caderno contém 20 questões, cada uma com itens (a)–(d); os itens totalizam 200 pontos, e a nota é pontos ÷ 20.

## Conteúdo e organização

As respostas estão separadas por questão em [`02_questoes/`](02_questoes/). Cada README tem uma apresentação prévia, resolução comentada, imagem do gráfico numerado e observações sobre limites dos dados. A sequência dos gráficos está em [`03_graficos/`](03_graficos/).

| Questões | Eixo |
|---|---|
| 01–03 | Fundamentos, Canvas, dados e EDA |
| 04–05 | Qualidade/preparação de dados e pipeline |
| 06–10 | Modelos supervisionados |
| 11–13 | Avaliação, validação cruzada e regularização |
| 14–17 | Agrupamento e redução de dimensionalidade |
| 18–20 | Reprodutibilidade, comunicação e apresentação final |

## Acesso direto

- [Questão 01 — Programação tradicional × aprendizado de máquina](02_questoes/questao-01/README.md) · [gráfico](03_graficos/grafico-questao-01.png)
- [Questão 02 — Canvas de projeto, vazamento de dados e critérios de sucesso](02_questoes/questao-02/README.md) · [gráfico](03_graficos/grafico-questao-02.png)
- [Questão 03 — Dicionário de dados e exploração (EDA)](02_questoes/questao-03/README.md) · [gráfico](03_graficos/grafico-questao-03.png)
- [Questão 04 — Qualidade dos dados: faltantes, duplicadas e outliers](02_questoes/questao-04/README.md) · [gráfico](03_graficos/grafico-questao-04.png)
- [Questão 05 — Escala, codificação, divisão e pipeline](02_questoes/questao-05/README.md) · [gráfico](03_graficos/grafico-questao-05.png)
- [Questão 06 — Regressão linear: comprimento da pétala](02_questoes/questao-06/README.md) · [gráfico](03_graficos/grafico-questao-06.png)
- [Questão 07 — Regressão logística: probabilidade, odds e limiar](02_questoes/questao-07/README.md) · [gráfico](03_graficos/grafico-questao-07.png)
- [Questão 08 — k-NN e árvore de decisão](02_questoes/questao-08/README.md) · [gráfico](03_graficos/grafico-questao-08.png)
- [Questão 09 — Random Forest](02_questoes/questao-09/README.md) · [gráfico](03_graficos/grafico-questao-09.png)
- [Questão 10 — SVM, kernels e parâmetro C](02_questoes/questao-10/README.md) · [gráfico](03_graficos/grafico-questao-10.png)
- [Questão 11 — Métricas de classificação: matriz de confusão, AUC e custo](02_questoes/questao-11/README.md) · [gráfico](03_graficos/grafico-questao-11.png)
- [Questão 12 — Métricas de regressão e validação cruzada](02_questoes/questao-12/README.md) · [gráfico](03_graficos/grafico-questao-12.png)
- [Questão 13 — Overfitting e regularização](02_questoes/questao-13/README.md) · [gráfico](03_graficos/grafico-questao-13.png)
- [Questão 14 — K-Means por dentro](02_questoes/questao-14/README.md) · [gráfico](03_graficos/grafico-questao-14.png)
- [Questão 15 — Escolha de k e interpretação dos clusters](02_questoes/questao-15/README.md) · [gráfico](03_graficos/grafico-questao-15.png)
- [Questão 16 — Hierárquico, DBSCAN e comparação de métodos](02_questoes/questao-16/README.md) · [gráfico](03_graficos/grafico-questao-16.png)
- [Questão 17 — Redução de dimensionalidade: PCA e t-SNE](02_questoes/questao-17/README.md) · [gráfico](03_graficos/grafico-questao-17.png)
- [Questão 18 — Reprodutibilidade, interpretabilidade e análise de erros](02_questoes/questao-18/README.md) · [gráfico](03_graficos/grafico-questao-18.png)
- [Questão 19 — Comunicação de resultados: confiança](02_questoes/questao-19/README.md) · [gráfico](03_graficos/grafico-questao-19.png)
- [Questão 20 — Apresentação final e Canvas previsto × realizado](02_questoes/questao-20/README.md) · [gráfico](03_graficos/grafico-questao-20.png)

## Importante sobre o gabarito e resultados esperados

Os dados numéricos reproduzem a avaliação AV03 com semente 42. Como o PDF não transcreve alguns detalhes, as respostas das questões 16(d), 18(b) e 20(d) foram complementadas/conferidas pelo [notebook original já presente no repositório](../ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb). O notebook de apoio incluído neste pacote é independente; mantenha o Colab original como referência executável.

## Esclarecimento de métricas

Na questão 11(d), o limiar bayesiano para custos informados é C_FP/(C_FP+C_FN)=1/6≈0,167, supondo probabilidades calibradas; não se deve substituir custos por contagens FP/FN observadas. Na questão 19(b), a regra abaixo de 0,80 encaminha 28 flores (23,3%) e captura os 5 erros observados; o custo financeiro não pode ser calculado sem custo por revisão.
