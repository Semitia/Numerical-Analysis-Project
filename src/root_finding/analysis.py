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


def scan_secant_convergence_2d(
    runner: Callable[[float, float], MethodResult],
    x0_min: float,
    x0_max: float,
    x1_min: float,
    x1_max: float,
    samples_x0: int,
    samples_x1: int,
    target_root: float,
    root_tolerance: float = 1e-6,
) -> list[dict[str, object]]:
    """Evaluate secant convergence on a 2D initial-value grid."""
    if samples_x0 < 2 or samples_x1 < 2:
        raise ValueError("samples_x0 and samples_x1 must both be at least 2.")

    step_x0 = (x0_max - x0_min) / (samples_x0 - 1)
    step_x1 = (x1_max - x1_min) / (samples_x1 - 1)
    rows: list[dict[str, object]] = []

    for row_index in range(samples_x1):
        x1 = x1_min + row_index * step_x1
        for col_index in range(samples_x0):
            x0 = x0_min + col_index * step_x0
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


def write_convergence_svg_2d(
    rows: list[dict[str, object]],
    file_path: str,
    title: str,
    width: int = 760,
    height: int = 760,
) -> None:
    """Draw a 2D convergence map for secant initial pairs."""
    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    x0_values = sorted({float(row["x0"]) for row in rows})
    x1_values = sorted({float(row["x1"]) for row in rows})
    x0_min, x0_max = min(x0_values), max(x0_values)
    x1_min, x1_max = min(x1_values), max(x1_values)

    plot_left = 90
    plot_top = 80
    plot_width = width - 150
    plot_height = height - 150
    cell_width = plot_width / len(x0_values)
    cell_height = plot_height / len(x1_values)

    def map_x0(value: float) -> float:
        index = x0_values.index(value)
        return plot_left + index * cell_width

    def map_x1(value: float) -> float:
        index = x1_values.index(value)
        return plot_top + (len(x1_values) - 1 - index) * cell_height

    rects: list[str] = []
    for row in rows:
        x0 = float(row["x0"])
        x1 = float(row["x1"])
        color = "#1f77b4" if row["target_root"] else "#d62728" if row["converged"] else "#bdbdbd"
        rects.append(
            f'<rect x="{map_x0(x0):.2f}" y="{map_x1(x1):.2f}" '
            f'width="{cell_width + 0.15:.2f}" height="{cell_height + 0.15:.2f}" '
            f'fill="{color}" stroke="none" />'
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
  <rect width="100%" height="100%" fill="#ffffff" />
  <text x="{width / 2:.1f}" y="30" text-anchor="middle" font-size="22" font-family="Arial">{title}</text>
  <text x="{width / 2:.1f}" y="54" text-anchor="middle" font-size="12" font-family="Arial" fill="#555555">Blue: converges to target root, red: converges elsewhere, gray: no convergence</text>
  <rect x="{plot_left}" y="{plot_top}" width="{plot_width}" height="{plot_height}" fill="none" stroke="#333333" stroke-width="1.5" />
  {"".join(rects)}
  <text x="{plot_left}" y="{plot_top + plot_height + 28}" text-anchor="middle" font-size="12" font-family="Arial">{x0_min:.2f}</text>
  <text x="{plot_left + plot_width}" y="{plot_top + plot_height + 28}" text-anchor="middle" font-size="12" font-family="Arial">{x0_max:.2f}</text>
  <text x="{plot_left - 18}" y="{plot_top + plot_height}" text-anchor="end" font-size="12" font-family="Arial">{x1_min:.2f}</text>
  <text x="{plot_left - 18}" y="{plot_top + 4}" text-anchor="end" font-size="12" font-family="Arial">{x1_max:.2f}</text>
  <text x="{plot_left + plot_width / 2:.1f}" y="{height - 22}" text-anchor="middle" font-size="14" font-family="Arial">Initial value x0</text>
  <text x="24" y="{plot_top + plot_height / 2:.1f}" text-anchor="middle" font-size="14" font-family="Arial" transform="rotate(-90 24,{plot_top + plot_height / 2:.1f})">Initial value x1</text>
</svg>
"""

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(svg)


def write_convergence_matplotlib_2d(
    rows: list[dict[str, object]],
    file_path: str,
    title: str,
    dpi: int = 220,
) -> None:
    """Draw a 2D convergence map with matplotlib using nearest-neighbor pixels."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap

    directory = os.path.dirname(file_path)
    if directory:
        ensure_directory(directory)

    x0_values = sorted({float(row["x0"]) for row in rows})
    x1_values = sorted({float(row["x1"]) for row in rows})
    x0_index = {value: idx for idx, value in enumerate(x0_values)}
    x1_index = {value: idx for idx, value in enumerate(x1_values)}

    grid = [[0 for _ in x0_values] for _ in x1_values]
    for row in rows:
        x0 = float(row["x0"])
        x1 = float(row["x1"])
        # 0 gray: no convergence, 1 red: converges elsewhere, 2 blue: target root
        category = 2 if row["target_root"] else 1 if row["converged"] else 0
        grid[x1_index[x1]][x0_index[x0]] = category

    # origin="lower" expects y increasing upward, so grid order matches sorted x1_values
    cmap = ListedColormap(["#bdbdbd", "#d62728", "#1f77b4"])

    fig, ax = plt.subplots(figsize=(7.2, 7.2), dpi=dpi)
    ax.imshow(
        grid,
        origin="lower",
        interpolation="nearest",
        cmap=cmap,
        extent=[x0_values[0], x0_values[-1], x1_values[0], x1_values[-1]],
        aspect="equal",
    )
    ax.set_title(title)
    ax.set_xlabel("Initial value x0")
    ax.set_ylabel("Initial value x1")
    ax.set_xticks([x0_values[0], x0_values[-1]])
    ax.set_yticks([x1_values[0], x1_values[-1]])
    ax.set_facecolor("white")
    fig.tight_layout()
    fig.savefig(file_path, bbox_inches="tight")
    plt.close(fig)
