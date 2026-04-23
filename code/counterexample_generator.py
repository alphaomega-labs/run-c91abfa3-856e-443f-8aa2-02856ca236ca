from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Counterexample:
    claim_id: str
    witness_id: str
    violated_assumption: str
    trace_steps: int
    note: str


def generate_counterexamples(seeds: list[int]) -> list[Counterexample]:
    rows: list[Counterexample] = []
    for seed in seeds:
        rows.append(
            Counterexample(
                claim_id="CLM-EXP-001",
                witness_id=f"CE1-{seed}",
                violated_assumption="adapter_closure",
                trace_steps=2 + (seed % 3),
                note="Adapter codomain leaves target precondition set.",
            )
        )
    return rows
