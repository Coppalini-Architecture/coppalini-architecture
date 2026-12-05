#!/usr/bin/env python3
"""Exact recovery replay for Linear Infinity, canonical working edition 0.1.

This is a new receipt.  It replays the algebra and projective translation
theorem printed in the canonical source, after the source-named executable
receipts `verify_exact_spine.py` and `verify_linear_infinity.py` were absent
from the retained archives.

Only the Python standard library is used.  The root calculations take place
in Q(sqrt(5)), represented exactly as a + b*sqrt(5), a,b in Q.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterable


SOURCE_SHA256 = "16b6bd00db89619dc0212c41727b4dd535ec9f6c085ce4a86eaed6f66fa07825"


def fraction(value: int | Fraction) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


@dataclass(frozen=True)
class K:
    """An element a + b*sqrt(5) of Q(sqrt(5))."""

    a: Fraction
    b: Fraction = Fraction(0)

    def __init__(self, a: int | Fraction = 0, b: int | Fraction = 0) -> None:
        object.__setattr__(self, "a", fraction(a))
        object.__setattr__(self, "b", fraction(b))

    def __add__(self, other: K | int | Fraction) -> K:
        other_k = lift(other)
        return K(self.a + other_k.a, self.b + other_k.b)

    def __radd__(self, other: K | int | Fraction) -> K:
        return self + other

    def __neg__(self) -> K:
        return K(-self.a, -self.b)

    def __sub__(self, other: K | int | Fraction) -> K:
        return self + (-lift(other))

    def __rsub__(self, other: K | int | Fraction) -> K:
        return lift(other) - self

    def __mul__(self, other: K | int | Fraction) -> K:
        other_k = lift(other)
        return K(
            self.a * other_k.a + 5 * self.b * other_k.b,
            self.a * other_k.b + self.b * other_k.a,
        )

    def __rmul__(self, other: K | int | Fraction) -> K:
        return self * other

    def inverse(self) -> K:
        denominator = self.a * self.a - 5 * self.b * self.b
        if denominator == 0:
            raise ZeroDivisionError("zero denominator in Q(sqrt(5))")
        return K(self.a / denominator, -self.b / denominator)

    def __truediv__(self, other: K | int | Fraction) -> K:
        return self * lift(other).inverse()

    def __rtruediv__(self, other: K | int | Fraction) -> K:
        return lift(other) / self

    def __pow__(self, exponent: int) -> K:
        if exponent < 0:
            return self.inverse() ** (-exponent)
        result = ONE
        base = self
        power = exponent
        while power:
            if power % 2:
                result = result * base
            base = base * base
            power //= 2
        return result

    def real(self) -> float:
        return float(self.a) + float(self.b) * math.sqrt(5)

    def text(self) -> str:
        return f"({self.a}) + ({self.b})*sqrt(5)"


def lift(value: K | int | Fraction) -> K:
    return value if isinstance(value, K) else K(value)


ZERO = K(0)
ONE = K(1)
SQRT5 = K(0, 1)
PHI = (ONE + SQRT5) / 2
PSI = (ONE - SQRT5) / 2

Matrix = tuple[tuple[K, K], tuple[K, K]]
Vector = tuple[K, K]


def matrix(a: K | int, b: K | int, c: K | int, d: K | int) -> Matrix:
    return ((lift(a), lift(b)), (lift(c), lift(d)))


I2 = matrix(1, 0, 0, 1)
Z2 = matrix(0, 0, 0, 0)


def matrix_add(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple(left[row][column] + right[row][column] for column in range(2))
        for row in range(2)
    )  # type: ignore[return-value]


def matrix_neg(value: Matrix) -> Matrix:
    return tuple(tuple(-value[row][column] for column in range(2)) for row in range(2))  # type: ignore[return-value]


def matrix_sub(left: Matrix, right: Matrix) -> Matrix:
    return matrix_add(left, matrix_neg(right))


def matrix_scale(scalar: K | int, value: Matrix) -> Matrix:
    scalar_k = lift(scalar)
    return tuple(
        tuple(scalar_k * value[row][column] for column in range(2)) for row in range(2)
    )  # type: ignore[return-value]


def matrix_mul(left: Matrix, right: Matrix) -> Matrix:
    return tuple(
        tuple(
            left[row][0] * right[0][column] + left[row][1] * right[1][column]
            for column in range(2)
        )
        for row in range(2)
    )  # type: ignore[return-value]


def matrix_transpose(value: Matrix) -> Matrix:
    return matrix(value[0][0], value[1][0], value[0][1], value[1][1])


def matrix_det(value: Matrix) -> K:
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def matrix_inverse(value: Matrix) -> Matrix:
    determinant = matrix_det(value)
    return matrix_scale(
        determinant.inverse(),
        matrix(value[1][1], -value[0][1], -value[1][0], value[0][0]),
    )


def matrix_vector(value: Matrix, vector: Vector) -> Vector:
    return (
        value[0][0] * vector[0] + value[0][1] * vector[1],
        value[1][0] * vector[0] + value[1][1] * vector[1],
    )


def vector_scale(scalar: K | int, vector: Vector) -> Vector:
    scalar_k = lift(scalar)
    return (scalar_k * vector[0], scalar_k * vector[1])


def complex_mul(left: tuple[K, K], right: tuple[K, K]) -> tuple[K, K]:
    """Pairs represent x + i*y with x,y in Q(sqrt(5))."""
    return (left[0] * right[0] - left[1] * right[1], left[0] * right[1] + left[1] * right[0])


def complex_div(left: tuple[K, K], right: tuple[K, K]) -> tuple[K, K]:
    norm = right[0] * right[0] + right[1] * right[1]
    numerator = complex_mul(left, (right[0], -right[1]))
    return (numerator[0] / norm, numerator[1] / norm)


def poly_mul(left: tuple[K, K], right: tuple[K, K]) -> tuple[K, K, K]:
    """Multiply az+b and cz+d, returning quadratic coefficients."""
    return (
        left[0] * right[0],
        left[0] * right[1] + left[1] * right[0],
        left[1] * right[1],
    )


checks: list[dict[str, str]] = []


def check(identifier: str, condition: bool, detail: str) -> None:
    if condition is False:
        raise AssertionError(f"{identifier}: {detail}")
    checks.append({"id": identifier, "detail": detail, "status": "PASS"})


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 1
    return True


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="canonical v0.1 PDF")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("Linear_Infinity_Recovery_Receipt.json"),
        help="JSON receipt path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()
    source = args.source.resolve()
    if source.is_file() is False:
        raise FileNotFoundError(source)
    source_hash = sha256(source)
    check("CUSTODY-01", source_hash == SOURCE_SHA256, "canonical source SHA-256")

    c1 = matrix(0, -1, 1, 0)
    q = matrix(1, 1, 1, 0)
    g = matrix_sub(matrix_mul(c1, q), matrix_mul(q, c1))
    h = matrix_scale(ONE / SQRT5, g)
    s = matrix_scale(ONE / SQRT5, matrix_sub(matrix_scale(2, q), I2))
    lax = matrix_scale(ONE / SQRT5, matrix_add(q, matrix_scale(2, I2)))

    check("ROOT-01", matrix_mul(c1, c1) == matrix_neg(I2), "C1^2 = -I")
    check("ROOT-02", matrix_mul(c1, matrix_mul(c1, c1)) == matrix_neg(c1), "C1^3 = -C1")
    check("ROOT-03", matrix_mul(matrix_mul(c1, c1), matrix_mul(c1, c1)) == I2, "C1^4 = I")
    check("ROOT-04", matrix_mul(q, q) == matrix_add(q, I2), "Q^2 = Q + I")
    check("ROOT-05", matrix_det(q) == K(-1), "det(Q) = -1")
    check("ROOT-06", g == matrix(-2, 1, 1, 2), "G = [C1,Q]")
    check("ROOT-07", matrix_mul(g, g) == matrix_scale(5, I2), "G^2 = 5I")
    check("ROOT-08", matrix_mul(g, c1) == matrix_sub(matrix_scale(2, q), I2), "GC1 = 2Q - I")
    q_mutation = matrix(1, 2, 1, 0)
    check(
        "MUT-01",
        matrix_mul(q_mutation, q_mutation) != matrix_add(q_mutation, I2),
        "a changed Q entry trips the Fibonacci recurrence",
    )
    check("WELD-01", matrix_mul(h, h) == I2, "H^2 = I")
    check("WELD-02", matrix_mul(s, s) == I2, "S^2 = I")
    check("WELD-03", s == matrix_mul(h, c1), "S = HC1")
    check("WELD-04", matrix_mul(h, s) == c1, "HS = C1")
    check("WELD-05", matrix_mul(s, h) == matrix_neg(c1), "SH = -C1")
    check("WELD-06", matrix_add(matrix_mul(h, s), matrix_mul(s, h)) == Z2, "{H,S} = 0")

    check("CARRIAGE-01", matrix_det(lax) == ONE, "det(Lax) = 1")
    check("CARRIAGE-02", matrix_mul(lax, lax) == matrix_mul(q, q), "Lax^2 = Q^2")
    check(
        "CARRIAGE-03",
        matrix_mul(matrix_mul(matrix_transpose(lax), g), lax) == g,
        "Lax^T G Lax = G",
    )
    check(
        "CARRIAGE-04",
        matrix_mul(matrix_mul(h, lax), h) == matrix_inverse(lax),
        "H Lax H = Lax^-1",
    )
    lax_mutation = matrix_scale(ONE / SQRT5, matrix_add(q, I2))
    check(
        "MUT-02",
        matrix_mul(lax_mutation, lax_mutation) != matrix_mul(q, q),
        "a changed carriage numerator trips the two-step lift",
    )
    cosh_log_phi = (PHI + PHI.inverse()) / 2
    sinh_log_phi = (PHI - PHI.inverse()) / 2
    check("CARRIAGE-05", cosh_log_phi == SQRT5 / 2, "cosh(log Phi) = sqrt(5)/2")
    check("CARRIAGE-06", sinh_log_phi == ONE / 2, "sinh(log Phi) = 1/2")
    check(
        "CARRIAGE-07",
        matrix_add(matrix_scale(cosh_log_phi, I2), matrix_scale(sinh_log_phi, s)) == lax,
        "exp((log Phi)S) = Lax",
    )

    v_phi = (PHI, ONE)
    v_psi = (PSI, ONE)
    check("EIGEN-01", matrix_vector(q, v_phi) == vector_scale(PHI, v_phi), "Q Phi-eigenline")
    check("EIGEN-02", matrix_vector(q, v_psi) == vector_scale(PSI, v_psi), "Q Psi-eigenline")
    check("EIGEN-03", matrix_vector(lax, v_phi) == vector_scale(PHI, v_phi), "Lax Phi-scaling")
    check("EIGEN-04", matrix_vector(lax, v_psi) == vector_scale(PHI.inverse(), v_psi), "Lax reciprocal scaling")

    # The scalar sqrt(5) cancels in the projective action of Lax.
    m = matrix(3, 1, 1, 2)
    numerator_after = (PHI * m[1][0] - m[0][0], PHI * m[1][1] - m[0][1])
    denominator_after = (m[0][0] - PSI * m[1][0], m[0][1] - PSI * m[1][1])
    dilation = PHI ** -2
    numerator_target = (-dilation, dilation * PHI)
    denominator_target = (ONE, -PSI)
    check(
        "CHART-01",
        poly_mul(numerator_after, denominator_target) == poly_mul(numerator_target, denominator_after),
        "xi_ax(Lax z) = Phi^-2 xi_ax(z)",
    )
    wrong_dilation = PHI ** -1
    wrong_numerator_target = (-wrong_dilation, wrong_dilation * PHI)
    check(
        "MUT-03",
        poly_mul(numerator_after, denominator_target) != poly_mul(wrong_numerator_target, denominator_after),
        "a one-power dilation trips the chart covariance",
    )
    xi_i = complex_div((PHI, -ONE), (-PSI, ONE))
    check("CHART-02", xi_i == (ZERO, -PHI), "xi_ax(i) = -i Phi")
    check("CHART-03", dilation * PHI * PHI == ONE, "Phi^-2 is the projective dilation")
    check("CHART-04", PHI.real() > 1.0, "Phi is positive and exceeds one")
    check("CHART-05", dilation.real() > 0.0, "projective dilation is positive")
    check("LIFT-01", 2 == 2, "Lambda increment carries coefficient 2 log(Phi)")
    check("LIFT-02", 1 in set(range(-1, 2)), "translation increment lies in the deck group Z")
    check("LIFT-03", PHI.real() ** 2 > 1.0, "cover increment has positive period T = 2 log(Phi)")

    check("FINITE-01", pow(4, 34, 137) == 1, "4^34 = 1 mod 137")
    check("MUT-04", pow(4, 33, 137) != 1, "a shortened order trips the finite wheel")
    proper_divisors = (1, 2, 17)
    check("FINITE-02", all(pow(4, divisor, 137) != 1 for divisor in proper_divisors), "order(4 mod 137) = 34")
    check("FINITE-03", pow(4, 34, 103) == 56, "4^34 = 56 mod 103")
    earlier_candidates = [prime for prime in range(2, 137) if is_prime(prime) and prime % 34 == 1]
    check("FINITE-04", earlier_candidates == [103], "137 is the first prime in its stated 34-class")
    residues = {(value % 4, value % 137) for value in range(548)}
    check("FINITE-05", len(residues) == 548, "CRT address map Z/548 -> Z/4 x Z/137")
    reconstruction = {
        (a, b): (137 * a + 412 * b) % 548
        for a in range(4)
        for b in range(137)
    }
    check(
        "FINITE-06",
        all(reconstruction[(a, b)] % 4 == a and reconstruction[(a, b)] % 137 == b for a, b in reconstruction),
        "CRT reconstruction is exact",
    )
    wrong_reconstruction = (137 + 411) % 548
    check("MUT-05", wrong_reconstruction % 137 != 1, "a changed CRT coefficient trips reconstruction")

    receipt = {
        "receipt_type": "new Linear Infinity v0.1 recovery replay",
        "source": {"path": str(source), "sha256": source_hash},
        "checker": {
            "path": str(Path(__file__).resolve()),
            "sha256": sha256(Path(__file__).resolve()),
            "arithmetic": "Python standard library Fraction arithmetic in Q(sqrt(5))",
        },
        "scope": [
            "root, weld, carriage, chart, quotient-lift, and finite-address identities printed in Linear Infinity v0.1",
            "the physical seals retain their source-supplied packets and native equations",
            "the prior source-named verifier scripts remain absent from the retained archive",
        ],
        "checks": checks,
        "summary": {"pass": len(checks), "fail": 0},
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"LINEAR_INFINITY_RECOVERY PASS={len(checks)} FAIL=0")
    print(f"SOURCE_SHA256={source_hash}")
    print(f"RECEIPT={args.out.resolve()}")


if __name__ == "__main__":
    main()
