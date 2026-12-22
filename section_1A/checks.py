# --- Axiom Verifier

from __future__ import annotations

from .fields import Scalar, validate_scalar
from .vector import FnVector

def verify_axioms(u: FnVector, v: FnVector, w: FnVector, a: Scalar, b: Scalar) -> dict[str, bool]:
    zero = FnVector.zero(len(u), u.field)
    sa, sb = validate_scalar(a, u.field), validate_scalar(b, u.field)
    return {
        "add_comm": (u + v).approx_eq(v + u),
        "add_assoc": ((u + v) + w).approx_eq(u + (v + w)),
        "zero_id": (u + zero).approx_eq(u),
        "neg_inv": (u + (-u)).approx_eq(zero),
        "mul_id": (1 * u).approx_eq(u),
        "mul_assoc": ((sa * sb) * u).approx_eq(sa * (sb * u)),
        "dist_vec": (sa * (u + v)).approx_eq((sa * u) + (sa * v)),
        "dist_scalar": ((sa + sb) * u).approx_eq((sa * u) + (sb * u)),
    }