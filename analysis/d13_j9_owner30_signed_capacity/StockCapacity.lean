import JointLift

namespace StockCapacity

/-- A pair equal to one at a divisor of the signed modulus passes that
    component of the exact phase to the remaining factor. -/
theorem project_phase {M d p pair r : Nat} (hd : d ∣ M)
    (hpair : pair%d = 1) (h : (p*pair)%M = r%M) : p%d = r%d := by
  have hj := congrArg (· % d) h
  change ((p*pair)%M)%d = (r%M)%d at hj
  rw [Nat.mod_mod_of_dvd _ hd,Nat.mod_mod_of_dvd _ hd,
    Nat.mul_mod p pair d,hpair,Nat.mul_one,Nat.mod_mod] at hj
  exact hj

/-- The upper bound for the first factor depends on the least permissible
    product of its two labeled companions. The bound retains repeats. -/
theorem capacity {m p q z U : Nat} (floorB floorC pairLow : Nat → Nat)
    (domainA domainB domainC allowed : Nat → Prop)
    (hm : 0 < m) (hp : domainA (p%m)) (hq : domainB (q%m)) (hz : domainC (z%m))
    (hB : floorB (q%m) ≤ q) (hC : floorC (z%m) ≤ z)
    (ha : allowed ((p*q*z)%m)) (hU : p*q*z ≤ U)
    (hpos : 0 < pairLow (p%m))
    (hmin : ∀ r s t, r < m → s < m → t < m →
      domainA r → domainB s → domainC t → allowed ((r*s*t)%m) →
      pairLow r ≤ floorB s*floorC t) :
    p ≤ U/(pairLow (p%m)) := by
  have ha' : allowed (((p%m)*(q%m)*(z%m))%m) := by
    rw [← MixedThreshold.product_mod]
    exact ha
  have hl := hmin (p%m) (q%m) (z%m) (Nat.mod_lt _ hm) (Nat.mod_lt _ hm)
    (Nat.mod_lt _ hm) hp hq hz ha'
  apply (Nat.le_div_iff_mul_le hpos).mpr
  have hpair := Nat.le_trans hl (Nat.mul_le_mul hB hC)
  exact Nat.le_trans (Nat.mul_le_mul_left p hpair) (by simpa [Nat.mul_assoc] using hU)

/-- Both physical cuts, once expressed as bounds on the product,
    divide by the same fixed positive prefix. -/
theorem prefix_window {y p L U : Int} (hy : 0 < y) :
    (L ≤ y*p ∧ y*p ≤ U) ↔ -((-L)/y) ≤ p ∧ p ≤ U/y := by
  have lb : L ≤ y*p ↔ -p ≤ (-L)/y := by
    rw [Int.le_ediv_iff_mul_le hy,Int.neg_mul,Int.mul_comm p y]
    omega
  have ub : y*p ≤ U ↔ p ≤ U/y := by
    rw [Int.le_ediv_iff_mul_le hy,Int.mul_comm p y]
  constructor
  · rintro ⟨hl,hu⟩
    have h := lb.mp hl
    exact ⟨by omega,ub.mp hu⟩
  · rintro ⟨hl,hu⟩
    exact ⟨lb.mpr (by omega),ub.mpr hu⟩

/-- Exact phase inversion after fixing the prefix, with an explicit
    inverse of the product of the known factor and the prefix. -/
theorem prefix_phase {m known p r inv : Int} (hi : m ∣ inv*known-1)
    (he : (known*p)%m = r%m) : p%m = (inv*r)%m := by
  have hp := Int.dvd_iff_emod_eq_zero.mpr
    (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp he)
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  apply Int.dvd_iff_emod_eq_zero.mp
  rw [show p-inv*r = inv*(known*p-r)-(inv*known-1)*p by grind]
  exact Int.dvd_sub (Int.dvd_mul_of_dvd_right hp) (Int.dvd_mul_of_dvd_left hi)

end StockCapacity

#print axioms StockCapacity.project_phase
#print axioms StockCapacity.capacity
#print axioms StockCapacity.prefix_window
#print axioms StockCapacity.prefix_phase
