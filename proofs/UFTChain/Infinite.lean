import proofs.UFTChain.Minimum
set_option autoImplicit false
namespace UFTChain
attribute [local simp] ProjectiveReturn.mul ProjectiveReturn.matAdd ProjectiveReturn.matNeg ProjectiveReturn.I

def power (A : Mat2) (n : Nat) : Mat2 := Nat.rec ident (fun _ X => mul X A) n
theorem power_zero (A : Mat2) : power A 0=ident := rfl
theorem power_succ (A : Mat2) (n : Nat) : power A (n+1)=mul (power A n) A := rfl

def fibPair : Nat → Int × Int
 | 0 => (0,1)
 | n+1 => let p:=fibPair n; (p.2,p.1+p.2)

theorem fib_nonneg (n : Nat) : 0 ≤ (fibPair n).1 ∧ 0 < (fibPair n).2 := by
 induction n with
 | zero => decide
 | succ n ih => simp only [fibPair]; omega

theorem fib_positive (n : Nat) (h : n>0) : 0 < (fibPair n).1 := by
 cases n with
 | zero => omega
 | succ n => exact (fib_nonneg n).2

theorem fibonacci_power (A : Mat2) (hp : mul A A=add A ident) (n : Nat) :
 power A n=add (scale (fibPair n).1 A) (scale ((fibPair n).2-(fibPair n).1) ident) := by
 induction n with
 | zero => cases A; simp [power_zero,fibPair,scale,add,ident]
 | succ n ih =>
  rw [power_succ,ih]
  have hpa:=congrArg ProjectiveReturn.Mat2.a hp
  have hpb:=congrArg ProjectiveReturn.Mat2.b hp
  have hpc:=congrArg ProjectiveReturn.Mat2.c hp
  have hpd:=congrArg ProjectiveReturn.Mat2.d hp
  apply mat_ext <;> simp [mul,add,scale,ident,fibPair] at * <;> grind

theorem positive_root_infinite (A : Mat2) (hp : mul A A=add A ident)
 (hb : A.b≠0) : infiniteOrder A := by
 intro n hn he
 have hf:=fib_positive n hn
 have hform:=fibonacci_power A hp n
 change power A n=ident at he
 rw [he] at hform
 have hh:=congrArg ProjectiveReturn.Mat2.b hform
 simp [add,scale,ident] at hh
 have hz:=Int.mul_ne_zero (by omega : (fibPair n).1≠0) hb
 exact hz hh.symm

theorem negative_power (A : Mat2) (n : Nat) :
 power (neg A) n=scale ((-1:Int)^n) (power A n) := by
 induction n with
 | zero => cases A; simp [power_zero,scale,ident]
 | succ n ih =>
  rw [power_succ,ih,power_succ]
  apply mat_ext <;> simp [mul,neg,scale,Int.pow_succ] <;> grind

theorem negative_infinite (A : Mat2) (h : infiniteOrder (neg A)) : infiniteOrder A := by
 intro n hn he
 change power A n=ident at he
 have hneg:=negative_power A (2*n)
 have htwice : power A (2*n)=ident := by
  have hmul : ∀ m : Nat, power A (n+m)=mul (power A n) (power A m) := by
   intro m; induction m with
   | zero => cases A; simp [power_zero,mul,ident]
   | succ m ih =>
    change power A ((n+m)+1)=mul (power A n) (power A (m+1))
    rw [power_succ,ih,power_succ]
    apply mat_ext <;> simp [mul] <;> grind
  have hh:=hmul n
  have hn2 : 2*n=n+n := by omega
  rw [hn2,hh,he]
  decide
 have hsign : (-1:Int)^(2*n)=1 := by
  rw [Int.pow_mul]; simp [Int.one_pow]
 rw [htwice,hsign] at hneg
 have hnegI : power (neg A) (2*n)=ident := by
  rw [hneg]; decide
 exact h (2*n) (by omega) hnegI

set_option maxHeartbeats 1000000 in
theorem all_eight_infinite : ∀ i : Fin 8,
 infiniteOrder (minima.getD i.val ident) := by
 intro i
 have hcases : i=0 ∨ i=1 ∨ i=2 ∨ i=3 ∨ i=4 ∨ i=5 ∨ i=6 ∨ i=7 := by omega
 rcases hcases with h|h|h|h|h|h|h|h <;> subst i
 all_goals first
  | exact positive_root_infinite _ (by decide +kernel) (by decide +kernel)
  | exact negative_infinite _ (positive_root_infinite _ (by decide +kernel) (by decide +kernel))

set_option maxHeartbeats 1000000 in
theorem exact_eight_minimum (A : Mat2) :
 (det A= -1 ∧ infiniteOrder A ∧ size A=5) ↔ A ∈ minima := by
 constructor
 · rintro ⟨hd,hi,hm⟩
   exact infinite_minimizer_classified A hd hi hm
 · intro h
   simp [minima] at h
   rcases h with h|h|h|h|h|h|h|h <;> subst A
   all_goals refine ⟨by decide +kernel, ?_, by decide +kernel⟩
   all_goals first
    | exact positive_root_infinite _ (by decide +kernel) (by decide +kernel)
    | exact negative_infinite _ (positive_root_infinite _ (by decide +kernel) (by decide +kernel))

#print axioms exact_eight_minimum
#print axioms all_eight_infinite
end UFTChain
