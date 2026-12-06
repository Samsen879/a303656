import SignedSupport

namespace MixedLabel

structure Sample where
  total : Rat
  subcount : Rat
  weight : Rat
  deriving Repr, DecidableEq

def Valid (xs : List Sample) : Prop :=
  ∀ r ∈ xs, 0 ≤ r.weight ∧ 0 ≤ r.subcount ∧ r.subcount ≤ r.total

def expect (xs : List Sample) (f : Sample → Rat) : Rat :=
  (xs.map (fun r => r.weight * f r)).sum

def highShare (r : Sample) : Rat :=
  if 0 < r.total then r.subcount / r.total else 0

def lowShare (r : Sample) : Rat :=
  if 0 < r.total then 1 - r.subcount / r.total else 0

def atoms (xs : List Sample) (share : Sample → Rat) : List SignedSupport.Atom :=
  xs.map (fun r => ⟨r.total, r.weight * share r⟩)

def whole (xs : List Sample) : List SignedSupport.Atom := atoms xs (fun _ => 1)

def high (xs : List Sample) : List SignedSupport.Atom := atoms xs highShare

def low (xs : List Sample) : List SignedSupport.Atom := atoms xs lowShare

theorem shares_zero (r : Sample) (h : r.total = 0) : highShare r = 0 ∧ lowShare r = 0 := by
  simp [highShare, lowShare, h]

theorem shares_sum (r : Sample) : highShare r + lowShare r = SignedSupport.indicator r.total := by
  by_cases h : 0 < r.total <;> simp [highShare, lowShare, SignedSupport.indicator, h] <;> grind

theorem share_bounds (r : Sample) (hb : 0 ≤ r.subcount) (hba : r.subcount ≤ r.total) :
    0 ≤ highShare r ∧ highShare r ≤ 1 ∧ 0 ≤ lowShare r ∧ lowShare r ≤ 1 := by
  by_cases h : 0 < r.total
  · have hnonneg : 0 ≤ r.subcount / r.total :=
      Rat.mul_nonneg hb (Rat.le_of_lt (Rat.inv_pos.mpr h))
    have hle : r.subcount / r.total ≤ 1 := by
      apply (Lean.Grind.Field.IsOrdered.mul_le_mul_iff_of_pos_right h).mp
      rwa [Rat.div_mul_cancel (Rat.ne_of_gt h), Rat.one_mul]
    simp only [highShare, lowShare, if_pos h]
    exact ⟨hnonneg, hle, by grind, by grind⟩
  · simp [highShare, lowShare, h, Rat.le_refl]
    decide +kernel

theorem expect_congr (xs : List Sample) {f g : Sample → Rat} (h : ∀ r ∈ xs, f r = g r) :
    expect xs f = expect xs g := by
  unfold expect
  exact congrArg List.sum (List.map_congr_left (fun r hr => congrArg (r.weight * ·) (h r hr)))

theorem expect_add (xs : List Sample) (f g : Sample → Rat) :
    expect xs (fun r => f r + g r) = expect xs f + expect xs g := by
  induction xs with
  | nil => simp [expect, Rat.zero_add]
  | cons r xs ih =>
    simp only [expect, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    grind

theorem expect_scale (xs : List Sample) (a : Rat) (f : Sample → Rat) :
    expect xs (fun r => a * f r) = a * expect xs f := by
  induction xs with
  | nil => simp [expect, Rat.mul_zero]
  | cons r xs ih =>
    simp only [expect, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    grind

theorem integral_lift (xs : List Sample) (share : Sample → Rat) (f : Rat → Rat) :
    SignedSupport.integral (atoms xs share) f = expect xs (fun r => share r * f r.total) := by
  induction xs with
  | nil => rfl
  | cons r xs ih =>
    simp only [SignedSupport.integral, expect, atoms, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih, Rat.mul_assoc]

theorem atoms_valid (xs : List Sample) (h : Valid xs) (share : Sample → Rat)
    (hs : ∀ r ∈ xs, 0 ≤ share r) : SignedSupport.Valid (atoms xs share) := by
  intro a ha
  obtain ⟨r, hr, rfl⟩ := List.mem_map.mp ha
  obtain ⟨hw, hb, hba⟩ := h r hr
  exact ⟨Rat.le_trans hb hba, Rat.mul_nonneg hw (hs r hr)⟩

theorem high_valid (xs : List Sample) (h : Valid xs) : SignedSupport.Valid (high xs) :=
  atoms_valid xs h highShare (fun r hr => (share_bounds r (h r hr).2.1 (h r hr).2.2).1)

theorem low_valid (xs : List Sample) (h : Valid xs) : SignedSupport.Valid (low xs) :=
  atoms_valid xs h lowShare (fun r hr => (share_bounds r (h r hr).2.1 (h r hr).2.2).2.2.1)

/-- Conservation holds for every integrand vanishing at zero. -/
theorem integral_split (xs : List Sample) (h : Valid xs) (f : Rat → Rat) (h0 : f 0 = 0) :
    SignedSupport.integral (high xs) f + SignedSupport.integral (low xs) f =
      SignedSupport.integral (whole xs) f := by
  simp only [high, low, whole, integral_lift, Rat.one_mul]
  rw [← expect_add]
  apply expect_congr
  intro r hr
  rw [← Rat.add_mul, shares_sum]
  by_cases ha : 0 < r.total
  · simp [SignedSupport.indicator, ha, Rat.one_mul]
  · have haz : r.total = 0 :=
      Rat.le_antisymm (Rat.not_lt.mp ha) (Rat.le_trans (h r hr).2.1 (h r hr).2.2)
    rw [haz, h0, Rat.mul_zero]

theorem support_split (xs : List Sample) (h : Valid xs) :
    SignedSupport.support (high xs) + SignedSupport.support (low xs) =
      SignedSupport.support (whole xs) :=
  integral_split xs h SignedSupport.indicator (by decide)

theorem support_shares (xs : List Sample) :
    SignedSupport.support (high xs) = expect xs highShare ∧
      SignedSupport.support (low xs) = expect xs lowShare := by
  simp only [SignedSupport.support, high, low, integral_lift]
  constructor
  · apply expect_congr
    intro r _
    by_cases h : 0 < r.total <;> simp [highShare, SignedSupport.indicator, h, Rat.mul_one, Rat.mul_zero]
  · apply expect_congr
    intro r _
    by_cases h : 0 < r.total <;> simp [lowShare, SignedSupport.indicator, h, Rat.mul_one, Rat.mul_zero]

theorem moment_split (xs : List Sample) (h : Valid xs) (k : Nat) :
    SignedSupport.moment (high xs) (k + 1) + SignedSupport.moment (low xs) (k + 1) =
      SignedSupport.moment (whole xs) (k + 1) :=
  integral_split xs h (fun x => x ^ (k + 1)) (by
    change (0 : Rat) ^ (k + 1) = 0
    rw [Rat.pow_succ, Rat.mul_zero])

theorem moment_whole (xs : List Sample) (k : Nat) :
    SignedSupport.moment (whole xs) k = expect xs (fun r => r.total ^ k) := by
  simp [SignedSupport.moment, whole, integral_lift, Rat.one_mul]

theorem shares_mul_power (r : Sample) (hb : 0 ≤ r.subcount) (hba : r.subcount ≤ r.total) (k : Nat) :
    highShare r * r.total ^ (k + 1) = r.subcount * r.total ^ k ∧
      lowShare r * r.total ^ (k + 1) = (r.total - r.subcount) * r.total ^ k := by
  by_cases h : 0 < r.total
  · have hH := Rat.div_mul_cancel (a := r.subcount) (Rat.ne_of_gt h)
    have hL : (1 - r.subcount / r.total) * r.total = r.total - r.subcount := by grind
    simp only [highShare, lowShare, if_pos h, Rat.pow_succ]
    constructor
    · calc
        r.subcount / r.total * (r.total ^ k * r.total) =
            (r.subcount / r.total * r.total) * r.total ^ k := by grind
        _ = _ := by rw [hH]
    · calc
        (1 - r.subcount / r.total) * (r.total ^ k * r.total) =
            ((1 - r.subcount / r.total) * r.total) * r.total ^ k := by grind
        _ = _ := by rw [hL]
  · have hz : r.total = 0 := Rat.le_antisymm (Rat.not_lt.mp h) (Rat.le_trans hb hba)
    have hbz : r.subcount = 0 := Rat.le_antisymm (hz ▸ hba) hb
    simp [highShare, lowShare, hz, hbz, Rat.zero_mul, Rat.sub_eq_add_neg]
    grind

/-- At degree k+1, the two original label counts contribute against A^k. -/
theorem moments_exact (xs : List Sample) (h : Valid xs) (k : Nat) :
    SignedSupport.moment (high xs) (k + 1) = expect xs (fun r => r.subcount * r.total ^ k) ∧
      SignedSupport.moment (low xs) (k + 1) =
        expect xs (fun r => (r.total - r.subcount) * r.total ^ k) := by
  simp only [SignedSupport.moment, high, low, integral_lift]
  constructor
  · exact expect_congr xs (fun r hr => (shares_mul_power r (h r hr).2.1 (h r hr).2.2 k).1)
  · exact expect_congr xs (fun r hr => (shares_mul_power r (h r hr).2.1 (h r hr).2.2 k).2)

theorem first_moments (xs : List Sample) (h : Valid xs) :
    SignedSupport.moment (high xs) 1 = expect xs (fun r => r.subcount) ∧
      SignedSupport.moment (low xs) 1 = expect xs (fun r => r.total - r.subcount) := by
  simpa only [Rat.pow_zero, Rat.mul_one] using moments_exact xs h 0

theorem second_moments (xs : List Sample) (h : Valid xs) :
    SignedSupport.moment (high xs) 2 = expect xs (fun r => r.total * r.subcount) ∧
      SignedSupport.moment (low xs) 2 = expect xs (fun r => r.total * (r.total - r.subcount)) := by
  simpa only [Rat.pow_one, Rat.mul_comm] using moments_exact xs h 1

theorem third_moments (xs : List Sample) (h : Valid xs) :
    SignedSupport.moment (high xs) 3 = expect xs (fun r => r.total ^ 2 * r.subcount) ∧
      SignedSupport.moment (low xs) 3 = expect xs (fun r => r.total ^ 2 * (r.total - r.subcount)) := by
  simpa only [Rat.mul_comm] using moments_exact xs h 2

end MixedLabel
