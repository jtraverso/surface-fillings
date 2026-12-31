import Filling.AllAssemblies

/-! Start a handle presentation at the fixed PL ball. The boundary is part
of the assertion, including in genus zero. -/
noncomputable section
namespace Filling.Handle
open Product.FloorMark Product.FloorMark.Zero Space State Flags
open scoped Classical
attribute [local instance] faceTop faceDisc
set_option maxHeartbeats 2400000

theorem terminal_marked327 {S : State} (reg : S.mesh.Regular) (zero : S.b = 0) :
    ∃ e : (lastModel S).X ≃ₜ PLball,
      e '' surfaceImage (lastModel S) = Set.range basePoint := by
  let i := home S (Classical.arbitrary S.D)
  obtain ⟨f,B,_,_,_,ports,_,_⟩ := terminal_ball reg zero i
  refine ⟨B, ?_⟩
  ext y
  constructor
  · rintro ⟨x, ⟨⟨j,w⟩,rfl⟩, rfl⟩
    exact ⟨_, (ports j w).symm⟩
  · rintro ⟨z, rfl⟩
    obtain ⟨x, rfl⟩ := f.surjective z
    induction x using Quot.inductionOn with
    | _ a =>
      obtain ⟨j,w⟩ := a
      exact ⟨_, ⟨(j,w), rfl⟩, ports j w⟩

/-- Rebase a sequence of actual product-handle attachments. Each attachment
uses its original feet and marking, including after changes of coordinates. -/
theorem Handles.rebase327 {X₀ X Y : Type} [TopologicalSpace X₀]
    [TopologicalSpace X] [TopologicalSpace Y] {U₀ : Set X₀} {U : Set X} {V : Set Y}
    {n : ℕ} (run : Handles X₀ U₀ X U n) (e : X₀ ≃ₜ Y) (mark : e '' U₀ = V) :
    Handles Y V X U n := by
  induction run with
  | start => exact .transport .start e mark
  | transport _ f b ih => exact .transport ih f b
  | add _ size R P base f b ih => exact .add ih size R P base f b

theorem from_fixed_ball327 {S : State} {X : Type} [TopologicalSpace X]
    {U : Set X} {n : ℕ} (reg : S.mesh.Regular) (zero : S.b = 0)
    (run : Handles (lastModel S).X (surfaceImage (lastModel S)) X U n) :
    Handles PLball (Set.range basePoint) X U n := by
  obtain ⟨e,m⟩ := terminal_marked327 reg zero
  exact run.rebase327 e m

end Filling.Handle
end
