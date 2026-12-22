# LADR — Linear Algebra Done Right (Section 1A)

A modular Python implementation of the core ideas from **Section 1A** of Sheldon Axler's *Linear Algebra Done Right*, built as a package to pair proof-oriented linear algebra study with executable checks.

## Intention & Direction
- **Mathematical grounding first:** Treat fields ($\mathbb{R}$ and $\mathbb{C}$), coordinate tuples ($\mathbb{F}^n$), and vector-space axioms as explicit contracts rather than implicit assumptions.
- **Incremental, verifiable modules:** Keep each concern isolated so bugs in validation, arithmetic, or axiom checks are easy to inspect and test.
- **Longer-term roadmap:** Grow this repository alongside later sections of *Linear Algebra Done Right* (subspaces, direct sums, linear maps, inner products) and broader AI/math study notes.

## Package Structure
- `__init__.py` — Marks `LADR` as a Python package for module execution (`python3 -m LADR.demo`).
- `fields.py` — Field types (`"R"`, `"C"`), scalar helpers, and strict `validate_scalar` checks (including rejecting booleans and non-real complex values in $\mathbb{R}$).
- `lists.py` — List/tuple utilities and tolerance-aware equality (`lists_equal`).
- `vector.py` — Immutable `FnVector` dataclass with `zero`, `__len__`, addition, negation, subtraction, scalar multiplication (`__mul__`/`__rmul__`), and approximate equality.
- `checks.py` — Automated verification of the vector-space axioms via `verify_axioms`.
- `demo.py` — End-to-end runnable showcase exercising complex arithmetic, tuple operations, and axiom checks.

## Module Deep Dive

### `__init__.py` — Package Boundary & Namespace
- **Role:** Turns `/workspaces/LADR` into an importable Python package so relative imports (`from .checks import ...`, `from .fields import ...`) resolve reliably when executed as `python3 -m LADR.demo`.
- **Design choice:** Kept free of side effects (no auto-running demos on import) so importing individual modules stays predictable and fast.

### `fields.py` — Scalar Contracts & Field Coercion
- **Role:** Encodes the field vocabulary ($\mathbb{R}$ and $\mathbb{C}$) and enforces scalar validity before any arithmetic happens.
- **Key pieces:** `Field`, `Scalar`, and `validate_scalar(value, field)`.
- **How it thinks:**
  - **Booleans are rejected first:** In Python, `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`. Checking `isinstance(value, bool)` up front prevents accidental `True -> 1.0` coercion.
  - **Field-specific narrowing:** For `"R"`, non-zero imaginary parts are rejected, while real numbers (and complex values with `imag == 0`) normalize to `float`. For `"C"`, values normalize to `complex`.
  - **Flat branch discipline:** Field checks (`"R"`, `"C"`, and the fallback error) live at the same indentation level so valid `"C"` scalars never fall through to an implicit `None`.

### `lists.py` — Ordered Tuples & Tolerance-Aware Comparison
- **Role:** Supports the ordered-list/tuple foundation of $\mathbb{F}^n$ (where equality requires matching length, order, and entries) alongside numerical comparisons.
- **Key pieces:** `lists_equal` (plus any tuple/list helpers you add for concatenation or entry checks).
- **How it thinks:** Floating-point and complex arithmetic accumulates rounding error, so exact `==` can be brittle when verifying identities; tolerance-based comparison (`tol`) bridges exact definitions and numerical reality.

### `vector.py` — Immutable $\mathbb{F}^n$ Vectors (`FnVector`)
- **Role:** Models elements of $\mathbb{F}^n$ as value objects with explicit field tags and operator overloads.
- **Key pieces:** `FnVector` (frozen dataclass with custom `__init__`, `zero`, `__len__`, `_check`, `__add__`, `__neg__`, `__sub__`, `__mul__`, `__rmul__`, and `approx_eq`).
- **How it thinks:**
  - **Immutability with validation:** Overriding `__init__` on a `frozen=True` dataclass (using `object.__setattr__`) guarantees every constructed vector has validated coordinates and can't be silently mutated afterward.
  - **Guardrails before math:** `_check` enforces same-field and same-dimension invariants before addition/subtraction, while `__mul__` and `__rmul__` route scalars through `validate_scalar` using `self.field`.
  - **Protocol completeness:** Implementing `__len__` makes `FnVector` play nicely with Python built-ins and axiom harnesses.

### `checks.py` — Executable Axiom Verification
- **Role:** Translates Axler's Section 1A vector-space axioms into automated checks (`verify_axioms`).
- **Key pieces:** `verify_axioms(u, v, w, a, b)` returning a dictionary of boolean results for commutativity, associativity, additive identity, additive inverses, multiplicative identity, scalar associativity, and both distributive laws.
- **How it thinks:** Pairs symbolic/algebraic expectations with `approx_eq` so you can catch field mismatches, wrong zero elements, or broken scaling rules immediately.

### `demo.py` — End-to-End Smoke Test & Showcase
- **Role:** Provides a single runnable script (`main()`) demonstrating scalar multiplication in $\mathbb{C}$, complex magnitude/powers, tuple operations, and the full axiom report.
- **How it thinks:** Acts as a fast "is the contract alive?" check after refactors—especially when run from `/workspaces` via `python3 -m LADR.demo`.

## Running the Demo
Run from the parent directory (`/workspaces`) so relative imports resolve within the `LADR` package:

```bash
cd /workspaces
python3 -m LADR.demo