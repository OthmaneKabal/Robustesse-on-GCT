# Robustness of GNNs on Text-Derived Knowledge Graphs

![Paper](https://img.shields.io/badge/Paper-EGC%202027%20(to%20appear)-B31B1B.svg)
[![Python](https://img.shields.io/badge/Python-3.10--3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TDGBench](https://img.shields.io/badge/TDGBench-2.0.0rc5-FFD21E)](https://github.com/OthmaneKabal/tdg-bench)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

This repository reproduces the results of the EGC 2027 paper **“Étude de la
robustesse des GNN sur des graphes de connaissances construits à partir de
textes”**. It is based on the
[TDGBench](https://github.com/OthmaneKabal/tdg-bench) library.

**Paper:** EGC 2027, to appear.

For an easier start, explore
[TDGBench Studio](https://huggingface.co/spaces/othmanekabal/tdgbench-studio).

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.\.venv\Scripts\Activate.ps1
```

> Neither `tdgbench` nor `tdg-bench` is currently published on PyPI. The
> declared package name is `tdg-bench` (imported as `tdg_bench`), so until its
> public release `requirements.txt` installs the pinned source revision.

## Data

The three text-derived graphs — GT2KG and KGGen for the Biomedical domain, and
GT2KG for DBpedia-174 — are publicly available. The DBpedia-174 reference graph,
corpora, annotations and fixed splits are included in the same release.

To obtain them, run:

```bash
python scripts/download_data.py --destination Data
```

### UMLS-NCI

UMLS-NCI is derived from the NCI vocabulary distributed in the licensed UMLS
Metathesaurus. Obtain the
[official UMLS 2024AB release](https://www.nlm.nih.gov/research/umls/licensedcontent/umlsarchives04.html),
load its RRF tables into a local MySQL database, then provide the connection:

```bash
export UMLS_DB_HOST=localhost
export UMLS_DB_PORT=3306
export UMLS_DB_USER=root
export UMLS_DB_PASSWORD='<your-password>'
export UMLS_DB_NAME=umls_2024ab
```

Build UMLS-NCI in `Data/` with:

```bash
python scripts/build_umls_nci.py --data-dir Data --umls-release 2024AB
```

## Reproduce the results

Each command evaluates the reference graph, the corresponding text-derived
graphs and the no-graph MLP baseline.

### Sentence-BERT initialization

Biomedical:

```bash
python scripts/run_experiments.py --domain biomed --features sentence-bert --data-dir Data --device auto
```

DBpedia-174:

```bash
python scripts/run_experiments.py --domain dbpedia --features sentence-bert --data-dir Data --device auto
```

### Random initialization

Biomedical:

```bash
python scripts/run_experiments.py --domain biomed --features random --data-dir Data --device auto
```

DBpedia-174:

```bash
python scripts/run_experiments.py --domain dbpedia --features random --data-dir Data --device auto
```

## Contact

[Othmane Kabal](mailto:othmane.kabal@univ-nantes.fr) —
[GitHub issues](https://github.com/OthmaneKabal/Robustesse-on-GCT/issues)
