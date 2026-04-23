from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
try:
    import seaborn as sns  # type: ignore
except Exception:
    sns = None

from experiments.src.analysis.theorem_boundary_analysis import bootstrap_ci
from experiments.src.utils.io_utils import ensure_dir

if sns is not None:
    sns.set_theme(style="whitegrid", palette="colorblind")
else:
    plt.style.use("default")


def write_table(path: Path, rows: list[dict[str, object]]) -> None:
    ensure_dir(path.parent)
    if not rows:
        raise ValueError("rows must be non-empty")
    fieldnames = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def figure_invariant_boundary(path: Path, xs: list[float], ys: list[float], labels: list[str]) -> None:
    ensure_dir(path.parent)
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    for idx, label in enumerate(labels):
        ax.plot(xs, ys[idx::len(labels)], marker="o", linewidth=2.0, label=label)
    ax.set_xlabel("Adapter violation rate")
    ax.set_ylabel("Invariant preservation rate")
    ax.set_title("Invariant Preservation Boundary")
    ax.legend(title="Validator mode")
    fig.tight_layout()
    fig.savefig(path, format="pdf")
    plt.close(fig)


def figure_halt_envelope(path: Path, bounded_steps: list[float], unbounded_steps: list[float]) -> None:
    ensure_dir(path.parent)
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.0), sharey=True)

    m_b, lo_b, hi_b = bootstrap_ci(bounded_steps)
    m_u, lo_u, hi_u = bootstrap_ci(unbounded_steps)

    axes[0].bar(["bounded"], [m_b], yerr=[[m_b - lo_b], [hi_b - m_b]], capsize=5, color="#2a9d8f", label="95% CI")
    axes[1].bar(["unbounded"], [m_u], yerr=[[m_u - lo_u], [hi_u - m_u]], capsize=5, color="#e76f51", label="95% CI")

    axes[0].set_ylabel("Halt steps")
    axes[0].set_title("Bounded regime")
    axes[1].set_title("Unbounded regime")
    for ax in axes:
        ax.set_xlabel("Controller regime")
        ax.legend()
    fig.tight_layout()
    fig.savefig(path, format="pdf")
    plt.close(fig)


def figure_regime_mismatch_panels(path: Path, strict_vals: list[float], relaxed_vals: list[float], out_vals: list[float]) -> None:
    ensure_dir(path.parent)
    fig, axes = plt.subplots(1, 3, figsize=(11.0, 3.8), sharey=True)
    data = [("Strict", strict_vals, "#1d3557"), ("Relaxed", relaxed_vals, "#457b9d"), ("Out", out_vals, "#e63946")]
    for ax, (name, vals, color) in zip(axes, data):
        m, lo, hi = bootstrap_ci(vals)
        ax.bar([name], [m], yerr=[[m - lo], [hi - m]], capsize=4, color=color, label="95% CI")
        ax.set_xlabel("Regime filter")
        ax.set_title(f"{name} theorem applicability")
        ax.legend()
    axes[0].set_ylabel("Regime match precision")
    fig.tight_layout()
    fig.savefig(path, format="pdf")
    plt.close(fig)
