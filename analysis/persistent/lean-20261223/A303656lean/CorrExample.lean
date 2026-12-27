module

public import A303656lean.CorrRange

/-! Exact checks for the coefficient, the origin convention, and the
inclusive integer endpoints of Lane V. -/

@[expose] public noncomputable section

namespace AC.Small

open Corr Real Finset Limit Window

theorem coeff_two_power (j : ℕ) :
    coeff (2^j) = 8 * |(2:ℝ)^(j+1)-3| / 2^j := by
  rw [coeff,Nat.factorization_pow_self Nat.prime_two,Nat.div_self (by positivity),
    sigma,Nat.divisors_one,sum_singleton,Nat.cast_one,mul_one,Nat.cast_pow,Nat.cast_ofNat]

theorem parity_factor : coeff 1 = 8 ∧ coeff 2 = 4 ∧ coeff 4 = 10 ∧ coeff 8 = 13 ∧
    coeff 3 = 32/3 := by
  have h₀ := coeff_two_power 0
  have h₁ := coeff_two_power 1
  have h₂ := coeff_two_power 2
  have h₃ := coeff_two_power 3
  norm_num at h₀ h₁ h₂ h₃
  refine ⟨h₀,h₁,h₂,h₃,?_⟩
  rw [coeff,Nat.factorization_eq_zero_of_not_dvd (by decide : ¬2 ∣ 3),pow_zero,Nat.div_one,
    sigma,Nat.prime_three.divisors,sum_insert (by decide),sum_singleton]
  norm_num

theorem S_nat (x m : ℕ) :
    S x m = ↑(∑ i ∈ range (x+1), r2 i * r2 (i+m)) := by
  simp only [S,Nat.cast_sum,Nat.cast_mul]

theorem correlation_one :
    S 1 1 = 20 ∧ Corr.E 1 1 = 12 ∧
    (1:ℝ)^(-(1/96:ℝ))*|Corr.E 1 1| ≤ 16 * branches 1 1 ∧
    branches 1 1 ≤ (1:ℝ)^(71/96:ℝ) := by
  have hs : S 1 1 = 20 := by
    rw [S_nat,show (∑ i ∈ range (1+1), r2 i * r2 (i+1)) = 20 by decide]
    norm_num
  have he : Corr.E 1 1 = 12 := by norm_num [Corr.E,hs,parity_factor.1]
  refine ⟨hs,he,?_,branches_le le_rfl le_rfl⟩
  norm_num [he,branches]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem endpoints8 :
    S 3 2 = 20 ∧ S 12 2 = 52 ∧ Corr.E 3 2 = 8 ∧ Corr.E 12 2 = 4 ∧
    corr 8 4 2 = 4 ∧ corr 8 2 4 = 4 ∧
    corr 8 4 2 - Corr.scale 8 * coeff 2 = -1/2 := by
  have hu : S 3 2 = 20 := by
    rw [S_nat,show (∑ i ∈ range (3+1), r2 i * r2 (i+2)) = 20 by decide]
    norm_num
  have hv : S 12 2 = 52 := by
    rw [S_nat,show (∑ i ∈ range (12+1), r2 i * r2 (i+2)) = 52 by decide]
    norm_num
  have h : corr 8 4 2 = 4 := by
    rw [corr_prefix (by decide) (by decide)]
    norm_num [hv,hu]
  rw [corr_comm 8 2 4]
  norm_num [Corr.E,hu,hv,h,Corr.scale,parity_factor.2.1]

end AC.Small
