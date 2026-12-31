import MarkedBall
import SeamOrientation
import Schedule326
import Filling.SignedScheme
import Filling.SpokeSlidePL

noncomputable section
namespace Filling.Space
open Flags
variable {J B K : Type} (s : Scheme J B K)

/-- Crossing and port labels depend only on the scheme. -/
def crossSign327 (i : K) : ℤ :=
  Seams327.cross (s.slot (.inr (i,false))).2 (s.slot (.inr (i,true))).2
    (parity (s.seam i))

def portSign327 (i : B) : ℤ :=
  Seams327.face (s.slot (.inl i)).2 (parity (s.edge i))

abbrev SeamWalk327 :=
  Seams327.Crossing (fun i => s.slot (.inr (i,false)))
    (fun i => s.slot (.inr (i,true))) (fun i => parity (s.seam i))

variable {s} {c : J → ℤ} {b : B → ℤ}

theorem Directs.step327 (d : Directs s c b) (i : K) :
    c (s.slot (.inr (i,false))).1 * crossSign327 s i =
      c (s.slot (.inr (i,true))).1 :=
  Seams327.cross_step (i := (s.slot (.inr (i,false))).2)
    (j := (s.slot (.inr (i,true))).2) (p := parity (s.seam i)) (d.inside i)

theorem Directs.no_flip327 (d : Directs s c b) (x : J) (r : ℤ)
    (p : SeamWalk327 s x x r) : r = 1 :=
  Seams327.no_reversal (left := fun i => (s.slot (.inr (i,false))).1)
    (right := fun i => (s.slot (.inr (i,true))).1)
    (label := crossSign327 s) c d.unit d.step327 p

theorem Directs.sheet327 (d : Directs s c b) {x y : J} {r : ℤ}
    (p : SeamWalk327 s x y r) (u v : ℤ) :
    v = u * r ↔ v * c y = u * c x :=
  Seams327.sheet (a := fun i => s.slot (.inr (i,false)))
    (b := fun i => s.slot (.inr (i,true))) (perm := fun i => parity (s.seam i))
    c d.unit d.inside p u v

/-- Comparison in the actual boundary frames, including the ordering
of the three vertices of each exposed face. -/
theorem Directs.boundary327 (d : Directs s c b) (i j : B) (r : ℤ)
    (path : SeamWalk327 s (s.slot (.inl i)).1 (s.slot (.inl j)).1 r) :
    b i * b j = r * (portSign327 s i * portSign327 s j) :=
  Seams327.boundary (a := fun k => s.slot (.inr (k,false)))
    (b := fun k => s.slot (.inr (k,true))) (perm := fun k => parity (s.seam k))
    c d.unit d.inside path (i := (s.slot (.inl i)).2) (j := (s.slot (.inl j)).2)
    (p := parity (s.edge i)) (q := parity (s.edge j)) (d.outside i) (d.outside j)

end Filling.Space
end

/-! The outer triangulation itself, with its prescribed boundary, marked
ball, product handles, PL charts and induced orientation, at the direct cost. -/
noncomputable section
namespace Filling
open Handle Product.FloorMark Product.FloorMark.Zero Space State Flags
open scoped Classical
set_option maxHeartbeats 5000000
set_option synthInstance.maxSize 512
attribute [local instance] top279

/-- The signed gluing quotient splits continuously over the given realization.
Both directions refer to the points of the solid, not only to dual vertices. -/
def SheetChart327 {J B K X : Type} [TopologicalSpace X] (s : Scheme J B K)
    (N : Model J B) (w : J → ℤ) (e : X ≃ₜ N.X) :=
  letI : TopologicalSpace J := ⊥
  ∃ H : Quot (Seams327.liftJoin (pairAt s) (crossSign327 s)) ≃ₜ X × Bool,
    ∀ (x : Body J) b, H (Quot.mk _ (x,b)) = (e.symm (N.read x), Seams327.turn (w x.1) b)

theorem sheetChart327 {J B K : Type} {s : Scheme J B K} {N : Model J B}
    {w : J → ℤ} {b : B → ℤ} (pr : Presents s N) (c : Directs s w b) :
    ∀ {X : Type} [TopologicalSpace X] (e : X ≃ₜ N.X), SheetChart327 s N w e := by
  intro X _ e
  let _ : TopologicalSpace J := ⊥
  let _ : DiscreteTopology J := ⟨rfl⟩
  have split : Seams327.SplitOver (pairAt s) (crossSign327 s) (fun x => w x.1) := by
    apply Seams327.splitOver _ _ _ (fun x => c.unit x.1)
    rintro i x y ⟨t,rfl,rfl⟩
    change crossSign327 s i = w (s.slot (.inr (i,false))).1 * w (s.slot (.inr (i,true))).1
    rw [← c.step327 i,← mul_assoc,Seams327.square _ (c.unit _),one_mul]
  obtain ⟨H,h⟩ := Seams327.productChart split (by
    intro b
    apply continuous_prod_of_discrete_left.mpr
    intro j
    exact continuous_const (y := Seams327.turn (w j) b))
  obtain ⟨U,read⟩ := model_chart pr
  refine ⟨H.trans ((U.trans e.symm).prodCongr (Homeomorph.refl Bool)),?_⟩
  intro x b
  refine (congrArg (fun p => (e.symm (U p.1), p.2)) (h x b)).trans ?_
  exact Prod.ext (congrArg e.symm (read x)) rfl

/-- This is the skin of the entire PL atlas, including every boundary
point of every local chart. The equality concerns the actual solid. -/
def FullSkin327 {I J K D W : Type} {r : ℕ} [Fintype J]
    (s : Scheme J (Triples.Ports I r) K) (a : D → R → W) (v : I → Tri W) : Prop :=
  (first s).LocalAtlas ∧
  ∃ F : poly a ≃ₜ (first s).copySpace false, GraphPL F ∧
    ∀ p, p ∈ marked285 a v ↔ (F p).val ∈ (first s).skin

theorem fullSkin327 {I J K D W : Type} {r : ℕ} [Fintype J]
    {s : Scheme J (Triples.Ports I r) K} {N : Model J (Triples.Ports I r)}
    {a : D → R → W} {v : I → Tri W}
    {e : poly a ≃ₜ poly (core283 s)} {u : poly (core283 s) ≃ₜ N.X}
    (zero : r = 0) (atlas : BoundaryAtlas s N) (chart : ModelChart s N u)
    (mark : (e.trans u) '' marked285 a v = surfaceImage N)
    (pl : Tiled (fun t => (t.val,(e t).val))) : FullSkin327 s a v := by
  have ports : allPorts N = surfaceImage N := by
    ext x
    rw [piece_union]
    constructor
    · rintro ⟨o,h⟩
      cases o with
      | none => exact h
      | some i => have := i.isLt; omega
    · intro h
      exact ⟨none,h⟩
  obtain ⟨localAtlas,G,skin,read⟩ := atlas
  obtain ⟨F,graph,extF⟩ := localAtlas.1
  have agree (p : poly (core283 s)) : G (F p) = u p := by
    obtain ⟨y,x,rfl⟩ := p
    obtain ⟨q,h,f⟩ := read x
    have eq : F (baryPoint (first s) x) = q := Subtype.ext ((extF _).trans h.symm)
    change G (F (baryPoint (first s) x)) = u (baryPoint (first s) x)
    rw [eq,f]
    exact (chart.1 x).symm
  refine ⟨localAtlas,e.trans F,?_,?_⟩
  · exact tile_chain284 (p := fun x : poly a => x.val)
      (q := fun x : poly (core283 s) => x.val)
      (u := fun x => (F x).val) Subtype.val_injective e pl graph
  · intro x
    change x ∈ marked285 a v ↔ (F (e x)).val ∈ (first s).skin
    rw [skin]
    change _ ↔ G (F (e x)) ∈ allPorts N
    rw [agree,ports,← mark]
    constructor
    · intro h
      exact ⟨x,h,rfl⟩
    · rintro ⟨y,hy,he⟩
      have eq : y = x := (e.trans u).injective he
      exact eq ▸ hy

namespace Triples
variable {I V : Type} [Fintype I] [Fintype V] [Nonempty I] [DecidableEq I]
    (T : Triples I V)

/-- The original surface is carried to the final boundary by the vertex
inclusion itself. Both graphs use the ambient barycentric coordinates. -/
def BoundaryCopy327 {D W : Type} (a : D → R → W) (ι : V ↪ W) :=
  ∃ H : RealPatch T.v ≃ₜ marked285 a (fun i => ι ∘ T.v i),
    (∀ x, (H x).val.val = extendBy ι x.val) ∧
    Tiled (fun x => (x.val,(H x).val.val)) ∧
    Tiled (fun y => (y.val.val,(H.symm y).val))

omit [Nonempty I] [DecidableEq I] in
theorem boundaryCopy327 {D W : Type} (a : D → R → W) (ι : V ↪ W)
    (solid : Solid a) (exposed : Exposed a (fun i => ι ∘ T.v i)) :
    T.BoundaryCopy327 a ι := by
  let v := fun i => ι ∘ T.v i
  let read (p : W → ℝ) (x : V) := p (ι x)
  have retract (p : V → ℝ) : read (extendBy ι p) = p :=
    funext (extend_hit ι.injective p)
  have into (x : RealPatch T.v) :
      ∃ h : extendBy ι x.val ∈ poly a, (⟨extendBy ι x.val,h⟩ : poly a) ∈ marked285 a v := by
    obtain ⟨⟨i,w⟩,eq⟩ := (mass_range _ T.inj).symm.subset x.property
    have e : extendBy ι x.val = baryMass (v i) w := by
      rw [← eq]
      exact extend_simplex ι.injective (T.v i) w
    obtain ⟨j,incl,_⟩ := exposed i
    have mem : baryMass (v i) w ∈ Set.range (baryMass (a j)) := by
      apply support_transfer (solid.simple j)
      intro z hz
      exact incl (occupied (v i) w z hz)
    obtain ⟨t,ht⟩ := mem
    exact ⟨⟨(j,t),ht.trans e.symm⟩,i,w,e⟩
  have back (p : marked285 a v) : read p.val.val ∈ RealPatch T.v ∧
      extendBy ι (read p.val.val) = p.val.val := by
    obtain ⟨i,w,h⟩ := p.property
    have e : p.val.val = extendBy ι (baryMass (T.v i) w) :=
      h.trans (extend_simplex ι.injective (T.v i) w).symm
    rw [e,retract]
    exact ⟨(mass_range _ T.inj).subset ⟨(i,w),rfl⟩,rfl⟩
  let H : RealPatch T.v ≃ₜ marked285 a v :=
    { toFun := fun x => ⟨⟨_,(into x).choose⟩,(into x).choose_spec⟩
      invFun := fun y => ⟨_,(back y).1⟩
      left_inv := fun x => Subtype.ext (retract x.val)
      right_inv := fun y => Subtype.ext (Subtype.ext (back y).2)
      continuous_toFun := (((extend_ct ι).comp continuous_subtype_val).subtype_mk
        (fun x => (into x).choose)).subtype_mk (fun x => (into x).choose_spec)
      continuous_invFun := (continuous_pi (fun i =>
        (continuous_apply (ι i)).comp
          (continuous_subtype_val.comp continuous_subtype_val))).subtype_mk (fun y => (back y).1) }
  have graph : Tiled (fun x => (x.val,(H x).val.val)) :=
    (Handle.Move.patch_tile285 T).image (fun z => (z,extendBy ι z))
      (continuous_id.prodMk (extend_ct ι))
      (fun x y a b _ => Prod.ext rfl (extend_linear ι x y a b))
  refine ⟨H,fun _ => rfl,graph,?_⟩
  exact retile284 (tile_swap284 (f := fun x => x.val)
    (g := fun x => (H x).val.val) graph) H.symm H.symm.surjective
      (fun y => by simp only [H.apply_symm_apply])

/-- Orientation of the same body, expressed on the chambers of the
marked core. The boundary signs are prescribed on every original face. -/
def SignedCore327 {D W : Type} (a : D → R → W) (r : I → Tri W) :=
  ∃ (J K : Type) (_ : Fintype J) (_ : Fintype K)
    (s : Scheme J (Ports I (T.betti % 2)) K) (N : Model J (Ports I (T.betti % 2)))
    (e : poly a ≃ₜ poly (core283 s)) (u : poly (core283 s) ≃ₜ N.X),
    ModelChart s N u ∧ (e.trans u) '' marked285 a r = surfaceImage N ∧
    Tiled (fun t => (t.val,(e t).val)) ∧ Tiled (fun t => (t.val,(e.symm t).val)) ∧
    Presents s N ∧ ConnectedSpace N.X ∧
    BoundaryAtlas s N ∧ OriginalPL s N T.v ∧ ExactComponents N ∧ FullSkin327 s a r ∧
    (∀ x d, SeamWalk327 s x x d → d = 1) ∧
    ∀ z : T.Fundamental, ∃ w b, Directs s w b ∧ SheetChart327 s N w (e.trans u) ∧
      (∀ i, b (.inl i) = z.sign i) ∧
      ∀ i j d, SeamWalk327 s (s.slot (.inl (.inl i))).1 (s.slot (.inl (.inl j))).1 d →
        z.sign i * z.sign j = d * (portSign327 s (.inl i) * portSign327 s (.inl j))

/-- No choice of a prism chart, a cone, a collar or a handle
presentation is required from the caller. The final face rows are
literal copies of the original rows in the final vertex type. -/
def DirectFilling327 (g cost : ℕ) :=
  ∃ (D W : Type) (_ : Fintype D) (_ : Finite W) (a : D → R → W) (ι : V ↪ W),
    let r := fun i k => ι (T.v i k)
    let U := marked285 a r
    Fintype.card D ≤ cost ∧ Solid a ∧ Exposed a r ∧ T.BoundaryCopy327 a ι ∧
    HasPL284 U Subtype.val ∧ Trace285 U Subtype.val g ∧
    Handles PLball (Set.range basePoint) (poly a) U g ∧
    T.SignedCore327 a r

theorem physical327 {L p g cost : ℕ} (sep : Apart T.v)
    (orientation : T.Fundamental)
    (gen : T.betti = 2*g) (h : T.A7 L p 0)
    (budget : 576*p + 112*Fintype.card I ≤ cost) :
    T.DirectFilling327 g cost := by
  obtain ⟨J,K,fj,fk,s,N,_,card,pr,_,_,conn,atlas,orig,_,parts,_,_,_,_,sig,
    run,layers,_,_,absorb⟩ := h
  obtain ⟨_,_,built,A,reg,zero,path⟩ := run rfl
  have eq : T.betti/2 = g := by omega
  rw [eq] at built path
  obtain ⟨f,hf,l,hl⟩ := layers
  obtain ⟨c,trace⟩ := built f hf l hl
  obtain ⟨e,edge,pl,back⟩ := absorb f hf l hl
  obtain ⟨u,chart⟩ := (compose_global _ _ pr).1
  let a := Prism.join (Prism.join (core283 s) (roof T.v) f) T.v l
  let U := marked285 a (Prism.outside T.v)
  have mark : (e.trans u) '' U = surfaceImage N := by
    refine (Set.image_comp u e U).trans ?_
    exact (congrArg (fun t => u '' t) edge).trans (core_mark285 chart)
  have base := from_fixed_ball327 reg zero path
  have assembled : Handles PLball (Set.range basePoint) (poly a) U g :=
    .transport base (e.trans u) mark
  refine ⟨Blocks J I,_,inferInstance,?_,a,
    ⟨fun x => Sum.inr (Sum.inl x),fun _ _ h => Sum.inl.inj (Sum.inr.inj h)⟩,
    card.le.trans budget,hl.1.simplex,hl.1.free sep,?_,c,trace,assembled,?_⟩
  · infer_instance
  · exact T.boundaryCopy327 _ _ hl.1.simplex (hl.1.free sep)
  obtain ⟨_,_,directs,_⟩ := (sig orientation).2
  have noEnds : T.betti % 2 = 0 := by omega
  refine ⟨J,K,fj,fk,s,N,e,u,chart,mark,pl,back,pr,conn,atlas,orig,parts,
    fullSkin327 noEnds atlas chart mark pl,directs.no_flip327,?_⟩
  intro z
  obtain ⟨w,b,d,bnd⟩ := (sig z).2
  refine ⟨w,b,d,sheetChart327 pr d (e.trans u),bnd,?_⟩
  intro i j factor walk
  rw [← bnd i,← bnd j]
  exact d.boundary327 (.inl i) (.inl j) factor walk

end Triples

theorem Final.direct327 {V : Type} [Fintype V] [DecidableEq V]
    (Y : PLInput.Triangulation V) {g : ℕ} (orientation : Y.surface.table.Fundamental)
    (gen : Y.surface.table.betti = 2*g) :
    Y.surface.table.DirectFilling327 g (3312*Y.faces.card + 6400*Final.evenCost g) ∧
    3312*Y.faces.card + 6400*Final.evenCost g ≤
      3312*Y.faces.card + 691200*Dyadic.price g := by
  obtain ⟨_,_,h,_,bound⟩ := Final.direct Y orientation gen
  constructor
  · apply Y.surface.table.physical327 Y.apart_rows orientation gen h
    rw [show Fintype.card Y.surface.Face = Y.faces.card from Fintype.card_coe _]
    exact bound
  · have := Final.oriented_savings g
    omega
end Filling
end
