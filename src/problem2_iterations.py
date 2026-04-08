"""Problem 2: compare three iterations and analyze convergence ranges."""

from __future__ import annotations

from root_finding.analysis import (
    estimate_order,
    scan_secant_convergence,
    scan_single_start_convergence,
    summarize_scan,
    write_convergence_svg,
    write_history_csv,
    write_summary_csv,
)
from root_finding.equations import f1, phi1_problem2, phi2_problem2
from root_finding.methods import MethodResult, fixed_point_iteration, secant_method


TARGET_ROOT = 0.2462661722


def run_phi1(x0: float) -> MethodResult:
    return fixed_point_iteration(
        phi=phi1_problem2,
        func=f1,
        x0=x0,
        tolerance=5e-4,
        max_iterations=100,
        method_name="phi1_fixed_point",
    )


def run_phi2(x0: float) -> MethodResult:
    return fixed_point_iteration(
        phi=phi2_problem2,
        func=f1,
        x0=x0,
        tolerance=5e-4,
        max_iterations=50,
        method_name="phi2_newton",
    )


def run_secant(x0: float, x1: float) -> MethodResult:
    return secant_method(
        func=f1,
        x0=x0,
        x1=x1,
        tolerance=5e-4,
        max_iterations=50,
        method_name="phi3_secant",
    )


def run(output_dir: str = "outputs") -> dict[str, object]:
    """Execute Problem 2 experiments."""
    single_runs = {
        "phi1_fixed_point": run_phi1(0.0),
        "phi2_newton": run_phi2(0.0),
        "phi3_secant": run_secant(0.0, 0.1),
    }
    
    # 迭代法求解
    for name, result in single_runs.items():
        write_history_csv(result, f"{output_dir}/{name}_history.csv")

    # 判断收敛域
    scan_phi1 = scan_single_start_convergence(run_phi1, -2.0, 2.0, 401, TARGET_ROOT)
    scan_phi2 = scan_single_start_convergence(run_phi2, -2.0, 2.0, 401, TARGET_ROOT)
    scan_phi3 = scan_secant_convergence(run_secant, -2.0, 2.0, 401, 0.1, TARGET_ROOT)

    write_summary_csv(scan_phi1, f"{output_dir}/problem2_phi1_scan.csv")
    write_summary_csv(scan_phi2, f"{output_dir}/problem2_phi2_scan.csv")
    write_summary_csv(scan_phi3, f"{output_dir}/problem2_phi3_scan.csv")

    write_convergence_svg(scan_phi1, f"{output_dir}/problem2_phi1_scan.svg", "Problem 2 Method 1 Convergence Range")
    write_convergence_svg(scan_phi2, f"{output_dir}/problem2_phi2_scan.svg", "Problem 2 Method 2 Convergence Range")
    write_convergence_svg(scan_phi3, f"{output_dir}/problem2_phi3_scan.svg", "Problem 2 Method 3 Convergence Range")

    summary_rows = []
    for name, result in single_runs.items():
        errors = [row.error for row in result.history if row.error is not None]
        summary_rows.append(
            {
                "method": name,
                "converged": int(result.converged),
                "root": result.root,
                "iterations": result.iterations,
                "estimated_order": estimate_order(errors),
                "message": result.message,
            }
        )

    write_summary_csv(summary_rows, f"{output_dir}/problem2_single_run_summary.csv")

    scan_summaries = {
        "phi1_fixed_point": summarize_scan(scan_phi1),
        "phi2_newton": summarize_scan(scan_phi2),
        "phi3_secant": summarize_scan(scan_phi3),
    }

    return {
        "single_runs": single_runs,
        "scan_summaries": scan_summaries,
    }


if __name__ == "__main__":
    data = run()
    for name, result in data["single_runs"].items():
        print(f"{name}: converged={result.converged}, root={result.root:.10f}, iterations={result.iterations}")

