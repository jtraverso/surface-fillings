/-! Total size from the actual number of blocks, not a separately
optimized history. The outer half of the return collar is rounded down. -/
namespace Filling.RelativeCost

theorem layers {m b L j p B M R Q full : Nat}
    (cuts : L ≤ full) (oddCuts : j ≤ b)
    (history : 9*p ≤ 50*(m + 2*L + 12*j))
    (front : B = 36*m + 216*(b%2))
    (inside : M ≤ 51*(576*p) + 38*B)
    (outer : 2*R ≤ 11*B) (union : Q ≤ M+R) :
    Q + 112*m ≤
      (164794*m + 326400*full + 1958400*b + 9396*(b%2)) + 84*m := by
  omega

end Filling.RelativeCost

#print axioms Filling.RelativeCost.layers
