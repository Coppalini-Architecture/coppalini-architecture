import proofs.UFTChain.XiEmbedding
set_option autoImplicit false
namespace UFTChain.HiggsWinding
open Matrix

-- Realification of R7 (5.6): (Re Phi+, Im Phi+, Re Phi0, Im Phi0).
def phase (c s : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
 !![c,-s,0,0; s,c,0,0; 0,0,1,0; 0,0,0,1]
def charged (x y : ℝ) : Fin 4 → ℝ := ![x,y,0,0]
def neutral (x y : ℝ) : Fin 4 → ℝ := ![0,0,x,y]

theorem charged_intertwiner (c s x y : ℝ) :
 phase c s *ᵥ charged x y = charged (c*x-s*y) (s*x+c*y) := by
 ext i
 fin_cases i <;> simp [phase,charged,Matrix.mulVec, dotProduct, Fin.sum_univ_succ] <;> ring

theorem neutral_fixed (c s x y : ℝ) :
 phase c s *ᵥ neutral x y = neutral x y := by
 ext i
 fin_cases i <;> simp [phase,neutral,Matrix.mulVec, dotProduct, Fin.sum_univ_succ]

theorem composition (a b c d : ℝ) :
 phase a b * phase c d = phase (a*c-b*d) (b*c+a*d) := by
 ext i j
 fin_cases i <;> fin_cases j <;>
 simp [phase,Matrix.mul_apply,Fin.sum_univ_succ] <;> ring

theorem modulus_preserved (c s x y u v : ℝ) (hcs : c^2+s^2=1) :
 (c*x-s*y)^2+(s*x+c*y)^2+u^2+v^2=x^2+y^2+u^2+v^2 := by
 calc
  _ = (c^2+s^2)*(x^2+y^2)+u^2+v^2 := by ring
  _ = _ := by rw [hcs]; ring

-- The integral of phase matrices is weighted, not automatically a group element.
-- m is the supplied total kernel mass; a and b are cosine/sine integrals.
def weighted (a b m : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
 !![a,-b,0,0; b,a,0,0; 0,0,m,0; 0,0,0,m]

theorem weighted_charged_read (a b m : ℝ) :
 weighted a b m *ᵥ charged 1 0 = charged a b := by
 ext i
 fin_cases i <;> simp [weighted,charged,Matrix.mulVec,dotProduct,Fin.sum_univ_succ]

theorem weighted_neutral_read (a b m x y : ℝ) :
 weighted a b m *ᵥ neutral x y = neutral (m*x) (m*y) := by
 ext i
 fin_cases i <;> simp [weighted,neutral,Matrix.mulVec,dotProduct,Fin.sum_univ_succ]

#print axioms charged_intertwiner
#print axioms neutral_fixed
#print axioms composition
#print axioms modulus_preserved
#print axioms weighted_charged_read
#print axioms weighted_neutral_read
end UFTChain.HiggsWinding
