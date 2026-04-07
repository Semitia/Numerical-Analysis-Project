"""Equation definitions used in the homework experiments."""

from __future__ import annotations

import math


def cbrt(value: float) -> float:
    """Return the real cube root for positive and negative inputs."""
    if value == 0:
        return 0.0
    return math.copysign(abs(value) ** (1.0 / 3.0), value)


def f1(x: float) -> float:
    """Target function for Problems 1-3."""
    return x**3 + 4.0 * x - 1.0


def df1(x: float) -> float:
    """Derivative of f1."""
    return 3.0 * x**2 + 4.0


def phi1_problem2(x: float) -> float:
    """Fixed-point map x_{n+1} = cbrt(1 - 4 x_n)."""
    return cbrt(1.0 - 4.0 * x)


def phi2_problem2(x: float) -> float:
    """Newton iteration for f1 written as a fixed-point map."""
    return x - f1(x) / df1(x)


def f2(x: float) -> float:
    """Target function for Problem 4."""
    return x**3 - 2.0 * x**2 + x


def df2(x: float) -> float:
    """Derivative of f2."""
    return 3.0 * x**2 - 4.0 * x + 1.0


def phi1_problem4(x: float) -> float:
    """Newton iteration for the multiple-root example."""
    derivative = df2(x)
    if derivative == 0:
        raise ZeroDivisionError("Derivative is zero in the Newton iteration.")
    return x - f2(x) / derivative

