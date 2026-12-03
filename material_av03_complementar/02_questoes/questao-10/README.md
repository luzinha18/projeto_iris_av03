# Questão 10 — SVM, kernels e parâmetro C

**Aula/tema:** SVM  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) C

C controla a penalização de erros/margens violadas: C maior ajusta mais rigidamente os dados e pode reduzir a margem ou aumentar sobreajuste. No poly, C=0,1 teve acurácia treino/validação 0,833/0,800 e 66 vetores de suporte; C=10 e 100 chegaram a 0,989/0,967, com 20 e 12 vetores. Menos vetores não significa automaticamente melhor generalização.

### b) RBF e luas

As luas têm fronteira não linear; o kernel RBF pode formar fronteiras curvas, ao contrário do linear, explicando 0,933 contra 0,856. Isso não demonstra que RBF seja melhor na Iris: conjunto, geometria, hiperparâmetros e validação são diferentes.

### c) Diferenças inconclusivas

Uma única divisão de validação pequena tem variabilidade; diferenças podem depender de quais flores caíram nela. Use validação cruzada estratificada (idealmente repetida), compare médias e dispersões e faça seleção dentro do treino.

### d) Fluxo Wine

Fluxo metodológico: definir alvo e métrica/baseline → separar teste estratificado e mantê-lo intocado → ajustar preparação/modelos e hiperparâmetros só em treino (CV) → escolher modelo → ajustar configuração selecionada no treino → abrir teste uma única vez e reportar 0,972. O número é estimativa honesta se essa separação e ausência de vazamento foram respeitadas; o PDF resume, mas não detalha todo o protocolo, então a confiabilidade depende dessa condição.

## Gráfico da questão

![Gráfico da questão 10](../../03_graficos/grafico-questao-10.png)

Acurácia treino/validação e número de vetores de suporte para o kernel polinomial; dados artificiais de luas.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
