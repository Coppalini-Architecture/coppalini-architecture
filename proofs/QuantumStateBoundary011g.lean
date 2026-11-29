import proofs.GaugeMatterTrunk011f
import proofs.YMGapRefusal010r

/-!
# 011g / S-04 — Finite commutator and denominator-profile boundary

This stage joins the root-aware gauge/matter trunk to the retained finite
audit of `YMDiracGapAudit010q` and `YMGapRefusal010r`. Its exact content is:

* the spin-1 \(3\times 3\) non-abelian Gauss commutators (finite matrix
  identities over \(\mathbb{Q}\));
* two natural-number denominator profiles, `constantExcitations` and
  `accumulatingExcitations`, one admitting a positive rational lower bound
  \(p/q\) and the other not.

That is the whole theorem content. It constructs no Hamiltonian, no Hilbert
space, no physical inner product, no quotient by constraints, no evolution,
and no spectral theorem for Yang–Mills theory. The analytic realization
described in the `YMGapRefusal010r` docstring is prose there and is not
formalized in Lean.

The seven offices below are the constructions that a physical quantum-state
carrier would need. They are listed as S-04's own obligation type; none is
discharged here.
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

theorem quantum_offices_complete : ∀ o : QuantumOffice, o ∈ quantumOffices := by
  intro o; cases o <;> decide

/-- S-04's own obligation type: one construction witness per quantum office. -/
inductive S04Obligation where
  | constructionWitness (office : QuantumOffice)
  deriving DecidableEq, Repr

def S04Obligation.office : S04Obligation → QuantumOffice
  | .constructionWitness o => o

def s04Obligations : List S04Obligation :=
  quantumOffices.map S04Obligation.constructionWitness

theorem s04_obligations_cover_offices :
    s04Obligations.map S04Obligation.office = quantumOffices := by
  simp [s04Obligations, Function.comp_def, S04Obligation.office]

theorem s04_obligations_complete : ∀ ob : S04Obligation, ob ∈ s04Obligations := by
  intro ob; cases ob with
  | constructionWitness o => cases o <;> decide

/--
The exact finite statement preserved by the 010q/010r chain: fixed non-abelian
Gauss commutators, a denominator profile with a positive rational bound, and a
denominator profile without one.
-/
def CommutatorProfileStatement : Prop :=
  FixedNonabelianGauss ∧
  HasPositiveRationalGap constantExcitations ∧
  ¬ HasPositiveRationalGap accumulatingExcitations

theorem commutator_profile_exact : CommutatorProfileStatement := by
  exact ⟨fixed_nonabelian_gauss, constant_excitation_gap,
    accumulating_excitation_no_gap⟩

/-- S-03's trunk together with the finite commutator/profile statement. -/
def CommutatorProfileBoundary : Prop :=
  RootAndStandardModelTrunk ∧ CommutatorProfileStatement

theorem commutator_profile_boundary_exact : CommutatorProfileBoundary := by
  exact ⟨⟨finiteSeed_carries_root, standard_model_trunk_exact⟩,
    commutator_profile_exact⟩

/-- S-04 retains the finite boundary and its own construction obligations. -/
structure S04CommutatorProfileRecord where
  boundary : CommutatorProfileBoundary
  requiredOffices : List QuantumOffice
  obligations : List S04Obligation
  offices_exact : requiredOffices = quantumOffices
  obligations_exact : obligations = s04Obligations

def s04CommutatorProfileRecord : S04CommutatorProfileRecord where
  boundary := commutator_profile_boundary_exact
  requiredOffices := quantumOffices
  obligations := s04Obligations
  offices_exact := rfl
  obligations_exact := rfl

theorem s04_record_retains_every_quantum_office :
    s04CommutatorProfileRecord.obligations.map S04Obligation.office = quantumOffices := by
  simpa [s04CommutatorProfileRecord] using s04_obligations_cover_offices

#print axioms quantum_offices_complete
#print axioms s04_obligations_cover_offices
#print axioms s04_obligations_complete
#print axioms commutator_profile_exact
#print axioms commutator_profile_boundary_exact
#print axioms s04_record_retains_every_quantum_office

end QuantumStateBoundary011g
