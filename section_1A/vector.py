# -- F^n Vector

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Union
from .fields import Field, Scalar, validate_scalar
from .lists import lists_equal

@dataclass(frozen=True)
class FnVector:
    coordinates: tuple[Union[float, complex], ...]
    field: Field = "R"

    def __init__(self, coordinates: Iterable[Scalar], field: Field = "R") -> None:
        coords = tuple(validate_scalar(c, field) for c in coordinates)
        object.__setattr__(self, "coordinates", coords)
        object.__setattr__(self, "field", field)

    @classmethod
    def zero(cls, n: int, field: Field = "R") -> FnVector:
        z: Scalar = 0.0 if field == "R" else 0j
        return cls((z,) * n, field=field)

    def __add__(self, other: FnVector) -> FnVector:
        self._check(other)
        return FnVector((a + b for a, b in zip(self.coordinates, other.coordinates)), self.field)

    def __neg__(self) -> FnVector:
        return FnVector((-c for c in self.coordinates), self.field)

    def __sub__(self, other: FnVector) -> FnVector:
        return self + (-other)

    def __mul__(self, scalar: Scalar) -> FnVector:
        alpha = validate_scalar(scalar, self.field)
        return FnVector((alpha * c for c in self.coordinates), self.field)

    def __rmul__(self, scalar: Scalar) -> FnVector:
        return self * scalar

    def approx_eq(self, other: FnVector, tol: float = 1e-9) -> bool:
        return self.field == other.field and lists_equal(self.coordinates, other.coordinates, tol)

    def _check(self, other: FnVector) -> None:
        if self.field != other.field or len(self) != len(other):
            raise ValueError("Vectors must share the same field and dimension.")

    def __len__(self) -> int:
        return len(self.coordinates)