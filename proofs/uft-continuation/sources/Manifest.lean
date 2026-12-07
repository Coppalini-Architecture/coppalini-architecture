import proofs.UFTChain.Yukawa
import proofs.UFTChain.Infinite
import proofs.UFTChain.Reader
import proofs.UFTChain.Coframe
import proofs.UFTChain.XiEmbedding
set_option autoImplicit false
namespace UFTChain.Manifest

theorem yukawa_metric_composition : comm Yukawa.incidence omega=G := by
 rw [Yukawa.integer_incidence]
 rfl

theorem yukawa_metric_square :
 mul (comm Yukawa.incidence omega) (comm Yukawa.incidence omega)=scale 5 ident := by
 rw [yukawa_metric_composition]
 exact metric_square

theorem integer_minimum_manifest (A : Mat2) :
 ((det A= -1 ∧ infiniteOrder A ∧ size A=5) ↔ A∈minima) ∧
 (minima.length=8 ∧ minima.Nodup) :=
 ⟨exact_eight_minimum A,eight_distinct⟩

-- These are the actual reused 2x2 entries of the inherited construction.
-- This theorem does not equate the full 4D and 8D coframe images.
theorem inherited_block_binding :
 rows (comm Yukawa.incidence omega)=RootCarrier.G2 ∧ rows C=RootCarrier.C2 := by
 rw [yukawa_metric_composition]
 exact ⟨inherited_metric_binding,inherited_turn_binding⟩

theorem new_algebraic_chain :
 Yukawa.incidence=Q ∧
 comm Yukawa.incidence Yukawa.higgsProjector=omega ∧
 mul G G=scale 5 ident ∧
 XiEmbedding.embedding.transpose * XiEmbedding.tensor * XiEmbedding.embedding=XiEmbedding.rootMetric :=
 ⟨Yukawa.integer_incidence,Yukawa.higgs_turn,metric_square,XiEmbedding.embedding_gram⟩

#print axioms yukawa_metric_composition
#print axioms yukawa_metric_square
#print axioms integer_minimum_manifest
#print axioms inherited_block_binding
#print axioms new_algebraic_chain
end UFTChain.Manifest
