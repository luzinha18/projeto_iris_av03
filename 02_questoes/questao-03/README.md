# Questão 03 — Dicionário de dados e exploração (EDA)

**Aula/tema:** Exploração de dados  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Medida que separa setosa

**comp_petala**. A média de setosa (1,46 cm) fica 2,80 cm abaixo de versicolor (4,26) e 4,09 cm abaixo de virginica (5,55), diferenças muito maiores que os desvios informados (0,17; 0,47; 0,55). larg_petala também separa bem (0,24 contra 1,33 e 2,03), mas a separação absoluta das médias é maior no comprimento.

### b) Correlação não é causalidade

Não. A correlação 0,96 descreve associação, não prova que uma medida cause a outra. As médias de ambas crescem entre espécies, de modo que a separação entre grupos pode elevar a correlação geral; espécie, desenvolvimento e outros fatores podem explicar associação.

### c) Linhas diferentes

A comparação apontou duas linhas distintas (36 e 39); o PDF não informa uma causa conclusiva. O procedimento correto é investigar origem, versões e valores, não substituir silenciosamente. Registrar fonte, diferença encontrada e decisão (mantida a cópia do projeto ou aplicada correção documentada) preserva rastreabilidade.

### d) Sobreposição

O par que mais se sobrepõe é **versicolor e virginica**, especialmente nas medidas de pétala. Isso antecipa mais confusões entre essas classes; setosa tende a ficar mais separada.

## Gráfico da questão

![Gráfico da questão 03](../../03_graficos/grafico-questao-03.png)

Médias ± desvios-padrão de comprimento e largura da pétala por espécie, transcritos da Tabela 3.3.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
