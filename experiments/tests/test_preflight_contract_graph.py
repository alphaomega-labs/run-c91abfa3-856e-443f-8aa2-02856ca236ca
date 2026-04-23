from __future__ import annotations

from pathlib import Path

from experiments.run_experiments import load_config, preflight


class Args:
    stage = "smoke"
    workspace_root = "."
    output_dir = "experiments/contract_graph_validation_test"
    config = "experiments/configs/default.json"


def test_preflight_writes_reports() -> None:
    args = Args()
    cfg = load_config(Path(args.config))
    report = preflight(args, cfg)
    assert report["status"] == "ok"
    preflight_path = Path(args.output_dir) / "reports" / "preflight_report.json"
    assert preflight_path.exists()
