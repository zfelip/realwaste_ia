# RealWaste - Avaliação 4

Trabalho da disciplina DCT1401 - Inteligência Artificial, do curso de Sistemas de Informação da UFRN/CERES, semestre 2026.2.

Aluno: Felipe Erik Brito Costa da Silva

Professor: Thommas K. S. Flores

## Objetivo

Aplicar técnicas de redução de dimensionalidade e agrupamento ao dataset RealWaste, composto por 4.752 imagens de resíduos distribuídas em nove classes. As imagens foram redimensionadas para 32 × 32 pixels e representadas por 3.072 atributos.

Foram utilizados PCA, t-SNE, K-Means, agrupamento hierárquico e DBSCAN. Os rótulos originais foram utilizados apenas na avaliação e interpretação dos agrupamentos.

## Estrutura do projeto

- notebooks/: notebooks com os experimentos e resultados.
- src/: funções auxiliares.
- data/processed/: dados processados gerados durante a execução.
- reports/figures/: gráficos e imagens.
- reports/tables/: tabelas de resultados.
- docs/: relatório do trabalho.
- requirements.txt: dependências do projeto.

## Execução

Utilize Python 3.12. Na raiz do projeto, instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Abra os notebooks no VS Code ou Jupyter e execute-os em ordem:

1. 01_carregamento_exploracao.ipynb
2. 02_pca.ipynb
3. 03_tsne.ipynb
4. 04_kmeans.ipynb
5. 05_hierarquico.ipynb
6. 06_dbscan.ipynb
7. 07_analise_integrada.ipynb

O dataset é baixado automaticamente pelo KaggleHub no primeiro notebook. Os dados processados e os resultados são armazenados durante a execução.

## Dataset

https://www.kaggle.com/datasets/joebeachcapital/realwaste

## Relatório

[Relatório da Avaliação 4](docs/relatorio_avaliacao4.pdf)
