module

public import A303656lean.LogDivisor
public import Mathlib.NumberTheory.Harmonic.Bounds

/-! The reciprocal-divisor mass is controlled by the weighted prime sum. Only a polynomial in the logarithm of the order cutoff is needed here. -/

@[expose] public noncomputable section

namespace AC.Romanoff

open Filter Topology
open scoped Classical

open Finset Real

theorem harmonic_upper {s : Finset ℕ} {y : ℝ} (hy : 1 ≤ y)
    (hs : ∀ d ∈ s, 0 < d ∧ (d:ℝ) ≤ y) :
    ∑ d ∈ s, 1/(d:ℝ) ≤ 1 + log y := by
  have h := harmonic_floor_le_one_add_log y hy
  rw [harmonic_eq_sum_Icc,Rat.cast_sum] at h
  simp only [Rat.cast_inv,Rat.cast_natCast] at h
  simp only [← one_div] at h
  have hu : s ⊆ Icc 1 ⌊y⌋₊ := by
    intro d hd
    exact mem_Icc.mpr ⟨(hs d hd).1,Nat.le_floor (hs d hd).2⟩
  exact (sum_le_sum_of_subset_of_nonneg hu (fun _ _ _ => by positivity)).trans h

theorem weight_bound (N : ℕ) : weight N ≤ 10 + 8*primeWeight N := by
  let L := 4*(1 + primeWeight N)
  have hp := primeWeight_nn N
  have hL : 0 < L := by unfold L; positivity
  let s := N.divisors.filter fun d : ℕ => (d:ℝ) ≤ exp L
  let t := N.divisors.filter fun d : ℕ => ¬(d:ℝ) ≤ exp L
  have he : (∑ d ∈ s, 1/(d:ℝ)) + (∑ d ∈ t, 1/(d:ℝ)) = weight N :=
    sum_filter_add_sum_filter_not _ (fun d : ℕ => (d:ℝ) ≤ exp L) _
  have hs : ∑ d ∈ s, 1/(d:ℝ) ≤ 1+L := by
    rw [← log_exp L]
    apply harmonic_upper (one_le_exp_iff.mpr hL.le)
    exact fun d hd => ⟨Nat.pos_of_mem_divisors (mem_filter.mp hd).1,(mem_filter.mp hd).2⟩
  have ht : L * (∑ d ∈ t, 1/(d:ℝ)) ≤ 2 * weight N * primeWeight N := by
    rw [mul_sum]
    refine le_trans ?_ (log_weight N)
    refine le_trans (b := ∑ d ∈ t, log d / d) (sum_le_sum ?_)
      (sum_le_sum_of_subset_of_nonneg (filter_subset ..)
        (fun d _ _ => div_nonneg (log_natCast_nonneg d) (Nat.cast_nonneg _)))
    intro d hd
    have he' := lt_of_not_ge (mem_filter.mp hd).2
    have hl := log_le_log (exp_pos L) he'.le
    rw [log_exp] at hl
    rw [mul_one_div]
    exact div_le_div_of_nonneg_right hl (Nat.cast_nonneg _)
  have huv : (∑ d ∈ t, 1/(d:ℝ)) ≤ weight N / 2 := by
    apply le_of_mul_le_mul_left _ hL
    refine ht.trans ?_
    unfold L
    nlinarith [weight_nn N]
  unfold L at hs
  linarith

theorem sum_prime_log {N : ℕ} (hn : N ≠ 0) :
    ∑ p ∈ N.primeFactors, log p ≤ log N := by
  rw [log_split (Nat.mem_divisors.mpr ⟨dvd_refl N,hn⟩)]
  refine sum_le_sum fun p hp => le_mul_of_one_le_left (log_natCast_nonneg _) ?_
  exact_mod_cast (Nat.prime_of_mem_primeFactors hp).factorization_pos_of_dvd hn
    (Nat.dvd_of_mem_primeFactors hp)

theorem prime_weight_bound {N z : ℕ} (hn : N ≠ 0) (hz : 0 < z) :
    primeWeight N ≤ log z * (1 + log z) + log N / z := by
  have hZ : 1 ≤ (z:ℝ) := by exact_mod_cast hz
  let s := N.primeFactors.filter (· ≤ z)
  let t := N.primeFactors.filter (fun p => ¬ p ≤ z)
  unfold primeWeight
  rw [← sum_filter_add_sum_filter_not _ (· ≤ z)]
  apply add_le_add
  · have hh : ∑ p ∈ s, 1/(p:ℝ) ≤ 1 + log z :=
      harmonic_upper hZ (fun p hp => ⟨(Nat.prime_of_mem_primeFactors (mem_filter.mp hp).1).pos,
        Nat.cast_le.mpr (mem_filter.mp hp).2⟩)
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hh (log_natCast_nonneg _))
    rw [mul_sum]
    apply sum_le_sum
    intro p hp
    have hp' := (Nat.prime_of_mem_primeFactors (mem_filter.mp hp).1).pos
    rw [mul_one_div]
    exact div_le_div_of_nonneg_right (log_le_log (by positivity)
      (Nat.cast_le.mpr (mem_filter.mp hp).2)) (Nat.cast_nonneg _)
  have hh : ∑ p ∈ t, log p ≤ log N :=
    (sum_le_sum_of_subset_of_nonneg (filter_subset ..)
      (fun p _ _ => log_natCast_nonneg p)).trans (sum_prime_log hn)
  refine le_trans ?_ (div_le_div_of_nonneg_right hh (Nat.cast_nonneg _))
  rw [AC.sum_div_by]
  apply sum_le_sum
  intro p hp
  exact div_le_div_of_nonneg_left (log_natCast_nonneg p) (by positivity)
    (Nat.cast_le.mpr (le_of_not_ge (mem_filter.mp hp).2))

end AC.Romanoff
