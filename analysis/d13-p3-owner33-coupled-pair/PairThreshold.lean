import SingletonMask

namespace PairThreshold

/-- The receiver pulls back to an allocated pair in front of a unit
    companion that is one modulo the square-test modulus. -/
theorem pair_from_quotient
    {N e E p q v k g h i beta c x : Int}
    (he : e = E*((p*q)*v)) (hq : N = e*k) (hi : 17 ∣ i*e-1)
    (hg : 17 ∣ g*N) (hb : 17 ∣ h*E-beta) (hv : 17 ∣ v-1)
    (hc : c%17 = 9) (hpq : (p*q)%17 ≠ 0) (hbeta : beta = 1 ∨ beta = 3)
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) :
    (beta = 1 ∧ (p*q)%17 ∈ SingletonMask.mask1) ∨
    (beta = 3 ∧ (p*q)%17 ∈ SingletonMask.mask3) :=
  SingletonMask.native_from_quotient he hq hi hg hb hv hc hpq hbeta hx

/-- Keep both occurrences in the allocation when bounding the pair product. -/
theorem pair_height {p q c L U : Nat} (hL : 0 < L)
    (hc : L ≤ c) (hU : (p*q)*c ≤ U) : p*q ≤ U/L :=
  (Nat.le_div_iff_mul_le hL).mpr
    (Nat.le_trans (Nat.mul_le_mul_left (p*q) hc) hU)

/-- A checked product of stock addresses certifies the first remaining floor. -/
theorem floor_from_cover {p stock product floor : Nat}
    (hp : 1 < p) (hs : p ∣ stock)
    (hcover : p < floor → p ∣ product)
    (hg : Nat.gcd (product%stock) stock = 1) : floor ≤ p := by
  by_cases h : p < floor
  · exact (SingletonMask.stock_reject_mod hp hs (hcover h) hg).elim
  · exact Nat.le_of_not_gt h

/-- Any physically bounded pair is excluded if every allowed residue edge
    has lower endpoint product above the cap. -/
theorem reject_by_thresholds {m p q U : Nat} (lower : Nat → Nat)
    (allowed : Nat → Prop) (hm : 0 < m) (hp0 : p%m ≠ 0) (hq0 : q%m ≠ 0)
    (hp : lower (p%m) ≤ p) (hq : lower (q%m) ≤ q)
    (ha : allowed ((p*q)%m)) (hU : p*q ≤ U)
    (hbarrier : ∀ r s, r < m → s < m → r ≠ 0 → s ≠ 0 →
      allowed ((r*s)%m) → U < lower r * lower s) :
    False := by
  have hr : allowed (((p%m)*(q%m))%m) := by
    rw [← Nat.mul_mod]
    exact ha
  exact Nat.not_lt_of_ge (Nat.le_trans (Nat.mul_le_mul hp hq) hU)
    (hbarrier (p%m) (q%m) (Nat.mod_lt p hm) (Nat.mod_lt q hm) hp0 hq0 hr)

/-- These two residue classes have no allowed product in either native mask. -/
theorem spare_pair (r s : Nat) (hr : r = 6 ∨ r = 11) (hs : s = 6 ∨ s = 11) :
    (((r*s)%17 : Nat) : Int) ∉ SingletonMask.mask1 ∧
    (((r*s)%17 : Nat) : Int) ∉ SingletonMask.mask3 := by
  rcases hr with hr|hr <;> rcases hs with hs|hs <;> rw [hr,hs] <;> decide

-- Factoring an accepted product residue does not give accepted singleton residues.
example : (((2*10)%17 : Nat) : Int) ∈ SingletonMask.mask1 ∧
    (2 : Int) ∉ SingletonMask.mask1 ∧ (10 : Int) ∉ SingletonMask.mask1 := by decide

end PairThreshold

#print axioms PairThreshold.pair_from_quotient
#print axioms PairThreshold.pair_height
#print axioms PairThreshold.floor_from_cover
#print axioms PairThreshold.reject_by_thresholds
#print axioms PairThreshold.spare_pair
