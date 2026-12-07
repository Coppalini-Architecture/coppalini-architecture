import proofs.UFTChain.XiEmbedding
import proofs.UFTChain.Coframe
set_option autoImplicit false
namespace UFTChain.Seams
open Matrix

-- R7 4.2: the representation and anomaly conditions constrain ratios.
theorem hypercharge_ratio_line (q u d l e h : ℝ)
 (hu : -q-h+u=0) (hd : -q+h+d=0) (he : -l+h+e=0)
 (hweak : 3*q+l=0) (hgrav : 6*q-3*u-3*d+2*l-e=0) :
 u=4*q ∧ d= -2*q ∧ l= -3*q ∧ e= -6*q ∧ h=3*q := by
 constructor
 · linarith
 constructor
 · linarith
 constructor
 · linarith
 constructor <;> linarith

theorem hypercharge_cubic_vanishes (q : ℝ) :
 6*q^3-3*(4*q)^3-3*(-2*q)^3+2*(-3*q)^3-(-6*q)^3=0 := by ring

-- Same reference metric; the added electric-plane amplitude has its own slot.
def electromagnetic (a b : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
 !![0,-a,0,0; a,0,0,0; 0,0,0,-b; 0,0,b,0]

theorem electromagnetic_pfaffian (a b : ℝ) :
 Coframe.pfaffian (electromagnetic a b)=a*b := by
 simp [Coframe.pfaffian,electromagnetic]

theorem electromagnetic_invariant (a b : ℝ) :
 -Matrix.trace ((Coframe.inverseReference*electromagnetic a b)*
 (Coframe.inverseReference*electromagnetic a b))/2=b^2-a^2/5 := by
 simp [Coframe.inverseReference,electromagnetic,Matrix.trace,Matrix.diag,
 Matrix.mul_apply,Fin.sum_univ_succ]
 ring

theorem original_electromagnetic_slot (b : ℝ) :
 electromagnetic 0 b=b • Coframe.axial := by
 ext i j
 fin_cases i <;> fin_cases j <;> simp [electromagnetic,Coframe.axial]

-- General metric-sector chain rule: every symmetric metric tangent is reached.
-- R is the symmetric inverse of P^T eta P. Differential field equations and
-- the joint spinor/connection lift retain their separate hypotheses.
theorem metric_variation_surjective
 (P R h : Matrix (Fin 4) (Fin 4) ℝ)
 (hR : R.transpose=R) (hh : h.transpose=h)
 (hleft : R*(P.transpose*Coframe.eta*P)=1)
 (hright : (P.transpose*Coframe.eta*P)*R=1) :
 let dP := (1/2 : ℝ) • (P*R*h)
 dP.transpose*Coframe.eta*P+P.transpose*Coframe.eta*dP=h := by
 dsimp
 simp only [Matrix.transpose_smul,Matrix.transpose_mul,hR,hh,
 Matrix.smul_mul,Matrix.mul_smul]
 have h₁ : (h*(R*P.transpose))*Coframe.eta*P=h := by
  calc
   _ = h*(R*(P.transpose*Coframe.eta*P)) := by simp only [Matrix.mul_assoc]
   _ = h := by rw [hleft]; simp
 have h₂ : P.transpose*Coframe.eta*(P*R*h)=h := by
  calc
   _ = ((P.transpose*Coframe.eta*P)*R)*h := by simp only [Matrix.mul_assoc]
   _ = h := by rw [hright]; simp
 rw [h₁,h₂,← add_smul]
 norm_num

-- A central scalar sign and the disconnected vector map have distinct projections.
-- Any Clifford-compatible identification must preserve these projections.
theorem projection_obstruction (V W : Type*) (p : W → V) (a b : W)
 (ha : p a ≠ p b) : a ≠ b := by
 intro hab
 exact ha (congrArg p hab)

#print axioms hypercharge_ratio_line
#print axioms hypercharge_cubic_vanishes
#print axioms electromagnetic_pfaffian
#print axioms electromagnetic_invariant
#print axioms original_electromagnetic_slot
#print axioms metric_variation_surjective
#print axioms projection_obstruction
end UFTChain.Seams
