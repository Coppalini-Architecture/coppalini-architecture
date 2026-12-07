import proofs.UFTChain.Root
set_option autoImplicit false
namespace UFTChain.Yukawa
/-! I4 is represented by the displayed sign assignments. These finite proofs
recover the integer incidence and label identification from those inputs. -/
inductive Operation | spatialTurn | weakCenter deriving DecidableEq, Repr
inductive Factor | leftBar | higgs | right deriving DecidableEq, Repr

def sign : Operation → Factor → Int
 | .spatialTurn, .leftBar => -1
 | .spatialTurn, .higgs => 1
 | .spatialTurn, .right => -1
 | .weakCenter, .leftBar => -1
 | .weakCenter, .higgs => -1
 | .weakCenter, .right => 1

def odd (o : Operation) (f : Factor) : Int := (1-sign o f)/2
def incidence : Mat2 := ⟨odd .spatialTurn .leftBar, odd .spatialTurn .right,
 odd .weakCenter .leftBar, odd .weakCenter .right⟩
def higgsProjector : Mat2 := ⟨0,0,0,1⟩
def swap : Mat2 := ⟨0,1,1,0⟩

theorem spatial_invariance : sign .spatialTurn .leftBar * sign .spatialTurn .higgs *
 sign .spatialTurn .right = 1 := by decide +kernel
theorem weak_invariance : sign .weakCenter .leftBar * sign .weakCenter .higgs *
 sign .weakCenter .right = 1 := by decide +kernel
theorem integer_incidence : incidence = Q := by decide +kernel
theorem higgs_turn : comm incidence higgsProjector = omega := by decide +kernel
theorem incidence_gram : sub (mul incidence (transpose incidence)) ident = Q := by decide +kernel
theorem relabel_turn : mul swap (mul omega swap) = neg omega := by decide +kernel

-- Path order: right electron, spatial turn, left conjugate, weak center.
def adjacent (i j : Fin 4) : Prop := i.val+1=j.val ∨ j.val+1=i.val
instance (i j : Fin 4) : Decidable (adjacent i j) := inferInstanceAs (Decidable (_ ∨ _))
def vertexMap (a b c d : Fin 4) (i : Fin 4) : Fin 4 :=
 if i=0 then a else if i=1 then b else if i=2 then c else d

def automorphism (a b c d : Fin 4) : Prop :=
 (∀ i j : Fin 4, vertexMap a b c d i = vertexMap a b c d j → i=j) ∧
 (∀ i j : Fin 4, adjacent i j ↔ adjacent (vertexMap a b c d i) (vertexMap a b c d j))
instance (a b c d : Fin 4) : Decidable (automorphism a b c d) :=
 inferInstanceAs (Decidable (_ ∧ _))
set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
theorem exactly_two_path_automorphisms : ∀ a b c d : Fin 4,
 automorphism a b c d ↔
 (a=0 ∧ b=1 ∧ c=2 ∧ d=3) ∨ (a=3 ∧ b=2 ∧ c=1 ∧ d=0) := by decide +kernel

theorem unique_side_exchange : ∀ a b c d : Fin 4,
 automorphism a b c d → a=3 → a=3 ∧ b=2 ∧ c=1 ∧ d=0 := by
 intro a b c d h ha
 have hx := (exactly_two_path_automorphisms a b c d).mp h
 rcases hx with h | h
 · have h0 := h.1; omega
 · exact h

-- Reversal pairs degree-two spatial turn with leftBar, and degree-one
-- weakCenter with right. The degree-two-first order is the chosen display.
def operationDegree : Fin 2 → Nat := fun i => if i=0 then 2 else 1
def factorDegree : Fin 2 → Nat := fun i => if i=0 then 2 else 1
theorem degree_pairing_unique : ∀ a b : Fin 2,
 (operationDegree 0=factorDegree a ∧ operationDegree 1=factorDegree b) ↔ a=0 ∧ b=1 := by
 decide +kernel

#print axioms integer_incidence
#print axioms higgs_turn
#print axioms exactly_two_path_automorphisms
#print axioms unique_side_exchange
#print axioms degree_pairing_unique
end UFTChain.Yukawa
