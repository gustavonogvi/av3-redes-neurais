# av3-redes-neurais

Trabalho 3 — Classificação de fontes tipográficas com redes neurais convolucionais.

**Disciplina:** T326 Ciência de Dados · Prof. Rilder de Sousa Pires · UNIFOR  
**Integrantes:** Gustavo Vinhas Nogueira · Wadson Gurgel Sátiro

---

## Sobre o projeto

Pipeline completo de classificação de imagens usando o dataset [20 Fonts Classification](https://www.kaggle.com/datasets/samoilovmikhail/20-fonts-classification) (20.000 imagens, 20 classes).

Dois modelos foram treinados e comparados:

| Modelo | Acurácia (teste) | F1-macro |
|---|---|---|
| CNN simples (do zero) | 99,57% | 0,9957 |
| ResNet18 (transfer learning) | 99,93% | 0,9993 |

## Estrutura

```
av3-redes-neurais/
├── notebooks/
│   ├── 01_eda.ipynb            # Análise exploratória
│   ├── 02_preprocessing.ipynb  # Pré-processamento e splits
│   ├── 03_training.ipynb       # Treinamento dos modelos
│   └── 04_evaluation.ipynb     # Avaliação e métricas
├── reports/
│   ├── relatorio_av3.pdf       # Relatório técnico
│   ├── gerar_relatorio.py      # Script para regenerar o PDF
│   └── figures/                # Figuras geradas pelos notebooks
├── src/                        # Código reutilizável
├── requirements.txt
└── README.md
```

> `data/` e `models/` não são versionados — veja as instruções abaixo.

## Instalação

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

## Download do dataset

```bash
# Requer conta no Kaggle e token configurado
kaggle datasets download -d samoilovmikhail/20-fonts-classification -p data/ --unzip
```

O token do Kaggle fica em `~/.kaggle/access_token` (formato `KGAT_...`).  
Após o download, a estrutura esperada é:

```
data/
├── files/          # 20.000 arquivos PNG
└── metadata.csv    # colunas: FileName, Font, Text
```

## Execução

Abrir o Jupyter e rodar os notebooks em ordem:

```bash
jupyter lab
```

1. `01_eda.ipynb` — análise exploratória
2. `02_preprocessing.ipynb` — pré-processamento e DataLoaders
3. `03_training.ipynb` — treinamento (salva checkpoints em `models/`)
4. `04_evaluation.ipynb` — avaliação final

O treinamento foi executado com GPU (NVIDIA RTX 3050); em CPU o tempo será maior.  
Seed fixada em `42` — resultados são reprodutíveis.
