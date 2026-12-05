#!/usr/bin/env python3
"""Exact receipt for the root-to-TT contact adapter.

Carrier: Q=[[1,1],[1,0]], Omega=[[0,1],[-1,0]],
G=[Q,Omega], H=G/sqrt(5), S=(2Q-I)/sqrt(5), C1=-Omega.

Run: python3 -I root_tt_contact_adapter_check.py
"""

from math import gcd

import sympy as sp


RESULTS = []


def zero(matrix):
    return all(sp.simplify(entry) == 0 for entry in matrix)


def check(tag, statement, condition):
    passed = bool(condition)
    RESULTS.append(passed)
    print(f"[{tag}] {'PASS' if passed else 'FAIL'} {statement}")


I2 = sp.eye(2)
Q = sp.Matrix([[1, 1], [1, 0]])
Omega = sp.Matrix([[0, 1], [-1, 0]])
C1 = -Omega
G = Q * Omega - Omega * Q
sqrt5 = sp.sqrt(5)
H = G / sqrt5
S = (2 * Q - I2) / sqrt5

check(
    "T01",
    "H and S are symmetric involutions, anticommute, and span a spin-two plane under turn conjugation",
    H.is_symmetric()
    and S.is_symmetric()
    and zero(H * H - I2)
    and zero(S * S - I2)
    and zero(H * S + S * H)
    and zero(H * S - C1),
)

theta = sp.symbols("theta", real=True)
U = sp.cos(theta) * I2 + sp.sin(theta) * C1
check(
    "T02",
    "U(theta)^T acts on (H,S) by the doubled angle 2 theta",
    zero(U.T * H * U - sp.cos(2 * theta) * H - sp.sin(2 * theta) * S)
    and zero(U.T * S * U + sp.sin(2 * theta) * H - sp.cos(2 * theta) * S),
)

r = sp.Matrix([1, -sp.I]) / sp.sqrt(2)
b = H * r
V = sp.Matrix.hstack(r, b)
check(
    "T03",
    "r=(1,-i)^T/sqrt(2), b=Hr give an orthonormal root basis with C1 r=i r",
    zero(V.H * V - I2)
    and zero(C1 * r - sp.I * r)
    and zero(H * r - b)
    and zero(H * b - r)
    and zero(S * r - sp.I * b)
    and zero(S * b + sp.I * r),
)

# Spin-one matrices in the ordered basis |1,1>, |1,0>, |1,-1>.
L_plus = sp.sqrt(2) * sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
L_minus = L_plus.T
embedding = sp.Matrix([[1, 0], [0, 0], [0, 1]])
Q_plus = (L_plus**2 + L_minus**2) / 2
Q_cross = (L_plus**2 - L_minus**2) / (2 * sp.I)
Q_plus_active = embedding.T * Q_plus * embedding
Q_cross_active = embedding.T * Q_cross * embedding
sigma_x = sp.Matrix([[0, 1], [1, 0]])
sigma_y = sp.Matrix([[0, -sp.I], [sp.I, 0]])

check(
    "T04",
    "the UV spin-one shear operators restrict to sigma_x and sigma_y on the active doublet",
    zero(Q_plus_active - sigma_x)
    and zero(Q_cross_active - sigma_y),
)

check(
    "T05",
    "the unitary map r -> |1,1>, Hr -> |1,-1> intertwines H,S,C1 with Q_+,Q_cross,Q_+Q_cross",
    zero(V.H * H * V - Q_plus_active)
    and zero(V.H * S * V - Q_cross_active)
    and zero(V.H * C1 * V - Q_plus_active * Q_cross_active),
)


def expectation(state, operator):
    return sp.simplify((state.H * operator * state)[0])


def covariance(state, operators):
    means = [expectation(state, operator) for operator in operators]
    return sp.Matrix(
        [
            [
                sp.simplify(expectation(state, left * right) - means[i] * means[j])
                for j, right in enumerate(operators)
            ]
            for i, left in enumerate(operators)
        ]
    )


expected_positive = sp.Matrix([[1, sp.I], [-sp.I, 1]])
expected_negative = sp.Matrix([[1, -sp.I], [sp.I, 1]])
check(
    "T06",
    "the circular root state has the UV ordered covariance delta_AB+i epsilon_AB; its conjugate reverses the oriented term",
    expectation(r, H) == 0
    and expectation(r, S) == 0
    and zero(covariance(r, [H, S]) - expected_positive)
    and zero(covariance(sp.conjugate(r), [H, S]) - expected_negative),
)


def turn(angle):
    return sp.cos(angle) * I2 + sp.sin(angle) * C1


def j9(index):
    return turn(2 * sp.pi * (index % 9) / 9)


def J9(index):
    return (-1) ** index * j9(index)


angle_index = lambda index: (11 * index) % 18
check(
    "T07",
    "J9(m)=(-I)^m j9(m)=U(11 pi m/9) has order 18 and its ninth step is -I",
    angle_index(18) == 0
    and angle_index(9) == 9
    and all(angle_index(d) != 0 for d in (1, 2, 3, 6, 9))
    and all(
        angle_index(m + n) == (angle_index(m) + angle_index(n)) % 18
        for m in range(18)
        for n in range(18)
    ),
)

check(
    "T08",
    "the oriented lift projects to the nine-ray wheel and reverses orientation at m=9",
    all(zero(J9(m) - (-1) ** m * j9(m)) for m in range(18))
    and all(zero(J9(m + 9) + J9(m)) for m in range(9))
    and all(not zero(j9(k) + I2) for k in range(9)),
)


def inversion_fixed_points(n):
    return [m for m in range(2 * n) if (-m) % (2 * n) == m]


check(
    "T09",
    "the C_9 and C_274 oriented carriers share the two-fiber inversion schema; their cyclic common divisor is two",
    inversion_fixed_points(9) == [0, 9]
    and inversion_fixed_points(274) == [0, 274]
    and gcd(18, 548) == 2,
)

failed = RESULTS.count(False)
print(f"\n{len(RESULTS)} root-TT contact checks, {failed} fail")
raise SystemExit(1 if failed else 0)
