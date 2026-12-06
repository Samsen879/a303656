import Std

namespace MixedThreshold

/-- Product reduction keeps all three occurrences. -/
theorem product_mod (m p q z : Nat) :
    (p*q*z)%m = ((p%m)*(q%m)*(z%m))%m := by
  calc
    (p*q*z)%m = (((p*q)%m)*(z%m))%m := Nat.mul_mod (p*q) z m
    _ = ((((p%m)*(q%m))%m)*(z%m))%m := by rw [Nat.mul_mod p q m]
    _ = ((p%m)*(q%m)*(z%m))%m := by
      symm
      rw [Nat.mul_mod ((p%m)*(q%m)) (z%m) m,Nat.mod_mod]

/-- A lower bound valid on the labeled residue table is a lower bound on
    the product. Each position keeps its own floor and allowed residues. -/
theorem lower_of_table {m p q z L : Nat}
    (floorA floorB floorC : Nat → Nat)
    (domainA domainB domainC allowed : Nat → Prop)
    (hm : 0 < m) (hp : floorA (p%m) ≤ p) (hq : floorB (q%m) ≤ q)
    (hz : floorC (z%m) ≤ z)
    (ha : domainA (p%m)) (hb : domainB (q%m)) (hc : domainC (z%m))
    (hprod : allowed ((p*q*z)%m))
    (htable : ∀ r s t, r < m → s < m → t < m →
      domainA r → domainB s → domainC t → allowed ((r*s*t)%m) →
      L ≤ floorA r * floorB s * floorC t) :
    L ≤ p*q*z := by
  have hrem : allowed (((p%m)*(q%m)*(z%m))%m) := by
    rw [← product_mod]
    exact hprod
  have hend := htable (p%m) (q%m) (z%m)
    (Nat.mod_lt _ hm) (Nat.mod_lt _ hm) (Nat.mod_lt _ hm) ha hb hc hrem
  exact Nat.le_trans hend (Nat.mul_le_mul (Nat.mul_le_mul hp hq) hz)

/-- A strict table bound excludes the physically capped product. -/
theorem reject_of_table {m p q z U L : Nat}
    (floorA floorB floorC : Nat → Nat)
    (domainA domainB domainC allowed : Nat → Prop)
    (hm : 0 < m) (hp : floorA (p%m) ≤ p) (hq : floorB (q%m) ≤ q)
    (hz : floorC (z%m) ≤ z)
    (ha : domainA (p%m)) (hb : domainB (q%m)) (hc : domainC (z%m))
    (hprod : allowed ((p*q*z)%m)) (hcut : p*q*z ≤ U) (hUL : U < L)
    (htable : ∀ r s t, r < m → s < m → t < m →
      domainA r → domainB s → domainC t → allowed ((r*s*t)%m) →
      L ≤ floorA r * floorB s * floorC t) :
    False := by
  have hlow := lower_of_table floorA floorB floorC domainA domainB domainC allowed
    hm hp hq hz ha hb hc hprod htable
  exact Nat.not_lt_of_ge (Nat.le_trans hlow hcut) hUL

def sampleA (r : Nat) : Nat := if r = 2 then 19 else 200
def sampleB (r : Nat) : Nat := if r = 3 then 37 else 200
def sampleC (r : Nat) : Nat := if r = 5 then 73 else 200

/-- The genuine labeling fits the cap. The swapped residues have the same
    product class, but fail when their owner labels stay put. -/
theorem adversarial_labels :
    (19*37*73)%17 = 13 ∧ 19*37*73 = 51319 ∧
    sampleA (19%17) ≤ 19 ∧ sampleB (37%17) ≤ 37 ∧ sampleC (73%17) ≤ 73 ∧
    (3*2*5)%17 = 13 ∧ 51319 < sampleA 3*sampleB 2*sampleC 5 ∧
    19 < max (sampleA 2) (sampleB 2) := by decide

example : (19*19*37)%17 = 12 ∧ (19*37)%17 = 6 := by decide

end MixedThreshold

#print axioms MixedThreshold.product_mod
#print axioms MixedThreshold.lower_of_table
#print axioms MixedThreshold.reject_of_table
#print axioms MixedThreshold.adversarial_labels
