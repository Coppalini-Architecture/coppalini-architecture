/-
The Geometry of Reference — formal companion
Anthony Vito Coppa · Coppalini Architecture, 30 December 2026
Source: revised manuscript, equations (1)–(15), especially §§2–4.

Lean 4.33.0 / Mathlib v4.33.0.
The file proves the finite matrix algebra, golden covector pairings,
two-form invariant identities, exact polynomial-profile derivatives,
center reflection, tidal normal form, and algebraic stress balance.
The pp-wave identification of the tidal tensor with -H_ij/2 and the
physical stress/current formulas are the stated geometric/field inputs
from the paper; their full derivation is checked separately in the
83-check symbolic companion. No analytic Poisson recovery or RH proof
is asserted by this file.
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Data.Matrix.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add

set_option autoImplicit false
set_option linter.unnecessarySeqFocus false

namespace GeometryOfReference

open Matrix

/-! ## 1–2. Ordered comparison and marked minimum -/

abbrev M₂ := Matrix (Fin 2) (Fin 2) ℚ

def I₂ : M₂ := !![1, 0; 0, 1]
def Q : M₂ := !![1, 1; 1, 0]
def PH : M₂ := !![0, 0; 0, 1]
def Ω : M₂ := !![0, 1; -1, 0]
def G : M₂ := !![-2, 1; 1, 2]

def comm (A B : M₂) : M₂ := A * B - B * A

theorem ordered_difference (A B : M₂) : comm B A = -comm A B := by
  unfold comm
  abel

theorem identity_matrix : I₂ = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [I₂, Matrix.one_apply]

theorem marked_turn : comm Q PH = Ω := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [comm, Q, PH, Ω, Matrix.mul_apply, Fin.sum_univ_two]

theorem metric_template : comm Q Ω = G := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [comm, Q, Ω, G, Matrix.mul_apply, Fin.sum_univ_two]

theorem q_polynomial : Q * Q = Q + I₂ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Q, I₂, Matrix.mul_apply, Fin.sum_univ_two]

theorem turn_square : Ω * Ω = -I₂ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Ω, I₂, Matrix.mul_apply, Fin.sum_univ_two]

theorem metric_square : G * G = (5 : ℚ) • I₂ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [G, I₂, Matrix.mul_apply, Fin.sum_univ_two]

theorem alternating_transport : Q.transpose * G * Q = -G := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Q, G, Matrix.mul_apply, Fin.sum_univ_two]

theorem mirror_conjugacy_scaled : G * Q * G = (5 : ℚ) • (I₂ - Q) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [Q, G, I₂, Matrix.mul_apply, Fin.sum_univ_two]

/-- S₀ = √5 S: an exact rational-scaled generator. -/
def S₀ : M₂ := (2 : ℚ) • Q - I₂

theorem axial_square_scaled : S₀ * S₀ = (5 : ℚ) • I₂ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [S₀, Q, I₂, Matrix.mul_apply, Fin.sum_univ_two]

theorem axial_metric_generator : S₀.transpose * G + G * S₀ = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [S₀, Q, I₂, G, Matrix.mul_apply, Fin.sum_univ_two]

theorem axial_mirror_generator : G * S₀ * G = -(5 : ℚ) • S₀ := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [S₀, Q, I₂, G, Matrix.mul_apply, Fin.sum_univ_two]

def Pc : M₂ := (1 / 5 : ℚ) • ((3 : ℚ) • I₂ - Q)

theorem clock_center_commutes : comm Q Pc = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [comm, Q, Pc, I₂, Matrix.mul_apply, Fin.sum_univ_two]

theorem clock_initial_balance : -G + (5 : ℚ) • (PH - Pc) = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [G, PH, Pc, Q, I₂]

theorem commutator_cubic (A : M₂) :
    comm Q (comm Q (comm Q A)) = (5 : ℚ) • comm Q A := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [comm, Matrix.sub_apply, Matrix.smul_apply, Matrix.mul_apply, Fin.sum_univ_two] <;>
    norm_num [Q] <;> ring

/-! ## 3. Golden null edges and the prism

The inverse metric of the first plane is G/5. The second golden
coordinate is 1-φ = -φ⁻¹, using φ²=φ+1.
-/

noncomputable def φ : ℝ := (1 + Real.sqrt 5) / 2

theorem golden_polynomial : φ ^ 2 = φ + 1 := by
  unfold φ
  nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)]

theorem golden_inverse : φ * (φ - 1) = 1 := by
  nlinarith [golden_polynomial]

theorem golden_nonzero : φ ≠ 0 := by
  intro h
  have hmul := golden_inverse
  rw [h] at hmul
  norm_num at hmul

noncomputable def covectorPair (a b c d : ℝ) : ℝ := (-2*a*c + a*d + b*c + 2*b*d) / 5

theorem golden_positive_null : covectorPair φ 1 φ 1 = 0 := by
  unfold covectorPair
  nlinarith [golden_polynomial]

theorem golden_negative_null : covectorPair (1-φ) 1 (1-φ) 1 = 0 := by
  unfold covectorPair
  nlinarith [golden_polynomial]

theorem golden_cross_pair : covectorPair φ 1 (1-φ) 1 = 1 := by
  unfold covectorPair
  nlinarith [golden_polynomial]

theorem golden_wedge : φ - (1-φ) = Real.sqrt 5 := by
  unfold φ
  ring

/-- The exact coframe bridge, componentwise for arbitrary covectors du and n. -/
theorem golden_coframe_edges (u n : ℝ) :
    φ*((u+n)/Real.sqrt 5) + ((φ-1)*u-φ*n)/Real.sqrt 5 = u ∧
    (1-φ)*((u+n)/Real.sqrt 5) + ((φ-1)*u-φ*n)/Real.sqrt 5 = -n := by
  have hs : Real.sqrt (5 : ℝ) ≠ 0 := by positivity
  constructor
  · calc
      φ*((u+n)/Real.sqrt 5) + ((φ-1)*u-φ*n)/Real.sqrt 5
          = (φ-(1-φ))*u/Real.sqrt 5 := by ring
      _ = u := by
        rw [golden_wedge]
        apply (div_eq_iff hs).2
        ring
  · calc
      (1-φ)*((u+n)/Real.sqrt 5) + ((φ-1)*u-φ*n)/Real.sqrt 5
          = (φ-(1-φ))*(-n)/Real.sqrt 5 := by ring
      _ = -n := by
        rw [golden_wedge]
        apply (div_eq_iff hs).2
        ring

/--
Six covariant components in the ordered null coframe (+,-,2,3).
They represent F_{+-}, F_{+2}, F_{+3}, F_{-2}, F_{-3}, F_{23}.
-/
structure Prism where
  E : ℝ
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  B : ℝ

/-- Raising with the inverse null Gram matrix swaps + and -. -/
def raisePrism (f : Prism) : Prism := ⟨-f.E, f.c, f.d, f.a, f.b, f.B⟩

/-- I = 1/2 F_{μν} F^{μν}; the sum is over independent pairs. -/
def invI (f : Prism) : ℝ :=
  let h := raisePrism f
  f.E*h.E + f.a*h.a + f.b*h.b + f.c*h.c + f.d*h.d + f.B*h.B

/-- J is the Pfaffian in the specified oriented null coframe (F∧F = 2J vol). -/
def invJ (f : Prism) : ℝ := f.E*f.B - f.a*f.d + f.b*f.c

theorem prism_norm (f : Prism) :
    invI f = f.B^2 - f.E^2 + 2*(f.a*f.c + f.b*f.d) := by
  simp [invI, raisePrism]
  ring

theorem electric_magnetic (E B : ℝ) :
    invI ⟨E, 0, 0, 0, 0, B⟩ = B^2 - E^2 ∧
    invJ ⟨E, 0, 0, 0, 0, B⟩ = E*B := by
  constructor <;> simp [invI, invJ, raisePrism] <;> ring

theorem mixed_invariants (a b c d : ℝ) :
    invI ⟨0, a, b, c, d, 0⟩ = 2*(a*c+b*d) ∧
    invJ ⟨0, a, b, c, d, 0⟩ = -(a*d-b*c) := by
  constructor <;> simp [invI, invJ, raisePrism] <;> ring

theorem mixed_determinant (a b c d : ℝ) :
    (a*c+b*d)^2 + (a*d-b*c)^2 = (a^2+b^2)*(c^2+d^2) := by
  ring

theorem mixed_null_iff (a b c d : ℝ) :
    (a*c+b*d = 0 ∧ a*d-b*c = 0) ↔
      (a = 0 ∧ b = 0) ∨ (c = 0 ∧ d = 0) := by
  constructor
  · rintro ⟨h1, h2⟩
    have hp : (a^2+b^2)*(c^2+d^2) = 0 := by
      rw [← mixed_determinant a b c d, h1, h2]
      norm_num
    rcases mul_eq_zero.mp hp with hab | hcd
    · left
      constructor
      · nlinarith [sq_nonneg b]
      · nlinarith [sq_nonneg a]
    · right
      constructor
      · nlinarith [sq_nonneg d]
      · nlinarith [sq_nonneg c]
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> simp

theorem one_edge_null (a b : ℝ) :
    invI ⟨0, a, b, 0, 0, 0⟩ = 0 ∧
    invJ ⟨0, a, b, 0, 0, 0⟩ = 0 ∧
    invI ⟨0, 0, 0, a, b, 0⟩ = 0 ∧
    invJ ⟨0, 0, 0, a, b, 0⟩ = 0 := by
  simp [invI, invJ, raisePrism]

theorem both_edges_change_type :
    invI ⟨0, 1, 0, 1, 0, 0⟩ = 2 ∧
    invI ⟨0, 1, 0, -1, 0, 0⟩ = -2 := by
  norm_num [invI, raisePrism]

theorem invariant_radius (E B : ℝ) :
    Real.sqrt ((B^2-E^2)^2 + 4*(E*B)^2) = B^2+E^2 := by
  have h : (B^2-E^2)^2 + 4*(E*B)^2 = (B^2+E^2)^2 := by ring
  rw [h, Real.sqrt_sq_eq_abs, abs_of_nonneg (by positivity)]

theorem canonical_amplitudes (E B : ℝ) :
    B^2 = (Real.sqrt ((B^2-E^2)^2 + 4*(E*B)^2) + (B^2-E^2))/2 ∧
    E^2 = (Real.sqrt ((B^2-E^2)^2 + 4*(E*B)^2) - (B^2-E^2))/2 := by
  rw [invariant_radius]
  constructor <;> ring

/-! ## 4. Endurance — exact profile and the reflection-fixed center -/

noncomputable def profile (κ x : ℝ) : ℝ := -κ * (x^2 + x^4/4)
noncomputable def slope (κ x : ℝ) : ℝ := -κ * (2*x + x^3)
noncomputable def hessianXX (κ x : ℝ) : ℝ := -κ * (2 + 3*x^2)

/-- Genuine real derivatives, not separately assigned coefficient values. -/
theorem profile_hasDerivAt (κ x : ℝ) : HasDerivAt (profile κ) (slope κ x) x := by
  have h : HasDerivAt (fun t : ℝ => t) 1 x := hasDerivAt_id' x
  have h2 : HasDerivAt (fun t : ℝ => t^2) (2*x) x := by
    simpa using HasDerivAt.fun_pow h 2
  have h4 : HasDerivAt (fun t : ℝ => t^4) (4*x^3) x := by
    simpa using HasDerivAt.fun_pow h 4
  have hs : HasDerivAt (fun t : ℝ => t^2+t^4/4) (2*x+4*x^3/4) x :=
    HasDerivAt.add h2 (HasDerivAt.div_const h4 4)
  change HasDerivAt (fun t : ℝ => -κ*(t^2+t^4/4)) (-κ*(2*x+x^3)) x
  rw [show -κ*(2*x+x^3) = -κ*(2*x+4*x^3/4) by ring]
  exact HasDerivAt.const_mul (-κ) hs

theorem slope_hasDerivAt (κ x : ℝ) : HasDerivAt (slope κ) (hessianXX κ x) x := by
  have h : HasDerivAt (fun t : ℝ => t) 1 x := hasDerivAt_id' x
  have hlin : HasDerivAt (fun t : ℝ => 2*t) 2 x := by
    simpa using HasDerivAt.const_mul 2 h
  have h3 : HasDerivAt (fun t : ℝ => t^3) (3*x^2) x := by
    simpa using HasDerivAt.fun_pow h 3
  have hs : HasDerivAt (fun t : ℝ => 2*t+t^3) (2+3*x^2) x :=
    HasDerivAt.add hlin h3
  exact HasDerivAt.const_mul (-κ) hs

theorem profile_deriv (κ x : ℝ) : deriv (profile κ) x = slope κ x :=
  (profile_hasDerivAt κ x).deriv

theorem profile_second_deriv (κ x : ℝ) :
    deriv (deriv (profile κ)) x = hessianXX κ x := by
  have h : deriv (profile κ) = slope κ := funext (profile_deriv κ)
  rw [h]
  exact (slope_hasDerivAt κ x).deriv

theorem profile_even (κ x : ℝ) : profile κ (-x) = profile κ x := by
  unfold profile
  ring

theorem slope_odd (κ x : ℝ) : slope κ (-x) = -slope κ x := by
  unfold slope
  ring

theorem hessian_even (κ x : ℝ) : hessianXX κ (-x) = hessianXX κ x := by
  unfold hessianXX
  ring

/-- The two-dimensional transverse profile, independent of y. -/
noncomputable def profile2 (κ x _y : ℝ) : ℝ := profile κ x

noncomputable def partialX (κ x y : ℝ) : ℝ :=
  deriv (fun t => profile2 κ t y) x

noncomputable def partialY (κ x y : ℝ) : ℝ :=
  deriv (profile2 κ x) y

theorem partialX_value (κ x y : ℝ) : partialX κ x y = slope κ x := by
  exact profile_deriv κ x

theorem partialY_value (κ x y : ℝ) : partialY κ x y = 0 := by
  change deriv (fun _ : ℝ => profile κ x) y = 0
  simp

theorem full_transverse_hessian (κ x y : ℝ) :
    deriv (fun t => partialX κ t y) x = hessianXX κ x ∧
    deriv (partialX κ x) y = 0 ∧
    deriv (fun t => partialY κ t y) x = 0 ∧
    deriv (partialY κ x) y = 0 := by
  have hx : (fun t => partialX κ t y) = slope κ :=
    funext (fun t => partialX_value κ t y)
  have hxy : partialX κ x = (fun _ => slope κ x) :=
    funext (partialX_value κ x)
  have hyx : (fun t => partialY κ t y) = (fun _ => (0 : ℝ)) :=
    funext (fun t => partialY_value κ t y)
  have hy : partialY κ x = (fun _ => (0 : ℝ)) :=
    funext (partialY_value κ x)
  rw [hx, hxy, hyx, hy]
  simp [(slope_hasDerivAt κ x).deriv]

/-- F = x dx ∧ du. Reflection reverses x and dx together. -/
noncomputable def fieldAmplitude (x : ℝ) : ℝ := x

theorem electromagnetic_reflection (x : ℝ) :
    fieldAmplitude (-x)*(-1) = fieldAmplitude x := by
  unfold fieldAmplitude
  ring

/--
Tidal normal form R_uiuj = -H_ij/2 of the specified pp-wave.
The curvature-tensor identification is the input from the geometric
calculation; here its xx component is computed from the actual derivative.
-/
noncomputable def tidalXX (κ x : ℝ) : ℝ := -deriv (deriv (profile κ)) x / 2

theorem tidalXX_value (κ x : ℝ) : tidalXX κ x = κ * (1 + 3*x^2/2) := by
  rw [tidalXX, profile_second_deriv]
  unfold hessianXX
  ring

/-- The source stress coefficients from the explicitly checked coupled solution. -/
noncomputable def materialStress (x : ℝ) : ℝ := 1 + x^2/2
noncomputable def electromagneticStress (x : ℝ) : ℝ := x^2

theorem source_balance (κ x : ℝ) :
    tidalXX κ x = κ * (materialStress x + electromagneticStress x) := by
  rw [tidalXX_value]
  unfold materialStress electromagneticStress
  ring

/-- The transverse coordinate acceleration in the stated geodesic normal form. -/
noncomputable def accelerationX (κ x : ℝ) : ℝ := deriv (profile κ) x / 2

theorem acceleration_value (κ x : ℝ) :
    accelerationX κ x = -κ*(x+x^3/2) := by
  rw [accelerationX, profile_deriv]
  unfold slope
  ring

theorem acceleration_restoring (κ x : ℝ) (hκ : 0 < κ) (hx : x ≠ 0) :
    x * accelerationX κ x < 0 := by
  rw [acceleration_value]
  have hx2 : 0 < x^2 := sq_pos_of_ne_zero hx
  have hpos : 0 < κ * (x^2 * (1 + x^2/2)) := by positivity
  have heq : x * (-κ * (x + x^3/2)) = -(κ * (x^2*(1+x^2/2))) := by ring
  rw [heq]
  linarith

/-- The center result: the zero first-order read and nonzero curvature coexist. -/
theorem center_silence (κ : ℝ) (hκ : 0 < κ) :
    fieldAmplitude 0 = 0 ∧
    profile κ 0 = 0 ∧
    deriv (profile κ) 0 = 0 ∧
    accelerationX κ 0 = 0 ∧
    deriv (deriv (profile κ)) 0 = -2*κ ∧
    tidalXX κ 0 = κ ∧ tidalXX κ 0 ≠ 0 ∧
    electromagneticStress 0 = 0 ∧ materialStress 0 = 1 := by
  simp [fieldAmplitude, profile, profile_deriv, slope, acceleration_value, profile_second_deriv,
    hessianXX, tidalXX_value, electromagneticStress, materialStress, ne_of_gt hκ] <;> ring

/-! ## 5. Recognition — exact compositional interface

This is the purely algebraic window-addition law. The analytic
Poisson-semigroup, uniqueness and boundary theorems remain in the
Riemann Processor source; no unsupported Lean proof is claimed here.
-/

theorem window_composition (phase : ℝ → ℝ) (a b c : ℝ) :
    phase b - phase a = (phase c - phase a) + (phase b - phase c) := by ring

end GeometryOfReference

-- Kernel axiom-dependency audit of every theorem in this companion.
#print axioms GeometryOfReference.ordered_difference
#print axioms GeometryOfReference.identity_matrix
#print axioms GeometryOfReference.marked_turn
#print axioms GeometryOfReference.metric_template
#print axioms GeometryOfReference.q_polynomial
#print axioms GeometryOfReference.turn_square
#print axioms GeometryOfReference.metric_square
#print axioms GeometryOfReference.alternating_transport
#print axioms GeometryOfReference.mirror_conjugacy_scaled
#print axioms GeometryOfReference.axial_square_scaled
#print axioms GeometryOfReference.axial_metric_generator
#print axioms GeometryOfReference.axial_mirror_generator
#print axioms GeometryOfReference.clock_center_commutes
#print axioms GeometryOfReference.clock_initial_balance
#print axioms GeometryOfReference.commutator_cubic
#print axioms GeometryOfReference.golden_polynomial
#print axioms GeometryOfReference.golden_inverse
#print axioms GeometryOfReference.golden_nonzero
#print axioms GeometryOfReference.golden_positive_null
#print axioms GeometryOfReference.golden_negative_null
#print axioms GeometryOfReference.golden_cross_pair
#print axioms GeometryOfReference.golden_wedge
#print axioms GeometryOfReference.golden_coframe_edges
#print axioms GeometryOfReference.prism_norm
#print axioms GeometryOfReference.electric_magnetic
#print axioms GeometryOfReference.mixed_invariants
#print axioms GeometryOfReference.mixed_determinant
#print axioms GeometryOfReference.mixed_null_iff
#print axioms GeometryOfReference.one_edge_null
#print axioms GeometryOfReference.both_edges_change_type
#print axioms GeometryOfReference.invariant_radius
#print axioms GeometryOfReference.canonical_amplitudes
#print axioms GeometryOfReference.profile_hasDerivAt
#print axioms GeometryOfReference.slope_hasDerivAt
#print axioms GeometryOfReference.profile_deriv
#print axioms GeometryOfReference.profile_second_deriv
#print axioms GeometryOfReference.profile_even
#print axioms GeometryOfReference.slope_odd
#print axioms GeometryOfReference.hessian_even
#print axioms GeometryOfReference.partialX_value
#print axioms GeometryOfReference.partialY_value
#print axioms GeometryOfReference.full_transverse_hessian
#print axioms GeometryOfReference.electromagnetic_reflection
#print axioms GeometryOfReference.tidalXX_value
#print axioms GeometryOfReference.source_balance
#print axioms GeometryOfReference.acceleration_value
#print axioms GeometryOfReference.acceleration_restoring
#print axioms GeometryOfReference.center_silence
#print axioms GeometryOfReference.window_composition
