import Std

namespace SharedCap

structure Row where
  loss : Rat
  mass : Rat
  cap : Rat
  deriving Repr, DecidableEq

def Valid (rows : List Row) : Prop :=
  ∀ r ∈ rows, 0 ≤ r.loss ∧ 0 ≤ r.mass ∧ r.mass ≤ r.cap

def totalMass (rows : List Row) : Rat := (rows.map Row.mass).sum

def totalLoss (rows : List Row) : Rat := (rows.map (fun r => r.loss * r.mass)).sum

def Row.excess (r : Row) (threshold : Rat) : Rat :=
  max (r.loss - threshold) 0 * r.cap

def totalExcess (rows : List Row) (threshold : Rat) : Rat :=
  (rows.map (fun r => r.excess threshold)).sum

def thresholdBound (rows : List Row) (Q threshold : Rat) : Rat :=
  threshold * Q + totalExcess rows threshold

theorem row_bound (r : Row) (threshold : Rat) (hm : 0 ≤ r.mass) (hc : r.mass ≤ r.cap) :
    r.loss * r.mass ≤ threshold * r.mass + r.excess threshold := by
  unfold Row.excess
  rw [Rat.max_def]
  split
  next h =>
    have hh : r.loss ≤ threshold := by grind
    simpa only [Rat.zero_mul, Rat.add_zero] using Rat.mul_le_mul_of_nonneg_right hh hm
  next h =>
    have hh : 0 ≤ r.loss - threshold := Rat.le_of_lt (Rat.not_le.mp h)
    have ht := Rat.mul_le_mul_of_nonneg_left hc hh
    grind

theorem row_sum_bound (rows : List Row) (threshold : Rat) (h : Valid rows) :
    totalLoss rows ≤ threshold * totalMass rows + totalExcess rows threshold := by
  induction rows with
  | nil => simp [totalLoss, totalMass, totalExcess, Rat.mul_zero, Rat.zero_add, Rat.le_refl]
  | cons r rows ih =>
    have hr := h r List.mem_cons_self
    have hhead := row_bound r threshold hr.2.1 hr.2.2
    have htail := ih (fun t ht => h t (List.mem_cons_of_mem r ht))
    change r.loss * r.mass + totalLoss rows ≤
      threshold * (r.mass + totalMass rows) + (r.excess threshold + totalExcess rows threshold)
    rw [Rat.mul_add]
    grind

/-- A common cap on the actual masses and independent caps on the rows. -/
theorem shared_cap_bound (rows : List Row) (Q threshold : Rat) (h : Valid rows)
    (hQ : totalMass rows ≤ Q) (hthreshold : 0 ≤ threshold) :
    totalLoss rows ≤ thresholdBound rows Q threshold := by
  have hr := row_sum_bound rows threshold h
  have hmass := Rat.mul_le_mul_of_nonneg_left hQ hthreshold
  unfold thresholdBound
  grind

theorem excess_zero (r : Row) (t : Rat) (h : r.loss ≤ t) : r.excess t = 0 := by
  have hd : r.loss - t ≤ 0 := by grind
  simp [Row.excess, Rat.max_def, hd, Rat.zero_mul]

theorem excess_at_or_above (r : Row) (t : Rat) (h : t ≤ r.loss) :
    r.excess t = (r.loss - t) * r.cap := by
  unfold Row.excess
  rw [Rat.max_def]
  split
  next hd =>
    have he : r.loss - t = 0 := by grind
    rw [he]
  next => rfl

theorem total_excess_zero (rows : List Row) (t : Rat) (h : ∀ r ∈ rows, r.loss ≤ t) :
    totalExcess rows t = 0 := by
  induction rows with
  | nil => rfl
  | cons r rows ih =>
    change r.excess t + totalExcess rows t = 0
    rw [excess_zero r t (h r List.mem_cons_self), ih (fun r hr => h r (List.mem_cons_of_mem _ hr)),
      Rat.zero_add]

end SharedCap
