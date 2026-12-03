# Avaliação AV03 — Machine Learning Aplicado (Iris)

Pacote estruturado para consulta e versionamento no GitHub. A avaliação fornecida contém 20 questões, dados e métricas do notebook Iris executado com semente 42.

> **Escopo e transparência:** o arquivo enviado na conversa foi o PDF da avaliação. O repositório GitHub de destino já contém o notebook original `ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`; algumas respostas dependentes de tabelas ausentes no PDF foram conferidas com ele. Este pacote acrescenta um gabarito comentado e gráficos derivados dos dados da prova, sem substituir nem editar o Colab original. O notebook em `04_colab/` é um caderno de apoio independente, não respostas do aluno.

## Navegação rápida

- [Apresentação geral da avaliação](README_AVALIACAO.md)
- [Respostas comentadas — questões 01 a 20](02_questoes/)
- [Notebook completo original já existente no repositório](../ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb)
- [Notebook de apoio com respostas comentadas](04_colab/resolucoes_av03.ipynb) · [README do notebook](04_colab/README.md)
- [Gráficos numerados 01–20](03_graficos/)
- [PDF original da avaliação](01_documentos/01-AVALIACAO-AV03-original.pdf)
- [Dados citados e metadados](05_dados/resultados_extraidos.json)

## Estrutura

```text
01_documentos/     PDF original fornecido
02_questoes/       README separado por questão, com respostas e link do gráfico
03_graficos/       PNG numerados na mesma ordem das questões
04_colab/          notebook de apoio (não é o Colab original) e instruções
05_dados/          transcrição estruturada de resultados essenciais
README_AVALIACAO.md visão geral, critérios e limites da avaliação
```

## Como usar

Clone/baixe o ZIP, abra este README e navegue pelos links. Para abrir o notebook no Google Colab, carregue `04_colab/resolucoes_av03.ipynb` no Colab. As figuras pré-renderizadas também estão no diretório `03_graficos/`.

## Reprodutibilidade

Os gráficos foram gerados com Python/Matplotlib usando exclusivamente números explicitados no PDF. Quando o gráfico representa uma interpretação (em vez de um resultado bruto), isso está assinalado no README da questão. As figuras PNG já estão incluídas e prontas para visualização. Elas podem ser regeneradas em um ambiente Python com Matplotlib, usando os valores documentados no pacote; não reconstróem o treinamento original sem o `.ipynb` e a base usados no curso.


| Campo | Informação |
|---|---|
| **Instituição** | CETAM — Centro de Educação Tecnológica do Amazonas (Manaus - AM) |
| **Curso** | Técnico de Nível Médio em Inteligência Artificial |
| **Componente Curricular** | Machine Learning Aplicado — 60h |
| **Professora** | Priscila Gonçalves |
| **Aluno 1** | Lídia Amorim dos Santos |
| **Aluno 2** | Richardson Wilquer Ribeiro Rego |

| **Turma / Turno** | 2026/1 — Noturno |
| **Avaliação** | AV03 — Caderno de 20 Questões + Notebook Colab + Entrega Técnica GitHub |
| **Semente de Reprodutibilidade** | `SEED = 42` |
