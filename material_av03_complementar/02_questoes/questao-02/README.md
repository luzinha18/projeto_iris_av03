# Questão 02 — Canvas de projeto, vazamento de dados e critérios de sucesso

**Aula/tema:** Planejamento e vazamento  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) codigo_etiqueta

Não serve porque é artificial e não estará disponível/legítima no uso real; codifica a resposta ou informação posterior ao alvo, gerando vazamento e desempenho enganoso. Pergunta de verificação: **“Esta variável estaria disponível no momento real da previsão e foi obtida sem conhecer a resposta?”**

### b) Variáveis candidatas

(A) larg_petala e (C) comp_sepala são medidas legítimas de entrada, conforme o projeto. (B) especie_confirmada_pelo_botanico revela diretamente o rótulo-alvo e é vazamento. Se o momento de coleta dessas medidas mudar, isso deve ser conferido no contexto do uso.

### c) Tolerância a erros

Acurácia ≥ 0,93 em 30 casos exige ao menos ceil(27,9)=28 acertos, logo **no máximo 2 erros** (28/30 = 0,933). Há 10 casos por espécie; recall ≥ 0,90 exige 9 acertos em cada, portanto **no máximo 1 erro por espécie**.

### d) Critério mensurável

Exemplo: “No conjunto de teste bloqueado de 30 flores (10 por espécie), obter acurácia ≥ 0,93 (baseline 0,333) e recall ≥ 0,90 em cada espécie; para o alvo contínuo comp_petala, obter R² ≥ 0,90. O teste é usado somente na avaliação final.”

## Gráfico da questão

![Gráfico da questão 02](../../03_graficos/grafico-questao-02.png)

Visualização dos critérios de sucesso e do baseline declarados no enunciado; os limiares são metas, não novas medições.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
