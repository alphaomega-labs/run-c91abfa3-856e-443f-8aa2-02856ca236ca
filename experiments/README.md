# Contract Graph Validation Experiments

## Goal
Proof-first validation for FC-DMM-001 and FC-DMM-002 claims using Quarks graph-contract artifacts, symbolic checks, and controlled counterexample stress tests.

## Entrypoint
- `experiments/run_experiments.py --stage smoke`
- `experiments/run_experiments.py --stage full`

## Package Layout
- `experiments/src/adapters`: Quarks graph/contract snapshot extraction.
- `experiments/src/methods`: theorem-context formulas and deterministic runtime checks.
- `experiments/src/symbolic`: SymPy theorem and boundary audits.
- `experiments/src/generators`: counterexample and policy-trace generators.
- `experiments/src/analysis`: confidence-interval and robustness summaries.
- `experiments/src/reporting`: table and vector-PDF figure generation.
- `experiments/tests`: smoke/preflight tests.
- `experiments/configs/default.json`: run configuration.

## Reproducibility
- All runs append metadata to `experiments/experiment_log.jsonl`.
- Main outputs are stored under `experiments/contract_graph_validation/`.
- Figures/tables for manuscript handoff are written under `paper/figures` and `paper/tables`.
