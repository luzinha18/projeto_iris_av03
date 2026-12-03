# Questão 02 — Aula 2: Etapas de um Projeto de ML e Critérios de Sucesso

[⬅️ Anterior: Questão 01](./questao_01.md) | [🏠 Início AV03](../README.md) | [Próxima: Questão 03 ➡️](./questao_03.md)

---

### 📋 Contexto da Aula
Definição do Canvas de Projeto de ML, análise de vazamento de dados (*data leakage*) com a variável artificial `codigo_etiqueta` e cálculo das metas no conjunto de teste.

---

### ✅ Respostas

#### **Letra a) Diagnóstico de vazamento de dados (`codigo_etiqueta`)**
A coluna `codigo_etiqueta` é artificial e carrega informação gerada **após** a identificação da espécie pelo botânico, entregando indiretamente a resposta. Como essa informação não existirá no momento real da medição em campo, a acurácia de `0,980` é enganosa e caracteriza **vazamento de dados (*data leakage*)**.  
* **Pergunta de verificação:** *"Esta variável estará legitimamente disponível no momento em que o modelo precisar fazer a previsão?"*

#### **Letra b) Classificação das variáveis candidatas**
* **(A) `larg_petala`:** **Não é vazamento** — é uma medida física legítima coletada antes da identificação.
* **(B) `especie_confirmada_pelo_botanico`:** **É vazamento** — revela diretamente a classe-alvo que o modelo deveria prever.
* **(C) `comp_sepala`:** **Não é vazamento** — é uma medida morfométrica legítima da flor.

#### **Letra c) Cálculo de acertos mínimos e tolerância a erros no teste ($N = 30$)**
* **Acurácia Global ($\ge 0,93$):** Em $30$ flores, exige $0,93 \times 30 = 27,9$ acertos. Como o número de acertos é inteiro, são necessários **no mínimo 28 acertos** ($28/30 = 0,933$), tolerando **no máximo 2 erros** no total.
* **Recall por Espécie ($\ge 0,90$):** Como há $10$ flores de cada espécie no teste, exige-se $0,90 \times 10 =$ **no mínimo 9 acertos por classe**, admitindo **no máximo 1 falso negativo por espécie**.

#### **Letra d) Redação do critério de sucesso mensurável**
> *"No conjunto de teste independente, composto por 30 flores (10 de cada espécie), o modelo final deverá alcançar acurácia $\ge 0,93$, recall $\ge 0,90$ para cada espécie individualmente e $R^2 \ge 0,90$ na regressão de `comp_petala`, superando o baseline de classificação (`0,333`) em uma única avaliação final."*

---

[⬅️ Anterior: Questão 01](./questao_01.md) | [🏠 Início AV03](../README.md) | [Próxima: Questão 03 ➡️](./questao_03.md)
### 📈 Gráfico da Questão 02

![Figura da Questão 02: Baseline, acurácia-meta e recall-meta do projeto.](../graficos/fig_02_01_canvas_metas.png)

[Abrir a imagem em tamanho original](../graficos/fig_02_01_canvas_metas.png)
