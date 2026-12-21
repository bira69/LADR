# -- List Operations

from __future__ import annotations

from typing import Sequence
from .fields import Scalar

def lists_equal(xs: Sequence[Scalar], ys: Sequence[Scalar], tol: float = 1e-9) -> bool:
    if len(xs) != len(ys):
        return False
    return all(abs(complex(a) - complex(b)) <= tol for a, b in zip(xs, ys))

def concat_lists(xs: Sequence[Scalar], ys: Sequence[Scalar]) -> tuple[Scalar, ...]:
    return tuple(xs) + tuple(ys)
