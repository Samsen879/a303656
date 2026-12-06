import CenteredGain
import MixedLabel

namespace MultiLabel

structure Row (ι : Type u) where
  total : Rat
  weight : Rat
  count : ι → Rat

def Valid (ids : List ι) (xs : List (Row ι)) : Prop :=
  ∀ r ∈ xs, 0 ≤ r.weight ∧ (∀ i ∈ ids, 0 ≤ r.count i) ∧
    sumOver ids r.count = r.total

/-- The original mixed-label view of a single component. -/
def project (i : ι) (r : Row ι) : MixedLabel.Sample :=
  ⟨r.total, r.count i, r.weight⟩

def share (r : Row ι) (i : ι) : Rat := MixedLabel.highShare (project i r)

def cell (xs : List (Row ι)) (i : ι) : List SignedSupport.Atom :=
  MixedLabel.high (xs.map (project i))

def whole (xs : List (Row ι)) : List SignedSupport.Atom :=
  MixedLabel.whole (xs.map (fun r => ⟨r.total, 0, r.weight⟩))

theorem count_le_total (ids : List ι) (r : Row ι) (hn : ∀ i ∈ ids, 0 ≤ r.count i)
    (hs : sumOver ids r.count = r.total) (i : ι) (hi : i ∈ ids) : r.count i ≤ r.total := by
  rw [← hs]
  exact le_sum_of_mem ids r.count hn i hi

theorem project_valid (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) : MixedLabel.Valid (xs.map (project i)) := by
  intro s hs
  obtain ⟨r, hr, rfl⟩ := List.mem_map.mp hs
  obtain ⟨hw, hn, hsum⟩ := h r hr
  exact ⟨hw, hn i hi, count_le_total ids r hn hsum i hi⟩

theorem cell_valid (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) : SignedSupport.Valid (cell xs i) :=
  MixedLabel.high_valid _ (project_valid ids xs h i hi)

theorem zero_share (r : Row ι) (i : ι) (h : r.total = 0) : share r i = 0 :=
  (MixedLabel.shares_zero (project i r) h).1

theorem shares_sum (ids : List ι) (r : Row ι) (hs : sumOver ids r.count = r.total) :
    sumOver ids (share r) = SignedSupport.indicator r.total := by
  by_cases ha : 0 < r.total
  · have eq : sumOver ids (share r) = sumOver ids (fun i => r.count i / r.total) := by
      apply sum_congr
      intro i _
      simp [share, project, MixedLabel.highShare, ha]
    rw [eq]
    simp only [Rat.div_def, sum_scale_right, hs, SignedSupport.indicator, if_pos ha]
    exact Rat.mul_inv_cancel _ (Rat.ne_of_gt ha)
  · have eq : sumOver ids (share r) = sumOver ids (fun _ => 0) := by
      apply sum_congr
      intro i _
      simp [share, project, MixedLabel.highShare, ha]
    rw [eq, sum_zero]
    simp [SignedSupport.indicator, ha]

/-- All other shares together give the original MixedLabel complement. -/
theorem complement_shares (i : ι) (ids : List ι) (r : Row ι)
    (hs : sumOver (i :: ids) r.count = r.total) :
    sumOver ids (share r) = MixedLabel.lowShare (project i r) := by
  have hm := shares_sum (i :: ids) r hs
  change MixedLabel.highShare (project i r) + sumOver ids (share r) = _ at hm
  have hl := MixedLabel.shares_sum (project i r)
  change MixedLabel.highShare (project i r) + MixedLabel.lowShare (project i r) =
    SignedSupport.indicator r.total at hl
  grind

theorem cell_integral (xs : List (Row ι)) (i : ι) (f : Rat → Rat) :
    SignedSupport.integral (cell xs i) f =
      sumOver xs (fun r => r.weight * (share r i * f r.total)) := by
  unfold cell MixedLabel.high
  rw [MixedLabel.integral_lift]
  simp only [MixedLabel.expect, sumOver, List.map_map]
  rfl

theorem whole_integral (xs : List (Row ι)) (f : Rat → Rat) :
    SignedSupport.integral (whole xs) f = sumOver xs (fun r => r.weight * f r.total) := by
  unfold whole MixedLabel.whole
  rw [MixedLabel.integral_lift]
  simp only [MixedLabel.expect, sumOver, List.map_map, Rat.one_mul]
  rfl

theorem integral_split (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (f : Rat → Rat) (h0 : f 0 = 0) :
    sumOver ids (fun i => SignedSupport.integral (cell xs i) f) =
      SignedSupport.integral (whole xs) f := by
  simp only [cell_integral, whole_integral]
  rw [sum_swap]
  apply sum_congr
  intro r hr
  rw [sum_scale, sum_scale_right, shares_sum ids r (h r hr).2.2]
  by_cases hp : 0 < r.total
  · simp [SignedSupport.indicator, hp, Rat.one_mul]
  · have hn := sum_nonneg ids r.count (h r hr).2.1
    rw [(h r hr).2.2] at hn
    have hz := Rat.le_antisymm (Rat.not_lt.mp hp) hn
    simp [SignedSupport.indicator, hz, h0, Rat.mul_zero]

theorem support_split (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    sumOver ids (fun i => SignedSupport.support (cell xs i)) = SignedSupport.support (whole xs) :=
  integral_split ids xs h SignedSupport.indicator (by decide)

theorem moment_split (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) (k : Nat) :
    sumOver ids (fun i => SignedSupport.moment (cell xs i) (k + 1)) =
      SignedSupport.moment (whole xs) (k + 1) :=
  integral_split ids xs h (fun a => a ^ (k + 1)) (by
    change (0 : Rat) ^ (k + 1) = 0
    rw [Rat.pow_succ, Rat.mul_zero])

theorem cell_moment (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) (k : Nat) :
    SignedSupport.moment (cell xs i) (k + 1) =
      sumOver xs (fun r => r.weight * (r.count i * r.total ^ k)) := by
  rw [SignedSupport.moment, cell_integral]
  apply sum_congr
  intro r hr
  have hn := (h r hr).2.1
  have hb := count_le_total ids r hn (h r hr).2.2 i hi
  exact congrArg (r.weight * ·) (MixedLabel.shares_mul_power (project i r) (hn i hi) hb k).1

theorem first_nonneg (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) : 0 ≤ SignedSupport.moment (cell xs i) 1 := by
  rw [cell_moment ids xs h i hi 0]
  simp only [Rat.pow_zero, Rat.mul_one]
  exact sum_nonneg xs _ (fun r hr => Rat.mul_nonneg (h r hr).1 ((h r hr).2.1 i hi))

theorem zero_first_moments (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) (h0 : SignedSupport.moment (cell xs i) 1 = 0) (k : Nat) :
    SignedSupport.moment (cell xs i) (k + 1) = 0 := by
  rw [cell_moment ids xs h i hi 0] at h0
  simp only [Rat.pow_zero, Rat.mul_one] at h0
  rw [cell_moment ids xs h i hi k]
  calc
    _ = sumOver xs (fun _ => 0) := by
      apply sum_congr
      intro r hr
      have hzero := term_eq_zero xs (fun r => r.weight * r.count i)
        (fun r hr => Rat.mul_nonneg (h r hr).1 ((h r hr).2.1 i hi)) h0 r hr
      change r.weight * r.count i = 0 at hzero
      rw [← Rat.mul_assoc, hzero, Rat.zero_mul]
    _ = 0 := sum_zero xs

end MultiLabel
