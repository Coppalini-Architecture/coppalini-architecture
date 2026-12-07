import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Trace
set_option autoImplicit false
namespace UFTChain.Coframe
open Matrix

-- This is R7's 4x4 reference, distinct from the inherited 8x8 reference.
def eta : Matrix (Fin 4) (Fin 4) ℝ := !![-2,1,0,0; 1,2,0,0; 0,0,1,0; 0,0,0,1]
def axial : Matrix (Fin 4) (Fin 4) ℝ := !![0,0,0,0; 0,0,0,0; 0,0,0,-1; 0,0,1,0]
def metric (P : Matrix (Fin 4) (Fin 4) ℝ) := P.transpose * eta * P

def etaInt : Matrix (Fin 4) (Fin 4) ℤ := !![-2,1,0,0; 1,2,0,0; 0,0,1,0; 0,0,0,1]
set_option maxRecDepth 10000 in
set_option maxHeartbeats 1000000 in
theorem integer_determinant : etaInt.det= -5 := by decide +kernel

theorem reference_determinant : eta.det = -5 := by
 have hmap : eta = etaInt.map (fun x : ℤ => (x : ℝ)) := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [eta,etaInt]
 rw [hmap,← Int.cast_det,integer_determinant]
 norm_num

theorem coframe_determinant (P : Matrix (Fin 4) (Fin 4) ℝ) :
 (metric P).det = -5*P.det^2 := by
 rw [metric,Matrix.det_mul,Matrix.det_mul,Matrix.det_transpose,reference_determinant]
 ring

-- The row-wise form of P^T axial P, with amplitude chi.
def field (P : Matrix (Fin 4) (Fin 4) ℝ) (chi : ℝ) : Matrix (Fin 4) (Fin 4) ℝ := fun i j =>
 -chi*(P 2 i*P 3 j-P 3 i*P 2 j)

def pfaffian (F : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
 F 0 1*F 2 3-F 0 2*F 1 3+F 0 3*F 1 2

theorem electromagnetic_pullback (P : Matrix (Fin 4) (Fin 4) ℝ) (chi : ℝ) :
 field P chi = chi • (P.transpose * axial * P) := by
 ext i j
 simp [field,axial,Matrix.mul_apply,Fin.sum_univ_succ]
 ring

theorem field_alternating (P : Matrix (Fin 4) (Fin 4) ℝ) (chi : ℝ) (i j : Fin 4) :
 field P chi i j = -field P chi j i := by simp [field]; ring

theorem field_simple_pfaffian (P : Matrix (Fin 4) (Fin 4) ℝ) (chi : ℝ) :
 pfaffian (field P chi)=0 := by unfold pfaffian field; ring

-- Naturality: successive pullbacks are one composed pullback.
theorem metric_composition (P L : Matrix (Fin 4) (Fin 4) ℝ) :
 metric (L*P) = P.transpose * metric L * P := by
 simp only [metric,Matrix.transpose_mul]
 simp only [Matrix.mul_assoc]

theorem metric_patch (P L : Matrix (Fin 4) (Fin 4) ℝ)
 (preserves : L.transpose*eta*L=eta) : metric (L*P)=metric P := by
 rw [metric_composition]; simp only [metric,preserves]

noncomputable def inverseReference : Matrix (Fin 4) (Fin 4) ℝ :=
 !![-2/5,1/5,0,0;1/5,2/5,0,0;0,0,1,0;0,0,0,1]
noncomputable def inverseRead (R : Matrix (Fin 4) (Fin 4) ℝ) := R * inverseReference * R.transpose

theorem raised_field (P R : Matrix (Fin 4) (Fin 4) ℝ) (hPR : P*R=1) (chi : ℝ) :
 inverseRead R * field P chi = chi • (R*inverseReference*axial*P) := by
 rw [electromagnetic_pullback]
 change (R*inverseReference*R.transpose)*(chi • (P.transpose*axial*P)) = _
 calc
  _ = chi • (R*inverseReference*(R.transpose*P.transpose)*axial*P) := by
   simp only [Matrix.mul_smul,Matrix.mul_assoc]
  _ = _ := by rw [← Matrix.transpose_mul,hPR]; simp

theorem reference_field_trace :
 Matrix.trace (inverseReference*axial*inverseReference*axial)= -2 := by
 norm_num [inverseReference,axial,Matrix.trace,Matrix.diag,Matrix.mul_apply,Fin.sum_univ_succ]

theorem field_invariant (P R : Matrix (Fin 4) (Fin 4) ℝ) (hPR : P*R=1) (chi : ℝ) :
 -(Matrix.trace ((inverseRead R*field P chi)*(inverseRead R*field P chi)))/2 = chi^2 := by
 rw [raised_field P R hPR chi]
 have hm : (R*inverseReference*axial*P)*(R*inverseReference*axial*P) =
   R*(inverseReference*axial*inverseReference*axial)*P := by
  calc
   _ = R*inverseReference*axial*(P*R)*inverseReference*axial*P := by simp only [Matrix.mul_assoc]
   _ = _ := by rw [hPR]; simp only [Matrix.mul_one,Matrix.mul_assoc]
 have ht : Matrix.trace (R*(inverseReference*axial*inverseReference*axial)*P)= -2 := by
  rw [Matrix.trace_mul_cycle,hPR,Matrix.one_mul,reference_field_trace]
 rw [Matrix.smul_mul,Matrix.mul_smul,smul_smul,hm,Matrix.trace_smul,ht]
 simp
 ring

#print axioms field_invariant
#print axioms reference_determinant
#print axioms coframe_determinant
#print axioms electromagnetic_pullback
#print axioms field_simple_pfaffian
#print axioms metric_patch
end UFTChain.Coframe
