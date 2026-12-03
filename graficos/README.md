# Galeria de gráficos numerados — AV03

[Voltar à apresentação geral](../README.md) · [Caderno de questões](../questoes/README.md)

Há uma figura para cada questão 01–20. As figuras das questões 03, 04 e 06–19 foram extraídas das imagens PNG já incorporadas nas saídas do notebook original; a figura da questão 05 combina a divisão informada na avaliação com a saída de escalonamento do Colab. As figuras das questões 01, 02 e 20 são gráficos explicativos produzidos a partir dos números do PDF.

Para exportar novamente as saídas do Colab e gerar as imagens ausentes, execute na raiz do repositório:

```bash
python graficos/exportar_graficos_notebook.py --overwrite
```

A opção `--overwrite` substitui explicitamente as imagens exportadas. Sem ela, o script interrompe se encontrar arquivos que seriam sobrescritos.

| Questão | Link ao enunciado/resposta | Descrição | Origem | Imagem |
|---:|---|---|---|---|
| **01** | [Questão 01](../questoes/questao_01.md) | Comparação das acurácias da regra manual e da árvore. | `Gráfico explicativo a partir dos números da avaliação` | [PNG](./fig_01_01_fundamentos_acuracia.png) |
| **02** | [Questão 02](../questoes/questao_02.md) | Baseline, acurácia-meta e recall-meta do projeto. | `Gráfico explicativo a partir dos números da avaliação` | [PNG](./fig_02_01_canvas_metas.png) |
| **03** | [Questão 03](../questoes/questao_03.md) | Distribuições e boxplots das medidas por espécie, extraídos do notebook. | `Saída PNG do notebook original` | [PNG](./fig_03_01_distribuicoes_eda.png) |
| **04** | [Questão 04](../questoes/questao_04.md) | Detecção de outliers pelo IQR na base original, saída do notebook. | `Saída PNG do notebook original` | [PNG](./fig_04_01_outliers_escalas.png) |
| **05** | [Questão 05](../questoes/questao_05.md) | Divisão estratificada e comparação de escalonadores (figura composta). | `Composição: PDF da avaliação + saída do notebook` | [PNG](./fig_05_01_divisao_pipeline.png) |
| **06** | [Questão 06](../questoes/questao_06.md) | Previsões e resíduos da regressão no notebook. | `Saída PNG do notebook original` | [PNG](./fig_06_01_regressao_petala.png) |
| **07** | [Questão 07](../questoes/questao_07.md) | Sigmoide e classificação probabilística do notebook. | `Saída PNG do notebook original` | [PNG](./fig_07_01_fronteira_logistica.png) |
| **08** | [Questão 08](../questoes/questao_08.md) | Árvore de decisão, regras e medidas de importância. | `Saída PNG do notebook original` | [PNG](./fig_08_01_arvore_decisao.png) |
| **09** | [Questão 09](../questoes/questao_09.md) | Random Forest: métricas e importância das variáveis. | `Saída PNG do notebook original` | [PNG](./fig_09_01_importancia_rf.png) |
| **10** | [Questão 10](../questoes/questao_10.md) | SVM linear e RBF em dados artificiais de luas. | `Saída PNG do notebook original` | [PNG](./fig_10_01_margens_svm.png) |
| **11** | [Questão 11](../questoes/questao_11.md) | Matriz de confusão e curvas ROC extraídas do notebook. | `Saída PNG do notebook original` | [PNG](./fig_11_01_matriz_confusao_roc.png) |
| **12** | [Questão 12](../questoes/questao_12.md) | Validação cruzada e desempenho dos modelos. | `Saída PNG do notebook original` | [PNG](./fig_12_01_curvas_aprendizado.png) |
| **13** | [Questão 13](../questoes/questao_13.md) | Curvas para diagnóstico de overfitting e underfitting. | `Saída PNG do notebook original` | [PNG](./fig_13_01_regularizacao_overfit.png) |
| **14** | [Questão 14](../questoes/questao_14.md) | K-Means nas medidas de pétala. | `Saída PNG do notebook original` | [PNG](./fig_14_01_kmeans_clusters.png) |
| **15** | [Questão 15](../questoes/questao_15.md) | Inércia e silhueta para escolha de k. | `Saída PNG do notebook original` | [PNG](./fig_15_01_cotovelo_silhueta.png) |
| **16** | [Questão 16](../questoes/questao_16.md) | Comparação dos métodos de agrupamento nas íris. | `Saída PNG do notebook original` | [PNG](./fig_16_01_dendrograma_dbscan.png) |
| **17** | [Questão 17](../questoes/questao_17.md) | PCA e t-SNE, combinados a partir das figuras do notebook. | `Saída PNG do notebook original` | [PNG](./fig_17_01_pca_tsne.png) |
| **18** | [Questão 18](../questoes/questao_18.md) | Importância e interpretações do modelo, extraídas do notebook. | `Saída PNG do notebook original` | [PNG](./fig_18_01_interpretabilidade_pdp.png) |
| **19** | [Questão 19](../questoes/questao_19.md) | Acertos e erros por faixa de confiança. | `Saída PNG do notebook original` | [PNG](./fig_19_01_confianca_erros.png) |
| **20** | [Questão 20](../questoes/questao_20.md) | Metas previstas e resultados no teste final. | `Gráfico explicativo a partir dos números da avaliação` | [PNG](./fig_20_01_canvas_metas_teste.png) |
