import SeamWalk
import Mathlib.Topology.ContinuousOn
import Mathlib.Topology.Homeomorph.Defs

open Topology
/- The quotient topology is taken on all the points of the chambers,
including seams of any multiplicity. The claimed map preserves the
projection and fixes the coordinates of both sheets on representatives. -/
namespace Filling.Seams327

variable {X K : Type} [TopologicalSpace X] {R : K → X → X → Prop} {d : K → Int}
    {w : X → Int}

theorem productChart (h : SplitOver R d w)
    (cw : ∀ b : Bool, Continuous (fun x => turn (w x) b)) :
    ∃ H : Quot (liftJoin R d) ≃ₜ Quot (join R) × Bool,
      ∀ x b, H (Quot.mk _ (x,b)) = (Quot.mk _ x,turn (w x) b) := by
  obtain ⟨F,G,hf,hg,l,r⟩ := h
  have cf : Continuous F := by
    apply isQuotientMap_quot_mk.continuous_iff.mpr
    apply continuous_prod_of_discrete_right.mpr
    intro b
    simp only [Function.comp_apply,hf]
    exact continuous_quot_mk.prodMk (cw b)
  have cg : Continuous G := by
    apply continuous_prod_of_discrete_right.mpr
    intro b
    apply isQuotientMap_quot_mk.continuous_iff.mpr
    change Continuous (fun x : X => G (Quot.mk (join R) x,b))
    simp only [hg]
    exact continuous_quot_mk.comp (continuous_id.prodMk (cw b))
  exact ⟨⟨⟨F,G,l,r⟩,cf,cg⟩,hf⟩

end Filling.Seams327

#print axioms Filling.Seams327.productChart
