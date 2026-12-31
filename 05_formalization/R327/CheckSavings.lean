import AuditPL

/- Section 5.5. Check the sharpened estimate on the same geometric witness.
This file is an audit client. It adds no named theorem to the library. -/
namespace Filling
example {V : Type} [Fintype V] [DecidableEq V]
    (Y : PLInput.Triangulation V) {g : ℕ} (hg : 0 < g)
    (orientation : Y.surface.table.Fundamental) (gen : Y.surface.table.betti = 2*g) :
    ∃ cost, Y.surface.table.DirectFilling327 g cost ∧
      cost + 1382400 ≤ 3312*Y.faces.card + 691200*Dyadic.price g := by
  refine ⟨_, (Final.direct327 Y orientation gen).1, ?_⟩
  have h := Final.oriented_savings g
  rw [min_eq_right (show 1 ≤ g by omega)] at h
  omega
#print axioms Final.oriented_savings
#print axioms Final.direct327
end Filling
