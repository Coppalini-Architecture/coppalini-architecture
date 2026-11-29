import proofs.QuantumStateBoundary011g

/-!
# 011h / S-05 — Observable exposure and declared-decision receipt

This module provides the exact formal boundary for a root-to-record
prediction. It does not manufacture an empirical result. It fixes the
information that a result carries: parameter origins, a declared forward
model, apparatus and calibration identities, a held-out record, and a declared
PASS/FAIL/VOID decision.

The finite integer decision carrier is intentionally minimal. A physical
instantiation supplies its own units, uncertainty propagation, apparatus
model, and independently retained measurement.
-/

set_option autoImplicit false

namespace ObservableExposure011h

open RootFieldLift011a QuantumStateBoundary011g

inductive RecordOrigin where
  | rootCertificate
  | importedTheory
  | empiricallyCalibrated
  | apparatusDeclared
  | heldOutMeasurement
  deriving DecidableEq, Repr

inductive ReceiptVerdict where
  | pass
  | fail
  | void
  deriving DecidableEq, Repr

def intAbs (z : Int) : Int := if z < 0 then -z else z

def WithinTolerance (prediction observed tolerance : Int) : Prop :=
  0 ≤ tolerance ∧ intAbs (prediction - observed) ≤ tolerance

structure DeclaredDecision where
  prediction : Int
  observed : Int
  tolerance : Int
  apparatusDeclared : Bool
  calibrationDeclared : Bool
  heldOut : Bool

def decideReceipt (d : DeclaredDecision) : ReceiptVerdict :=
  if d.apparatusDeclared && d.calibrationDeclared && d.heldOut then
    if 0 ≤ d.tolerance && intAbs (d.prediction - d.observed) ≤ d.tolerance
      then .pass else .fail
  else .void

theorem decision_is_exhaustive (d : DeclaredDecision) :
    decideReceipt d = .pass ∨ decideReceipt d = .fail ∨ decideReceipt d = .void := by
  cases decideReceipt d <;> simp

/-! A PASS means that this finite receipt is complete and within its declared
tolerance. It is not an empirical validation theorem: this carrier does not
establish when the tolerance was chosen, bind a forward model to the number,
or certify parameter independence from a held-out record. -/
theorem pass_has_complete_external_record (d : DeclaredDecision)
    (h : decideReceipt d = .pass) :
    d.apparatusDeclared = true ∧
    d.calibrationDeclared = true ∧
    d.heldOut = true ∧
    WithinTolerance d.prediction d.observed d.tolerance := by
  cases ha : d.apparatusDeclared <;>
    cases hc : d.calibrationDeclared <;>
    cases hh : d.heldOut <;>
    simp [decideReceipt, ha, hc, hh, WithinTolerance] at h ⊢ <;>
    assumption

theorem void_marks_incomplete_external_record (d : DeclaredDecision)
    (h : decideReceipt d = .void) :
    d.apparatusDeclared = false ∨
    d.calibrationDeclared = false ∨
    d.heldOut = false := by
  cases ha : d.apparatusDeclared <;>
    cases hc : d.calibrationDeclared <;>
    cases hh : d.heldOut <;>
    simp [decideReceipt, ha, hc, hh] at h ⊢ <;>
    split at h <;> contradiction

/-- The typed mathematical interface for an actual root-to-observable run. -/
structure ObservablePrediction where
  State : Type
  Parameter : Type
  Observable : Type
  rootState : State
  parameter : Parameter
  parameterOrigins : List RecordOrigin
  forwardModel : State → Parameter → Observable
  apparatusModel : String
  calibrationRecord : String
  heldOutRecord : String
  decisionRecord : DeclaredDecision

def ObservableExposureStatement : Prop :=
  QuantumBoundaryStatement ∧
  ∀ d : DeclaredDecision,
    decideReceipt d = .pass →
      d.apparatusDeclared = true ∧
      d.calibrationDeclared = true ∧
      d.heldOut = true ∧
      WithinTolerance d.prediction d.observed d.tolerance

theorem observable_exposure_exact : ObservableExposureStatement := by
  refine ⟨quantum_boundary_exact, ?_⟩
  intro d h
  exact pass_has_complete_external_record d h

inductive ObservableOffice where
  | forwardModel
  | parameterOrigins
  | uncertaintyPropagation
  | apparatusModel
  | calibrationRecord
  | heldOutMeasurement
  | declaredDecision
  deriving DecidableEq, Repr

def observableOffices : List ObservableOffice :=
  [.forwardModel, .parameterOrigins, .uncertaintyPropagation, .apparatusModel,
    .calibrationRecord, .heldOutMeasurement, .declaredDecision]

def observableObligations : List ClosureObligation :=
  observableOffices.map (fun _ => ClosureObligation.empiricalInstantiation)

theorem observable_obligations_cover_offices :
    observableObligations.length = observableOffices.length := by
  simp [observableObligations]

structure S05ObservableRecord where
  boundary : ObservableExposureStatement
  offices : List ObservableOffice
  obligations : List ClosureObligation
  offices_exact : offices = observableOffices
  obligations_exact : obligations = observableObligations

def s05ObservableRecord : S05ObservableRecord where
  boundary := observable_exposure_exact
  offices := observableOffices
  obligations := observableObligations
  offices_exact := rfl
  obligations_exact := rfl

theorem s05_record_carries_every_observable_office :
    s05ObservableRecord.obligations.length = observableOffices.length := by
  simpa [s05ObservableRecord] using observable_obligations_cover_offices

#print axioms decision_is_exhaustive
#print axioms pass_has_complete_external_record
#print axioms void_marks_incomplete_external_record
#print axioms observable_exposure_exact
#print axioms s05_record_carries_every_observable_office

end ObservableExposure011h
