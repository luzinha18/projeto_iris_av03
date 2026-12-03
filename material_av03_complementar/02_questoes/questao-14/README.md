# Questão 14 — K-Means por dentro

**Aula/tema:** Agrupamento  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Passos

Escolhe k centroides iniciais; atribui cada observação ao centroide mais próximo; recalcula cada centroide como a média dos pontos atribuídos; repete atribuição/recalculo até convergência ou limite de iterações. Na implementação mencionada, compara-se com scikit-learn.

### b) Inércia e escala

Inércia é a soma das distâncias quadráticas dos pontos aos centroides de seus grupos. Padronizar as quatro medidas evita que unidades/amplitudes maiores dominem as distâncias; a escolha de escala ainda expressa uma decisão sobre a importância relativa.

### c) Inicialização

Início aleatório pode colocar centroides em posições ruins; mínimos locais diferentes explicam inércia máxima 192,037 frente a mínima 140,966. Recomenda-se múltiplas inicializações e escolher a solução de menor inércia; k-means++ tende a iniciar de modo mais disperso.

### d) ARI

ARI compara a partição produzida com rótulos de referência, ajustando concordâncias esperadas ao acaso; perto de 1 indica concordância, perto de 0 desempenho semelhante ao acaso (pode ser negativo). A espécie fica oculta durante ajuste para evitar transformar avaliação externa em supervisão; só se compara no final.

## Gráfico da questão

![Gráfico da questão 14](../../03_graficos/grafico-questao-14.png)

Faixas de inércia por inicialização, usando os valores da Tabela 14.4; a Tabela 14.2 também informa uma execução com inércia 18,047.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
