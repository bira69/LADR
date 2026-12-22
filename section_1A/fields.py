## --- Fields & Complex Helpers

from __future__ import annotations

import math
from typing import Literal, Union

Field = Literal["R", "C"]
Scalar = Union[int, float, complex]

def validate_scalar(value: Scalar, field: Field) -> Union[float, complex]:
    
    if isinstance(value, bool):
        raise TypeError("Booleans are not valid scalars.")
    
    if field == "R":
    
        if isinstance(value, complex):
    
            if value.imag != 0:
                raise ValueError(f"{value} is not in R.")
            return float(value.real)

        if isinstance(value, (int, float)):
            return float(value)
        raise TypeError(f"Expected real scalr for R, got {type(value).__name__}.")

    if field == "C":
        if isinstance(value, (int, float, complex)):
            return complex(value)
        raise TypeError(f"Expected complex scalar for C, got {type(value).__name__}.")

    raise ValueError(f"Unsupported field: {field!r}")

def modulus(z: complex) -> float:
    return math.hypot(z.real, z.imag)

def power(alpha: Scalar, m: int, field: Field = "C") -> Union[float, complex]:
    
    if m < 0:
        raise ValueError("Exponent m must be >= 0.")

    base = validate_scalar(alpha, field)
    result = 1.0 if field == "R" else 1 + 0j
    for _ in range(m):
        result = result * base
    return result