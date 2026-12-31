import Volume326
import RelativeCost
/-! A common witness for Proposition 2.3, Lemma 3.1 and Proposition 5.1.
The R326 proofs in Volume326 are specialized here so that passing to the
load estimate does not hide the atlas, the history, or the other end. -/
noncomputable section
namespace Filling.Queue.Shell
open Finset PLInput Disk State Sharpen Filling.Flags Space Product.FloorMark Handle
open scoped Classical
set_option maxHeartbeats 5000000
set_option synthInstance.maxSize 512
attribute [local instance high] decTarget289
variable {V : Type} [Fintype V] [DecidableEq V]

theorem history327 (Y : Triangulation V) :
    ∃ L p j, Routed Y.surface.table.surface L p j ∧
      L ≤ Final.full Y.surface.table.betti ∧ j ≤ Y.surface.table.betti ∧
      9*p ≤ 50*(Y.faces.card + 2*L + 12*j) ∧ Y.surface.table.A7 L p j := by
  obtain ⟨L,p,j,r,e,_⟩ := Final.schedule Y.surface.table.surface
  have cv : IsPreconnected (Flags.RealPatch Y.surface.table.v) := by
    rw [Y.input.1];exact Y.connected
  have m := Y.surface.table.mount_route Y.apart_rows cv r
  rw [Y.surface.table.rank_eq_betti] at m
  obtain ⟨t,c⟩ := cut_counts r.compile.1
  change 2*t+j = Triples.rank Y.surface.Face V at c
  change L ≤ Final.full (Triples.rank Y.surface.Face V) at e
  rw [Y.surface.table.rank_eq_betti] at e c
  have h := Optimize297.history_bound r.compile.1
  change 9*p ≤ 50*(Y.surface.table.triangles.mesh.faces + 2*L + 12*j) at h
  rw [Y.surface.area] at h
  change 9*p ≤ 50*(Y.faces.card + 2*L + 12*j) at h
  exact ⟨L,p,j,r,e,by omega,h,
    Y.surface.table.close286 Y.apart_rows (Y.surface.table.finish283 m)⟩

def LayersResult327 (Y : Triangulation V) : Prop :=
    let k := Y.surface.table.betti%2
    ∃ L p j, Routed Y.surface.table.surface L p j ∧
    L ≤ Final.full Y.surface.table.betti ∧ j ≤ Y.surface.table.betti ∧
    9*p ≤ 50*(Y.faces.card + 2*L + 12*j) ∧
    ∃ (J K : Type) (_ : Fintype J) (_ : Fintype K)
      (s : Scheme J (Triples.Ports Y.surface.Face k) K)
      (N : Model J (Triples.Ports Y.surface.Face k)),
      let A := core289 (first s)
      let B := front289 (first s)
      Presents s N ∧ ConnectedSpace N.X ∧ BoundaryAtlas s N ∧
      OriginalPL s N Y.surface.table.v ∧ (∀ i, ProjectivePL s N i) ∧
      ExactComponents N ∧ Mesh288 A B ∧ A.card = 576*p ∧
      B = univ.image (plate289 s) ∧ Function.Injective (plate289 s) ∧
      B.card = 36*Y.faces.card + 216*k ∧ (extraFaces292 s).card = 216*k ∧
      ∃ (D : Panels (capped292 s)) (M : Finset (Finset (World288 (Option (first s).Vertex)))),
        let Q := complete292 M D none
        let d := max (height292 Y.faces) (height292 (extraFaces292 s))
        Exact288 D ∧ Sealed292 D none M ∧ Global292 D none M ∧
        ∃ f : ∀ t ∈ Q, t.card = 4,
          poly (row292 f) = body291 Q ∧
          HasPL284 (marked285 (row292 f) (outside292 s)) Subtype.val ∧
          finish292 s Y.surface.table.v (row292 f) (max 182 (20*d)) ∧
          Fintype.card (FinalIndex292 (↥Q) Y.surface.Face) ≤
            budget326 Y.faces.card Y.surface.table.betti + 84*Y.faces.card

theorem layers327 (Y : Triangulation V) : LayersResult327 Y := by
  unfold LayersResult327
  obtain ⟨L,p,j,r,lc,jb,hp,a⟩ := history327 Y
  obtain ⟨J,K,fj,fk,s,N,size,_,pr,bal,_,conn,atlas,orig,proj,parts,_,_,_,_,_,_,layers,_⟩ := a
  have h := mesh289 _ bal
  obtain ⟨D,M,q,rp,_,sz,d0,v0,c⟩ := marked311 h
  have load := And.intro d0 v0
  have sizeA : (core289 (first s)).card = 576*p := by rw [core_card289,size]
  have sizeB : (front289 (first s)).card = 36*Y.faces.card + 216*(Y.surface.table.betti%2) := by
    rw [port_card289]
    simp only [Triples.Ports,Fintype.card_sum,Fintype.card_prod,Fintype.card_fin,Fintype.card_bool]
    rw [show Fintype.card Y.surface.Face = Y.faces.card from Fintype.card_coe _]
    ring
  refine ⟨L,p,j,r,lc,jb,hp,J,K,fj,fk,s,N,pr,conn,atlas,orig,proj,parts,h,sizeA,
    port_table289 s,tag_inj289 s,sizeB,extra_size292 s,D,M,q,?_⟩
  obtain ⟨l,globalChart,f,g,y⟩ := start292 h q rp sz load
  have u := core_band292 h pr parts f l
  obtain ⟨b,e⟩ := double_exposed292 h load.1 f
  obtain ⟨a,z⟩ := root_budget292 pr parts layers Y.surface.inject h f g
  let d := max (height292 Y.faces) (height292 (extraFaces292 s))
  have bd (x) : hits290 Y.surface.table.v x ≤ d := by
    rw [row_hits290];exact (degree_height292 _ _).trans (le_max_left ..)
  have w := z d bd (fun x => (degree_height292 _ x).trans (le_max_right ..))
  have done := finish_layers292 Y.surface.inject Y.apart_rows (source_mark290 Y) pr parts
    layers (row_solid292 f) b e u bd w a
  refine ⟨l,globalChart,f,poly_rows292 f,u,done,?_⟩
  have card (Q : Finset (Finset (World288 (Option (first s).Vertex)))) :
      Fintype.card (FinalIndex292 (↥Q) Y.surface.Face) = Q.card + 112*Y.faces.card := by
    rw [volume292,Fintype.card_coe,show Fintype.card Y.surface.Face = Y.faces.card from Fintype.card_coe _]
  apply (card _).le.trans
  rw [sizeA] at c
  exact RelativeCost.layers lc jb hp sizeB c y (complete_card292 M D none)

end Filling.Queue.Shell
end
