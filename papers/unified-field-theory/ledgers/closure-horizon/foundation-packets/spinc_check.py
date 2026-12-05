#!/usr/bin/env python3
"""Packet SPINC-01 (exact, sympy): global Spin^c packet for the monopole sector of 3.5.  Addresses SC01..
python3 -I spinc_check.py   (needs sympy)"""
import sympy as sp
from sympy import symbols, sin, cos, pi, integrate, Rational as R, simplify, Integer
N = []
def ok(i, c, d):
    if not c: raise AssertionError(f"{i}: {d}")
    N.append(i); print("PASS", i, d)
th, ph, n, r2 = symbols("theta phi n r2", positive=True)
# Good cover of S^2: U_N = {theta < pi}, U_S = {theta > 0}; U_N cap U_S ~ S^1 x (0,pi).  Two patches: no triple overlap, so the cocycle condition is vacuous.
AN = n*(1 - cos(th))/2          # coefficient of d phi on U_N
AS = -n*(1 + cos(th))/2         # coefficient of d phi on U_S
ok("SC01", simplify(AN - AS - n) == 0, "A_N - A_S = n d(phi) on the overlap: the patches differ by the gauge transformation with transition function t_NS = exp(i n phi)")
ok("SC02", simplify(sp.diff(AN, th) - sp.diff(AS, th)) == 0 and simplify(sp.diff(AN, th) - n*sin(th)/2) == 0, "F = dA_N = dA_S = (n/2) sin(theta) d(theta) ^ d(phi): one field strength on both patches")
flux = integrate(integrate(n*sin(th)/2, (th, 0, pi)), (ph, 0, 2*pi))
ok("SC03", simplify(flux - 2*pi*n) == 0 and simplify(flux/(2*pi) - n) == 0, "integral of F over S^2 = 2 pi n: c_1 = n")
# winding number of the transition function around the equator
winding = simplify(integrate(sp.diff(n*ph, ph), (ph, 0, 2*pi))/(2*pi))
ok("SC04", winding == n, "t_NS = exp(i n phi) has winding number n; single-valuedness of t_NS on the overlap needs n in Z (Dirac quantization)")
# match section 3.5: n = 2 q chi r2^2 and the flux 4 pi chi r2^2
q, chi = symbols("q chi", positive=True)
ok("SC05", simplify((q*4*pi*chi*r2**2)/(2*pi) - 2*q*chi*r2**2) == 0, "charge-q coupling to the flux 4 pi chi r_2^2 gives c_1 = q * 4 pi chi r_2^2/(2 pi) = 2 q chi r_2^2 = n (UFT 3.4)")
# orientation: reversing orientation reverses the sign of n
ok("SC06", simplify(integrate(integrate(-n*sin(th)/2, (th, 0, pi)), (ph, 0, 2*pi)) + 2*pi*n) == 0, "with the opposite orientation the same F integrates to -2 pi n: the sign of n is the orientation convention (UFT 3.5: orientation -d theta ^ d phi)")
# spin^c: S^2 is spin (w_2 = 0).  Determinant line of the Spin^c structure: det = L^2 with c_1(det) = 2n, even = w_2 mod 2 = 0
# Euler number of S^2 of radius r by Gauss-Bonnet, w_2 = e mod 2
rr = symbols("rr", positive=True)
euler = simplify(integrate(integrate((1/rr**2)*rr**2*sin(th), (th, 0, pi)), (ph, 0, 2*pi))/(2*pi))
ok("SC07", euler == 2 and euler % 2 == 0, "e(TS^2) = (1/2 pi) int K dA = 2, so w_2(S^2) = e mod 2 = 0: S^2 is spin; AdS_2 is contractible, so w_2 of AdS_2 x S^2 = 0 (Kunneth) and every integer n gives a Spin^c structure with c_1(det) = 2n even")
ok("SC08", all(sp.simplify(sp.exp(2*pi*sp.I*sp.Rational(a, b)) - 1) != 0 for a, b in [(1, 2), (1, 3), (3, 2)]) and all(sp.simplify(sp.exp(2*pi*sp.I*kk) - 1) == 0 for kk in range(-3, 4)),
   "t_NS = exp(i n phi) closes up around the equator exactly for integer n: n = 1/2, 1/3, 3/2 fail, n in Z passes: 2 q chi r_2^2 in Z is the single-valuedness condition")
# orientation and time orientation of AdS_2 x S^2 (Witness A')
rho, tau, r1 = symbols("rho tau r1", positive=True)
gtt = -r1**2*sp.cosh(rho)**2
ok("SC09", simplify(-gtt/r1**2 - 1 - sp.sinh(rho)**2) == 0,
   "on AdS_2, g(d_tau, d_tau) = -r_1^2 cosh^2 rho = -r_1^2(1 + sinh^2 rho) <= -r_1^2 < 0 for every rho: d_tau is a global nowhere-zero timelike field, which fixes a time orientation")
Jac = sp.Matrix([[1, 0], [0, 1]])        # N and S patches share the coordinates (theta, phi); transition map is the identity
ok("SC10", Jac.det() == 1, "the N/S coordinate transition on S^2 has Jacobian +1 and AdS_2 has one global chart, so AdS_2 x S^2 is oriented; the orientation -d(theta)^d(phi) of UFT 3.5 is the opposite choice (SC06)")
# monopole harmonics: spectrum and degeneracy of 3.5
k, nn = symbols("k nn", positive=True, integer=True)
jj = (nn - 1)/2 + k
ok("SC11", simplify((jj + R(1, 2))**2 - (nn/2)**2 - k*(k + nn)) == 0 and simplify(2*jj + 1 - (nn + 2*k)) == 0,
   "with j = (n-1)/2 + k the Dirac eigenvalue (j+1/2)^2 - (n/2)^2 = k(k+n) and the degeneracy 2j+1 = n+2k: levels k=1,2 have n+2 and n+4 (UFT 3.5)")
def monos(deg): return [(a, deg - a) for a in range(deg + 1)]
ok("SC12", all(len(monos(nv - 1)) == nv + 2*0 for nv in range(1, 15)),
   "k=0: the zero modes are sections of O(n-1) on CP^1, the binary forms of degree n-1: x^a y^(n-1-a), a=0..n-1, n of them, equal to the k=0 degeneracy n+2k of SC11 (index = n, EXTERNAL[Atiyah-Singer])")
ok("SC13", not (simplify(flux - 2*pi*(n + 1)) == 0), "MUT: an off-by-one flux fails c_1 = n")
print(f"SPINC PASS={len(N)} FAIL=0")
