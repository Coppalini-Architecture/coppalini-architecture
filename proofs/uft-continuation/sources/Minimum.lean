import proofs.UFTChain.Root
set_option autoImplicit false
namespace UFTChain

def minima : List Mat2 := [⟨1,1,1,0⟩,⟨1,-1,-1,0⟩,
 ⟨-1,1,1,0⟩,⟨-1,-1,-1,0⟩,
 ⟨0,1,1,1⟩,⟨0,-1,-1,1⟩,⟨0,1,1,-1⟩,⟨0,-1,-1,-1⟩]

theorem square_bound_two (t : Int) (h : t^2 ≤ 5) : -2 ≤ t ∧ t ≤ 2 := by
 have hs : t*t ≤ 5 := by simpa [Int.pow_succ] using h
 constructor
 · apply Classical.byContradiction
   intro hn
   have hp : 3 ≤ -t := by omega
   have hx := Int.mul_self_le_mul_self (by decide : (0:Int)≤3) hp
   have he : (-t)*(-t)=t*t := by grind
   omega
 · apply Classical.byContradiction
   intro hn
   have hp : 3 ≤ t := by omega
   have hx := Int.mul_self_le_mul_self (by decide : (0:Int)≤3) hp
   omega

theorem minimizer_symmetric (A : Mat2) (hd : det A = -1)
 (ht : trace A ≠ 0) (hm : size A = 5) : A.b=A.c := by
 have hs := determinant_identity A hd
 have htn := Int.sq_nonneg (trace A)
 have hbn := Int.sq_nonneg (A.b-A.c)
 have htz : (trace A)^2 ≠ 0 := by
  simpa [Int.pow_succ] using Int.mul_ne_zero ht ht
 have hbz : (A.b-A.c)^2 = 0 := by omega
 have hb0 : A.b-A.c=0 := by
  apply Classical.byContradiction
  intro h
  have hz : (A.b-A.c)^2 ≠ 0 := by
   simpa [Int.pow_succ] using Int.mul_ne_zero h h
  exact hz hbz
 omega

set_option maxHeartbeats 1000000 in
theorem classify_minimizer (A : Mat2) (hd : det A = -1)
 (ht : trace A ≠ 0) (hm : size A = 5) : A ∈ minima := by
 have hs := minimizer_symmetric A hd ht hm
 have hsum := determinant_identity A hd
 have htn := Int.sq_nonneg (trace A)
 have hbn := Int.sq_nonneg (A.b-A.c)
 have htbound := square_bound_two (trace A) (by omega)
 have hex : size A = (A.a-A.d)^2+(A.b+A.c)^2 := by
  simp [size,metric_entries,det,ProjectiveReturn.determinant]; grind
 have hdifn := Int.sq_nonneg (A.a-A.d)
 have haddn := Int.sq_nonneg (A.b+A.c)
 have hdif := square_bound_two (A.a-A.d) (by omega)
 have hadd := square_bound_two (A.b+A.c) (by omega)
 have htval : trace A=1 ∨ trace A= -1 := by
  have htz : (trace A)^2 ≠ 0 := by
   simpa [Int.pow_succ] using Int.mul_ne_zero ht ht
  have hsq : (trace A)^2=1 := by omega
  have htwo : trace A ≠ 2 ∧ trace A ≠ -2 := by constructor <;> intro h <;> rw [h] at hsq <;> contradiction
  omega
 have hat : -1 ≤ A.a ∧ A.a ≤ 1 := by simp [trace] at htval; omega
 have hdt : -1 ≤ A.d ∧ A.d ≤ 1 := by simp [trace] at htval; omega
 have hbt : -1 ≤ A.b ∧ A.b ≤ 1 := by omega
 have ha : A.a= -1 ∨ A.a=0 ∨ A.a=1 := by omega
 have hb : A.b= -1 ∨ A.b=0 ∨ A.b=1 := by omega
 have hc : A.c= -1 ∨ A.c=0 ∨ A.c=1 := by omega
 have hdd : A.d= -1 ∨ A.d=0 ∨ A.d=1 := by omega
 cases A with
 | mk a b c d =>
  simp only at ha hb hc hdd hs
  rcases ha with ha|ha|ha <;> rcases hb with hb|hb|hb <;>
   rcases hc with hc|hc|hc <;> rcases hdd with hdd|hdd|hdd <;>
   subst a <;> subst b <;> subst c <;> subst d <;>
   simp_all [minima,det,ProjectiveReturn.determinant,trace]

theorem infinite_minimizer_classified (A : Mat2) (hd : det A = -1)
 (hi : infiniteOrder A) (hm : size A = 5) : A ∈ minima :=
 classify_minimizer A hd (infinite_trace_nonzero A hd hi) hm

theorem eight_distinct : minima.length=8 ∧ minima.Nodup := by decide +kernel
theorem listed_values : ∀ i : Fin 8,
 let A := minima.getD i.val ident
 det A= -1 ∧ size A=5 ∧ trace A≠0 ∧ centeredOf A=mul omega (metricOf A) := by decide +kernel

#print axioms classify_minimizer
#print axioms infinite_minimizer_classified
#print axioms eight_distinct
#print axioms listed_values
end UFTChain
