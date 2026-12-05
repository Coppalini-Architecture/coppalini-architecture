#!/usr/bin/env python3
"""Horizon custody and lift replay (HZ01-HZ12).

Binds the Linear Infinity recovery replay and the Theta contact bridge replay
to Unified Field Theory v4.1, and replays the axial chart exactly (sympy,
Q(sqrt5)).  Needs sympy.  Run:  python3 -I horizon_custody_check.py DIR
DIR holds: Unified_Field_Theory_v4_1_2026-12-05.md, Unified_Field_Theory_v4_0_2026-12-04.md,
LINEAR_INFINITY_CANONICAL_v0_1.pdf, Root_TT_Contact_Adapter_Read_2026-12-05.md,
linear_infinity_recovery_check.py, theta_contact_bridge_check.py.
Repo locations: papers/LINEAR_INFINITY_CANONICAL_v0_1.pdf; papers/unified-field-theory/v4.0/ and v4.1/;
the Root-TT read is Root_TT_Contact_Adapter_Read_2026-12-05.md (sha256 pinned below); the two scripts sit beside this file.
"""
import hashlib, subprocess, sys, tempfile, re
from pathlib import Path
import sympy as sp

PIN = {
 "Unified_Field_Theory_v4_1_2026-12-05.md": "4837749b6ea137d38637ef238813c64f2fbd432563c0ee132341c5216f131287",
 "Unified_Field_Theory_v4_0_2026-12-04.md": "ee0f8615701f84aa16f0b4235c0ee0684a7a3b17d84f85b658324649a530901f",
 "LINEAR_INFINITY_CANONICAL_v0_1.pdf": "16b6bd00db89619dc0212c41727b4dd535ec9f6c085ce4a86eaed6f66fa07825",
 "Root_TT_Contact_Adapter_Read_2026-12-05.md": "63ebed10ec26637246f68e41338de612420fd3e470181829d3a7d821f91239dc",
 "linear_infinity_recovery_check.py": "8b4c6265280dff568d354bd73a7098cfffb755538526368c434b135948dc34a0",
 "theta_contact_bridge_check.py": "1937112fefc3ac49151f0a2384d1337f4ec57a0bff1ac496cba835f3ecead6d1",
}
N = []
def ok(i, c, d):
    if not c: raise AssertionError(f"{i}: {d}")
    N.append(i); print("PASS", i, d)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

D = Path(sys.argv[1])
for f, h in PIN.items():
    ok("HZ01:" + f[:24], sha(D / f) == h, f"sha256 {h[:8]}")
uft = (D / "Unified_Field_Theory_v4_1_2026-12-05.md").read_text(encoding="utf-8")

with tempfile.TemporaryDirectory() as t:
    r1 = subprocess.run([sys.executable, "-I", str(D/"linear_infinity_recovery_check.py"), "--source", str(D/"LINEAR_INFINITY_CANONICAL_v0_1.pdf"), "--out", t+"/a.json"], capture_output=True, text=True)
    ok("HZ02", "PASS=45 FAIL=0" in r1.stdout, "Linear Infinity recovery replay 45/0")
    r2 = subprocess.run([sys.executable, "-I", str(D/"theta_contact_bridge_check.py"), "--uft-source", str(D/"Unified_Field_Theory_v4_0_2026-12-04.md"), "--root-tt-read", str(D/"Root_TT_Contact_Adapter_Read_2026-12-05.md"), "--out", t+"/b.json"], capture_output=True, text=True)
    ok("HZ03", "PASS=28 FAIL=0" in r2.stdout, "Theta contact bridge replay 28/0")

# v4.1 binding: the paper carries the facts the bridge extends
ok("HZ04", "RTC:T07" in uft and "$\\gcd(18,548)=2$" in uft and "$\\operatorname{Fix}(\\iota_n)=\\{0,n\\}$" in uft,
   "v4.1 section 9.3.2 carries the common C_n schema, Fix pairs and gcd(18,548)=2")
ok("HZ05", "A map of the nine-line wheel into the 548-state address with its preservation law is `APERTURE[new; searched: this edition" in uft,
   "v4.1 types the nine-line-wheel map as APERTURE")

# exact axial chart, v4.1 coordinates: z=(Phi w+Psi)/(w+1), Lambda = log Phi + ln|w|
s5 = sp.sqrt(5); Phi = (1+s5)/2; Psi = (1-s5)/2
x, y = sp.symbols("x y", real=True)
z = x + sp.I*y; zc = x - sp.I*y
def w_of(zz): return (zz - Psi)/(Phi - zz)          # inverse of z=(Phi w+Psi)/(w+1)
def simp(e): return sp.simplify(sp.radsimp(sp.expand(e)))
Lz = lambda zz: (3*zz+1)/(zz+2)                     # boost (Q+2I)/sqrt5
Hz = lambda zc_: (-2*zc_+1)/(zc_+2)                 # mirror, acts on conj
Qz = lambda zz: (zz+1)/zz                           # Q = [[1,1],[1,0]]
ok("HZ06", simp(w_of(Lz(z)) - Phi**2*w_of(z)) == 0, "w(Lz) = Phi^2 w(z): Lambda advances by 2 log Phi exactly (upgrades the 25-point CHART)")

def zero_rf(e):
    num = sp.numer(sp.together(e))
    P = sp.Poly(sp.expand(num), x, y)
    return all(sp.simplify(sp.radsimp(c)) == 0 for c in P.coeffs())
def absq(e): return e*sp.conjugate(e)
wz, wHz = w_of(z), w_of(Hz(zc))
ok("HZ07", zero_rf(absq(wHz)*absq(wz) - Phi**-4), "|w(Hz)||w(z)| = Phi^-2: Lambda(Hz) = -Lambda(z), exact")
ok("HZ08", zero_rf(w_of(Qz(z)) + Phi**2*wz) , "w(Qz) = -Phi^2 w(z): the mirror Q advances Lambda by 2 log Phi and carries the sign -1")
ok("HZ09", sp.simplify(sp.radsimp(w_of(sp.I)) - sp.I/Phi) == 0 and sp.simplify(sp.radsimp(Hz(sp.conjugate(sp.I))) - sp.I) == 0,
   "z=i: |w|=1/Phi so Lambda=log Phi+ln|w|=0, and H fixes i (exact)")
# powers of the boost: Mobius composition, w(L^n z) = Phi^(2n) w(z), n=-4..4; free action
M = sp.Matrix([[3, 1], [1, 2]])
def mob(Mx, zz): return (Mx[0,0]*zz + Mx[0,1])/(Mx[1,0]*zz + Mx[1,1])
good, free = True, True
for n in range(-4, 5):
    Mn = M**n if n >= 0 else (M.inv())**(-n)
    good = good and zero_rf(w_of(mob(Mn, z)) - Phi**(2*n)*wz)
    if n: free = free and (Mn[0,1] != 0 or Mn[1,0] != 0 or Mn[0,0] != Mn[1,1])
ok("HZ10", good, "w(L^n z) = Phi^(2n) w(z) for n=-4..4 (exact rational-function identity)")
ok("HZ11", free and len({sp.nsimplify(Phi**(2*n)) for n in range(-4,5)}) == 9,
   "L^n is not the identity for n != 0 and the 9 dilations are distinct: the deck group is Z, period T = 2 log Phi")
# mutations
ok("HZ12", not zero_rf(w_of(Lz(z)) - Phi*wz), "MUT: dilation Phi instead of Phi^2 fails")
ok("HZ13", not zero_rf(w_of((3*z+2)/(z+2)) - Phi**2*wz), "MUT: changed boost entry fails")
# trace/rapidity relations (v4.1 section 1.6) and the minimum principle (section 1.9)
ok("HZ14", sp.simplify(Phi + 1/Phi - s5) == 0 and sp.simplify((Phi**2 + Phi**-2)/2 - sp.Rational(3,2)) == 0 and sp.simplify((Phi+1/Phi)**2 - 5) == 0,
   "tr L = Phi+1/Phi = sqrt5; cosh(2 log Phi) = 3/2; (Phi+1/Phi)^2 = 5 = -det G")
lam = sp.symbols("lam", positive=True)
ok("HZ15", sp.simplify((lam - 1/lam)**2 + 4 - (lam + 1/lam)**2) == 0,
   "(tr Q)^2+4 = (lam+1/lam)^2 = 4cosh^2(log lam) for det Q=-1, Q symmetric: -det G at b=c is 4cosh^2 of the rapidity (section 1.9 minimum is rapidity log Phi)")
# Theta bridge, independent implementation
j = lambda m: (274*m) % 548
ok("HZ16", all(j(m+18) == j(m) for m in range(548)) and {j(m) for m in range(18)} == {0, 274}, "j is well defined on Z/18 with image {0,274}")
hom = [v for v in range(548) if (18*v) % 548 == 0]
ok("HZ17", hom == [0, 274], "Hom(Z/18, Z/548) = {0, 274}: a group map carries the sign and nothing of the position")
ok("HZ18", not any(v % 274 == 1 and (274*v) % 548 == 0 for v in range(548)), "Z/548 -> Z/274 has no homomorphic section")
ok("HZ19", any((9*v) % 18 == 0 and v % 9 == 1 for v in range(18)), "Z/18 -> Z/9 has a homomorphic section")
print(f"HORIZON_CUSTODY PASS={len(N)} FAIL=0")
