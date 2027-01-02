module

public import A303656lean.PSRange
public import Mathlib.Data.Nat.Choose.Factorization

/-! The prime logarithm estimate needed in A2 Lemma 8, proved from
Legendre's formula. It applies to arbitrary finite subsets of primes. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Real Romanoff

theorem factorial_lower {p y : ℕ} (hp : p.Prime) (h : p ≤ y) :
    y ≤ 2 * y.factorial.factorization p * p := by
  have hu : y/p ≤ y.factorial.factorization p := by
    rw [Nat.factorization_factorial hp (show Nat.log p y < Nat.log p y + 2 by omega)]
    have h₁ : (1:ℕ) ∈ Ico 1 (Nat.log p y + 2) := mem_Ico.mpr ⟨le_rfl,by omega⟩
    simpa using single_le_sum (f := fun i => y / p^i) (fun _ _ => Nat.zero_le _) h₁
  have hv := Nat.mul_le_mul_right p hu
  have hw : 1 ≤ y/p := Nat.div_pos h hp.pos
  have hz := Nat.mul_le_mul_right p hw
  have he := Nat.mod_add_div y p
  rw [Nat.mul_comm p (y/p)] at he
  have hm := Nat.mod_lt y hp.pos
  rw [mul_assoc]
  omega

theorem prime_log {y : ℕ} (hy : 0 < y) (s : Finset ℕ)
    (hs : ∀ p ∈ s, p.Prime ∧ p ≤ y) : ∑ p ∈ s, log p / p ≤ 2 * log y := by
  have hsub : s ⊆ y.factorial.primeFactors := fun p hp =>
    Nat.mem_primeFactors.mpr ⟨(hs p hp).1,Nat.dvd_factorial (hs p hp).1.pos (hs p hp).2,
      Nat.factorial_ne_zero _⟩
  have hl : log (y.factorial:ℝ) ≤ (y:ℝ) * log y := by
    have h := log_le_log (Nat.cast_pos.mpr (Nat.factorial_pos y))
      (Nat.cast_le.mpr (Nat.factorial_le_pow y) : (y.factorial:ℝ) ≤ _)
    rwa [Nat.cast_pow,log_pow] at h
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr hy : (0:ℝ) < y)
  calc
    _ ≤ ∑ p ∈ s, (2:ℝ) * ((y.factorial.factorization p:ℝ) * log p) := by
      rw [mul_sum]
      apply sum_le_sum
      intro p hp
      obtain ⟨pr,hle⟩ := hs p hp
      have hh : (y:ℝ) ≤ 2 * y.factorial.factorization p * p := by
        exact_mod_cast factorial_lower pr hle
      rw [← mul_div_assoc,div_le_iff₀ (Nat.cast_pos.mpr pr.pos)]
      linarith [mul_le_mul_of_nonneg_right hh (log_natCast_nonneg p)]
    _ ≤ ∑ p ∈ y.factorial.primeFactors, (2:ℝ) * ((y.factorial.factorization p:ℝ) * log p) :=
      sum_le_sum_of_subset_of_nonneg hsub (fun p _ _ =>
        mul_nonneg (by norm_num) (mul_nonneg (Nat.cast_nonneg _) (log_natCast_nonneg _)))
    _ = 2 * log (y.factorial:ℝ) := by
      rw [← mul_sum,← log_split (Nat.mem_divisors.mpr ⟨dvd_refl _,Nat.factorial_ne_zero y⟩)]
    _ ≤ _ := by linarith

end AC.Tail
