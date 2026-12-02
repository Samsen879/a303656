import Fourth

namespace LabelFourth

open LabelCube

def bit (p : Prop) [Decidable p] : Nat := if p then 1 else 0

/-- The number of equal slot pairs classifies the five equality patterns. -/
def collisions (x y z t : Int) : Nat :=
  bit (x = y) + bit (x = z) + bit (x = t) + bit (y = z) + bit (y = t) + bit (z = t)

def allEqual4 (x y z t : Int) : Nat := bit (x = y ∧ y = z ∧ z = t)
def threeOne (x y z t : Int) : Nat := bit (collisions x y z t = 3)
def twoTwo (x y z t : Int) : Nat := bit (collisions x y z t = 2)
def twoOneOne (x y z t : Int) : Nat := bit (collisions x y z t = 1)
def distinct4 (x y z t : Int) : Nat :=
  bit (x ≠ y ∧ x ≠ z ∧ x ≠ t ∧ y ≠ z ∧ y ≠ t ∧ z ≠ t)

def tripleFirst (x y z t : Int) : Nat := bit (x = y ∧ y = z ∧ x ≠ t)
def firstPairing (x y z t : Int) : Nat := bit (x = y ∧ z = t ∧ x ≠ z)
def pairFirst (x y z t : Int) : Nat := bit (x = y ∧ x ≠ z ∧ x ≠ t ∧ z ≠ t)

def increasingPairs (x y z t : Int) : Nat := bit (x = y ∧ z = t ∧ x < z)
def increasingSingles (x y z t : Int) : Nat :=
  bit (x = y ∧ x ≠ z ∧ x ≠ t ∧ z < t)
def increasing4 (x y z t : Int) : Nat := bit (x < y ∧ y < z ∧ z < t)

def minimumFirst (x y z t : Int) : Nat :=
  if x < y ∧ x < z ∧ x < t then distinct y z t else 0

theorem pointwise_patterns (x y z t : Int) :
    (allEqual4 x y z t + threeOne x y z t + twoTwo x y z t +
      twoOneOne x y z t + distinct4 x y z t = 1) ∧
    (threeOne x y z t =
      tripleFirst x y z t + tripleFirst x y t z + tripleFirst x z t y + tripleFirst y z t x) ∧
    (twoTwo x y z t = firstPairing x y z t + firstPairing x z y t + firstPairing x t y z) ∧
    (twoOneOne x y z t =
      pairFirst x y z t + pairFirst x z y t + pairFirst x t y z +
      pairFirst y z x t + pairFirst y t x z + pairFirst z t x y) := by
  by_cases hxy : x = y <;> by_cases hxz : x = z <;> by_cases hxt : x = t <;>
    by_cases hyz : y = z <;> by_cases hyt : y = t <;> by_cases hzt : z = t <;>
    simp_all [allEqual4, threeOne, twoTwo, twoOneOne, distinct4, collisions, bit,
      tripleFirst, firstPairing, pairFirst, eq_comm]

theorem pair_orders (x y z t : Int) :
    firstPairing x y z t = increasingPairs x y z t + increasingPairs z t x y := by
  by_cases hx : x < z <;> by_cases hz : z < x <;>
    simp [firstPairing, increasingPairs, bit, eq_comm, hx, hz] <;>
    (try split) <;> (try split) <;> simp_all <;> omega

theorem singleton_orders (x y z t : Int) :
    pairFirst x y z t = increasingSingles x y z t + increasingSingles x y t z := by
  by_cases hz : z < t <;> by_cases ht : t < z <;>
    simp [pairFirst, increasingSingles, bit, hz, ht] <;>
    (try split) <;> (try split) <;> simp_all <;> omega

theorem minimum_placements (x y z t : Int) :
    distinct4 x y z t =
      minimumFirst x y z t + minimumFirst y x z t +
      minimumFirst z x y t + minimumFirst t x y z := by
  by_cases h : x ≠ y ∧ x ≠ z ∧ x ≠ t ∧ y ≠ z ∧ y ≠ t ∧ z ≠ t
  · obtain ⟨hxy, hxz, hxt, hyz, hyt, hzt⟩ := h
    by_cases hx : x < y ∧ x < z ∧ x < t <;>
      by_cases hy : y < x ∧ y < z ∧ y < t <;>
      by_cases hz : z < x ∧ z < y ∧ z < t <;>
      by_cases ht : t < x ∧ t < y ∧ t < z <;>
      simp [distinct4, bit, minimumFirst, distinct, hx, hy, hz, ht,
        hxy, hxz, hxt, hyz, hyt, hzt] <;> omega
  · have zeros : minimumFirst x y z t = 0 ∧ minimumFirst y x z t = 0 ∧
        minimumFirst z x y t = 0 ∧ minimumFirst t x y z = 0 := by
      refine ⟨?_, ?_, ?_, ?_⟩
      all_goals
        unfold minimumFirst distinct
        split
        next hmin =>
          split
          next htail =>
            exfalso
            apply h
            exact ⟨by omega, by omega, by omega, by omega, by omega, by omega⟩
          next => rfl
        next => rfl
    obtain ⟨hx, hy, hz, ht⟩ := zeros
    simp [distinct4, bit, h, hx, hy, hz, ht]

theorem increasing4_guard (x y z t : Int) :
    increasing4 x y z t = if x < y ∧ x < z ∧ x < t then increasing y z t else 0 := by
  unfold increasing4 bit increasing
  split <;> split <;> (try split) <;> (first | rfl | omega)

def above (x : Int) (w : Int → Nat) (y : Int) : Nat := if x < y then w y else 0

theorem order3_above (ss : List Int) (w : Int → Nat) (x : Int) (f : Int → Int → Int → Nat) :
    order3 ss (above x w) f =
      order3 ss w (fun y z t => if x < y ∧ x < z ∧ x < t then f y z t else 0) := by
  rw [order3_expand, order3_expand]
  apply sum_congr
  intro y _
  apply sum_congr
  intro z _
  apply sum_congr
  intro t _
  by_cases hy : x < y <;> by_cases hz : x < z <;> by_cases ht : x < t <;>
    simp [above, hy, hz, ht]

theorem minimum_6 (ss : List Int) (w : Int → Nat) :
    order4 ss w minimumFirst = 6 * order4 ss w increasing4 := by
  unfold order4
  rw [← sum_scale]
  apply sum_congr
  intro x _
  have left : order3 ss w (minimumFirst x) = order3 ss (above x w) distinct :=
    (order3_above ss w x distinct).symm
  have right : order3 ss w (increasing4 x) = order3 ss (above x w) increasing := by
    rw [order3_above]
    exact order3_congr ss w (increasing4_guard x)
  rw [left, right, distinct_6, Nat.mul_left_comm]

end LabelFourth
