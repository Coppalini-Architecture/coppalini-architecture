import proofs.GaugeMatterTrunk011f
import proofs.YMGapRefusal010r

/-!
# 011g / S-04 — Quantum-state boundary and finite spectral-profile audit

This stage joins the root-aware gauge/matter trunk to the retained exact
Yang–Mills/Dirac spectral audit. It establishes the precise finite boundary
for a physical-state construction:

* non-abelian Gauss commutators are exact;
* the same commutators are paired with a positive-gap and an
  accumulating-gapless rational-denominator profile;
* a physical inner product, constraint quotient, unitary evolution, UV
  completion, and classical-limit map each require their own witness.

Consequently the record keeps every quantum office visible. The finite carrier
contains neither a Hamiltonian nor a Hilbert space; an operator realization
and four-dimensional Yang--Mills remain separate construction offices.
-/

set_option autoImplicit false

namespace QuantumStateBoundary011g

open RootFieldLift011a GaugeMatterTrunk011f YMGapRefusal010r

inductive QuantumOffice where
  | stateCarrier
  | physicalConstraint
  | positiveInnerProduct
  | unitaryEvolution
  | classicalLimit
  | ultravioletCompletion
  | finiteHelicityOverlap
  deriving DecidableEq, Repr

def quantumOffices : List QuantumOffice :=
  [.stateCarrier, .physicalConstraint, .positiveInnerProduct, .unitaryEvolution,
    .classicalLimit, .ultravioletCompletion, .finiteHelicityOverlap]

def quantumObligations : List ClosureObligation :=
  quantumOffices.map (fun _ => ClosureObligation.physicalStateConstruction)

theorem quantum_obligations_cover_offices :
    quantumObligations.length = quantumOffices.length := by
  simp [quantumObligations]

/-- The exact finite commutator/profile distinction preserved by 010q/010r. -/
def SpectralIndependenceStatement : Prop :=
  FixedNonabelianGauss ∧
  HasPositiveRationalGap constantExcitations ∧
  ¬ HasPositiveRationalGap accumulatingExcitations

theorem spectral_independence_exact : SpectralIndependenceStatement := by
  exact ⟨fixed_nonabelian_gauss, constant_excitation_gap,
    accumulating_excitation_no_gap⟩

theorem gauss_algebra_does_not_select_gap :
    ¬ (FixedNonabelianGauss →
      HasPositiveRationalGap accumulatingExcitations) :=
  commutators_do_not_force_positive_gap

theorem gauss_algebra_does_not_select_gaplessness :
    ¬ (FixedNonabelianGauss →
      ¬ HasPositiveRationalGap constantExcitations) :=
  commutators_do_not_force_gaplessness

/-- The office list for a later physical-state witness. This is a ledger, not
a construction: it supplies no bare propositions as stand-ins for proofs. -/
structure PhysicalStateConstructionLedger where
  requiredOffices : List QuantumOffice
  obligations : List ClosureObligation
  offices_exact : requiredOffices = quantumOffices
  obligations_exact : obligations = quantumObligations

def QuantumBoundaryStatement : Prop :=
  RootAndStandardModelTrunk ∧ SpectralIndependenceStatement

theorem quantum_boundary_exact : QuantumBoundaryStatement := by
  exact ⟨⟨finiteSeed_carries_root, standard_model_trunk_exact⟩,
    spectral_independence_exact⟩

/-- S-04 retains both the inherited exact boundary and the named construction offices. -/
structure S04QuantumRecord where
  boundary : QuantumBoundaryStatement
  ledger : PhysicalStateConstructionLedger

def s04QuantumRecord : S04QuantumRecord where
  boundary := quantum_boundary_exact
  ledger := {
    requiredOffices := quantumOffices
    obligations := quantumObligations
    offices_exact := rfl
    obligations_exact := rfl }

theorem s04_record_retains_every_quantum_office :
    s04QuantumRecord.ledger.obligations.length = quantumOffices.length := by
  simpa [s04QuantumRecord] using quantum_obligations_cover_offices

#print axioms quantum_obligations_cover_offices
#print axioms spectral_independence_exact
#print axioms gauss_algebra_does_not_select_gap
#print axioms gauss_algebra_does_not_select_gaplessness
#print axioms quantum_boundary_exact
#print axioms s04_record_retains_every_quantum_office

end QuantumStateBoundary011g
