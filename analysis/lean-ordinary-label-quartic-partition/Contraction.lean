import Coefficients

namespace LabelFourth

open LabelCube

private def weighted (ss : List Int) (w : Int → Nat) (f : Int → Nat) : Nat :=
  sumOver ss (fun s => w s * f s)

private theorem weighted_guard (ss : List Int) (w f : Int → Nat) (p : Prop) [Decidable p] :
    weighted ss w (fun s => if p then f s else 0) =
      if p then weighted ss w f else 0 := by
  by_cases hp : p <;> simp [weighted, hp, sum_zero]

private theorem weighted_eq (ss : List Int) (w : Int → Nat) (x : Int) (hx : x ∈ ss)
    (unique : ss.Nodup) (f : Int → Nat) :
    weighted ss w (fun s => if x = s then f s else 0) = w x * f x := by
  unfold weighted
  rw [← sum_pick ss unique x hx (fun s => w s * f s)]
  apply sum_congr
  intro s _
  by_cases h : x = s <;> simp [h]

private theorem order4_weighted (ss : List Int) (w : Int → Nat)
    (f : Int → Int → Int → Int → Nat) :
    order4 ss w f =
      sumOver ss (fun x => w x *
        weighted ss w (fun y => weighted ss w (fun z => weighted ss w (f x y z)))) := rfl

def sameShift (ss : List Int) (w : Int → Nat) : Nat :=
  sumOver ss (fun s => (w s)^4)

/-- Ordered choice of triple shift and distinct singleton shift. -/
def tripleAndSingle (ss : List Int) (w : Int → Nat) : Nat :=
  sumOver ss (fun s => (w s)^3 * sumOver ss (fun t => if s ≠ t then w t else 0))

/-- One choice per unordered pair of doubled shifts. -/
def pairedShifts (ss : List Int) (w : Int → Nat) : Nat :=
  sumOver ss (fun s => (w s)^2 * sumOver ss (fun t => if s < t then (w t)^2 else 0))

/-- The doubled shift has its own role. The two singleton shifts are increasing. -/
def pairAndSingles (ss : List Int) (w : Int → Nat) : Nat :=
  sumOver ss (fun s => (w s)^2 * sumOver ss (fun t => sumOver ss (fun u =>
    if s ≠ t ∧ s ≠ u ∧ t < u then w t * w u else 0)))

theorem allEqual4_contract (ss : List Int) (w : Int → Nat) (unique : ss.Nodup) :
    order4 ss w allEqual4 = sameShift ss w := by
  rw [order4_weighted]
  unfold sameShift
  apply sum_congr
  intro x hx
  have shape (y z t : Int) :
      allEqual4 x y z t =
        if x = y then (if x = z then (if x = t then 1 else 0) else 0) else 0 := by
    by_cases h : x = y
    · subst y
      by_cases hz : x = z
      · subst z
        simp [allEqual4, bit]
      · simp [allEqual4, bit, hz]
    · simp [allEqual4, bit, h]
  rw [show allEqual4 x = (fun y z t => if x = y then (if x = z then (if x = t then 1 else 0) else 0) else 0) from
    funext (fun y => funext (fun z => funext (shape y z)))]
  simp only [weighted_guard, weighted_eq ss w x hx unique, Nat.mul_one,
    Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  ac_rfl

theorem tripleFirst_contract (ss : List Int) (w : Int → Nat) (unique : ss.Nodup) :
    order4 ss w tripleFirst = tripleAndSingle ss w := by
  rw [order4_weighted]
  unfold tripleAndSingle
  apply sum_congr
  intro x hx
  have shape (y z t : Int) :
      tripleFirst x y z t =
        if x = y then (if x = z then bit (x ≠ t) else 0) else 0 := by
    by_cases h : x = y
    · subst y
      by_cases hz : x = z <;> simp [tripleFirst, bit, hz]
    · simp [tripleFirst, bit, h]
  have last :
      weighted ss w (fun t => bit (x ≠ t)) = sumOver ss (fun t => if x ≠ t then w t else 0) := by
    unfold weighted
    apply sum_congr
    intro t _
    by_cases h : x = t <;> simp [bit, h]
  rw [show tripleFirst x = (fun y z t => if x = y then (if x = z then bit (x ≠ t) else 0) else 0) from
    funext (fun y => funext (fun z => funext (shape y z)))]
  simp only [weighted_guard, weighted_eq ss w x hx unique, last,
    Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  ac_rfl

theorem increasingPairs_contract (ss : List Int) (w : Int → Nat) (unique : ss.Nodup) :
    order4 ss w increasingPairs = pairedShifts ss w := by
  rw [order4_weighted]
  unfold pairedShifts
  apply sum_congr
  intro x hx
  have shape (y z t : Int) :
      increasingPairs x y z t =
        if x = y then (if x < z then (if z = t then 1 else 0) else 0) else 0 := by
    by_cases h : x = y <;> by_cases hlt : x < z <;> by_cases hz : z = t <;>
      simp [increasingPairs, bit, h, hlt, hz]
  have rest : weighted ss w (fun z =>
        if x < z then weighted ss w (fun t => if z = t then 1 else 0) else 0) =
      sumOver ss (fun z => if x < z then (w z)^2 else 0) := by
    unfold weighted
    apply sum_congr
    intro z hz
    change w z * (if x < z then weighted ss w (fun t => if z = t then 1 else 0) else 0) = _
    rw [weighted_eq ss w z hz unique]
    by_cases hlt : x < z <;> simp [hlt, Nat.pow_succ]
  rw [show increasingPairs x = (fun y z t => if x = y then (if x < z then (if z = t then 1 else 0) else 0) else 0) from
    funext (fun y => funext (fun z => funext (shape y z)))]
  simp only [weighted_guard, weighted_eq ss w x hx unique, rest,
    Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  ac_rfl

theorem increasingSingles_contract (ss : List Int) (w : Int → Nat) (unique : ss.Nodup) :
    order4 ss w increasingSingles = pairAndSingles ss w := by
  rw [order4_weighted]
  unfold pairAndSingles
  apply sum_congr
  intro x hx
  have shape (y z t : Int) :
      increasingSingles x y z t =
        if x = y then bit (x ≠ z ∧ x ≠ t ∧ z < t) else 0 := by
    by_cases h : x = y <;> simp [increasingSingles, bit, h]
  have rest : weighted ss w (fun z => weighted ss w (fun t =>
        bit (x ≠ z ∧ x ≠ t ∧ z < t))) =
      sumOver ss (fun z => sumOver ss (fun t => if x ≠ z ∧ x ≠ t ∧ z < t then w z * w t else 0)) := by
    unfold weighted
    apply sum_congr
    intro z _
    rw [← sum_scale]
    apply sum_congr
    intro t _
    by_cases h : x ≠ z ∧ x ≠ t ∧ z < t <;> simp [bit, h]
  rw [show increasingSingles x = (fun y z t => if x = y then bit (x ≠ z ∧ x ≠ t ∧ z < t) else 0) from
    funext (fun y => funext (fun z => funext (shape y z)))]
  simp only [weighted_guard, weighted_eq ss w x hx unique, rest,
    Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  ac_rfl

end LabelFourth
