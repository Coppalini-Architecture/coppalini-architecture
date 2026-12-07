#!/usr/bin/env python3
"""XI-DYN01: symbolic finite mechanics and separate numerical analytic probes.

Python 3, SymPy and mpmath. Run from any directory; receipt is written beside
this checker. Symbolic assertions check the displayed finite identities.
Quadrature probes are numerical witnesses, not interval certificates.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import mpmath as mp
import sympy as sp

I = sp.eye(2)
I4 = sp.eye(4)
Q = sp.Matrix([[1, 1], [1, 0]])
Omega = sp.Matrix([[0, 1], [-1, 0]])
C1 = -Omega
G = Q * Omega - Omega * Q
D = Omega * G
H, S = G / sp.sqrt(5), D / sp.sqrt(5)
Xi = sp.kronecker_product(G, G) + sp.kronecker_product(D, D)
P, C = Xi**2 / 100, Xi / 10
J = sp.kronecker_product(I, C1)
Jw = J * P
B = J * C
Pe, Po = (P + C) / 2, (P - C) / 2


def vec(m):
    return sp.Matrix([m[i, j] for j in range(2) for i in range(2)])


def zero(x):
    if hasattr(x, "applyfunc"):
        return x.applyfunc(lambda y: sp.trigsimp(sp.simplify(y))) == sp.zeros(*x.shape)
    return sp.trigsimp(sp.simplify(x)) == 0


def eq(a, b):
    return zero(a - b)


def rot(a):
    return sp.cos(a) * I + sp.sin(a) * C1


def boost(a):
    return sp.cosh(a) * P + sp.sinh(a) * B


exact = []
controls = []


def check(code, label, passed):
    exact.append({"id": code, "claim": label, "pass": bool(passed)})
    if not passed:
        raise AssertionError(f"{code}: {label}")


def reject(code, label, unchanged_assertion, changed_value):
    caught = not unchanged_assertion(changed_value)
    controls.append({"id": code, "operation_change": label, "rejected": caught})
    if not caught:
        raise AssertionError(f"Mutation survived: {code}")


a, b, r, q, t, lam, mu = sp.symbols("a b r q t lam mu", real=True)
u, v = sp.symbols("u v", real=True)
vi, vc = vec(I), vec(C1)

check("D01", "Root identities and column-vector convention",
      eq(D, 2 * Q - I) and eq(G**2, 5 * I) and eq(S**2, I)
      and eq(J * vi, vc) and eq(J * vc, -vi))
support_assertion = lambda x: eq(x**3, 100 * x) and eq(x**2 / 100, P)
check("D02", "Xi support polynomial and active plane", support_assertion(Xi)
      and eq(P, (I4 + sp.kronecker_product(C1, C1)) / 2)
      and eq(P * vi, vi) and eq(P * vc, vc)
      and eq(P * vec(H), sp.zeros(4, 1)) and eq(P * vec(S), sp.zeros(4, 1)))
check("D03", "Even and odd projectors",
      eq(Pe**2, Pe) and eq(Po**2, Po) and eq(Pe * Po, sp.zeros(4))
      and eq(Pe + Po, P) and eq(Pe * vi, vi) and eq(Pe * vc, sp.zeros(4, 1))
      and eq(Po * vi, sp.zeros(4, 1)) and eq(Po * vc, vc))
rotation_assertion = lambda j: eq(j**2, -I4) and eq(C * j, -j * C)
check("D04", "Phase generator and reflection anticommute", rotation_assertion(J)
      and eq(J * P, P * J) and eq(Jw**2, -P))
boost_assertion = lambda z: eq(z**2, P) and eq(z.T * Xi + Xi * z, sp.zeros(4))
check("D05", "Boost generator preserves the Xi form infinitesimally", boost_assertion(B))
check("D06", "Rotation composition", eq(rot(a) * rot(b), rot(a + b)))
check("D07", "Reflection reverses phase",
      eq(C * (sp.cos(a) * P + sp.sin(a) * Jw),
         (sp.cos(a) * P - sp.sin(a) * Jw) * C))
check("D08", "Boost composition and finite form preservation",
      eq(boost(r) * boost(q), boost(r + q)) and eq(boost(r).T * Xi * boost(r), Xi))

E = sp.Matrix.hstack(vi / (2 * sp.sqrt(10)) - vc / (2 * sp.sqrt(2)), vi / sp.sqrt(10))
embedding_assertion = lambda sign: eq(E.T * Xi * E, G) and eq(E * S, sign * B * E)
check("D09", "Retained embedding intertwines root boost with negative active boost",
      embedding_assertion(-1) and eq(P * E, E))
check("D10", "Reflection, rotation and boost commutators",
      eq(C * Jw - Jw * C, -2 * B)
      and eq(B * C - C * B, 2 * Jw)
      and eq(Jw * B - B * Jw, -2 * C))

phi = (1 + sp.sqrt(5)) / 2
co, si = sp.sqrt(5) / 2, sp.Rational(1, 2)
L = co * I + si * S
check("D11", "Golden rapidity: exp(eta)=phi, cosh(eta)=sqrt(5)/2, sinh(eta)=1/2",
      eq(co + si, phi) and eq(co - si, 1 / phi) and eq(co**2 - si**2, 1)
      and eq(L, (Q + 2 * I) / sp.sqrt(5)) and eq(L**2, Q**2))
check("D12", "One golden carriage already embeds into the active boost",
      eq(E * L, (co * P - si * B) * E))

Z = sp.diag(1, -1)
Uhalf = (2 * I + C1) / sp.sqrt(5)
Uangle = (3 * I + 4 * C1) / 5
check("D13", "The 3-4-5 orbit angle has an exact phase address",
      eq(Uhalf.T * Uhalf, I) and eq(Uhalf**2, Uangle)
      and eq(Uangle * G, Z * G * Z) and eq(Uangle * D, Omega * Z * G * Z))
check("D14", "Golden rapidity to half-angle conversion",
      eq((2 / sp.sqrt(5))**2 + (1 / sp.sqrt(5))**2, 1)
      and eq((1 / sp.sqrt(5)) / (2 / sp.sqrt(5)), si)
      and eq(2 / sp.sqrt(5), 1 / co) and eq(1 / sp.sqrt(5), si / co))

rho = rot(t * lam / 2)
check("D15", "Phase differential equation and reversal",
      eq(sp.diff(rho, lam), t * C1 * rho / 2) and eq(rho.T * rho, I)
      and eq(vec(rho.subs(lam, -lam)), C * vec(rho)))
memory_assertion = lambda cross: eq(rot(a + b) - I,
        (rot(a) - I) + (rot(b) - I) + cross * (rot(a) - I) * (rot(b) - I))
check("D16", "Increment composition retains its cross term", memory_assertion(1))
check("D17", "Scalar read and oriented component",
      eq(Pe * vec(rho), sp.cos(t * lam / 2) * vi)
      and eq(Po * vec(rho), sp.sin(t * lam / 2) * vc)
      and eq(sp.trace(rho) / 2, sp.cos(t * lam / 2)))

n = sp.symbols("n", positive=True, integer=True)
psi_n = sp.exp(-sp.pi * n**2 * sp.exp(lam))
psi_prime_at_exp = -sp.pi * n**2 * psi_n
kernel_from_derivative = 4 * sp.exp(-lam / 4) * sp.diff(
    sp.exp(3 * lam / 2) * psi_prime_at_exp, lam)
kernel_term = (4 * sp.pi**2 * n**4 * sp.exp(9 * lam / 4)
               - 6 * sp.pi * n**2 * sp.exp(5 * lam / 4)) * psi_n
kernel_assertion = lambda factor: eq(kernel_from_derivative, factor * kernel_term)
check("D18", "Theta-kernel derivative expansion and normalization", kernel_assertion(1))

k = sp.symbols("k", integer=True, nonnegative=True)
period = sp.symbols("T", positive=True)
check("D19", "Golden cell phase decomposition",
      eq(rot(t * (v + k * period) / 2), rot(t * v / 2) * rot(t * k * period / 2)))
weighted = a * I + b * C1
check("D20", "Weighted integral read, retained component and determinant",
      eq(Pe * vec(weighted), a * vi) and eq(Po * vec(weighted), b * vc)
      and eq(C * vec(weighted), vec(a * I - b * C1)) and eq(weighted.det(), a**2 + b**2))
check("D21", "Xi conjugation is the inherited H mirror on the complex plane",
      eq(C * vec(weighted), vec(H * weighted * H))
      and eq(C * vec(weighted), vec(S * weighted * S)))
check("D22", "Critical-line reflection at the centered input coordinate",
      eq(vec(-a * I + b * C1), -C * vec(weighted)))
check("D23", "Even and odd moment coefficients",
      all(eq(sp.diff(sp.cos(t * lam / 2), t, 2 * j).subs(t, 0),
             (-1)**j * (lam / 2)**(2 * j)) for j in range(5))
      and all(eq(sp.diff(sp.sin(t * lam / 2), t, 2 * j + 1).subs(t, 0),
                 (-1)**j * (lam / 2)**(2 * j + 1)) for j in range(5)))

Tq = (P - sp.sqrt(5) * B) / 2
check("D24", "One root step reverses the form; two steps are a pure boost",
      eq(Q, S * L) and eq(E * Q, Tq * E)
      and eq(Tq, -B * (co * P - si * B))
      and eq(Tq.T * Xi * Tq, -Xi)
      and eq(Tq**2, sp.Rational(3, 2) * P - sp.sqrt(5) * B / 2)
      and eq(E * Q**2, Tq**2 * E))

reject("M1", "Replace Xi by 6Xi/5", support_assertion, sp.Rational(6, 5) * Xi)
reject("M2", "Replace rotation generator J by the identity", rotation_assertion, I4)
reject("M3", "Add the support projector to the boost generator", boost_assertion, B + P)
reject("M4", "Reverse the embedding intertwiner sign", embedding_assertion, +1)
reject("M5", "Remove the increment cross term", memory_assertion, 0)
reject("M6", "Halve the theta kernel", kernel_assertion, sp.Rational(1, 2))

mp.mp.dps = 45
N_TERMS, L_MAX = 8, mp.mpf(5)
T = 2 * mp.log((1 + mp.sqrt(5)) / 2)


def kernel(x):
    ex = mp.exp(x)
    return mp.fsum((4 * mp.pi**2 * j**4 * mp.exp(9 * x / 4)
                    - 6 * mp.pi * j**2 * mp.exp(5 * x / 4))
                   * mp.exp(-mp.pi * j**2 * ex) for j in range(1, N_TERMS + 1))


def standard_xi(tt):
    ss = mp.mpf("0.5") + 1j * tt
    return mp.mpf("0.5") * ss * (ss - 1) * mp.pi**(-ss / 2) * mp.gamma(ss / 2) * mp.zeta(ss)


def integral(tt, sine=False):
    f = mp.sin if sine else mp.cos
    return mp.quad(lambda x: kernel(x) * f(tt * x / 2), [0, 1, 2, 3, 4, L_MAX])


def digits(x):
    return mp.nstr(x, 38)


probes = []
first_zero = mp.im(mp.zetazero(1))
for tt in (mp.mpf(0), mp.mpf(1), mp.mpf(5), first_zero):
    aa, bb = integral(tt), integral(tt, True)
    xx = standard_xi(tt)
    err = abs(aa - xx)
    assert err < mp.mpf("1e-38"), (tt, err)
    probes.append({"t": digits(tt), "cosine_read": digits(aa), "oriented_sine": digits(bb),
                   "standard_xi_real": digits(xx.real), "standard_xi_imag": digits(xx.imag),
                   "absolute_error": digits(err), "determinant_of_lift": digits(aa**2 + bb**2)})

cell_value = mp.fsum(mp.quad(lambda vv: kernel(vv + j * T)
                    * mp.cos((vv + j * T) / 2), [0, T]) for j in range(6))
cell_error = abs(cell_value - mp.mpf(probes[1]["cosine_read"]))
assert cell_error < mp.mpf("1e-35")

second_moment_read = -mp.quad(lambda x: x**2 * kernel(x) / 4, [0, 1, 2, 3, 4, L_MAX])
second_derivative = mp.diff(standard_xi, mp.mpf(0), 2)
moment_error = abs(second_moment_read - second_derivative)
assert moment_error < mp.mpf("1e-38")

receipt = {
    "entry": "XI-DYN01", "revision": "0.1", "date_label": "2026-12-06 (America/New_York)",
    "runtime": {"python": platform.python_version(), "sympy": sp.__version__, "mpmath": mp.__version__},
    "symbolic_checks": exact, "symbolic_pass_count": sum(x["pass"] for x in exact),
    "operation_mutations": controls, "mutations_rejected": sum(x["rejected"] for x in controls),
    "numerical_settings": {"decimal_digits": mp.mp.dps, "theta_terms": N_TERMS,
                           "lambda_cutoff": str(L_MAX), "interval_certificate": False,
                           "claim": "Numerical witnesses; exact integral identities are derived in the note."},
    "numerical_probes": probes,
    "cell_probe": {"t": 1, "cells": 6, "period": digits(T), "absolute_error": digits(cell_error)},
    "moment_probe": {"order": 2, "moment_read": digits(second_moment_read),
                     "xi_derivative_real": digits(second_derivative.real), "absolute_error": digits(moment_error)},
    "scope": "Finite reader/phase/boost identities and transport of the inherited theta kernel. Published UFT unchanged.",
    "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
target = Path(__file__).with_name("XI_Dynamics_Receipt.json")
target.write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({"symbolic_pass": receipt["symbolic_pass_count"],
                  "mutations_rejected": receipt["mutations_rejected"],
                  "cosine_integral_probes": len(probes), "cell_probe": "PASS", "moment_probe": "PASS",
                  "first_zero_sine": probes[-1]["oriented_sine"], "receipt": str(target)}, indent=2))
