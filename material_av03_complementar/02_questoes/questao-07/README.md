# Questão 07 — Regressão logística: probabilidade, odds e limiar

**Aula/tema:** Classificação probabilística  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Sigmoide

p(0)=**0,500**; p(2)=1/(1+e⁻²)=7,389/8,389≈**0,881**; p(−2)=1/(1+e²)=1/8,389≈**0,119**.

### b) Odds ratio

Mantendo as demais variáveis constantes, aumento de 1 desvio-padrão em larg_petala multiplica as odds estimadas de virginica por **17,107**. Isso não significa multiplicar a probabilidade por 17,107.

### c) Verdadeiros positivos e trade-off

TP ≈ precisão × número previsto: limiar 0,20: 0,67×15≈**10**; 0,50: 0,90×10=**9**; 0,80: 1,00×6=**6**. O limiar baixo recupera mais virginicas (recall maior), mas inclui mais falsos alarmes; limiar alto eleva precisão, mas deixa passar mais casos.

### d) Escolha do limiar

Para triagem em que perder uma virginica é mais grave, escolheria **0,20** entre os três avaliados, pois recall=1,00 (confirmar o custo dos falsos alarmes e calibrar no conjunto de validação). A equipe responsável pelo uso — em diálogo com especialistas e partes interessadas — define o limiar conforme custos e capacidade operacional, não o algoritmo sozinho.

## Gráfico da questão

![Gráfico da questão 07](../../03_graficos/grafico-questao-07.png)

Precisão e recall nos três limiares informados.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
