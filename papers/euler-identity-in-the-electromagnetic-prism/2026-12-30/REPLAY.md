# Euler's Identity in the Electromagnetic Prism — v1.0

Publication candidate · 30 December 2026

## Files

- Manuscript: Markdown edition.
- Typeset PDF and self-contained XeLaTeX source.
- Symbolic Python companion and its expected verification receipt.
- Publication-candidate custody receipt and SHA-256 manifest.

## Reproduce

From the extracted directory:

```sh
sha256sum -c SHA256SUMS.txt
python verify_euler_prism.py /tmp/euler_prism_replay.json
cmp Euler_Prism_Verification.json /tmp/euler_prism_replay.json
xelatex -interaction=nonstopmode -halt-on-error Euler_Identity_in_the_Electromagnetic_Prism.tex
xelatex -interaction=nonstopmode -halt-on-error Euler_Identity_in_the_Electromagnetic_Prism.tex
```

Python 3 and SymPy 1.14.0 reproduce the recorded symbolic checks. XeLaTeX requires a normal TeX Live installation with the packages listed in the source, including Latin Modern Roman, Latin Modern Sans, Latin Modern Mono and Latin Modern Math. PDF metadata and compiler differences may change the rendered PDF's byte hash; the manifest verifies the distributed copy, before rebuilding.

## Scope

The verifier establishes the finite symbolic identities listed in its receipt. The paper supplies the general pointwise proofs and source conditions. The explicit coupled wave is inherited from the cited paper and is not rederived in full by this verifier. The package is a publication candidate, not a deposited or peer-reviewed release.
