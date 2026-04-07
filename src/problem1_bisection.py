"""Problem 1: solve x^3 + 4x - 1 = 0 on [0, 1] with bisection."""

from __future__ import annotations

from root_finding.analysis import write_history_csv
from root_finding.equations import f1
from root_finding.methods import MethodResult, bisection


def run(output_dir: str = "outputs") -> MethodResult:
    """Execute Problem 1 and save iteration details."""
    result = bisection(f1, 0.0, 1.0, tolerance=5e-4, max_iterations=200)
    write_history_csv(result, f"{output_dir}/problem1_bisection_history.csv")
    return result


if __name__ == "__main__":
    outcome = run()
    print(f"Converged: {outcome.converged}")
    print(f"Root ≈ {outcome.root:.10f}")
    print(f"Iterations: {outcome.iterations}")

