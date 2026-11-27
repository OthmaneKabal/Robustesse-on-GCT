"""Run the EGC 2027 TDGBench experiments for one domain and feature type."""

from __future__ import annotations

import argparse
from pathlib import Path

from tdg_bench import TDGBench


SENTENCE_BERT = "sentence-transformers/all-MiniLM-L6-v2"
HIDDEN_DIMS = (64, 128, 256, 384)
TRAINING_SEEDS = (1, 2, 3, 4, 5)
GNN_MODELS = (
    "GCN",
    "GAT",
    "RGCN",
    "TransEGCN_conv",
    "TransEGCN_attn",
    "RotatEGCN_conv",
    "RotatEGCN_attn",
)
DOMAIN_GRAPHS = {
    "biomed": ("cg", "GT2KG_tdg", "kggen"),
    "dbpedia": ("cg", "GT2KG_tdg"),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", choices=tuple(DOMAIN_GRAPHS), required=True)
    parser.add_argument(
        "--features", choices=("sentence-bert", "random"), required=True
    )
    parser.add_argument("--data-dir", type=Path, default=Path("Data"))
    parser.add_argument("--results-dir", type=Path, default=Path("results"))
    parser.add_argument("--device", default="auto")
    parser.add_argument(
        "--graphs",
        nargs="+",
        help="Optional graph subset. Defaults to every graph in the domain.",
    )
    parser.add_argument(
        "--models",
        nargs="+",
        choices=GNN_MODELS,
        help="Optional GNN subset. Defaults to all seven architectures.",
    )
    parser.add_argument(
        "--skip-mlp", action="store_true", help="Do not evaluate the MLP baseline."
    )
    parser.add_argument("--num-workers", type=int, default=0)
    return parser.parse_args()


def validate_graphs(domain: str, requested: list[str] | None) -> tuple[str, ...]:
    defaults = DOMAIN_GRAPHS[domain]
    selected = defaults if requested is None else tuple(requested)
    unknown = set(selected) - set(defaults)
    if unknown:
        raise SystemExit(
            f"Unknown graph(s) for {domain}: {', '.join(sorted(unknown))}. "
            f"Choose from: {', '.join(defaults)}."
        )
    return selected


def main() -> int:
    args = parse_args()
    data_dir = args.data_dir.expanduser().resolve()
    if not (data_dir / "manifest.json").is_file():
        raise SystemExit(
            f"No TDGBench data manifest in {data_dir}. "
            "Run scripts/download_data.py first."
        )

    graphs = validate_graphs(args.domain, args.graphs)
    models = tuple(args.models or GNN_MODELS)
    feature_model = SENTENCE_BERT if args.features == "sentence-bert" else None
    output_root = (
        args.results_dir.expanduser().resolve() / args.domain / args.features
    )
    output_root.mkdir(parents=True, exist_ok=True)

    benchmark = TDGBench(data_root=data_dir)
    available = set(benchmark.available_graphs(args.domain))
    missing = set(graphs) - available
    if missing:
        detail = ""
        if args.domain == "biomed" and "cg" in missing:
            detail = " Build UMLS-NCI with scripts/build_umls_nci.py."
        raise SystemExit(
            f"Missing graph(s) in {data_dir}: {', '.join(sorted(missing))}.{detail}"
        )

    common = {
        "hidden_dims": HIDDEN_DIMS,
        "training_seeds": TRAINING_SEEDS,
        "feature_seed": 42,
        "feature_dim": 384,
        "initial_embedding_model": feature_model,
        "metrics": ("accuracy", "f1_macro"),
        "selection_metric": "f1_macro",
        "num_layers": 2,
        "dropout": 0.5,
        "learning_rate": 0.01,
        "weight_decay": 5e-4,
        "num_neighbors": (200, 200),
        "max_epochs": 200,
        "patience": 30,
        "device": args.device,
        "num_workers": args.num_workers,
        "persist": True,
        "resume": True,
        "verify_graph": True,
    }

    for graph in graphs:
        print(f"\n=== {args.domain}/{graph} | {args.features} ===", flush=True)
        benchmark.unified_evaluation(
            dataset=args.domain,
            graph=graph,
            models=models,
            results_dir=output_root / graph,
            **common,
        )

    if not args.skip_mlp:
        print(f"\n=== {args.domain}/MLP | {args.features} ===", flush=True)
        benchmark.unified_evaluation(
            dataset=args.domain,
            graph=None,
            model="MLP",
            results_dir=output_root / "MLP",
            **common,
        )

    print(f"\nResults are available in {output_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
