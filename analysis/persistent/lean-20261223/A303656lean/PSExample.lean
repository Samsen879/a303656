module

public import A303656lean.PS02
public import A303656lean.TailExample

/-! Nonempty evaluations of the PS02 counting problem and its real factors. -/

@[expose] public noncomputable section

namespace AC.Small

open Tail Finset Real

theorem dickman_two :
    0 < Dickman.rho 2 ∧ Dickman.rho 2 = 1 - log 2 ∧
      4^2 * Dickman.rho (4/2) < 16 := by
  refine ⟨Dickman.pos 2,Dickman.rho_two,?_⟩
  rw [show (4:ℝ)/2 = 2 by norm_num,Dickman.rho_two]
  linarith [log_two_gt_d9]

theorem log_five_seven : 3/2 ≤ log 5 ∧ log 7 ≤ 2 := by
  have h := log_le_log (exp_pos 3) (show exp 3 ≤ 5^2 from by
    rw [show (3:ℝ) = (3:ℕ)*1 by norm_num,exp_natCast_mul]
    exact (pow_le_pow_left₀ (exp_pos 1).le exp_one_lt_d9.le 3).trans (by norm_num))
  rw [log_exp,log_pow] at h
  constructor
  · norm_num at h
    linarith
  rw [log_le_iff_le_exp (by norm_num),show (2:ℝ) = 1+1 by norm_num,exp_add]
  nlinarith [exp_one_gt_d9]

theorem ps_seven :
    exp (√(log 7 * log (log 7))) ≤ 5 ∧
    7 ∈ psPrimes 7 5 ∧ 5 ∉ psPrimes 7 5 ∧
    ((psPrimes 7 5).card:ℝ) ≤ 2 * psMain 7 5 ∧ psMain 7 5 ≤ 256 * 7 * log 5 / (log 7)^2 := by
  obtain ⟨h₅,h₇⟩ := log_five_seven
  have hl := log_pos (by norm_num : (1:ℝ) < 7)
  have hr : exp (√(log 7 * log (log 7))) ≤ 5 := by
    rw [← le_log_iff_exp_le (by norm_num),sqrt_le_iff]
    exact ⟨by linarith,by nlinarith [log_le_sub_one_of_pos hl]⟩
  have hm : 7 ∈ psPrimes 7 5 := by
    rw [show (5:ℝ) = ↑(0+5:ℕ) by norm_num,mem_ps (by norm_num)]
    exact ⟨by decide,by norm_num,by decide,orders7.2.2.2.2.1⟩
  refine ⟨hr,hm,fun h => (mem_filter.mp h).2.1 (dvd_refl _),?_,psMain_upper (by norm_num)
    (by norm_num)⟩
  let u := log 7 / log 5
  have h₅' : 0 < log 5 := by linarith
  have hu : 1 ≤ u := (one_le_div h₅').mpr (log_le_log (by norm_num) (by norm_num))
  have hu' : u ≤ 2 := (div_le_iff₀ h₅').mpr (by linarith)
  have hb : 1 ≤ 2 * (u * Dickman.rho (u/2) / log (2*u)) := by
    rw [Dickman.rho_initial (by linarith : u/2 ≤ 1),← mul_div_assoc,
      le_div_iff₀ (log_pos (by linarith : 1 < 2*u))]
    linarith [log_le_sub_one_of_pos (by linarith : 0 < 2*u)]
  have hw : (psPrimes 7 5).card ≤ Nat.primeCounting ⌊(7:ℝ)⌋₊ := by
    rw [← Nat.primesLE_card_eq_primeCounting]
    exact card_filter_le _ _
  rw [psMain,← mul_assoc]
  exact (Nat.cast_le.mpr hw).trans (le_mul_of_one_le_left (Nat.cast_nonneg _) hb)

end AC.Small
