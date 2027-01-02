module

public import A303656lean.BoundedPS
public import A303656lean.PSExample

/-! The endpoint u=4 inside the corrected PS range. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Tail Real

theorem ps_endpoint :
    log (exp 80) / log (exp 20) = 4 ∧
    exp (√(log (exp 80) * log (log (exp 80)))) ≤ exp 20 ∧
    7 ∈ psPrimes (exp 80) (exp 20) ∧
    ((psPrimes (exp 80) (exp 20)).card:ℝ) ≤ 7 * psMain (exp 80) (exp 20) := by
  have hu : log (exp 80) / log (exp 20) = 4 := by norm_num
  have hx : 7 ≤ exp 80 := by linarith [add_one_le_exp 80]
  have hy : 5 ≤ exp 20 := by linarith [add_one_le_exp 20]
  have hl : log 80 ≤ 5 := by
    rw [log_le_iff_le_exp (by norm_num),show (5:ℝ) = (5:ℕ)*1 by norm_num,exp_natCast_mul]
    exact le_trans (by norm_num : (80:ℝ) ≤ (5/2)^5)
      (pow_le_pow_left₀ (by norm_num) (by linarith [exp_one_gt_d9]) _)
  refine ⟨hu,?_,?_,ps_four (by linarith) (exp_le_exp.mpr (by norm_num)) hu.le⟩
  · rw [log_exp,exp_le_exp,sqrt_le_iff]
    exact ⟨by norm_num,by linarith⟩
  obtain ⟨_,hn,h⟩ := mem_filter.mp ps_seven.2.1
  exact mem_filter.mpr ⟨Nat.mem_primesLE.mpr ⟨Nat.le_floor (by simpa using hx),by decide⟩,
    hn,fun p hp => (h p hp).trans hy⟩

end AC.Small
