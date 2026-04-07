"""Helpers for convergence analysis, tables, and lightweight SVG plots."""

from __future__ import annotations

import csv
import math
import os
from typing import Callable, Iterable

from root_finding.methods import MethodResult


def ensure_directory(path: str) -> None:
    """Create the parent directory when needed."""
    os.makedirs(path, exist_ok=True)


def write_history_csv(result: MethodResult, file_path: str) -> None:
    """Save one iteration history as a CSV file."""
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["step", "x", "f(x)", "error"])
        for row in result.history:
            writer.writerow([row.step, row.x, row.fx, row.error])


def write_summary_csv(rows: Iterable[dict[str, object]], file_path: str) -> None:
    """Save a list of dictionaries to CSV."""
    rows = list(rows)
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    if not rows:
        raise ValueError("No rows were provided for summary CSV output.")

    headers = list(rows[0].keys())
    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def estimate_order(errors: list[float]) -> float | None:
    """Estimate local convergence order using the last three positive errors."""
    cleaned = [abs(value) for value in errors if value not in (None, 0) and abs(value) < 1]
    if len(cleaned) < 3:
        return None

    e_n2, e_n1, e_n = cleaned[-3], cleaned[-2], cleaned[-1]
    if e_n2 == 0 or e_n1 == 0 or e_n == 0:
        return None
    denominator = math.log(e_n1 / e_n2)
    if denominator == 0:
        return None
    return math.log(e_n / e_n1) / denominator


def estimate_linear_rate(errors: list[float]) -> float | None:
    """Estimate the asymptotic linear rate e_(n+1) / e_n from recent errors."""
    cleaned = [abs(value) for value in errors if value not in (None, 0)]
    if len(cleaned) < 2:
        return None

    rates: list[float] = []
    for previous, current in zip(cleaned[-5:-1], cleaned[-4:]):
        if previous != 0:
            rates.append(current / previous)

    if not rates:
        return None
    return sum(rates) / len(rates)


def scan_single_start_convergence(
    runner: Callable[[float], MethodResult],
    x_min: float,
    x_max: float,
    samples: int,
    target_root: float,
    root_tolerance: float = 1e-6,
) -> list[dict[str, object]]:
    """Evaluate convergence for one-start iterations on a uniform grid."""
    if samples < 2:
        raise ValueError("samples must be at least 2.")

    step = (x_max - x_min) / (samples - 1)
    rows: list[dict[str, object]] = []
    for index in range(samples):
        x0 = x_min + index * step
        result = runner(x0)
        hits_target = result.converged and abs(result.root - target_root) <= root_tolerance
        rows.append(
            {
                "x0": x0,
                "converged": int(result.converged),
                "target_root": int(hits_target),
                "iterations": result.iterations,
                "root": result.root,
                "message": result.message,
            }
        )
    return rows


def scan_secant_convergence(
    runner: Callable[[float, float], MethodResult],
    x_min: float,
    x_max: float,
    samples: int,
    offset: float,
    target_root: float,
    root_tolerance: float = 1e-6,
) -> list[dict[str, object]]:
    """Evaluate convergence for secant iterations with x1 = x0 + offset."""
    if samples < 2:
        raise ValueError("samples must be at least 2.")

    step = (x_max - x_min) / (samples - 1)
    rows: list[dict[str, object]] = []
    for index in range(samples):
        x0 = x_min + index * step
        x1 = x0 + offset
        result = runner(x0, x1)
        hits_target = result.converged and abs(result.root - target_root) <= root_tolerance
        rows.append(
            {
                "x0": x0,
                "x1": x1,
                "converged": int(result.converged),
                "target_root": int(hits_target),
                "iterations": result.iterations,
                "root": result.root,
                "message": result.message,
            }
        )
    return rows


def summarize_scan(rows: list[dict[str, object]]) -> dict[str, float]:
    """Compute coarse statistics from a convergence scan."""
    total = len(rows)
    converged_rows = [row for row in rows if row["converged"]]
    target_rows = [row for row in rows if row["target_root"]]
    return {
        "total_samples": float(total),
        "converged_samples": float(len(converged_rows)),
        "target_samples": float(len(target_rows)),
        "converged_ratio": len(converged_rows) / total if total else 0.0,
        "target_ratio": len(target_rows) / total if total else 0.0,
    }


def write_convergence_svg(
    rows: list[dict[str, object]],
    file_path: str,
    title: str,
    x_key: str = "x0",
    width: int = 960,
    height: int = 260,
) -> None:
    """Draw a simple 1D convergence-range plot as SVG."""
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    x_values = [float(row[x_key]) for row in rows]
    x_min = min(x_values)
    x_max = max(x_values)
    plot_left = 70
    plot_right = width - 30
    axis_y = height // 2

    def map_x(value: float) -> float:
        if x_max == x_min:
            return (plot_left + plot_right) / 2
        ratio = (value - x_min) / (x_max - x_min)
        return plot_left + ratio * (plot_right - plot_left)

    points: list[str] = []
    for row in rows:
        value = float(row[x_key])
        color = "#1f77b4" if row["target_root"] else "#d62728" if row["converged"] else "#999999"
        points.append(f'<circle cx="{map_x(value):.2f}" cy="{axis_y}" r="3" fill="{color}" />')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
  <rect width="100%" height="100%" fill="#ffffff" />
  <text x="{width / 2:.1f}" y="28" text-anchor="middle" font-size="20" font-family="Arial">{title}</text>
  <text x="{width / 2:.1f}" y="52" text-anchor="middle" font-size="12" font-family="Arial" fill="#555555">Blue: converges to target root, red: converges elsewhere, gray: no convergence</text>
  <line x1="{plot_left}" y1="{axis_y}" x2="{plot_right}" y2="{axis_y}" stroke="#333333" stroke-width="2" />
  <text x="{plot_left}" y="{axis_y + 24}" text-anchor="middle" font-size="12" font-family="Arial">{x_min:.2f}</text>
  <text x="{plot_right}" y="{axis_y + 24}" text-anchor="middle" font-size="12" font-family="Arial">{x_max:.2f}</text>
  {"".join(points)}
</svg>
"""

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(svg)
