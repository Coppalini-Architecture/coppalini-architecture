# Smooth Completion — The Geometry and Dynamics of Endurance

Standalone website edition v1.0 · 30 December 2026 · Anthony Vito Coppa / Coppalini Architecture.

## Read / build / replay

- `Smooth_Completion.pdf`: the complete illustrated standalone edition.
- `Smooth_Completion.tex`: manuscript source; the `plates/` directory is required (original SVGs plus vector PDF conversions).
- `sources/`: unchanged owning-source snapshots and source disposition records.
- `verification/`: new Python companion, inherited exact Python suites, original C++/Lean finite register, original Endurance source/ref-deck dependencies, Geometry of Reference Lean companion and its source receipt.
- `receipts/`: fresh consolidated check record, native register and build/provenance records.
- `SHA256SUMS.txt`: integrity manifest of the package contents.

With a conventional TeX Live distribution including Latin Modern, TikZ, AMS, microtype and hyperref:
```sh
pdflatex -halt-on-error Smooth_Completion.tex
pdflatex -halt-on-error Smooth_Completion.tex
```
With Python 3 and SymPy, optionally a C++20 g++ compiler:
```sh
python -m pip install sympy==1.14.0
python verification/verify_smooth_completion.py > replay.json
sha256sum -c SHA256SUMS.txt
```
The Python replay is exact arithmetic and symbolic testing, not an automated proof of each smooth or analytic result. Its checks overlap with the inherited suites; counts are separate. The C++ replay is a finite register; it does not solve field equations.

For the Lean proofs, use a Lean 4.33.0 project with Mathlib v4.33.0 and run `lake env lean` on the specified file in `verification/`. Read the accompanying receipt for the exact replay status. The supplied original candidate is preserved even when a separate import/header-compatible replay copy is present.

## Provenance

Site research and publication sources recovered from the Coppalini Architecture repository at commit `3f1b5db6ba4b4be21503166e95f8238bf32b1b85`. All original SVG art is unchanged; its corresponding PDFs were rendered locally using Inkscape. The new white cover and diagrams are rendered by the TeX source. The original seven-color source wheel and the newer cover-color assignments are independent codebooks.

Two current TeX sources were read from the Library rather than copied into the package: The Minimum Formal Architecture (DOI 10.5281/zenodo.25701171) and The Riemann Processor (DOI 10.5281/zenodo.25729520). Their public DOI records are retained in the provenance receipt. The manuscript states the critical-line condition explicitly for the xi-phase identification; it does not establish the status of any external RH proof. The general Poisson result is unconditional. The continuum Yang–Mills construction and scale-uniform gap estimate are not claimed settled. The finite and classical smooth closures remain separately typed; full whole-root transport across physics is not proved by the finite address relay.

This package is the standalone website edition. The inherited check receipts record their actual replay versions; no independent DOI is assigned to this edition.
