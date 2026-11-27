# Data directory

This directory is the destination for the versioned public TDGBench data and
the locally reconstructed UMLS-NCI graph. Its generated contents are ignored
by Git.

Run from the repository root:

```bash
python scripts/download_data.py --destination Data
python scripts/build_umls_nci.py --data-dir Data --umls-release 2024AB
```
