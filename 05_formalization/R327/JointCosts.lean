import RouteMin
import Final326

namespace Filling.Final
open Finset Contrast Capacity
open Filling.Flexible (Path surface)
open scoped Classical
set_option maxHeartbeats 1500000
set_option synthInstance.maxSize 512

/-- The two optimizations and both width bounds use a single exceptional set.
An optimal history for length need not minimize volume. -/
theorem minima_and_width {g : ℕ} (F : Contrast.Family g)
    [Fintype (Quotient F.shape)] (hg : 0 < g) :
    ∃ bad : Finset (Quotient F.shape),
      bad.card * 2^g ≤ Fintype.card (Quotient F.shape) ∧
      ∀ w : Words g, Quotient.mk F.shape w ∉ bad →
        (∃ l p, RouteMin.Minima (Path (surface F w)) l p ∧
          g*(Nat.log 2 g+1) < 195*l ∧ 32*(g*(Nat.log 2 g+1)) < 129*p ∧
          l ≤ 187*(Nat.log 2 (g+1)*g) ∧ p ≤ 2238*(Nat.log 2 (g+1)*g)) ∧
        (∀ {k : ℕ}, Border.GraphTree (F.adjS w) k → g < 1700*(k+1)) ∧
        ∀ {W : Type} [Fintype W] [DecidableEq W] (i : Contrast.Family.World g ↪ W)
          (Q : Finset (Finset W)),
          Queue.Shell.Boundary288 Q (Queue.Shell.copy i (F.made w).faces) →
          g ≤ 6799*Width.incidenceWidth Q ∧ g < 3400*(Width.incidenceWidth Q+1) := by
  obtain ⟨bad,hb,good⟩ := joint_all F hg
  refine ⟨bad,hb,?_⟩
  intro w hw
  obtain ⟨hard,all⟩ := good w hw
  refine ⟨?_,fun {_} D => FinalWidth.shadow F hard D,?_⟩
  · apply RouteMin.two_costs
    · obtain ⟨l,p,t,_,hl,_,hp⟩ := upper_all F w
      exact ⟨l,p,0,t,hl,(hp hg).2⟩
    · intro l p i t
      obtain ⟨_,_,h,z⟩ := all l p i t
      exact ⟨h,by omega⟩
  · intro W _ _ i Q bd
    exact FinalWidth.filling F hard i Q bd

end Filling.Final

#print axioms Filling.Final.minima_and_width
