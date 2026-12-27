module

public import A303656lean.PS02

/-! Bounded-parameter step in the correction to Pomerance–Shparlinski
Theorem 3, lines 54–57. The bound here holds at every real x ≥ y ≥ 2. -/

@[expose] public noncomputable section

namespace AC.Tail

open Real Finset

theorem ps_trivial (x y : ℝ) :
    (psPrimes x y).card ≤ Nat.primeCounting ⌊x⌋₊ := by
  rw [← Nat.primesLE_card_eq_primeCounting]
  exact card_filter_le _ _

theorem ps_bounded {x y U : ℝ} (hy : 1 < y) (hxy : y ≤ x)
    (hu : log x / log y ≤ U) :
    ((psPrimes x y).card:ℝ) ≤ 2 / Dickman.rho (U/2) * psMain x y := by
  let u := log x / log y
  have h₁ : 1 ≤ u := (one_le_div (log_pos hy)).mpr (log_le_log (zero_lt_one.trans hy) hxy)
  have h₂ := Dickman.decreasing (show u/2 ≤ U/2 by unfold u; linarith)
  have hr := Dickman.pos (U/2)
  have hlog := log_pos (show 1 < 2*u by linarith)
  have hb : 1 ≤ 2 / Dickman.rho (U/2) * (u * Dickman.rho (u/2) / log (2*u)) := by
    rw [div_mul_div_comm,le_div_iff₀ (mul_pos hr hlog),one_mul]
    nlinarith [mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (by linarith : 0 < 2*u)) hr.le]
  rw [psMain,← mul_assoc]
  exact (Nat.cast_le.mpr (ps_trivial x y)).trans (le_mul_of_one_le_left (Nat.cast_nonneg _) hb)

theorem ps_four {x y : ℝ} (hy : 1 < y) (hxy : y ≤ x) (hu : log x / log y ≤ 4) :
    ((psPrimes x y).card:ℝ) ≤ 7 * psMain x y := by
  have h := ps_bounded hy hxy hu
  have hb : 2 / Dickman.rho (4/2) ≤ 7 := by
    rw [div_le_iff₀ (Dickman.pos _),show (4:ℝ)/2 = 2 by norm_num,Dickman.rho_two]
    linarith [log_two_lt_d9]
  refine h.trans (mul_le_mul_of_nonneg_right hb ?_)
  have hl := log_pos hy
  have hp : 1 ≤ log x / log y := (one_le_div hl).mpr (log_le_log (zero_lt_one.trans hy) hxy)
  have hh := log_pos (by linarith : 1 < 2 * (log x / log y))
  unfold psMain
  exact mul_nonneg (div_nonneg (mul_nonneg (by linarith) (Dickman.pos _).le) hh.le)
    (Nat.cast_nonneg _)

end AC.Tail
