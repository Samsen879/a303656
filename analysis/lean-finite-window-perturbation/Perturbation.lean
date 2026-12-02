import Window
import TwoPoint
import Directed

namespace WindowPerturb

open SignedSupport (Atom moment support)

structure Budget where
  firstLow : Rat
  oldUpper : Rat
  dropLow : Rat
  errorZ : Rat
  errorD : Rat
  deriving Repr, DecidableEq

def Budget.oldCap (b : Budget) : Rat := b.oldUpper + b.errorZ

def Budget.netDrop (b : Budget) : Rat := b.dropLow - b.errorD

def Budget.cap (b : Budget) : Rat := b.oldCap - b.netDrop

def Budget.floor (b : Budget) : Rat := b.firstLow ^ 2 / b.cap

def Budget.Admissible (b : Budget) : Prop :=
  0 < b.firstLow ∧ 0 < b.cap ∧ 0 ≤ b.errorZ ∧ 0 ≤ b.errorD

/-- The numerical gate is separate from the proof that the measured moments meet the budgets. -/
def Budget.check (b : Budget) : Option Rat :=
  if 0 < b.firstLow ∧ 0 < b.cap ∧ 0 ≤ b.errorZ ∧ 0 ≤ b.errorD then
    some b.floor
  else none

theorem checked_iff (b : Budget) (q : Rat) :
    b.check = some q ↔ b.Admissible ∧ b.floor = q := by
  by_cases h : 0 < b.firstLow ∧ 0 < b.cap ∧ 0 ≤ b.errorZ ∧ 0 ≤ b.errorD <;>
    simp [Budget.check, Budget.Admissible, h]

theorem reject_nonpositive_cap (b : Budget) (h : b.cap ≤ 0) : b.check = none := by
  have hn : ¬ 0 < b.cap := Rat.not_lt.mpr h
  simp [Budget.check, hn]

def signedDrop (xs : List Row) : Rat :=
  moment (sourceAtoms xs) 2 - moment (scoreAtoms xs) 2

structure Verified (xs : List Row) (b : Budget) : Prop where
  first : b.firstLow ≤ moment (scoreAtoms xs) 1
  oldSecond : moment (sourceAtoms xs) 2 ≤ b.oldCap
  drop : b.netDrop ≤ signedDrop xs

theorem expanded_cap (b : Budget) : b.cap = b.oldUpper - b.dropLow + b.errorZ + b.errorD := by
  unfold Budget.cap Budget.oldCap Budget.netDrop
  grind

theorem weighted_second_le (xs : List Row) (b : Budget) (h : Verified xs b) :
    moment (scoreAtoms xs) 2 ≤ b.cap := by
  have hZ := h.oldSecond
  have hD := h.drop
  unfold signedDrop at hD
  unfold Budget.cap
  grind

theorem cauchy_with_bounds (xs : List Atom) (h : SignedSupport.Valid xs) {m U : Rat}
    (hm : 0 < m) (hmom : m ≤ moment xs 1) (hcap : moment xs 2 ≤ U) :
    0 < U ∧ m ^ 2 / U ≤ support xs := by
  have hfirst : 0 < moment xs 1 := by grind
  have hsecond := second_positive_of_first xs h hfirst
  have hU : 0 < U := by grind
  have hs := TwoCell.square_mono_nonneg (Rat.le_of_lt hm) hmom
  have hr := TwoCell.div_le_div_of_nonneg (Rat.pow_nonneg (n := 2) (Rat.le_of_lt hm))
    hs hsecond hcap
  exact ⟨hU, Rat.le_trans hr (SignedSupport.cauchy_support xs h hsecond rfl rfl)⟩

/-- The measured premises force a strictly positive denominator. -/
theorem finite_ratio_lower (xs : List Row) (h : Valid xs) (b : Budget)
    (hm : 0 < b.firstLow) (hv : Verified xs b) :
    0 < b.cap ∧ b.floor ≤ support (sourceAtoms xs) := by
  have hc := cauchy_with_bounds _ (score_valid xs h) hm hv.first (weighted_second_le xs b hv)
  rw [support_preserved xs h] at hc
  exact hc

theorem certified_floor (xs : List Row) (h : Valid xs) (b : Budget) (hv : Verified xs b)
    {q : Rat} (hc : b.check = some q) :
    q ≤ support (sourceAtoms xs) := by
  obtain ⟨ha, hq⟩ := (checked_iff b q).mp hc
  rw [← hq]
  exact (finite_ratio_lower xs h b ha.1 hv).2

theorem invalid_cap_impossible (xs : List Row) (h : Valid xs) (b : Budget)
    (hm : 0 < b.firstLow) (hv : Verified xs b) (hbad : b.cap ≤ 0) : False :=
  Rat.not_lt.mpr hbad (finite_ratio_lower xs h b hm hv).1

/-- The finite coarse bound uses a verified source first lower bound and the error-inclusive cap. -/
theorem finite_coarse_floor (xs : List Row) (h : Valid xs) (b : Budget) (hv : Verified xs b) {m : Rat}
    (hm : 0 < m) (hmom : m ≤ moment (sourceAtoms xs) 1) :
    0 < b.oldCap ∧ m ^ 2 / b.oldCap ≤ support (sourceAtoms xs) :=
  cauchy_with_bounds _ (source_valid xs h) hm hmom hv.oldSecond

theorem ratio_lt_iff_cross (m₀ m C B : Rat) (hC : 0 < C) (hB : 0 < B) :
    m₀ ^ 2 / C < m ^ 2 / B ↔ B * m₀ ^ 2 < C * m ^ 2 := by
  rw [← Lean.Grind.Field.IsOrdered.mul_lt_mul_iff_of_pos_right (Rat.mul_pos hC hB)]
  have h1 : m₀ ^ 2 / C * (C * B) = B * m₀ ^ 2 := by
    rw [← Rat.mul_assoc, Rat.div_mul_cancel (Rat.ne_of_gt hC), Rat.mul_comm]
  have h2 : m ^ 2 / B * (C * B) = C * m ^ 2 := by
    rw [Rat.mul_comm C B, ← Rat.mul_assoc, Rat.div_mul_cancel (Rat.ne_of_gt hB), Rat.mul_comm]
  rw [h1, h2]

/-- The reduction of the denominator must pay for the loss in the first lower bound. -/
theorem improvement_iff (b : Budget) (coarseFirst coarseCap : Rat)
    (hC : 0 < coarseCap) (hB : 0 < b.cap) :
    coarseFirst ^ 2 / coarseCap < b.floor ↔
      coarseFirst ^ 2 * (coarseCap - b.cap) >
        coarseCap * (coarseFirst ^ 2 - b.firstLow ^ 2) := by
  unfold Budget.floor
  rw [ratio_lt_iff_cross _ _ _ _ hC hB]
  grind

theorem nominal_improvement_iff (b : Budget) (m : Rat) (hU : 0 < b.oldUpper) (hB : 0 < b.cap) :
    m ^ 2 / b.oldUpper < b.floor ↔
      m ^ 2 * (b.dropLow - b.errorZ - b.errorD) >
        b.oldUpper * (m ^ 2 - b.firstLow ^ 2) := by
  rw [improvement_iff b m b.oldUpper hU hB]
  have he : b.oldUpper - b.cap = b.dropLow - b.errorZ - b.errorD := by rw [expanded_cap]; grind
  rw [he]

theorem finite_improvement_iff (b : Budget) (m : Rat) (hU : 0 < b.oldCap) (hB : 0 < b.cap) :
    m ^ 2 / b.oldCap < b.floor ↔
      m ^ 2 * b.netDrop > b.oldCap * (m ^ 2 - b.firstLow ^ 2) := by
  rw [improvement_iff b m b.oldCap hU hB]
  have he : b.oldCap - b.cap = b.netDrop := by unfold Budget.cap; grind
  rw [he]

end WindowPerturb
