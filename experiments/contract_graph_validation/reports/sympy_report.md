# SymPy Validation Report

## Scope
This report mirrors FC-DMM-001 and FC-DMM-002 symbolic obligations plus regime-boundary checks.

## Checks
- CLM-EXP-002::bound_formula [pass] H(n,b,d) = Piecewise((n*(d + 1), Eq(b, 1)), (n*(b**(d + 1) - 1)/(b - 1), True))
- CLM-EXP-001::ce1_adapter_violation [pass] Witness q=-1, p=2 violates adapter-closure implication Implies(q <= 0, p <= 0)
- CLM-EXP-003::regime_filter_fail_open [pass] Fail-open corresponds to out-of-regime condition: Ne(mode, 0)

## Regime Notes
- Ambient setting: finite DAG with typed adapters Y_u -> X_v and discrete controller actions.
- Out-of-regime runs (fail-open, opaque guards, unbounded branching) are diagnostics only.
