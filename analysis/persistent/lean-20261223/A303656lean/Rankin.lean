module

public import A303656lean.Tilt

/-! Finite smooth-order sums in the last part of A2 Lemma 8. A first
logarithmic moment controls the mass beyond the auxiliary cutoff. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Real Romanoff
open scoped Classical

theorem mass_bound {N y : ℕ} (hy : 1 < y) (hL : 1 ≤ log y)
    (hs : ∀ p ∈ N.primeFactors, p ≤ y) :
    mass (log y) N ≤ 114 * exp 28 * log y := by
  let L := log y
  have hl : 0 < L := zero_lt_one.trans_le hL
  let s := N.divisors.filter fun d : ℕ => log d ≤ 56*L
  let t := N.divisors.filter fun d : ℕ => ¬log d ≤ 56*L
  have he : (∑ d ∈ s, tilt L d) + (∑ d ∈ t, tilt L d) = mass L N :=
    sum_filter_add_sum_filter_not _ (fun d : ℕ => log d ≤ 56*L) _
  have ha : ∑ d ∈ s, tilt L d ≤ exp 28 * (1+56*L) := by
    have hh : ∑ d ∈ s, 1/(d:ℝ) ≤ 1+56*L := by
      rw [← log_exp (56*L)]
      apply harmonic_upper (one_le_exp_iff.mpr (by positivity))
      intro d hd
      have hp := Nat.pos_of_mem_divisors (mem_filter.mp hd).1
      exact ⟨hp,(log_le_iff_le_exp (Nat.cast_pos.mpr hp)).mp (mem_filter.mp hd).2⟩
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hh (exp_pos _).le)
    rw [mul_sum]
    apply sum_le_sum
    intro d hd
    rw [tilt,mul_one_div]
    exact div_le_div_of_nonneg_right (exp_le_exp.mpr
      ((div_le_iff₀ (by positivity)).mpr (by linarith [(mem_filter.mp hd).2]))) (Nat.cast_nonneg _)
  have hb : 56*L * (∑ d ∈ t, tilt L d) ≤ 28*L * mass L N := by
    rw [mul_sum]
    refine le_trans ?_ (tilt_log_le hy hs)
    refine le_trans (b := ∑ d ∈ t, log d * tilt L d)
      (sum_le_sum (fun d hd => mul_le_mul_of_nonneg_right
        (le_of_not_ge (mem_filter.mp hd).2) (tilt_nn _ _))) ?_
    exact sum_le_sum_of_subset_of_nonneg (filter_subset ..)
      (fun d _ _ => mul_nonneg (log_natCast_nonneg d) (tilt_nn ..))
  have hc : 2 * (∑ d ∈ t, tilt L d) ≤ mass L N := by
    apply le_of_mul_le_mul_left _ (show 0 < 28*L by positivity)
    linarith
  change mass L N ≤ 114 * exp 28 * L
  change 1 ≤ L at hL
  linarith [mul_le_mul_of_nonneg_left hL (exp_pos 28).le]

theorem rankin_term {L : ℝ} (hL : 0 < L) {d : ℕ}
    (hd : exp (4*L*log L) < d) :
    L^2 * ((4 + log d)/d) ≤ 4 * tilt L d + log d * tilt L d := by
  have hd' : 0 < (d:ℝ) := (exp_pos _).trans hd
  have hu : 2 * log L ≤ log d / (2*L) := by
    rw [le_div_iff₀ (by positivity)]
    linarith [(le_log_iff_exp_le hd').mpr hd.le]
  have he := exp_le_exp.mpr hu
  rw [two_mul,exp_add,exp_log hL,← sq] at he
  calc
    _ = L^2 / d * (4 + log d) := by ring
    _ ≤ tilt L d * (4 + log d) := mul_le_mul_of_nonneg_right
      (div_le_div_of_nonneg_right he hd'.le) (by linarith [log_natCast_nonneg d])
    _ = _ := by ring

theorem smooth_rankin {y : ℕ} (hy : 1 < y) (hL : 1 ≤ log y) (s : Finset ℕ)
    (hs : ∀ d ∈ s, exp (4*log y*log (log y)) < d ∧ ∀ p ∈ d.primeFactors, p ≤ y) :
    ∑ d ∈ s, (4 + log d)/d ≤ 3648 * exp 28 := by
  let L := log y
  have hl : 0 < L := zero_lt_one.trans_le hL
  let N := ∏ d ∈ s, d
  have hn : N ≠ 0 := prod_ne_zero_iff.mpr fun d hd =>
    Nat.ne_of_gt (Nat.cast_pos.mp ((exp_pos _).trans (hs d hd).1))
  have hv : s ⊆ N.divisors := fun d hd =>
    Nat.mem_divisors.mpr ⟨dvd_prod_of_mem (fun i => i) hd,hn⟩
  have hp : ∀ p ∈ N.primeFactors, p ≤ y := by
    intro p he
    obtain ⟨pr,hd,_⟩ := Nat.mem_primeFactors.mp he
    rw [show N = ∏ d ∈ s, d by rfl,pr.prime.dvd_finsetProd_iff] at hd
    obtain ⟨d,hd,he⟩ := hd
    exact (hs d hd).2 p (Nat.mem_primeFactors.mpr
      ⟨pr,he,(Nat.pos_of_mem_divisors (hv hd)).ne'⟩)
  apply le_of_mul_le_mul_left _ (show 0 < L^2 by positivity)
  rw [mul_sum]
  calc
    _ ≤ ∑ d ∈ s, (4 * tilt L d + log d * tilt L d) :=
      sum_le_sum fun d hd => rankin_term hl (hs d hd).1
    _ ≤ ∑ d ∈ N.divisors, (4 * tilt L d + log d * tilt L d) :=
      sum_le_sum_of_subset_of_nonneg hv fun d _ _ =>
        add_nonneg (mul_nonneg (by norm_num) (tilt_nn ..))
          (mul_nonneg (log_natCast_nonneg d) (tilt_nn ..))
    _ = 4 * mass L N + tiltLog L N := by rw [sum_add_distrib,← mul_sum]; rfl
    _ ≤ 32 * L * mass L N := by
      have h := tilt_log_le hy hp
      change tiltLog L N ≤ 28*L * mass L N at h
      change 1 ≤ L at hL
      nlinarith [mass_nn L N]
    _ ≤ 32 * L * (114 * exp 28 * L) :=
      mul_le_mul_of_nonneg_left (mass_bound hy hL hp) (by positivity)
    _ = _ := by ring

end AC.Tail
