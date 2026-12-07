import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Data.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import proofs.UFTChain.Record
set_option autoImplicit false
namespace UFTChain.Reader

/-! The entries of the fixed-block projector, with real k,c,u. The analytic
specialization c=cos(ds), u=sin(ds)/d is not silently assumed. -/
structure ProjectorEntries where
 ll : ℝ
 rr : ℝ
 lrReal : ℝ
 lrImag : ℝ


def projector (k c u : ℝ) : ProjectorEntries :=
 ⟨4*u^2, 1-4*u^2, -2*k*u^2, 2*c*u⟩
def population (p : ProjectorEntries) : ℝ × ℝ := (p.ll,p.rr)

theorem even_population (k c u : ℝ) :
 population (projector k c u)=population (projector k c (-u)) := by
 apply Prod.ext <;> simp [population,projector]

theorem odd_coherence (k c u : ℝ) :
 (projector k c u).lrImag-(projector k c (-u)).lrImag=4*c*u := by
 simp [projector]; ring

theorem trace_one (k c u : ℝ) :
 (projector k c u).ll+(projector k c u).rr=1 := by simp [projector]

theorem projector_diagonal_identity (k c u : ℝ)
 (normalization : c^2+(k^2+4)*u^2=1) :
 (projector k c u).ll^2 + (projector k c u).lrReal^2 +
 (projector k c u).lrImag^2 = (projector k c u).ll := by
 simp only [projector]
 calc
  (4*u^2)^2+(-2*k*u^2)^2+(2*c*u)^2 = 4*u^2*(c^2+(k^2+4)*u^2) := by ring
  _ = 4*u^2 := by rw [normalization]; ring

theorem projectors_distinct (k c u : ℝ) (h : c*u≠0) :
 projector k c u ≠ projector k c (-u) := by
 intro he
 have hd:=congrArg ProjectorEntries.lrImag he
 have hz : 4*c*u=0 := by rw [← odd_coherence k c u]; rw [hd]; ring
 have hm : (4:ℝ)*(c*u)=0 := by simpa [mul_assoc] using hz
 exact h ((mul_eq_zero.mp hm).resolve_left (by norm_num))

theorem population_cannot_recover_orientation (k c u : ℝ) (h : c*u≠0) :
 ¬ ∃ recover : (ℝ × ℝ) → ProjectorEntries,
 recover (population (projector k c u))=projector k c u ∧
 recover (population (projector k c (-u)))=projector k c (-u) :=
 Record.read_fiber_obstruction population _ _ (even_population k c u)
  (projectors_distinct k c u h)

open Matrix
noncomputable def evolution (k c u : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
 !![c-Complex.I*k*u, -2*Complex.I*u; -2*Complex.I*u, c+Complex.I*k*u]
noncomputable def rightProjection : Matrix (Fin 2) (Fin 2) ℂ := !![0,0;0,1]
noncomputable def projectorMatrix (k c u : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
 !![4*(u:ℂ)^2, -2*k*(u:ℂ)^2+2*Complex.I*c*u;
    -2*k*(u:ℂ)^2-2*Complex.I*c*u, 1-4*(u:ℂ)^2]

theorem evolved_projection (k c u : ℝ)
 (normalization : c^2+(k^2+4)*u^2=1) :
 (evolution k c u).conjTranspose * rightProjection * evolution k c u = projectorMatrix k c u := by
 ext i j
 fin_cases i <;> fin_cases j <;> apply Complex.ext <;>
 simp [evolution,rightProjection,projectorMatrix,Matrix.mul_apply,Fin.sum_univ_succ,
 Matrix.conjTranspose_apply,Complex.mul_re,Complex.mul_im,Complex.add_re,Complex.add_im,
 Complex.sub_re,Complex.sub_im,pow_two] <;> grind

#print axioms evolved_projection

#print axioms even_population
#print axioms odd_coherence
#print axioms projector_diagonal_identity
#print axioms population_cannot_recover_orientation
end UFTChain.Reader
