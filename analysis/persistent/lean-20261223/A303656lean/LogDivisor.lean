module

public import A303656lean.Eventual
public import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! A finite bound for the logarithmic moment of the reciprocal-divisor measure. Stripping one p from a divisor is injective on the multiples of p. -/

@[expose] public noncomputable section

namespace AC.Romanoff

open Filter Topology
open scoped Classical

open Finset Real

def weight (N : ℕ) : ℝ := ∑ d ∈ N.divisors, 1/(d:ℝ)
def valuation (N p : ℕ) : ℝ := ∑ d ∈ N.divisors, (d.factorization p : ℝ)/d
def primeWeight (N : ℕ) : ℝ := ∑ p ∈ N.primeFactors, log p / p

theorem weight_nn (N : ℕ) : 0 ≤ weight N := sum_nonneg fun _ _ => by positivity

theorem primeWeight_nn (N : ℕ) : 0 ≤ primeWeight N :=
  sum_nonneg fun p _ => div_nonneg (log_natCast_nonneg p) (Nat.cast_nonneg _)

theorem strip_prime (N : ℕ) {p : ℕ} (hp : p.Prime) :
    p * valuation N p ≤ weight N + valuation N p := by
  let s := N.divisors.filter fun d => p ∣ d
  let g (x : ℕ) : ℝ := 1/(x:ℝ) + (x.factorization p:ℝ)/x
  have hs : s.image (· / p) ⊆ N.divisors := by
    intro x hx
    obtain ⟨d,hd,rfl⟩ := mem_image.mp hx
    obtain ⟨hd,he⟩ := mem_filter.mp hd
    exact Nat.mem_divisors.mpr ⟨(Nat.div_dvd_of_dvd he).trans (Nat.dvd_of_mem_divisors hd),
      (Nat.mem_divisors.mp hd).2⟩
  have hi : Set.InjOn (· / p) (s : Set ℕ) := by
    intro a ha b hb he
    exact (Nat.mul_div_cancel' (mem_filter.mp ha).2).symm.trans
      ((congrArg (p * ·) he).trans (Nat.mul_div_cancel' (mem_filter.mp hb).2))
  have he : valuation N p = ∑ d ∈ s, (d.factorization p : ℝ)/d := by
    symm
    apply sum_subset (filter_subset ..)
    intro d hd hn
    rw [Nat.factorization_eq_zero_of_not_dvd (fun h => hn (mem_filter.mpr ⟨hd,h⟩)),
      Nat.cast_zero,zero_div]
  have ht : ∑ x ∈ s.image (· / p), g x ≤ ∑ x ∈ N.divisors, g x :=
    sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by unfold g; positivity)
  rw [sum_image hi] at ht
  change (∑ d ∈ s, g (d/p)) ≤ ∑ x ∈ N.divisors, (1/(x:ℝ) + (x.factorization p:ℝ)/x) at ht
  rw [sum_add_distrib (s := N.divisors)] at ht
  refine le_trans ?_ ht
  rw [he,mul_sum]
  apply le_of_eq
  apply sum_congr rfl
  intro d hd
  obtain ⟨hd,he⟩ := mem_filter.mp hd
  obtain ⟨x,rfl⟩ := he
  have hx : x ≠ 0 := right_ne_zero_of_mul (Nat.pos_of_mem_divisors hd).ne'
  have hp' : (p:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hp.ne_zero
  unfold g
  rw [Nat.mul_div_cancel_left _ hp.pos,Nat.factorization_mul hp.ne_zero hx,add_apply,
    hp.factorization_self,Nat.cast_add,Nat.cast_one,Nat.cast_mul]
  field_simp

theorem valuation_le (N : ℕ) {p : ℕ} (hp : p.Prime) :
    valuation N p ≤ 2 * weight N / p := by
  have h₁ : 2 ≤ (p:ℝ) := by exact_mod_cast hp.two_le
  have h₂ : 0 ≤ valuation N p := sum_nonneg fun _ _ => by positivity
  rw [le_div_iff₀ (by linarith : 0 < (p:ℝ))]
  nlinarith [strip_prime N hp]

theorem log_split {N d : ℕ} (hd : d ∈ N.divisors) :
    log d = ∑ p ∈ N.primeFactors, (d.factorization p:ℝ) * log p := by
  have h₀ := (Nat.pos_of_mem_divisors hd).ne'
  have hs := Nat.primeFactors_mono (Nat.dvd_of_mem_divisors hd) (Nat.mem_divisors.mp hd).2
  have ht : ∏ p ∈ N.primeFactors, p^d.factorization p = d := by
    refine (prod_subset hs ?_).symm.trans (Nat.prod_primeFactors_pow_factorization h₀).symm
    intro p hp hn
    have hd' : ¬p ∣ d := fun h =>
      hn (Nat.mem_primeFactors.mpr ⟨Nat.prime_of_mem_primeFactors hp,h,h₀⟩)
    rw [Nat.factorization_eq_zero_of_not_dvd hd',pow_zero]
  have hv : (∏ p ∈ N.primeFactors, (p:ℝ)^d.factorization p) = d := by exact_mod_cast ht
  calc
    _ = log (∏ p ∈ N.primeFactors, (p:ℝ)^d.factorization p) := congrArg log hv.symm
    _ = _ := by
      rw [log_prod (fun p hp => pow_ne_zero _ (Nat.cast_ne_zero.mpr
        (Nat.prime_of_mem_primeFactors hp).ne_zero))]
      simp_rw [log_pow]

theorem log_weight (N : ℕ) :
    ∑ d ∈ N.divisors, log d / d ≤ 2 * weight N * primeWeight N := by
  have he (d : ℕ) (hd : d ∈ N.divisors) :
      log d / d = ∑ p ∈ N.primeFactors, (d.factorization p:ℝ)/d * log p := by
    rw [log_split hd,AC.sum_div_by]
    exact sum_congr rfl fun _ _ => by ring
  rw [sum_congr rfl he,sum_comm,primeWeight,mul_sum]
  apply sum_le_sum
  intro p hp
  rw [← sum_mul]
  exact (mul_le_mul_of_nonneg_right (valuation_le N (Nat.prime_of_mem_primeFactors hp))
    (log_natCast_nonneg p)).trans_eq (by ring)

end AC.Romanoff
