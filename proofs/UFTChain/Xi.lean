import proofs.UFTChain.Minimum
set_option autoImplicit false
namespace UFTChain.Xi

def entry (A : Mat2) (i j : Nat) : Int :=
 if i=0 then (if j=0 then A.a else A.b) else (if j=0 then A.c else A.d)
def tensor (A B : Mat2) (i j : Fin 4) : Int :=
 entry A (i.val/2) (j.val/2) * entry B (i.val%2) (j.val%2)
def xiOf (A : Mat2) (i j : Fin 4) : Int :=
 tensor (metricOf A) (metricOf A) i j + tensor (centeredOf A) (centeredOf A) i j
def xi := xiOf Q

theorem all_minima_same_tensor : ∀ k : Fin 8, ∀ i j : Fin 4,
 xiOf (minima.getD k.val ident) i j=xi i j := by decide +kernel

def vec (a b c d : Int) (i : Fin 4) : Int :=
 if i=0 then a else if i=1 then b else if i=2 then c else d
theorem xi_table : ∀ i j : Fin 4, xi i j =
 (if i=0 then vec 5 0 0 5 j else if i=1 then vec 0 (-5) 5 0 j
 else if i=2 then vec 0 5 (-5) 0 j else vec 5 0 0 5 j) := by decide +kernel

def act (M : Fin 4 → Fin 4 → Int) (v : Fin 4 → Int) (i : Fin 4) : Int :=
 M i 0*v 0+M i 1*v 1+M i 2*v 2+M i 3*v 3

theorem active_action (u v : Int) (i : Fin 4) :
 act xi (vec u v (-v) u) i = vec (10*u) (-10*v) (10*v) (10*u) i := by
 have hi : i=0 ∨ i=1 ∨ i=2 ∨ i=3 := by omega
 rcases hi with h|h|h|h <;> subst i <;>
 simp [act,xi_table,vec] <;> grind

theorem kernel_action (u v : Int) (i : Fin 4) :
 act xi (vec u v v (-u)) i=0 := by
 have hi : i=0 ∨ i=1 ∨ i=2 ∨ i=3 := by omega
 rcases hi with h|h|h|h <;> subst i <;>
 simp [act,xi_table,vec] <;> grind

-- Every matrix decomposes into these complementary planes; 2 clears halves.
theorem plane_decomposition (a b c d : Int) (i : Fin 4) :
 2*vec a b c d i =
 vec (a+d) (b-c) (c-b) (a+d) i + vec (a-d) (b+c) (b+c) (d-a) i := by
 have hi : i=0 ∨ i=1 ∨ i=2 ∨ i=3 := by omega
 rcases hi with h|h|h|h <;> subst i <;> simp [vec] <;> grind

def det3 (a b c d e f g h i : Int) : Int := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def det4 (M : Fin 4 → Fin 4 → Int) : Int :=
 M 0 0*det3 (M 1 1) (M 1 2) (M 1 3) (M 2 1) (M 2 2) (M 2 3) (M 3 1) (M 3 2) (M 3 3)
 - M 0 1*det3 (M 1 0) (M 1 2) (M 1 3) (M 2 0) (M 2 2) (M 2 3) (M 3 0) (M 3 2) (M 3 3)
 + M 0 2*det3 (M 1 0) (M 1 1) (M 1 3) (M 2 0) (M 2 1) (M 2 3) (M 3 0) (M 3 1) (M 3 3)
 - M 0 3*det3 (M 1 0) (M 1 1) (M 1 2) (M 2 0) (M 2 1) (M 2 2) (M 3 0) (M 3 1) (M 3 2)

theorem characteristic_polynomial (t : Int) :
 det4 (fun i j => (if i=j then t else 0)-xi i j)=t*t*(t-10)*(t+10) := by
 simp [det4,det3,xi_table,vec]
 grind

-- Coordinates u+v C1: conjugation is (u,-v), centered reflection is (-u,v).
def conjugate (p : Int × Int) : Int × Int := (p.1,-p.2)
def centeredReflection (p : Int × Int) : Int × Int := (-p.1,p.2)
def tau2 (sigma t : Int) : Int × Int := (2*sigma-1,2*t)
theorem centered_reflection (sigma t : Int) :
 tau2 (1-sigma) t=centeredReflection (tau2 sigma t) := by
 apply Prod.ext <;> simp [tau2,centeredReflection] <;> grind

theorem conjugate_is_xi_tenth (u v : Int) (i : Fin 4) :
 act xi (vec u v (-v) u) i=10*vec (conjugate (u,v)).1 (conjugate (u,v)).2
 (-(conjugate (u,v)).2) (conjugate (u,v)).1 i := by
 rw [active_action]
 have hi : i=0 ∨ i=1 ∨ i=2 ∨ i=3 := by omega
 rcases hi with h|h|h|h <;> subst i <;> simp [vec,conjugate] <;> grind

#print axioms all_minima_same_tensor
#print axioms active_action
#print axioms kernel_action
#print axioms plane_decomposition
#print axioms characteristic_polynomial
#print axioms centered_reflection
end UFTChain.Xi
