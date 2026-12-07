import Std
import proofs.ProjectiveReturn
import proofs.RootCarrier

/-! Additive UFT continuation. Integer carrier, exact operations; no physical
identification or choice of future direction is asserted by these theorems. -/
set_option autoImplicit false
namespace UFTChain
attribute [local simp] ProjectiveReturn.mul ProjectiveReturn.matAdd ProjectiveReturn.matNeg ProjectiveReturn.I
abbrev Mat2 := ProjectiveReturn.Mat2
abbrev mul := ProjectiveReturn.mul
abbrev ident := ProjectiveReturn.I
abbrev neg := ProjectiveReturn.matNeg
abbrev add := ProjectiveReturn.matAdd
abbrev det := ProjectiveReturn.determinant

def scale (n : Int) (A : Mat2) : Mat2 := ⟨n*A.a,n*A.b,n*A.c,n*A.d⟩
def sub (A B : Mat2) : Mat2 := add A (neg B)
def comm (A B : Mat2) : Mat2 := sub (mul A B) (mul B A)
def transpose (A : Mat2) : Mat2 := ⟨A.a,A.c,A.b,A.d⟩
def trace (A : Mat2) : Int := A.a+A.d
def Q : Mat2 := ⟨1,1,1,0⟩
def omega : Mat2 := ⟨0,1,-1,0⟩
def C : Mat2 := neg omega
def G : Mat2 := comm Q omega
def D : Mat2 := sub (scale 2 Q) ident
def zero : Mat2 := ⟨0,0,0,0⟩
def rows (A : Mat2) : List (List Int) := [[A.a,A.b],[A.c,A.d]]

theorem mat_ext (A B : Mat2) (ha : A.a=B.a) (hb : A.b=B.b)
 (hc : A.c=B.c) (hd : A.d=B.d) : A=B := by cases A; cases B; simp_all

theorem root_polynomial : mul Q Q = add Q ident := by decide +kernel
theorem axial_square : mul omega omega = neg ident := by decide +kernel
theorem commutator_value : G = ⟨-2,1,1,2⟩ := by decide +kernel
theorem metric_square : mul G G = scale 5 ident := by decide +kernel
theorem centered_root : D = mul omega G := by decide +kernel
theorem centered_square : mul D D = scale 5 ident := by decide +kernel
theorem metric_center_anticommute : add (mul G D) (mul D G) = zero := by decide +kernel
theorem root_reverses_metric : mul (transpose Q) (mul G Q) = neg G := by decide +kernel
theorem double_step_preserves_metric :
 mul (transpose (mul Q Q)) (mul G (mul Q Q)) = G := by decide +kernel

theorem inherited_metric_binding : rows G = RootCarrier.G2 := by decide +kernel
theorem inherited_turn_binding : rows C = RootCarrier.C2 := by decide +kernel

def metricOf (A : Mat2) : Mat2 := comm A omega
def centeredOf (A : Mat2) : Mat2 := sub (scale 2 A) (scale (trace A) ident)
def inverseDetNegOne (A : Mat2) : Mat2 := sub A (scale (trace A) ident)
def size (A : Mat2) : Int := -det (metricOf A)
def infiniteOrder (A : Mat2) : Prop := ∀ n : Nat, n>0 →
  Nat.rec ident (fun _ X => mul X A) n ≠ ident

theorem metric_entries (A : Mat2) :
 metricOf A = ⟨-(A.b+A.c), A.a-A.d, A.a-A.d, A.b+A.c⟩ := by
 apply mat_ext <;> simp [metricOf,comm,sub,add,neg,mul,omega] <;> grind

theorem determinant_identity (A : Mat2) (h : det A = -1) :
 size A = (trace A)^2+(A.b-A.c)^2+4 := by
 simp [size,metric_entries,det,ProjectiveReturn.determinant,trace] at *
 grind

theorem zero_trace_involution (A : Mat2) (h : det A = -1) (ht : trace A = 0) :
 mul A A = ident := by
 apply mat_ext <;> simp [mul,ident,ProjectiveReturn.I]
 all_goals simp [det,ProjectiveReturn.determinant,trace] at *; grind

theorem infinite_trace_nonzero (A : Mat2) (h : det A = -1)
 (hi : infiniteOrder A) : trace A ≠ 0 := by
 intro ht
 have hm := zero_trace_involution A h ht
 have hi2 := hi 2 (by decide)
 have he : Nat.rec ident (fun _ X => mul X A) 2 = mul A A := by
  change mul (mul ident A) A = mul A A
  have he : mul ident A = A := by cases A; simp [mul,ident]
  rw [he]
 exact hi2 (he.trans hm)

theorem minimum (A : Mat2) (h : det A = -1) (hi : infiniteOrder A) : 5 ≤ size A := by
 have ht := infinite_trace_nonzero A h hi
 have hn := Int.sq_nonneg (trace A)
 have hz : (trace A)^2 ≠ 0 := by
  simpa [Int.pow_succ] using Int.mul_ne_zero ht ht
 have hb := Int.sq_nonneg (A.b-A.c)
 rw [determinant_identity A h]
 omega

-- The inverse/trace relation is valid for every determinant-minus-one matrix.
theorem inverse_right (A : Mat2) (h : det A = -1) :
 mul A (inverseDetNegOne A) = ident := by
 apply mat_ext <;> simp [mul,inverseDetNegOne,sub,scale,add,neg,trace,ident,ProjectiveReturn.I]
 all_goals simp [det,ProjectiveReturn.determinant] at h; grind

theorem symmetric_center (A : Mat2) (hs : A.b=A.c) :
 centeredOf A = mul omega (metricOf A) := by
 apply mat_ext <;> simp [centeredOf,metric_entries,mul,omega,sub,scale,trace,add,neg] <;> grind

theorem recovery (A : Mat2) (hs : A.b=A.c) :
 scale 2 A = add (scale (trace A) ident) (mul omega (metricOf A)) := by
 rw [← symmetric_center A hs]
 apply mat_ext <;> simp [centeredOf,scale,sub,add,neg] <;> grind

#print axioms root_polynomial
#print axioms determinant_identity
#print axioms minimum
#print axioms inverse_right
#print axioms recovery
end UFTChain
