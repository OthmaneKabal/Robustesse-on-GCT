# Robustness of GNNs on Text-Derived Knowledge Graphs

[![Paper](https://img.shields.io/badge/Paper-EGC%202027-B31B1B.svg)](paper/EGC_2027.pdf)
[![Python](https://img.shields.io/badge/Python-3.10--3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TDGBench](https://img.shields.io/badge/TDGBench-2.0.0rc5-FFD21E)](https://github.com/OthmaneKabal/tdg-bench)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.5.1-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

This repository contains the code, data instructions and commands required to
reproduce the results of the EGC 2027 paper **“Étude de la robustesse des GNN
sur des graphes de connaissances construits à partir de textes”**. The
experiments compare GNNs on curated and text-derived knowledge graphs in the
Biomedical and DBpedia domains.

The experimental pipeline is based on the
[TDGBench](https://github.com/OthmaneKabal/tdg-bench) Python library. The
library revision and the dataset release are pinned so that later TDGBench
changes do not silently alter the results.

- **Paper:** [EGC 2027 manuscript](paper/EGC_2027.pdf)
- **Interactive demo:** for an easier start, explore
  [TDGBench Studio](https://huggingface.co/spaces/othmanekabal/tdgbench-studio).

## Installation

Python 3.10, 3.11 or 3.12 is required. Create and activate a virtual
environment:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install PyTorch first. Choose **one** of the following configurations.

CPU:

```bash
python -m pip install --upgrade pip
python -m pip install torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install torch_geometric==2.6.1 torch_scatter==2.1.2 torch_sparse==0.6.18 --find-links https://data.pyg.org/whl/torch-2.5.0+cpu.html
python -m pip install -r requirements.txt
```

NVIDIA GPU with CUDA 12.4:

```bash
python -m pip install --upgrade pip
python -m pip install torch==2.5.1 --index-url https://download.pytorch.org/whl/cu124
python -m pip install torch_geometric==2.6.1 torch_scatter==2.1.2 torch_sparse==0.6.18 --find-links https://data.pyg.org/whl/torch-2.5.0+cu124.html
python -m pip install -r requirements.txt
```

## Data

All data are stored under `Data/`. Large data files are ignored by Git.

### Public data

The public release contains the three open experimental data groups:

1. the GT2KG graph constructed from MedMentions;
2. the KGGen graph constructed from MedMentions;
3. the DBpedia-174 package, containing its reference graph and GT2KG graph.

It also contains the corpora, gold standards and ten predefined splits. The
following command downloads and verifies the immutable TDGBench `v2.0.0`
release from Hugging Face:

```bash
python scripts/download_data.py --destination Data
```

### Build UMLS-NCI

UMLS-NCI cannot be redistributed. You must hold a valid UMLS licence, obtain
the **UMLS 2024AB** release and load its RRF tables into MySQL before running
this step.

Set the database connection variables:

Linux/macOS:

```bash
export UMLS_DB_HOST=localhost
export UMLS_DB_PORT=3306
export UMLS_DB_USER=root
export UMLS_DB_PASSWORD='<your-password>'
export UMLS_DB_NAME=umls_2024ab
```

Windows PowerShell:

```powershell
$env:UMLS_DB_HOST = "localhost"
$env:UMLS_DB_PORT = "3306"
$env:UMLS_DB_USER = "root"
$env:UMLS_DB_PASSWORD = "<your-password>"
$env:UMLS_DB_NAME = "umls_2024ab"
```

Build the reference graph and its audited variants directly in
`Data/biomed/graphs/cg/`:

```bash
python scripts/build_umls_nci.py --data-dir Data --umls-release 2024AB
```

## Reproduce the experiments

The runner uses the paper protocol: seven GNN architectures plus the no-graph
MLP baseline, hidden dimensions `64`, `128`, `256` and `384`, ten stratified
splits, five training seeds, two message-passing layers, 200 neighbours per
layer, at most 200 epochs and early stopping with patience 30. Accuracy and
macro-F1 are recorded for every run.

### Sentence-BERT initial representations

Biomedical experiments on UMLS-NCI, GT2KG and KGGen:

```bash
python scripts/run_experiments.py --domain biomed --features sentence-bert --data-dir Data --device auto
```

DBpedia-174 experiments on the reference graph and GT2KG:

```bash
python scripts/run_experiments.py --domain dbpedia --features sentence-bert --data-dir Data --device auto
```

### Random initial representations

Biomedical experiments:

```bash
python scripts/run_experiments.py --domain biomed --features random --data-dir Data --device auto
```

DBpedia-174 experiments:

```bash
python scripts/run_experiments.py --domain dbpedia --features random --data-dir Data --device auto
```

Results are written under `results/<domain>/<features>/`. Completed runs are
persisted, so an interrupted command can be restarted safely. Use `--graphs`
or `--models` to run a subset; run `python scripts/run_experiments.py --help`
for the complete interface.

## Contact

For questions about the paper or the reproduction package, contact
[Othmane Kabal](mailto:othmane.kabal@univ-nantes.fr) or open a
[GitHub issue](https://github.com/OthmaneKabal/Robustesse-on-GCT/issues).
