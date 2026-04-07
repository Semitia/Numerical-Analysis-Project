"""Problem 3: compare convergence, convergence range, and speed."""

from __future__ import annotations

from problem1_bisection import run as run_problem1
from problem2_iterations import run as run_problem2
from root_finding.analysis import write_summary_csv


def run(output_dir: str = "outputs") -> list[dict[str, object]]:
    """Collect a concise comparison table for Problems 1-3."""
    problem1 = run_problem1(output_dir=output_dir)
    problem2 = run_problem2(output_dir=output_dir)

    rows = [
        {
            "method": "bisection",
            "problem": "problem1",
            "converged": int(problem1.converged),
            "root": problem1.root,
            "iterations": problem1.iterations,
            "target_ratio": 1.0,
            "note": "Robust but relatively slow; guarantees interval shrinkage.",
        }
    ]

    notes = {
        "phi1_fixed_point": "The chosen fixed-point map is not contractive near the root and fails to converge on the scanned interval.",
        "phi2_newton": "Fast local quadratic convergence; also shows a wide convergence range in the numerical scan.",
        "phi3_secant": "Superlinear convergence without derivatives; slightly slower than Newton in this problem.",
    }

    for name, result in problem2["single_runs"].items():
        rows.append(
            {
                "method": name,
                "problem": "problem2-3",
                "converged": int(result.converged),
                "root": result.root,
                "iterations": result.iterations,
                "target_ratio": problem2["scan_summaries"][name]["target_ratio"],
                "note": notes[name],
            }
        )

    write_summary_csv(rows, f"{output_dir}/problem3_comparison.csv")
    return rows


if __name__ == "__main__":
    for row in run():
        print(row)
