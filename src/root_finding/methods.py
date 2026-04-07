"""Root-finding algorithms implemented without external libraries."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional


@dataclass
class IterationRecord:
    """One row in the iteration history."""

    step: int
    x: float
    fx: Optional[float]
    error: Optional[float]


@dataclass
class MethodResult:
    """Result of one numerical root-finding run."""

    method: str
    converged: bool
    root: float
    iterations: int
    history: list[IterationRecord]
    message: str


def bisection(
    func: Callable[[float], float],
    left: float,
    right: float,
    tolerance: float = 5e-4,
    max_iterations: int = 200,
) -> MethodResult:
    """Classical bisection method."""
    f_left = func(left)
    f_right = func(right)
    history: list[IterationRecord] = []

    if f_left == 0:
        history.append(IterationRecord(0, left, f_left, 0.0))
        return MethodResult("bisection", True, left, 0, history, "Left endpoint is the root.")
    if f_right == 0:
        history.append(IterationRecord(0, right, f_right, 0.0))
        return MethodResult("bisection", True, right, 0, history, "Right endpoint is the root.")
    if f_left * f_right > 0:
        raise ValueError("Bisection requires function values of opposite signs at the endpoints.")

    for step in range(1, max_iterations + 1):
        midpoint = (left + right) / 2.0
        f_mid = func(midpoint)
        error = (right - left) / 2.0
        history.append(IterationRecord(step, midpoint, f_mid, error))

        if error <= tolerance or f_mid == 0:
            return MethodResult("bisection", True, midpoint, step, history, "Converged.")

        if f_left * f_mid < 0:
            right = midpoint
            f_right = f_mid
        else:
            left = midpoint
            f_left = f_mid

    return MethodResult("bisection", False, midpoint, max_iterations, history, "Maximum iterations reached.")


def fixed_point_iteration(
    phi: Callable[[float], float],
    func: Callable[[float], float],
    x0: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
    divergence_limit: float = 1e6,
    method_name: str = "fixed_point",
) -> MethodResult:
    """One-step fixed-point iteration x_{n+1} = phi(x_n)."""
    history = [IterationRecord(0, x0, func(x0), None)]
    current = x0

    for step in range(1, max_iterations + 1):
        try:
            nxt = phi(current)
        except (OverflowError, ZeroDivisionError, ValueError) as exc:
            return MethodResult(method_name, False, current, step - 1, history, f"Iteration failed: {exc}")

        fx = func(nxt)
        error = abs(nxt - current)
        history.append(IterationRecord(step, nxt, fx, error))

        if abs(nxt) > divergence_limit or abs(fx) > divergence_limit:
            return MethodResult(method_name, False, nxt, step, history, "Iteration diverged.")
        if error <= tolerance and abs(fx) <= max(tolerance, 1e-12):
            return MethodResult(method_name, True, nxt, step, history, "Converged.")

        current = nxt

    return MethodResult(method_name, False, current, max_iterations, history, "Maximum iterations reached.")


def secant_method(
    func: Callable[[float], float],
    x0: float,
    x1: float,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
    divergence_limit: float = 1e6,
    method_name: str = "secant",
) -> MethodResult:
    """Classical secant iteration."""
    f0 = func(x0)
    f1 = func(x1)
    history = [
        IterationRecord(0, x0, f0, None),
        IterationRecord(1, x1, f1, abs(x1 - x0)),
    ]

    previous = x0
    current = x1

    if abs(f1) <= tolerance and abs(x1 - x0) <= tolerance:
        return MethodResult(method_name, True, x1, 1, history, "Converged.")

    for step in range(2, max_iterations + 1):
        denominator = f1 - f0
        if denominator == 0:
            return MethodResult(method_name, False, current, step - 1, history, "Zero denominator in secant update.")

        nxt = current - f1 * (current - previous) / denominator
        fn = func(nxt)
        error = abs(nxt - current)
        history.append(IterationRecord(step, nxt, fn, error))

        if abs(nxt) > divergence_limit or abs(fn) > divergence_limit:
            return MethodResult(method_name, False, nxt, step, history, "Iteration diverged.")
        if error <= tolerance and abs(fn) <= max(tolerance, 1e-12):
            return MethodResult(method_name, True, nxt, step, history, "Converged.")

        previous, current = current, nxt
        f0, f1 = f1, fn

    return MethodResult(method_name, False, current, max_iterations, history, "Maximum iterations reached.")

