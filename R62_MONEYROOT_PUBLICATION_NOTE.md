# R62 · MoneyROOT deterministic read-sufficiency publication note

Date: 10 December 2026  
Status: Lean-elaborated; source and execution receipt published together

## Formal result

Let `X` be any source type, `C` any coordinate type, `A` any decision type,
`R : X → C` a reader, and `D : X → A` a required decision. If there exist
`x y : X` such that

```text
R(x) = R(y)    and    D(x) ≠ D(y),
```

then there is no function `g : C → A` satisfying

```text
D(z) = g(R(z))
```

for every `z : X`.

Equivalently: a read cannot determine a distinction it does not retain.

## What MoneyROOT is

MoneyROOT v0.3 is a typed Lean kernel for read sufficiency. It distinguishes:

- the source state `X`;
- the coordinate retained by a reader `R`;
- the decision or continuation requirement `D`;
- any proposed rule whose complete input is the retained coordinate.

The kernel asks one exact question: is the decision constant on every fiber of
the read? If yes, the decision descends to the read quotient. If one fiber
contains two states requiring different decisions, the factorization is
impossible.

## How it works

The reader partitions source states by exact equality of output. MoneyROOT
proves the quotient-factorization theorem for that partition, then derives the
finite obstruction:

1. Fix two source states.
2. Prove that their declared reads are equal.
3. Prove that their required decisions are unequal.
4. Conclude that every rule using only that read fails on at least one of the
   two states.

The witness is finite. No estimate over a population and no limiting argument
is required.

## What it measures

MoneyROOT does not measure an amount of money. It measures retained distinction
against required distinction.

- **Fiber sufficiency:** does `R(x) = R(y)` force `D(x) = D(y)`?
- **Residual distinction:** does a same-read pair still require different
  decisions?
- **Supplement necessity:** which distinction must any sufficient supplemental
  read preserve?
- **Recovery:** can the source be decoded exactly from the read?
- **Policy:** can a read-only controller select different actions for the two
  states?

## Why the result is absolute

The result is absolute within its declared type signature because it is forced
by the defining behavior of a deterministic function: one identical input has
one identical output. If the required outputs differ, no function of that input
alone can produce both.

This is not a numerical approximation. The proof uses:

- no floating-point calculation;
- no zero-point approximation;
- no tolerance, fit, confidence interval, or asymptotic limit;
- no random variable, probability distribution, stochastic transition, or
  probabilistic premise.

No probabilistic description is admitted into the theorem or its proof. A
probability distribution assigned after a read has collapsed two states does
not recreate the erased distinction. Introducing such a distribution defines a
different model; it does not alter this deterministic result.

## Why it matters

An exact coordinate may still be insufficient for the decision imposed on it.
The distinction is structural. Precision inside the coordinate does not restore
information outside the coordinate.

For monetary systems, MoneyROOT provides the exact test for any claim that a
monetary read determines access, use, continuation, exposure, or another
declared result. Once an actual same-money-read / different-required-decision
pair is established, coordinate-only determination is ruled out necessarily.

The consequence is operational: a system must either preserve the missing
distinction in an explicit supplemental record, narrow the decision to the
jurisdiction of the read, or accept deterministic insufficiency. Confidence,
scale, repetition, and prediction cannot substitute for the missing distinction.

## Relation to Exact-Read Physical Field Theory

Exact-Read Physical Field Theory constructs and audits declared physical reads,
their carriers, and their records. MoneyROOT states what can follow from any
such read. The field construction ties the read to what it carries; MoneyROOT
then gates downstream claims by retained distinction.

The sequence is:

```text
field construction → exact reader → retained record → deterministic sufficiency
```

First tie. Then gate.

## Verification receipt

- Canonical archive: `downloads/moneyroot-v0.3-lean.zip`
- Archive SHA-256: `b959ec1cf4f5aca4acb0623f4ee2b5175998ae01d1580c6d17e48b8a08a5b437`
- Source: `MoneyRoot_v0_3.lean`
- Source SHA-256: `4f2a8bf0d2754e9ceed87b339abbb678674355344cbc5200e28b91d9a0312c0c`
- Toolchain: `leanprover/lean4:v4.33.0`
- Lean commit: `d8b18978322de05a8f3dba51ef03cf5461676c17`
- Command: `lean MoneyRoot_v0_3.lean`
- Exit code: `0`
- Standard output: `0` bytes
- Standard error: `0` bytes
- Pre-run source hash equals post-run source hash.
- No `sorry`, proof `admit`, or user-written `axiom` occurs in the source.
- Audited core dependencies: `Quot.sound` on the quotient path; `propext` on
  the T7 finite chain; no `Classical.choice` dependency appeared.

The verified source was not changed for this publication.

## Application boundary

The theorem is universally exact as an implication over arbitrary types and
functions. A claim about an actual monetary system begins by establishing the
premise in that system: an actual pair of states with the same declared
monetary read and different required decisions. Once that witness is fixed, the
impossibility conclusion is necessary.
