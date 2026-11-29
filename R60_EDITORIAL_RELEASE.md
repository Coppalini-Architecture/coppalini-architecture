# R60 editorial release — capstone arrangement

Date: 2026-11-29. Parent: `8d470d9` (site-r57).

## What changed

- New capstone page `/theory-of-everything/`: the v10 paper (supersedes v9, doi:10.5281/zenodo.24637232), register verdict, readers, the 14 Lean files cited by Appendix A.12, the Lean checker release, the outside audit, boundary and open items, every hash.
- The paper is served at `/papers/theory-of-everything/v10/` (PDF, tar, SHA256SUMS) and unpacked as plain text under `extracted/` (LaTeX source, both readers, both transcripts, Lean pin). Each file is checked against the tar by `tools/verify_r59_publication.py`.
- Home recentred on the capstone with three entrances (read, inspect, verify) and the supporting structures listed around it. The earlier field result is one paragraph pointing to Metric Minimum.
- Primary navigation reduced to Home, Paper, Lean proof, Verify, Library, Notice, About. Language Mechanics and the Laboratory keep their routes.
- Library carries the capstone at its head and a statement of what is archived.
- Earlier home and library retained at `/archive/r59-home.html` and `/archive/r59-library.html` (noindex).

## Not changed

No Lean source, paper byte, verification package or model asset. The register verdict is the paper's own and is stated for its jurisdiction only; the Lean release does not claim the physics target. Independent kernel replay and a root-usage report remain open (see `/proofs/checker/HANDLE.md` §7).
