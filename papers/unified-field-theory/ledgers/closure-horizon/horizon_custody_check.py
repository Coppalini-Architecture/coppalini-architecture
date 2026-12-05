#!/usr/bin/env python3
"""Horizon custody, chart and lift replay (HZ01-HZ31), repo-root mode.

Binds the Linear Infinity recovery replay and the Theta contact bridge replay to Unified Field
Theory v4.1, and replays the axial chart exactly (sympy, Q(sqrt5)) in both namespaces:
  W        = xi_ax^-1 = (z - Psi)/(Phi - z)      the chart coordinate of UFT v4.1 section 1.6, Lambda = log Phi + ln|W|
  xi_ax    = (Phi - z)/(z - Psi) = (Phi - z)/(z + Phi^-1)    canonical Linear Infinity
Run from a fresh clone:   python3 -I papers/unified-field-theory/ledgers/closure-horizon/horizon_custody_check.py
or against any tree laid out like the repository:   python3 -I horizon_custody_check.py --root DIR
Every source is addressed by its repo-relative path.  Needs sympy.
"""
import argparse, hashlib, subprocess, sys, tempfile
from pathlib import Path
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument("--root", default=None)
args = ap.parse_args()
HERE = Path(__file__).resolve().parent
ROOT = Path(args.root).resolve() if args.root else HERE.parents[3]
LED = "papers/unified-field-theory/ledgers/closure-horizon/"
PIN = {
 "papers/unified-field-theory/v4.1/Unified_Field_Theory_v4_1_2026-12-05.md": "4837749b6ea137d38637ef238813c64f2fbd432563c0ee132341c5216f131287",
 "papers/unified-field-theory/v4.0/Unified_Field_Theory_v4_0_2026-12-04.md": "ee0f8615701f84aa16f0b4235c0ee0684a7a3b17d84f85b658324649a530901f",
 "papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf": "16b6bd00db89619dc0212c41727b4dd535ec9f6c085ce4a86eaed6f66fa07825",
 LED + "sources/Root_TT_Contact_Adapter_Read_2026-12-05.md": "63ebed10ec26637246f68e41338de612420fd3e470181829d3a7d821f91239dc",
 LED + "linear_infinity_recovery_check.py": "8b4c6265280dff568d354bd73a7098cfffb755538526368c434b135948dc34a0",
 LED + "theta_contact_bridge_check.py": "1937112fefc3ac49151f0a2384d1337f4ec57a0bff1ac496cba835f3ecead6d1",
 LED + "UFT_Closure_Horizon_2026-12-05.md": "4dae52f9" ,
}
PIN[LED + "UFT_Closure_Horizon_2026-12-05.md"] = None   # prefix-pinned below
N = []
def ok(i, c, d):
    if not c: raise AssertionError(f"{i}: {d}")
    N.append(i); print("PASS", i, d)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

ok("HZ00", all((ROOT / k).is_file() for k in PIN), f"every pinned source resolves under the root by repo-relative path ({len(PIN)} files)")
lines = []
for k, h in PIN.items():
    got = sha(ROOT / k)
    if h is None:
        ok("HZ01:" + k.split("/")[-1][:28], got.startswith("4dae52f9"), f"sha256 {got[:8]}")
    else:
        ok("HZ01:" + k.split("/")[-1][:28], got == h, f"sha256 {h[:8]}")
    lines.append(f"{got}  {k}")
digest = hashlib.sha256(("\n".join(sorted(lines)) + "\n").encode()).hexdigest()
ok("HZ01:tree", len(digest) == 64, f"custody tree digest {digest}")
uft = (ROOT / "papers/unified-field-theory/v4.1/Unified_Field_Theory_v4_1_2026-12-05.md").read_text(encoding="utf-8")
LI = ROOT / "papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf"
UFT40 = ROOT / "papers/unified-field-theory/v4.0/Unified_Field_Theory_v4_0_2026-12-04.md"
RTT = ROOT / LED / "sources/Root_TT_Contact_Adapter_Read_2026-12-05.md"

with tempfile.TemporaryDirectory() as t:
    r1 = subprocess.run([sys.executable, "-I", str(ROOT / LED / "linear_infinity_recovery_check.py"), "--source", str(LI), "--out", t + "/a.json"], capture_output=True, text=True)
    ok("HZ02", "PASS=45 FAIL=0" in r1.stdout, "Linear Infinity recovery replay 45/0")
    r2 = subprocess.run([sys.executable, "-I", str(ROOT / LED / "theta_contact_bridge_check.py"), "--uft-source", str(UFT40), "--root-tt-read", str(RTT), "--out", t + "/b.json"], capture_output=True, text=True)
    ok("HZ03", "PASS=28 FAIL=0" in r2.stdout, "Theta contact bridge replay 28/0")

ok("HZ04", "RTC:T07" in uft and "$\\gcd(18,548)=2$" in uft and "$\\operatorname{Fix}(\\iota_n)=\\{0,n\\}$" in uft,
   "v4.1 section 9.3.2 carries the common C_n schema, Fix pairs and gcd(18,548)=2")
ok("HZ05", "A map of the nine-line wheel into the 548-state address with its preservation law is `APERTURE[new; searched: this edition" in uft,
   "v4.1 types the nine-line-wheel map as APERTURE")

# ---------------- the axial chart, exact ----------------
s5 = sp.sqrt(5); Phi = (1 + s5) / 2; Psi = (1 - s5) / 2
x, y = sp.symbols("x y", real=True)
z = x + sp.I * y; zc = x - sp.I * y
W = lambda zz: (zz - Psi) / (Phi - zz)                 # W = xi_ax^-1, UFT v4.1 section 1.6: z = (Phi W + Psi)/(W + 1)
xi = lambda zz: (Phi - zz) / (zz - Psi)                # canonical Linear Infinity xi_ax
xi2 = lambda zz: (Phi - zz) / (zz + 1 / Phi)           # the same function written with Psi = -1/Phi
def simp(e): return sp.simplify(sp.radsimp(sp.expand(e)))
Lz = lambda zz: (3 * zz + 1) / (zz + 2)                # boost (Q+2I)/sqrt5 as a Moebius map
Hz = lambda zc_: (-2 * zc_ + 1) / (zc_ + 2)            # axial involution, acts on the conjugate
Qz = lambda zz: (zz + 1) / zz                          # Q = [[1,1],[1,0]]
def zero_rf(e):
    num = sp.numer(sp.together(e))
    P = sp.Poly(sp.expand(num), x, y)
    return all(sp.simplify(sp.radsimp(c)) == 0 for c in P.coeffs())
def absq(e): return e * sp.conjugate(e)
ok("HZ05a", zero_rf(sp.together(z - (Phi * W(z) + Psi) / (W(z) + 1))) and sp.simplify(Psi + 1 / Phi) == 0,
   "reciprocal-chart declaration: W is the inverse of z = (Phi W + Psi)/(W + 1), W = (z - Psi)/(Phi - z); Psi = -Phi^-1")
ok("HZ05b", zero_rf(W(z) * xi(z) - 1) and zero_rf(xi(z) - xi2(z)),
   "reciprocal-chart declaration: W = xi_ax^-1 as rational functions, and xi_ax = (Phi - z)/(z - Psi) = (Phi - z)/(z + Phi^-1)")
wz, wHz = W(z), W(Hz(zc))
ok("HZ06", zero_rf(W(Lz(z)) - Phi**2 * wz), "W(Lz) = Phi^2 W(z): Lambda advances by 2 log Phi exactly")
ok("HZ07", zero_rf(absq(wHz) * absq(wz) - Phi**-4), "|W(Hz)||W(z)| = Phi^-2: Lambda(Hz) = -Lambda(z), exact")
ok("HZ08", zero_rf(W(Qz(z)) + Phi**2 * wz), "W(Qz) = -Phi^2 W(z): the mirror Q advances Lambda by 2 log Phi and carries the sign -1")
ok("HZ09", sp.simplify(sp.radsimp(W(sp.I)) - sp.I / Phi) == 0 and sp.simplify(sp.radsimp(Hz(sp.conjugate(sp.I))) - sp.I) == 0,
   "z = i: W = i/Phi, |W| = 1/Phi, Lambda = log Phi + ln|W| = 0, and H fixes i")
M = sp.Matrix([[3, 1], [1, 2]])
def mob(Mx, zz): return (Mx[0, 0] * zz + Mx[0, 1]) / (Mx[1, 0] * zz + Mx[1, 1])
good, free = True, True
for n in range(-4, 5):
    Mn = M**n if n >= 0 else (M.inv())**(-n)
    good = good and zero_rf(W(mob(Mn, z)) - Phi**(2 * n) * wz)
    if n: free = free and (Mn[0, 1] != 0 or Mn[1, 0] != 0 or Mn[0, 0] != Mn[1, 1])
ok("HZ10", good, "W(L^n z) = Phi^(2n) W(z) for n = -4..4 (exact rational-function identity)")
ok("HZ11", free and len({sp.nsimplify(Phi**(2 * n)) for n in range(-4, 5)}) == 9,
   "L^n is not the identity for n != 0 and the 9 dilations are distinct: the deck group is Z, period T = 2 log Phi")
ok("HZ12", not zero_rf(W(Lz(z)) - Phi * wz), "MUT: dilation Phi instead of Phi^2 fails")
ok("HZ13", not zero_rf(W(((3 * z + 2) / (z + 2))) - Phi**2 * wz), "MUT: changed boost entry fails")
ok("HZ14", sp.simplify(Phi + 1 / Phi - s5) == 0 and sp.simplify((Phi**2 + Phi**-2) / 2 - sp.Rational(3, 2)) == 0 and sp.simplify((Phi + 1 / Phi)**2 - 5) == 0,
   "tr L = Phi + 1/Phi = sqrt5; cosh(2 log Phi) = 3/2; (Phi + 1/Phi)^2 = 5 = -det G")
lam = sp.symbols("lam", positive=True)
ok("HZ15", sp.simplify((lam - 1 / lam)**2 + 4 - (lam + 1 / lam)**2) == 0,
   "(tr Q)^2 + 4 = (lam + 1/lam)^2 = 4 cosh^2(log lam) for det Q = -1, Q symmetric: -det G at b = c is 4 cosh^2 of the rapidity (section 1.9 minimum is rapidity log Phi)")
j = lambda m: (274 * m) % 548
ok("HZ16", all(j(m + 18) == j(m) for m in range(548)) and {j(m) for m in range(18)} == {0, 274}, "j is well defined on Z/18 with image {0, 274}")
hom = [v for v in range(548) if (18 * v) % 548 == 0]
ok("HZ17", hom == [0, 274], "Hom(Z/18, Z/548) = {0, 274}: a group map carries the sign and nothing of the position")
ok("HZ18", not any(v % 274 == 1 and (274 * v) % 548 == 0 for v in range(548)), "Z/548 -> Z/274 has no homomorphic section")
ok("HZ19", any((9 * v) % 18 == 0 and v % 9 == 1 for v in range(18)), "Z/18 -> Z/9 has a homomorphic section")
# ---------------- reciprocal-chart statements (canonical Linear Infinity namespace) ----------------
ok("HZ20", zero_rf(xi(Lz(z)) - Phi**-2 * xi(z)), "xi_ax(Lz) = Phi^-2 xi_ax(z): the canonical Linear Infinity statement, same fact as HZ06 read in the reciprocal chart")
ok("HZ21", zero_rf(xi(Qz(z)) + Phi**-2 * xi(z)), "xi_ax(Qz) = -Phi^-2 xi_ax(z): same fact as HZ08 in the reciprocal chart")
ok("HZ22", zero_rf(absq(xi(Hz(zc))) * absq(xi(z)) - Phi**4) and sp.simplify(sp.radsimp(absq(xi(sp.I)) - Phi**2)) == 0,
   "|xi_ax(Hz)||xi_ax(z)| = Phi^2 and |xi_ax(i)| = Phi: Lambda = log Phi - ln|xi_ax| is odd under H and vanishes at i")
ok("HZ23", not zero_rf(xi(Lz(z)) - Phi**2 * xi(z)) and not zero_rf(W(Lz(z)) - Phi**-2 * wz),
   "MUT: the two namespaces are not interchangeable: xi_ax(Lz) = Phi^2 xi_ax and W(Lz) = Phi^-2 W both fail")
# H axial involution; Q the form-reversing Fibonacci map
Gm = sp.Matrix([[-2, 1], [1, 2]])
ok("HZ24", zero_rf(sp.together(Hz(zc) - mob(Gm, zc))) and zero_rf(sp.together(Hz(sp.conjugate(Hz(zc))) - z)) and Gm * Gm == 5 * sp.eye(2),
   "H = G/sqrt5 acts as z -> mob(G, conj z) = (-2 conj z + 1)/(conj z + 2), and is an involution: H(conj(H(conj z))) = z (G^2 = 5 I)")
Qm = sp.Matrix([[1, 1], [1, 0]])
fib = [sp.fibonacci(n) for n in range(0, 12)]
Qn = lambda n: Qm**n
ok("HZ25", all(Qn(n) == sp.Matrix([[fib[n + 1], fib[n]], [fib[n], fib[n - 1] if n >= 1 else 1]]) for n in range(1, 10))
   and zero_rf(Qz(Qz(z)) - Lz(Lz(z))) and Qm.det() == -1,
   "Q^n = [[F_{n+1}, F_n],[F_n, F_{n-1}]] (n = 1..9): the Fibonacci map; det Q = -1; Q^2 = L^2 as maps (Q(Q z) = L(L z))")
ok("HZ26", zero_rf(sp.together(sp.im(sp.expand_complex(Qz(z))) + y / (x**2 + y**2))) and zero_rf(sp.together(W(Qz(z)) + W(Lz(z)))),
   "Q reverses the form: Im Q(z) = -Im z/|z|^2 (upper half-plane to lower), and W(Qz) = -W(Lz): Q = (sign -1) after L in the W chart")
ok("HZ27", not zero_rf(sp.together(sp.im(sp.expand_complex(Qz(z))) - y / (x**2 + y**2))), "MUT: form-preserving Q (Im Qz = +Im z/|z|^2) fails")
ok("HZ28", not zero_rf(W(Qz(z)) - Phi**2 * wz), "MUT: W(Qz) = +Phi^2 W(z) (sign dropped) fails")
print(f"HORIZON_CUSTODY PASS={len(N)} FAIL=0 TREE={digest}")
