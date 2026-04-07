"""Problem 4: verify convergence properties near the multiple root x = 1."""

from __future__ import annotations

from root_finding.analysis import (
    estimate_linear_rate,
    estimate_order,
    scan_secant_convergence,
    scan_single_start_convergence,
    summarize_scan,
    write_convergence_svg,
    write_history_csv,
    write_summary_csv,
)
from root_finding.equations import f2, phi1_problem4
from root_finding.methods import MethodResult, fixed_point_iteration, secant_method


TARGET_ROOT = 1.0


def run_newton_multiple(x0: float) -> MethodResult:
    return fixed_point_iteration(
        phi=phi1_problem4,
        func=f2,
        x0=x0,
        tolerance=1e-12,
        max_iterations=80,
        method_name="problem4_newton",
    )


def run_secant_multiple(x0: float, x1: float) -> MethodResult:
    return secant_method(
        func=f2,
        x0=x0,
        x1=x1,
        tolerance=1e-12,
        max_iterations=80,
        method_name="problem4_secant",
    )


def run(output_dir: str = "outputs") -> dict[str, object]:
    """Execute Problem 4 experiments."""
    sample_runs = {
        "problem4_newton": run_newton_multiple(1.2),
        "problem4_secant": run_secant_multiple(1.2, 1.3),
    }

    for name, result in sample_runs.items():
        write_history_csv(result, f"{output_dir}/{name}_history.csv")

    scan_newton = scan_single_start_convergence(run_newton_multiple, 0.5, 1.5, 401, TARGET_ROOT)
    scan_secant = scan_secant_convergence(run_secant_multiple, 0.5, 1.5, 401, 0.1, TARGET_ROOT)

    write_summary_csv(scan_newton, f"{output_dir}/problem4_newton_scan.csv")
    write_summary_csv(scan_secant, f"{output_dir}/problem4_secant_scan.csv")
    write_convergence_svg(scan_newton, f"{output_dir}/problem4_newton_scan.svg", "Problem 4 Newton Convergence Range")
    write_convergence_svg(scan_secant, f"{output_dir}/problem4_secant_scan.svg", "Problem 4 Secant Convergence Range")

    comparison_rows = []
    for name, result in sample_runs.items():
        errors = [abs(row.x - TARGET_ROOT) for row in result.history if row.step >= 1]
        comparison_rows.append(
            {
                "method": name,
                "converged": int(result.converged),
                "root": result.root,
                "iterations": result.iterations,
                "estimated_order": estimate_order(errors),
                "linear_rate": estimate_linear_rate(errors),
                "message": result.message,
            }
        )

    write_summary_csv(comparison_rows, f"{output_dir}/problem4_summary.csv")

    return {
        "sample_runs": sample_runs,
        "scan_summaries": {
            "problem4_newton": summarize_scan(scan_newton),
            "problem4_secant": summarize_scan(scan_secant),
        },
    }


if __name__ == "__main__":
    data = run()
    for name, result in data["sample_runs"].items():
        print(f"{name}: converged={result.converged}, root={result.root:.10f}, iterations={result.iterations}")
