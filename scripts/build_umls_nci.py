"""Build the licensed UMLS-NCI reference graph inside the TDGBench data root."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from tdg_bench import TDGBench


ENVIRONMENT_VARIABLES = (
    "UMLS_DB_HOST",
    "UMLS_DB_PORT",
    "UMLS_DB_USER",
    "UMLS_DB_PASSWORD",
    "UMLS_DB_NAME",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("Data"))
    parser.add_argument("--umls-release", default="2024AB")
    parser.add_argument("--source", default="NCI")
    parser.add_argument("--min-relation-frequency", type=int, default=50)
    parser.add_argument("--semantic-type-fraction", type=float, default=0.01)
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def required_environment() -> dict[str, str]:
    missing = [name for name in ENVIRONMENT_VARIABLES if name not in os.environ]
    if missing:
        raise SystemExit(
            "Missing UMLS database environment variables: " + ", ".join(missing)
        )
    return {name: os.environ[name] for name in ENVIRONMENT_VARIABLES}


def main() -> int:
    args = parse_args()
    config = required_environment()
    data_dir = args.data_dir.expanduser().resolve()
    data_dir.mkdir(parents=True, exist_ok=True)

    benchmark = TDGBench(data_root=data_dir)
    result = benchmark.build_curated_umls(
        db_host=config["UMLS_DB_HOST"],
        db_port=int(config["UMLS_DB_PORT"]),
        db_user=config["UMLS_DB_USER"],
        db_password=config["UMLS_DB_PASSWORD"],
        db_name=config["UMLS_DB_NAME"],
        umls_release=args.umls_release,
        path=data_dir,
        source=args.source,
        min_relation_frequency=args.min_relation_frequency,
        semantic_type_fraction=args.semantic_type_fraction,
        random_seed=args.seed,
    )

    print(f"UMLS-NCI graphs are ready in {result.output_dir}")
    for name, path in sorted(result.graphs.items()):
        print(f"- {name}: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
