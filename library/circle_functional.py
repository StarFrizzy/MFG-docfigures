"""Functional S of the circular construction (MFG, document 2).

S(T, lambda) = (|sin 2A| + |sin 2B| + |sin 2C|) / (2 pi (lambda + 1)),
for the triangle T of angles A, B, C = pi - A - B (in radians) and lambda > 1.
"""
import numpy as np


def S(A, B, lam):
    """Value of S for the angles A, B (C = pi - A - B) and the parameter lam > 1."""
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    C = np.pi - A - B
    return (np.abs(np.sin(2 * A)) + np.abs(np.sin(2 * B))
            + np.abs(np.sin(2 * C))) / (2 * np.pi * (lam + 1))


def in_domain(A, B, tol=1e-12):
    """True on the closed domain A >= 0, B >= 0, A + B <= pi."""
    return (A >= -tol) & (B >= -tol) & (A + B <= np.pi + tol)


def in_study_domain(A, B, tol=1e-12):
    """True on the two Weyl chambers A >= B >= C and A >= C >= B (closed)."""
    C = np.pi - A - B
    return in_domain(A, B, tol) & (A >= B - tol) & (A >= C - tol)
