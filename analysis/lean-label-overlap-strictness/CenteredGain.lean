import Std

namespace MultiLabel

def sumOver (xs : List α) (f : α → Rat) : Rat := (xs.map f).sum

@[simp] theorem sum_nil (f : α → Rat) : sumOver [] f = 0 := rfl
@[simp] theorem sum_cons (x : α) (xs : List α) (f : α → Rat) :
    sumOver (x :: xs) f = f x + sumOver xs f := rfl

theorem sum_congr (xs : List α) {f g : α → Rat} (h : ∀ x ∈ xs, f x = g x) :
    sumOver xs f = sumOver xs g := congrArg List.sum (List.map_congr_left h)

theorem sum_zero (xs : List α) : sumOver xs (fun _ => 0) = 0 := by
  induction xs <;> simp_all [Rat.zero_add]

theorem sum_add (xs : List α) (f g : α → Rat) :
    sumOver xs (fun x => f x + g x) = sumOver xs f + sumOver xs g := by
  induction xs with
  | nil => simp [Rat.zero_add]
  | cons x xs ih =>
    simp only [sum_cons, ih]
    grind

theorem sum_scale (xs : List α) (a : Rat) (f : α → Rat) :
    sumOver xs (fun x => a * f x) = a * sumOver xs f := by
  induction xs <;> simp_all [Rat.mul_zero, Rat.mul_add]

theorem sum_scale_right (xs : List α) (f : α → Rat) (a : Rat) :
    sumOver xs (fun x => f x * a) = sumOver xs f * a := by
  simpa only [Rat.mul_comm] using sum_scale xs a f

theorem sum_swap (xs : List α) (ys : List β) (f : α → β → Rat) :
    sumOver xs (fun x => sumOver ys (f x)) =
      sumOver ys (fun y => sumOver xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [sum_zero]
  | cons x xs ih =>
    simp only [sum_cons]
    rw [sum_add, ih]

theorem sum_nonneg (xs : List α) (f : α → Rat) (h : ∀ x ∈ xs, 0 ≤ f x) :
    0 ≤ sumOver xs f := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons x xs ih =>
    exact Rat.add_nonneg (h x List.mem_cons_self)
      (ih (fun y hy => h y (List.mem_cons_of_mem x hy)))

theorem sum_mono (xs : List α) {f g : α → Rat} (h : ∀ x ∈ xs, f x ≤ g x) :
    sumOver xs f ≤ sumOver xs g := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons x xs ih =>
    have hx := h x List.mem_cons_self
    have ht := ih (fun y hy => h y (List.mem_cons_of_mem x hy))
    simp only [sum_cons]
    grind

theorem le_sum_of_mem (xs : List α) (f : α → Rat) (h : ∀ x ∈ xs, 0 ≤ f x)
    (x : α) (hx : x ∈ xs) : f x ≤ sumOver xs f := by
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    have hn : ∀ t ∈ ys, 0 ≤ f t := fun t ht => h t (List.mem_cons_of_mem y ht)
    simp only [sum_cons]
    rcases List.mem_cons.mp hx with rfl | hx
    · have := sum_nonneg ys f hn
      grind
    · have := ih hn hx
      have := h y List.mem_cons_self
      grind

theorem term_eq_zero (xs : List α) (f : α → Rat) (hn : ∀ x ∈ xs, 0 ≤ f x)
    (hz : sumOver xs f = 0) (x : α) (hx : x ∈ xs) : f x = 0 := by
  have hle := le_sum_of_mem xs f hn x hx
  rw [hz] at hle
  exact Rat.le_antisymm hle (hn x hx)

private theorem cancel_right {a b c : Rat} (hc : c ≠ 0) (h : a * c = b * c) : a = b := by
  simpa only [Rat.mul_div_cancel hc] using congrArg (fun x : Rat => x / c) h

theorem centered_term (m z t : Rat) (h : m = 0 → z = 0) :
    (z - t * m) ^ 2 / m = z ^ 2 / m + (-2 * t) * z + t ^ 2 * m := by
  by_cases hm : m = 0
  · rw [h hm, hm]
    simp [Rat.mul_zero, Rat.sub_eq_add_neg] <;> decide +kernel
  · apply cancel_right hm
    simp only [Rat.add_mul, Rat.div_mul_cancel hm]
    grind

/-- The exact centered gain on any finite index list, including zero components. -/
theorem centered_gain_identity (ids : List α) (m z : α → Rat)
    (hzero : ∀ i ∈ ids, m i = 0 → z i = 0) (hM : 0 < sumOver ids m) :
    sumOver ids (fun i => z i ^ 2 / m i) - (sumOver ids z) ^ 2 / sumOver ids m =
      sumOver ids (fun i => (z i - (sumOver ids z / sumOver ids m) * m i) ^ 2 / m i) := by
  let M := sumOver ids m
  let Z := sumOver ids z
  let t := Z / M
  change sumOver ids (fun i => z i ^ 2 / m i) - Z ^ 2 / M =
    sumOver ids (fun i => (z i - t * m i) ^ 2 / m i)
  have ht : t * M = Z := Rat.div_mul_cancel (Rat.ne_of_gt hM)
  have hsq : t ^ 2 * M = t * Z := by
    calc
      t ^ 2 * M = t * (t * M) := by grind
      _ = t * Z := by rw [ht]
  have hv : Z ^ 2 / M = t * Z := by
    dsimp only [t]
    rw [Rat.div_def, Rat.div_def]
    grind
  have hs := sum_congr ids (fun i hi => centered_term (m i) (z i) t (hzero i hi))
  rw [hs, sum_add, sum_add, sum_scale, sum_scale]
  change sumOver ids (fun i => z i ^ 2 / m i) - Z ^ 2 / M =
    sumOver ids (fun i => z i ^ 2 / m i) + (-2 * t) * Z + t ^ 2 * M
  rw [hsq, hv]
  grind

theorem centered_gain_nonneg (ids : List α) (m z : α → Rat) (t : Rat)
    (hm : ∀ i ∈ ids, 0 ≤ m i) :
    0 ≤ sumOver ids (fun i => (z i - t * m i) ^ 2 / m i) := by
  apply sum_nonneg
  intro i hi
  by_cases h0 : m i = 0
  · have hInv : (0 : Rat)⁻¹ = 0 := by decide +kernel
    rw [h0, Rat.div_def, hInv, Rat.mul_zero]
    exact Rat.le_refl
  · have hp := Rat.lt_of_le_of_ne (hm i hi) (Ne.symm h0)
    exact Rat.mul_nonneg Lean.Grind.OrderedRing.sq_nonneg (Rat.le_of_lt (Rat.inv_pos.mpr hp))

end MultiLabel
