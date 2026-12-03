# Unified Field Theory · Version 1.0

This release presents one exact four-dimensional frame built from

\[
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix},\qquad
\Omega=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
G=[Q,\Omega].
\]

The declared reference and alternating form are

\[
\hat\eta=G\oplus I_2,\qquad \hat C=0\oplus C_1,
\]

and an invertible coframe \(\Pi\) carries the paired reads

\[
g=\Pi^T\hat\eta\Pi,\qquad
f=\chi_{\rm cal}\Pi^T\hat C\Pi.
\]

The paper, source, checks, receipts, CI artifact, and source bundle travel together.

Begin with [START_HERE.md](START_HERE.md).  The complete replay procedure is in
[REPLAY.md](REPLAY.md), and the claim-to-source-to-receipt map is in
[CLAIMS.json](CLAIMS.json).

## Files

| File | Role |
|---|---|
| `unified_field_theory.pdf` | The 14-page paper |
| `uft_verification_record.pdf` | The verification record |
| `LICENSE-STATUS.md` | Copyright and public-use status |
| `requirements.txt` | Exact Python dependency pin: SymPy 1.14.0 |
| `check_uft.py`, `RESULTS.txt` | Exact field and root receipt: 129 PASS, 0 FAIL |
| `check_card.py`, `RESULTS_card.txt` | Reader-card receipt: 8 PASS, 0 FAIL |
| `check_ci_artifact.py`, `RESULTS_ci_artifact.txt` | Lean CI artifact binding: 3 PASS, 0 FAIL |
| `crosscheck_paper.py` | Printed paper and record crosscheck: 8 PASS, 0 FAIL |
| `check_closure.py`, `RESULTS_closure.txt` | Source and closure ledger: 10 kernel-replayed rows, 1 source-pinned continuation |
| `lean-011-ci-46299956623.zip` | Retained fresh Lean kernel replay receipt |
| `coppalini-architecture-312aedb.bundle` | Complete source history through the pinned commit |
| `SHA256SUMS` | SHA-256 manifest for this release |

Author: Anthony Vito Coppa · Coppalini Architecture · 2 December 2026
