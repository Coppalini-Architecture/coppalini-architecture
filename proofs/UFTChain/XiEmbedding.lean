import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import proofs.UFTChain.Xi
set_option autoImplicit false
namespace UFTChain.XiEmbedding
open Matrix

def tensor : Matrix (Fin 4) (Fin 4) ℝ :=
 !![5,0,0,5; 0,-5,5,0; 0,5,-5,0; 5,0,0,5]
def rootMetric : Matrix (Fin 2) (Fin 2) ℝ := !![-2,1;1,2]
noncomputable def embedding : Matrix (Fin 4) (Fin 2) ℝ :=
 let a:=Real.sqrt 10/20
 let b:=Real.sqrt 2/4
 !![a,2*a; -b,0; b,0; a,2*a]

theorem tensor_binding (i j : Fin 4) : tensor i j = (Xi.xi i j : ℝ) := by
 rw [Xi.xi_table]
 fin_cases i <;> fin_cases j <;> norm_num [tensor,Xi.vec,Fin.ext_iff]

theorem embedding_gram : embedding.transpose * tensor * embedding = rootMetric := by
 ext i j
 fin_cases i <;> fin_cases j <;>
 simp [embedding,tensor,rootMetric,Matrix.mul_apply,Fin.sum_univ_succ] <;>
 ring_nf <;> norm_num [Real.sq_sqrt]

-- The comparison tensor survives every orthogonal change of its two axes.
theorem comparison_basis_invariant (a b c d h₁ h₂ s₁ s₂ : ℝ)
 (hcol₁ : a^2+c^2=1) (hcol₂ : b^2+d^2=1) (horth : a*b+c*d=0) :
 (a*h₁+b*s₁)*(a*h₂+b*s₂)+(c*h₁+d*s₁)*(c*h₂+d*s₂)=h₁*h₂+s₁*s₂ := by
 calc
  _ = (a^2+c^2)*(h₁*h₂)+(b^2+d^2)*(s₁*s₂)+(a*b+c*d)*(h₁*s₂+s₁*h₂) := by ring
  _ = _ := by rw [hcol₁,hcol₂,horth]; ring

noncomputable def tau (sigma t : ℝ) : ℝ × ℝ := (sigma-1/2,t)
def conjugate (p : ℝ × ℝ) : ℝ × ℝ := (p.1,-p.2)
def reflect (p : ℝ × ℝ) : ℝ × ℝ := (-p.1,p.2)
theorem centered_reflection (sigma t : ℝ) : tau (1-sigma) t=reflect (tau sigma t) := by
 apply Prod.ext <;> simp [tau,reflect] <;> ring

theorem reflection_is_negative_conjugation (p : ℝ × ℝ) :
 reflect p = (-(conjugate p).1,-(conjugate p).2) := by
 cases p; simp [reflect,conjugate]

#print axioms tensor_binding
#print axioms embedding_gram
#print axioms comparison_basis_invariant
#print axioms centered_reflection
end UFTChain.XiEmbedding
