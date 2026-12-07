import Std
set_option autoImplicit false
namespace UFTChain.Record
universe u v

def appendEvent {X : Type u} (R : List (Nat × X)) (x : X) : List (Nat × X) :=
 R ++ [(R.length,x)]

theorem record_advances {X : Type u} (R : List (Nat × X)) (x : X) :
 (appendEvent R x).length=R.length+1 := by simp [appendEvent]

theorem distinct_occurrence_addresses {X : Type u} (R : List (Nat × X)) (x _y : X) :
 R.length ≠ (appendEvent R x).length := by rw [record_advances]; omega

theorem record_never_overwrites {X : Type u} (R : List (Nat × X)) (x : X) :
 appendEvent R x ≠ R := by
 intro h; have hl:=congrArg List.length h; rw [record_advances] at hl; omega

theorem append_is_injective {X : Type u} (R S : List (Nat × X)) (x y : X)
 (h : appendEvent R x=appendEvent S y) : R=S ∧ x=y := by
 have hl:=congrArg List.length h
 simp only [record_advances] at hl
 have hlen : R.length=S.length := by omega
 have hs := List.append_inj h hlen
 constructor
 · exact hs.1
 · have hz : (R.length,x)=(S.length,y) := by simpa using hs.2
   exact congrArg Prod.snd hz

theorem read_fiber_obstruction {X : Type u} {Y : Type v} (read : X → Y)
 (x y : X) (same : read x=read y) (different : x≠y) :
 ¬ ∃ recover : Y → X, recover (read x)=x ∧ recover (read y)=y := by
 rintro ⟨recover,hx,hy⟩
 apply different
 calc x = recover (read x) := hx.symm
      _ = recover (read y) := congrArg recover same
      _ = y := hy

def finitePushforward {X : Type u} {Y : Type v} (read : X → Y) (ensemble : List X) : List Y :=
 ensemble.map read

theorem finite_ensemble_count {X : Type u} {Y : Type v} (read : X → Y) (ensemble : List X) :
 (finitePushforward read ensemble).length=ensemble.length := by simp [finitePushforward]

#print axioms append_is_injective
#print axioms read_fiber_obstruction
#print axioms finite_ensemble_count
end UFTChain.Record
