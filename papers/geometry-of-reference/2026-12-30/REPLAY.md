# Replay instructions

The published PDF and Markdown are the reviewed manuscript. The introductory note is editorial front matter for the website; it does not alter the manuscript. Lean and Python check different scopes.

## Python 3
Install SymPy, then run `python verify_geometry_of_reference.py`. The expected final line is 83/83 checks passed. See Verification.json.

## Lean
Use a Mathlib project pinned to tag v4.33.0 (commit db584cd6d46c92f209a44c0f1c829460d327499d), with Lean 4.33.0. Copy GeometryOfReference.lean into the project root and run `lake env lean GeometryOfReference.lean`. The checked theorem and axiom inventory is GeometryOfReference_Lean_Receipt.json.

The Lean companion proves selected explicitly stated finite algebraic and differential identities. Python additionally checks the specified coupled wave. Neither replays the external Riemann Hypothesis proof or the full general Poisson recovery theorem.

## Custody
Run `sha256sum -c SHA256SUMS.txt` after extracting the package. The original source names recorded in the Lean receipt are now canonicalized as The_Geometry_of_Reference.md and The_Geometry_of_Reference.pdf; their bytes are unchanged.
