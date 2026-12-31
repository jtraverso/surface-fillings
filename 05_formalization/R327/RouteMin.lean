/-! The minima for routed histories can be achieved by different histories.
Both costs are minimized over the full relation, including the last index. -/
namespace Filling.RouteMin

def Minima (route : Nat → Nat → Nat → Prop) (l p : Nat) : Prop :=
  (∃ a i, route l a i) ∧ (∃ b j, route b p j) ∧
    ∀ a b i, route a b i → l ≤ a ∧ p ≤ b

theorem least (P : Nat → Prop) (n : Nat) (h : P n) :
    ∃ m, P m ∧ ∀ t, P t → m ≤ t := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases e : ∃ t, t < n ∧ P t
    · obtain ⟨t,lt,hp⟩ := e
      exact ih t lt hp
    exact ⟨n,h,fun t ht => Nat.le_of_not_gt (fun bad => e ⟨t,bad,ht⟩)⟩

theorem two_costs (route : Nat → Nat → Nat → Prop) {S T : Nat}
    (upper : ∃ l p i, route l p i ∧ l ≤ 187*T ∧ p ≤ 2238*T)
    (lower : ∀ l p i, route l p i → S < 195*l ∧ 32*S < 129*p) :
    ∃ l p, Minima route l p ∧ S < 195*l ∧ 32*S < 129*p ∧
      l ≤ 187*T ∧ p ≤ 2238*T := by
  obtain ⟨a,b,i,hab,ha,hb⟩ := upper
  obtain ⟨l,⟨u,j,hl⟩,bestL⟩ :=
    least (fun x => ∃ y k, route x y k) a ⟨b,i,hab⟩
  obtain ⟨p,⟨v,k,hp⟩,bestP⟩ :=
    least (fun y => ∃ x k, route x y k) b ⟨a,i,hab⟩
  exact ⟨l,p,⟨⟨u,j,hl⟩,⟨v,k,hp⟩,fun x y z h =>
    ⟨bestL x ⟨y,z,h⟩,bestP y ⟨x,z,h⟩⟩⟩,
    (lower l u j hl).1,(lower v p k hp).2,
    Nat.le_trans (bestL a ⟨b,i,hab⟩) ha,
    Nat.le_trans (bestP b ⟨a,i,hab⟩) hb⟩

end Filling.RouteMin

#print axioms Filling.RouteMin.two_costs
