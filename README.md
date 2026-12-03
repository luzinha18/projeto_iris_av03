# 📊 Avaliação AV03 — Machine Learning Aplicado (Base Iris · Aulas 1 a 20)

**Instituição:** CETAM · Curso Técnico em Inteligência Artificial  
**Componente Curricular:** Machine Learning Aplicado  
**Semente de Reprodutibilidade:** `SEED = 42`  

---

## 🔗 Links de Visualização Rápida (Acesso Compartilhado)

| Recurso | Descrição | Link Rápido |
| :--- | :--- | :--- |
| 📓 **Notebook Completo** | Código executado no Google Colab (Aulas 01 a 20) | [Abrir no Google Colab](./ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) |
| 📝 **Caderno de Questões** | Índice de respostas comentadas (Questões 01 a 20) | [Acessar Pasta `/questoes`](./questoes/README.md) |
| 📈 **Galeria de Gráficos** | Visualização numerada de todas as figuras geradas | [Acessar Pasta `/graficos`](./graficos/README.md) |
| 📄 **Base de Dados** | Base Iris usada pelo notebook | [Consultar o notebook original](./ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb) |

---

## 🎯 Resumo do Projeto e Resultados Esperados

O projeto utiliza a base **Iris** (150 amostras, 4 atributos morfométricos em cm e 3 espécies: *setosa*, *versicolor* e *virginica*) para resolver três frentes de Machine Learning:

1. **Classificação Supervisionada:** Identificar a espécie da flor.
2. **Regressão Supervisionada:** Estimar o comprimento da pétala (`comp_petala`).
3. **Aprendizado Não Supervisionado:** Descobrir agrupamentos naturais e reduzir dimensionalidade.

### Quadro de Metas vs. Resultados Esperados (Conjunto de Teste)

| Tarefa | Métrica Principal | Baseline | Meta Estabelecida | Resultado Esperado | Status |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Classificação (Espécie)** | Acurácia Global | `0,333` | `>= 0,930` | `0,933` (28/30 acertos) | ✅ Atingida |
| **Classificação (Espécie)** | Recall Mínimo por Classe | `0,000` | `>= 0,900` | `0,900` (*versicolor* / *virginica*) | ✅ Atingida |
| **Regressão (`comp_petala`)** | Coeficiente $R^2$ | `-0,002` | `>= 0,900` | `0,970` (MAE `~0,23 cm`) | ✅ Atingida |
| **Agrupamento ($k=3$)** | Silhueta / ARI | — | Estrutura clara | Silhueta `0,459` / ARI `0,620` | ✅ Atingida |

---

## 🗂️ Navegação Rápida por Questão

* **Fase 1 — Fundamentos e Definição:** [Q01](./questoes/questao_01.md) · [Q02](./questoes/questao_02.md)
* **Fase 2 — Exploração de Dados (EDA):** [Q03](./questoes/questao_03.md)
* **Fase 3 — Pré-processamento e Pipelines:** [Q04](./questoes/questao_04.md) · [Q05](./questoes/questao_05.md)
* **Fase 4 — Modelagem Supervisionada:** [Q06](./questoes/questao_06.md) · [Q07](./questoes/questao_07.md) · [Q08](./questoes/questao_08.md) · [Q09](./questoes/questao_09.md) · [Q10](./questoes/questao_10.md)
* **Fase 5 — Avaliação e Validação:** [Q11](./questoes/questao_11.md) · [Q12](./questoes/questao_12.md) · [Q13](./questoes/questao_13.md)
* **Fase 6 — Não Supervisionado (Clusters e Projeções):** [Q14](./questoes/questao_14.md) · [Q15](./questoes/questao_15.md) · [Q16](./questoes/questao_16.md) · [Q17](./questoes/questao_17.md)
* **Fase 7 — Comunicação, Interpretabilidade e Ética:** [Q18](./questoes/questao_18.md) · [Q19](./questoes/questao_19.md) · [Q20](./questoes/questao_20.md)


## Material complementar da AV03

Foi acrescentado um pacote complementar com resoluções comentadas e gráficos individuais, sem substituir os arquivos existentes.

- [Abrir o pacote — README e índice das questões 01–20](./material_av03_complementar/README.md)
- [Apresentação da avaliação e resultados esperados](./material_av03_complementar/README_AVALIACAO.md)
- [Notebook de apoio com as respostas comentadas](./material_av03_complementar/04_colab/resolucoes_av03.ipynb)
- [Notebook original completo de aulas 1–20](./ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb)
- [PDF original da avaliação](./material_av03_complementar/01_documentos/01-AVALIACAO-AV03-original.pdf)
