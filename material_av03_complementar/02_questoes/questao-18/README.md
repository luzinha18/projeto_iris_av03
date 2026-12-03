# Questão 18 — Reprodutibilidade, interpretabilidade e análise de erros

**Aula/tema:** Reprodutibilidade  
**Fonte:** avaliação AV03 em `01_documentos/`.

## Respostas comentadas

### a) Semente

Sem semente aparecem **2** valores distintos (0,933 e 0,900); com semente 42 aparece **1** valor (0,933). Fixar a semente torna partições/inicializações aleatórias reproduzíveis no mesmo ambiente, facilitando auditoria e comparação; não garante identidade em todo hardware/versão.

### b) Seis arquivos e segurança

Os seis artefatos do notebook são: `README.md` (documentação), `iris.csv` (dados), `metricas.json` (métricas finais), `modelo_classificacao.joblib` e `modelo_regressao.joblib` (modelos salvos) e `requirements.txt` (dependências/versões). Podem ir ao `.gitignore` caches (`__pycache__/`, `.ipynb_checkpoints/`) e modelos grandes (`*.joblib`), conforme a política do projeto. Nunca subir senhas, chaves de API ou dados pessoais reais; confira também licença e autorização dos dados.

### c) Importâncias

As três medidas concordam que larg_petala e comp_petala lideram. A ordem dos atributos de sépala varia: o coeficiente logístico dá maior peso absoluto a **comp_sepala** que a larg_sepala; a floresta por impureza também favorece comp_sepala, enquanto permutação põe larg_sepala ligeiramente acima. Os métodos medem coisas diferentes, atributos correlacionados repartem importância e importância não demonstra causalidade.

### d) Acertos e recall

Acurácia global=(40+38+37)/120=**115/120=0,9583 (95,8%)**. Recall: setosa 40/40=**1,00**; versicolor 38/40=**0,95**; virginica 37/40=**0,925**. Erros: 2 versicolor e 3 virginica. Examinar pares confundidos e casos, validar causas e discutir coleta/limiar; não corrigir ou excluir automaticamente sem evidência.

## Gráfico da questão

![Gráfico da questão 18](../../03_graficos/grafico-questao-18.png)

Importâncias de três métodos e contagem de acertos por classe conforme o enunciado.

## Observação de uso

Este material é um gabarito comentado para estudo, elaborado principalmente com base no PDF e complementado em pontos específicos pelo notebook original já existente no repositório. Não é resposta preenchida pelo aluno; confira as convenções da aula e execute o Colab original para reproduzir as métricas.
