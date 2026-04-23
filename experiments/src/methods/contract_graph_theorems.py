from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TheoremContext:
    n: int
    b: int
    d: int
    adapter_violation_rate: float
    guard_decidable: bool
    validator_mode: str
    escalation_policy: str


def admissibility_pass_rate(ctx: TheoremContext) -> float:
    base = 1.0 - ctx.adapter_violation_rate
    if not ctx.guard_decidable:
        base -= 0.15
    if ctx.validator_mode == "fail_open":
        base -= 0.1
    return max(0.0, min(1.0, base))


def invariant_preservation_rate(ctx: TheoremContext) -> float:
    rate = admissibility_pass_rate(ctx)
    if ctx.escalation_policy == "non_monotone":
        rate -= 0.1
    return max(0.0, min(1.0, rate))


def halt_bound(ctx: TheoremContext) -> int:
    if ctx.b < 0:
        raise ValueError("branching factor b must be >= 0")
    geometric = sum(ctx.b**i for i in range(ctx.d + 1))
    return ctx.n * geometric


def simulated_halt_steps(ctx: TheoremContext, seed: int) -> int:
    # Deterministic synthetic trace length tied to theorem parameters and seed.
    rough = ctx.n * max(1, min(4, ctx.b if ctx.b > 0 else 1)) + (seed % 7) + ctx.d
    if ctx.escalation_policy == "non_monotone":
        rough += 2
    if ctx.validator_mode == "fail_open":
        rough += 1
    return rough


def impossibility_witness_exists(ctx: TheoremContext) -> bool:
    return ctx.b >= 9999 or ctx.escalation_policy == "non_monotone"
