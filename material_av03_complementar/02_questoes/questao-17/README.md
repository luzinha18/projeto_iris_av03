# Questão 17 — Redução de dimensionalidade: PCA e t-SNE

**Aula/tema:** Redução de dimensionalidade  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Componentes

São necessários **3 componentes** para manter pelo menos 99% (99,48%). Com 2, retêm-se 95,80%, perdendo **4,20%** da variância; também se perdem nuances das duas direções descartadas, embora tenham pouca variância. A acurácia de validação cruzada fornecida empata em 0,958 com 3 e 4 componentes.

### b) Cargas

PC1 (72,77%) combina positivamente comprimento/largura de pétala e comprimento de sépala (cargas 0,566; 0,581; 0,522) e negativamente largura de sépala (−0,263): eixo geral de tamanho/forma. PC2 (23,03%) é dominado por largura de sépala (0,926), com contribuições menores de comprimento de sépala (0,372), representando sobretudo essa dimensão.

### c) t-SNE

Cuidados: (1) fixar semente e comparar várias execuções/perplexidades; (2) não interpretar distâncias globais/tamanhos entre ilhas como quantitativos; (3) padronizar apropriadamente e escolher perplexity compatível com tamanho dos dados. Trustworthiness 0,990 em perplexity 20 é evidência de vizinhanças locais, mas não basta para declarar essa configuração “melhor”: avaliar estabilidade e finalidade/visualização.

### d) Maldição da dimensionalidade

A razão entre maior e menor distância aproxima-se de 0,158 em 1.000 dimensões: distâncias ficam relativamente parecidas. Métodos baseados em distância perdem contraste para definir vizinhos/grupos; seleção de atributos, redução dimensional e validação tornam-se importantes.

## Gráfico da questão

![Gráfico da questão 17](../../03_graficos/grafico-questao-17.png)

Variância explicada acumulada do PCA e medidas de trustworthiness do t-SNE.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
