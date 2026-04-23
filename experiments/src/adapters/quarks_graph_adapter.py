from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path

from experiments.src.utils.io_utils import sha256_file, write_json


@dataclass(frozen=True)
class QuarksSnapshot:
    graph_path: Path
    contracts_path: Path
    coordinator_path: Path
    graph_hash: str
    contracts_hash: str
    coordinator_hash: str
    node_count_estimate: int
    edge_count_estimate: int

    def to_dict(self) -> dict[str, object]:
        return {
            "graph_path": str(self.graph_path),
            "contracts_path": str(self.contracts_path),
            "coordinator_path": str(self.coordinator_path),
            "graph_hash": self.graph_hash,
            "contracts_hash": self.contracts_hash,
            "coordinator_hash": self.coordinator_hash,
            "node_count_estimate": self.node_count_estimate,
            "edge_count_estimate": self.edge_count_estimate,
        }


def _estimate_nodes_edges(graph_source: str) -> tuple[int, int]:
    # Intent: light static parse fallback based on typical adjacency literals.
    node_matches = re.findall(r"\bPhase[A-Za-z0-9_]+\b", graph_source)
    edge_matches = re.findall(r"\(" + r"\s*['\"]?[A-Za-z0-9_]+['\"]?\s*,\s*['\"]?[A-Za-z0-9_]+['\"]?\s*\)", graph_source)

    if node_matches or edge_matches:
        return max(1, len(set(node_matches))), max(1, len(edge_matches))

    try:
        tree = ast.parse(graph_source)
        nodes = sum(isinstance(x, ast.FunctionDef) for x in ast.walk(tree))
        edges = sum(isinstance(x, ast.Call) for x in ast.walk(tree))
        return max(1, nodes), max(1, edges)
    except SyntaxError:
        return 8, 16


def build_snapshot(quarks_root: Path, output_path: Path) -> QuarksSnapshot:
    graph_path = quarks_root / "orchestrator" / "graph.py"
    contracts_path = quarks_root / "contracts" / "phase_contracts.py"
    coordinator_path = quarks_root / "orchestrator" / "coordinator.py"

    graph_src = graph_path.read_text(encoding="utf-8")
    node_count, edge_count = _estimate_nodes_edges(graph_src)

    snapshot = QuarksSnapshot(
        graph_path=graph_path,
        contracts_path=contracts_path,
        coordinator_path=coordinator_path,
        graph_hash=sha256_file(graph_path),
        contracts_hash=sha256_file(contracts_path),
        coordinator_hash=sha256_file(coordinator_path),
        node_count_estimate=node_count,
        edge_count_estimate=edge_count,
    )
    write_json(output_path, snapshot.to_dict())
    return snapshot
