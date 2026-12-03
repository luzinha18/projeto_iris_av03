# Questão 15 — Escolha de k e interpretação dos clusters

**Aula/tema:** Seleção e interpretação de clusters  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Escolha de k

Silhueta aponta **k=2** (0,580), mas o notebook escolhe **k=3** para examinar uma partição que separa setosa e subdivide o grupo versicolor/virginica, aproximando a pergunta didática sobre as três espécies. É uma decisão de objetivo/interpretação, não uma vitória universal de uma métrica.

### b) Pureza

Rotulando cada grupo pela classe majoritária: corretos = 50 + 39 + 36 = 125; pureza = 125/150 = **0,8333 (83,3%)**.

### c) Queda de inércia

k=2→3: 223,732−140,966=**82,766**. k=3→4: 140,966−114,618=**26,348**. A inércia não basta pois nunca aumenta quando se adiciona cluster; tende a favorecer k maior. Silhueta, interpretabilidade e objetivo devem ser considerados.

### d) Padronização

No experimento reportado, sem padronizar ARI=0,730 e silhueta=0,553; padronizado, ARI=0,620 e silhueta=0,459. A transformação mudou os pesos relativos das medidas e piorou esses índices nesse objetivo específico. Lição: escalar não melhora sempre; comparar decisões de escala justificadas e validar a estrutura no contexto.

## Gráfico da questão

![Gráfico da questão 15](../../03_graficos/grafico-questao-15.png)

Inércia e silhueta para k=2,3,4 e pureza de k=3; valores transcritos do enunciado.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
