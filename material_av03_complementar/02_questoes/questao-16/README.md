# Questão 16 — Hierárquico, DBSCAN e comparação de métodos

**Aula/tema:** Agrupamento por densidade e hierarquia  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Single e dendrograma

Single pode encadear pontos próximos em uma cadeia longa e deixar um grupo minúsculo (100/49/1), inflando a silhueta sem produzir agrupamento útil. O dendrograma mostra a sequência/altura das fusões; saltos e ramos ajudam a inspecionar cortes, mas não substituem avaliação substantiva.

### b) DBSCAN

eps é o raio da vizinhança; min_samples é o mínimo de pontos (conforme definição/implementação, incluindo o próprio ponto) para região densa. eps=0,3 deixa 120/150=**80%** como ruído e ARI 0,088, por isso reprova. eps=0,7 deixa 8/150=**5,33%** de ruído e encontra 2 grupos: satisfaz ≥2 grupos e ≤10% ruído.

### c) Luas e círculos

K-Means cria regiões de Voronoi convexas e favorece grupos compactos; falha em formatos não convexos (ARI 0,247/−0,003). DBSCAN segue regiões de densidade e recupera as formas artificiais (ARI 1,000) quando seus parâmetros são apropriados.

### d) Recomendação

Para descrever três grupos comparáveis às espécies, o notebook aceita **K-Means (k=3; ARI 0,620)** ou **hierárquico Ward (ARI 0,615)**; são grupos de tamanho parecido e fáceis de explicar. Para descrever a estrutura natural sem impor três grupos, **DBSCAN (eps=0,7)** revela dois blocos (setosa e versicolor+virginica), com 8 ruídos (5,3%). A escolha depende do formato esperado, do tamanho da base e da necessidade de explicação.

## Gráfico da questão

![Gráfico da questão 16](../../03_graficos/grafico-questao-16.png)

Comparação da Tabela 16.4 no notebook original já existente no repositório: ARI K-Means 0,620, Ward 0,615 e DBSCAN 0,532; DBSCAN deixa 8/150 = 5,3% como ruído.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
