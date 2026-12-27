module

public import A303656lean.PeriodOrder
public import A303656lean.OutputExample

@[expose] public noncomputable section

namespace AC.Small

open Local Limit Romanoff Finset

theorem axis_test :
    axis 25 5 = 1 ∧ axis 120 5 = 2 ∧
    powerAt 120 5 0 = powerAt 120 5 2 ∧ powerAt 120 5 0 ≠ powerAt 120 5 1 := by
  have he : axis 25 5 = 1 := by
    rw [show 25 = 5^2 by decide,axis_pow (by decide) (by decide),termPeriod,
      ite_eq_left (dvd_refl 5)]
  rw [period_iff,Ne,period_iff]
  have h : axis (120:ℕ+).val 5 = 2 := periods120.2
  rw [h,he,periods120.2]
  decide

theorem series_test :
    (∑ d ∈ ({25,120} : Finset ℕ), term5 d) = 53/1200 ∧
    53/1200 ≤ ∑' d, term5 d ∧
    1/(25:ℝ) + 1/120 ≤ 150 ∧
    120 ∣ 5^120 * aux 2 := by
  have he : (∑ d ∈ ({25,120} : Finset ℕ), term5 d) = 53/1200 := by
    rw [sum_insert (by decide),sum_singleton,term5,term5,axis_test.1,periods120.2]
    norm_num
  refine ⟨he,he ▸ finite_le {25,120},?_,covers (by decide) le_rfl periods120.2.le⟩
  have hs : ∀ d ∈ ({25,120} : Finset ℕ), d ≠ 0 ∧ axis d 5 ≤ 2^(0+1) := by
    intro d hd
    simp only [mem_insert,mem_singleton] at hd
    rcases hd with rfl|rfl
    · rw [axis_test.1]; decide
    rw [periods120.2]; decide
  have hb := horizon _ 0 hs
  rw [sum_insert (by decide),sum_singleton] at hb
  norm_num at hb ⊢

end AC.Small
