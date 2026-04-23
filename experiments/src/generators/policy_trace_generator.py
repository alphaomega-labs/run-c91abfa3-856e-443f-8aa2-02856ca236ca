from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PolicyTrace:
    seed: int
    branching_b: int
    depth_d: int
    escalation_policy: str
    halt_steps: int
    safe_termination: bool


def generate_policy_traces(seeds: list[int], branching_b: int, depth_d: int, escalation_policy: str) -> list[PolicyTrace]:
    traces: list[PolicyTrace] = []
    for seed in seeds:
        steps = max(1, branching_b) * (depth_d + 1) + (seed % 5)
        if escalation_policy == "non_monotone":
            steps += 3
        traces.append(
            PolicyTrace(
                seed=seed,
                branching_b=branching_b,
                depth_d=depth_d,
                escalation_policy=escalation_policy,
                halt_steps=steps,
                safe_termination=escalation_policy == "monotone" and branching_b < 9999,
            )
        )
    return traces
