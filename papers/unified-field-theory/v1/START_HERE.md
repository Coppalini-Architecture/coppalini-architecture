# Unified Field Theory · Version 1.0

## One exact frame

\[
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
G=[Q,\Omega]=\begin{pmatrix}-2&1\\1&2\end{pmatrix}.
\]

\[
\hat\eta=G\oplus I_2,\qquad
\hat C=0\oplus C_1,\qquad
g=\Pi^T\hat\eta\Pi,\qquad
f=\chi_{\rm cal}\Pi^T\hat C\Pi.
\]

One declared invertible coframe \(\Pi\) carries two simultaneous reads: a
Lorentzian metric \(g\) and an electromagnetic two-form \(f\).  The symmetric
and alternating structures share one four-dimensional frame.

## Read

1. Read `unified_field_theory.pdf` for the construction.
2. Read `uft_verification_record.pdf` for its source and receipt map.
3. Run the commands in [REPLAY.md](REPLAY.md).

## Verified results

| Layer | Exact content | Receipt class |
|---|---|---|
| Root | Integer matrices \(Q,\Omega\), the Lorentzian form \(G\), and the four-dimensional reference \(\hat\eta\) | Exact replay receipt |
| Coframe | \(g=\Pi^T\hat\eta\Pi\), \(f=\chi_{\rm cal}\Pi^T\hat C\Pi\) | Exact replay receipt |
| Seam | Commuting axial and compact generators, curvature reads, and joint return \((Q^2,I)\) | Exact replay receipt |
| Field realization | Stress, plane--sphere Einstein--Maxwell realization, charged transport, spin, and replayed \(k=1,2\) modes | Exact replay receipt |
| Reader | \(\mathbb Z/4\oplus\mathbb Z/137\cong\mathbb Z/548\) | Exact replay receipt |
| Regular branch | \(\det D\mathscr S_{\Pi_\star}[I,J]=368640\), rank \(16\) on its open branch | Lean kernel replay receipt |
| Action | Axial Euler--Lagrange equation and Noether invariants | Exact replay receipt |
| Gauge ledger | \(\mathfrak{sl}_3\oplus\mathfrak{sl}_2\oplus\mathfrak u_1\), ledger identities, and 19-coordinate register | Lean kernel replay receipt |
| Empirical gate | Frozen admission rule and obligation ledger | Lean kernel replay receipt |
| Correlation | CHSH root-carrier source line | Source-pinned continuation |

## Local verification

```bash
sha256sum -c SHA256SUMS
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
PYTHONHASHSEED=0 python3 -I check_uft.py | cmp - RESULTS.txt
PYTHONHASHSEED=1 python3 -I check_uft.py | cmp - RESULTS.txt
python3 -I check_card.py
python3 -I check_ci_artifact.py
python3 -I crosscheck_paper.py
git clone -b main coppalini-architecture-312aedb.bundle source
git -C source checkout 312aedb76dc04216245a2a2f3f0d23f9727ca0be
python3 -I check_closure.py source
```

Expected final lines:

| Reader | Result |
|---|---:|
| Exact UFT arithmetic | `COUNT PASS=129 FAIL=0` · `RESULT PASS` |
| Reader card | `COUNT PASS=8 FAIL=0` · `RESULT PASS` |
| Lean CI artifact | `COUNT PASS=3 FAIL=0` · `RESULT PASS` |
| Paper crosscheck | `RESULT PASS` |
| Architecture closure | `STATUS KERNEL_REPLAYED=10 OPEN=1` · `RESULT PASS` |

## Lean source and receipt

The source bundle resolves to `312aedb76dc04216245a2a2f3f0d23f9727ca0be`.
`lean-011-ci-46299956623.zip` is the retained artifact of GitHub Actions run
`46299956623`, using Lean `4.33.0` and Mathlib
`db584cd6d46c92f209a44c0f1c829460d327499d`.  Its embedded receipt records

```text
lake env leanchecker --fresh --verbose proofs.RootToPhysicsManifest011j
```

The artifact SHA-256, source commit, workflow, toolchain, and replay command
are recorded in [CI_RECEIPT.json](CI_RECEIPT.json).

## Claim classes

`Exact replay receipt` means an included deterministic reader produces the
included result from the included bytes.  `Lean kernel replay receipt` means
the pinned source and toolchain are bound to the retained fresh Lean replay.
`Source-pinned continuation` carries its exact source bytes and its next
replay certificate.

The complete claim register is [CLAIMS.json](CLAIMS.json).
