# Questão 19 — Comunicação de resultados: confiança

**Aula/tema:** Comunicação e incerteza  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Totais

Flores: 3+25+44+48=**120**. Acertos: 1+22+44+48=**115**; erros=**5**; acurácia=115/120=**95,83%**. Os cinco erros estão nas faixas abaixo de 0,80: 2 em <0,60 e 3 em 0,60–0,80.

### b) Encaminhamento

Confiança <0,80 encaminha 3+25=**28 flores**, 28/120=**23,33%**. Captura os **5 erros observados** nesse conjunto, mas inclui 23 acertos (2+22=24 acertos dos encaminhados? Precisando: faixa<.6 tem 1 acerto/2 erros; faixa .6-.8 tem 22 acertos/3 erros; total 23 acertos e 5 erros. total 28). Logo, não confundir workload com número de erros; o custo operacional monetário depende do tempo/custo por revisão, não informado.

### c) Resumo para gestor

“No teste, o modelo classificou corretamente 93,3% das flores (intervalo de confiança de 83% a 100%). A avaliação usou 30 flores, dentro de uma base de 150. O intervalo é amplo, portanto a estimativa ainda tem incerteza. Os resultados justificam um piloto com acompanhamento e revisão dos casos incertos, não uma garantia de desempenho igual em qualquer população.”

### d) Nota da rubrica

Soma=4+3+3+4=14 de 16. Nota em 0–10 = 14/16×10 = **8,75**.

## Gráfico da questão

![Gráfico da questão 19](../../03_graficos/grafico-questao-19.png)

Acertos e totais em cada faixa de confiança; os valores da Tabela 19.2 somam 120.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
