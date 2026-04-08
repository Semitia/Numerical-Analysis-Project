"""Problem 4: draw a 2D convergence map for the secant method."""

from __future__ import annotations

from root_finding.analysis import (
    write_convergence_matplotlib_2d,
    scan_secant_convergence_2d,
    summarize_scan,
    write_convergence_svg_2d,
    write_summary_csv,
)
from problem4_multiple_root import TARGET_ROOT, run_secant_multiple


def run(output_dir: str = "outputs") -> dict[str, object]:
    """Generate a 2D secant convergence map on the (x0, x1) plane."""
    rows = scan_secant_convergence_2d(
        runner=run_secant_multiple,
        x0_min=0.5,
        x0_max=1.5,
        x1_min=0.5,
        x1_max=1.5,
        samples_x0=161,
        samples_x1=161,
        target_root=TARGET_ROOT,
        root_tolerance=1e-6,
    )

    write_summary_csv(rows, f"{output_dir}/problem4_secant_2d_scan.csv")
    write_convergence_svg_2d(
        rows,
        f"{output_dir}/problem4_secant_2d_scan.svg",
        "Problem 4 Secant 2D Convergence Map",
    )
    write_convergence_matplotlib_2d(
        rows,
        f"{output_dir}/problem4_secant_2d_scan_matplotlib.png",
        "Problem 4 Secant 2D Convergence Map",
    )
    write_convergence_matplotlib_2d(
        rows,
        f"{output_dir}/problem4_secant_2d_scan_matplotlib.svg",
        "Problem 4 Secant 2D Convergence Map",
    )

    return {
        "summary": summarize_scan(rows),
        "samples": len(rows),
    }


if __name__ == "__main__":
    outcome = run()
    print(
        f"samples={outcome['samples']}, "
        f"target_ratio={outcome['summary']['target_ratio']:.3f}, "
        f"converged_ratio={outcome['summary']['converged_ratio']:.3f}"
    )
