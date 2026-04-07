"""Run all homework experiments and collect concise console summaries."""

from __future__ import annotations

from problem1_bisection import run as run_problem1
from problem2_iterations import run as run_problem2
from problem3_compare import run as run_problem3
from problem4_multiple_root import run as run_problem4


def main() -> None:
    problem1 = run_problem1()
    problem2 = run_problem2()
    problem3 = run_problem3()
    problem4 = run_problem4()

    print("Problem 1")
    print(f"  root ≈ {problem1.root:.10f}, iterations = {problem1.iterations}, converged = {problem1.converged}")

    print("Problem 2")
    for name, result in problem2["single_runs"].items():
        print(f"  {name}: root ≈ {result.root:.10f}, iterations = {result.iterations}, converged = {result.converged}")
    for name, summary in problem2["scan_summaries"].items():
        print(
            "  "
            f"{name} scan: target_ratio = {summary['target_ratio']:.3f}, "
            f"converged_ratio = {summary['converged_ratio']:.3f}"
        )

    print("Problem 3")
    for row in problem3:
        print(
            "  "
            f"{row['method']}: iterations = {row['iterations']}, "
            f"target_ratio = {row['target_ratio']:.3f}, converged = {bool(row['converged'])}"
        )

    print("Problem 4")
    for name, result in problem4["sample_runs"].items():
        print(f"  {name}: root ≈ {result.root:.10f}, iterations = {result.iterations}, converged = {result.converged}")
    for name, summary in problem4["scan_summaries"].items():
        print(
            "  "
            f"{name} scan: target_ratio = {summary['target_ratio']:.3f}, "
            f"converged_ratio = {summary['converged_ratio']:.3f}"
        )


if __name__ == "__main__":
    main()
