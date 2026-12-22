# ---Entry Point

from .checks import verify_axioms
from .fields import modulus, power
from .lists import concat_lists
from .vector import FnVector

def main() -> None:
    v = FnVector([1 + 1j, 2], field="C")
    print("1 * v =", 1j * v)
    print("|3+4i| =", modulus(3 + 4j), "(3+4i)^2 =", power(3 + 4j, 2, "C"))
    print("concat =", concat_lists([1, 2], [3, 4]))

    u = FnVector([1, -2, 3], field="R")
    x = FnVector([4, 0, -1], field="R")
    w = FnVector([-3, 5, 2], field="R")
    print("axioms =", verify_axioms(u, x, w, 2.3, -1.5))

if __name__ == "__main__":
    main()

