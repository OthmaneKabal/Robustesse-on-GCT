"""Download the public TDGBench v2.0.0 data into the local Data directory."""

from __future__ import annotations

import argparse
from pathlib import Path

from huggingface_hub import snapshot_download


REPO_ID = "othmanekabal/TDGBench"
REVISION = "v2.0.0"

# Three public experimental groups: the two biomedical TDGs and the complete
# DBpedia package. UMLS-NCI is intentionally excluded because of its licence.
PUBLIC_PATTERNS = (
    "manifest.json",
    "LICENSE_DATA.md",
    "THIRD_PARTY_NOTICES.md",
    "biomed/manifest.json",
    "biomed/corpus/**",
    "biomed/gold_standard/**",
    "biomed/splits/**",
    "biomed/graphs/GT2KG_tdg/**",
    "biomed/graphs/kggen/**",
    "dbpedia/**",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--destination",
        type=Path,
        default=Path("Data"),
        help="Destination data root (default: Data).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    destination = args.destination.expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)

    snapshot_download(
        repo_id=REPO_ID,
        repo_type="dataset",
        revision=REVISION,
        local_dir=destination,
        allow_patterns=list(PUBLIC_PATTERNS),
    )

    # Loading the catalogue makes TDGBench validate the downloaded manifests.
    from tdg_bench import TDGBench

    benchmark = TDGBench(data_root=destination)
    datasets = benchmark.available_datasets()
    expected = {"biomed", "dbpedia"}
    if set(datasets) != expected:
        raise RuntimeError(
            f"Unexpected dataset catalogue {datasets!r}; expected {sorted(expected)!r}."
        )

    print(f"TDGBench {REVISION} public data are ready in {destination}")
    for dataset in datasets:
        print(f"- {dataset}: {', '.join(benchmark.available_graphs(dataset))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
