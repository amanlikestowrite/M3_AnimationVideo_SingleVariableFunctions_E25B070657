"""
verify_math.py — Programmatic SymPy verification of all mathematical claims
in the Single-Variable Functions & Graphs animation video.

Run: python3 verify_math.py
"""

import sys
import sympy as sp
from sympy.calculus.util import function_range


def main() -> int:
    x, t = sp.symbols("x t", real=True)
    f = x**2 - 4 * x + 3

    checks = []

    def record(name: str, passed: bool, detail: str) -> None:
        checks.append((name, passed, detail))

    # 1. Factored form
    factored = (x - 1) * (x - 3)
    record(
        "Factored form equivalence",
        sp.simplify(sp.expand(factored) - f) == 0,
        f"(x - 1)(x - 3) expands to {sp.expand(factored)}",
    )

    # 2. Completed square form
    completed = (x - 2) ** 2 - 1
    record(
        "Completed square equivalence",
        sp.simplify(sp.expand(completed) - f) == 0,
        f"(x - 2)^2 - 1 expands to {sp.expand(completed)}",
    )

    # 3. Input-output table
    expected_table = [(-1, 8), (0, 3), (1, 0), (2, -1), (3, 0), (4, 3), (5, 8)]
    actual_table = [(xi, int(f.subs(x, xi))) for xi, _ in expected_table]
    record(
        "Input-output table values",
        actual_table == expected_table,
        f"computed={actual_table}",
    )

    # 4. Roots (x-intercepts)
    roots = sorted(sp.solve(sp.Eq(f, 0), x))
    record(
        "Roots / x-intercepts",
        roots == [1, 3],
        f"roots={roots}",
    )

    # 5. y-intercept
    y_int = f.subs(x, 0)
    record(
        "y-intercept f(0)",
        y_int == 3,
        f"(0, {y_int})",
    )

    # 6. Vertex & minimum via derivatives
    df = sp.diff(f, x)
    d2f = sp.diff(df, x)
    crit = sp.solve(sp.Eq(df, 0), x)
    vx = crit[0]
    vy = f.subs(x, vx)
    record(
        "Vertex and global minimum",
        crit == [2] and vy == -1 and d2f.subs(x, vx) > 0,
        f"vertex=({vx}, {vy}), f''(2)={d2f.subs(x, vx)} > 0",
    )

    # 7. Symmetry about x = 2
    sym_diff = sp.simplify(f.subs(x, 2 - t) - f.subs(x, 2 + t))
    pair_1 = (f.subs(x, 1), f.subs(x, 3))
    pair_2 = (f.subs(x, 0), f.subs(x, 4))
    record(
        "Axis of symmetry x = 2",
        sym_diff == 0 and pair_1 == (0, 0) and pair_2 == (3, 3),
        f"f(2-t)-f(2+t)={sym_diff}, f(1)=f(3)={pair_1}, f(0)=f(4)={pair_2}",
    )

    # 8. Domain and Range
    rng = function_range(f, x, sp.S.Reals)
    expected_rng = sp.Interval(-1, sp.oo)
    record(
        "Domain (-inf, inf) and Range [-1, inf)",
        rng == expected_rng,
        f"range={rng}",
    )

    # 9. Increasing / decreasing intervals
    dec_ok = sp.solve_univariate_inequality(df < 0, x, relational=False) == sp.Interval.open(-sp.oo, 2)
    inc_ok = sp.solve_univariate_inequality(df > 0, x, relational=False) == sp.Interval.open(2, sp.oo)
    record(
        "Monotonicity intervals",
        dec_ok and inc_ok,
        f"decreasing=(-oo, 2): {dec_ok}, increasing=(2, oo): {inc_ok}",
    )

    print("=== SymPy Verification Report: f(x) = x^2 - 4x + 3 ===")
    all_passed = True
    for name, passed, detail in checks:
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {name}: {detail}")
        if not passed:
            all_passed = False

    print("Overall:", "ALL CHECKS PASSED" if all_passed else "SOME CHECKS FAILED")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
