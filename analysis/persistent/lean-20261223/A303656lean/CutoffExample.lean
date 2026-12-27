module

public import A303656lean.LemmaExample
public import Mathlib.Tactic.NormNum.Prime

/-! Check both parts of the far range at the *same* y, with actual
thresholds. No uniform analytic hypothesis is used to test this partition. -/

@[expose] public noncomputable section

namespace AC.Small

open Tail Local Real Finset

theorem log_bounds5 : 3/2 ≤ log 5 ∧ log 5 ≤ 13/8 ∧
    2/5 ≤ log (log 5) ∧ log (log 5) ≤ 1/2 := by
  have hu : exp 1 ≤ 11/4 := by linarith [exp_one_lt_d9]
  have hl : 27/10 ≤ exp 1 := by linarith [exp_one_gt_d9]
  have h₁ : 3/2 ≤ log 5 := by
    have he : exp ((3:ℕ)*1) ≤ (5:ℝ)^2 := by
      rw [exp_natCast_mul]
      exact (pow_le_pow_left₀ (exp_pos _).le hu _).trans (by norm_num)
    have h := log_le_log (exp_pos _) he
    rw [log_exp,log_pow] at h
    norm_num at h
    linarith
  have h₂ : log 5 ≤ 13/8 := by
    have he : (5:ℝ)^8 ≤ exp ((13:ℕ)*1) := by
      rw [exp_natCast_mul]
      exact (by norm_num : (5:ℝ)^8 ≤ (27/10)^13).trans
        (pow_le_pow_left₀ (by norm_num) hl _)
    have h := log_le_log (by norm_num : (0:ℝ) < 5^8) he
    rw [log_exp,log_pow] at h
    norm_num at h
    linarith
  have h₃ : 2/5 ≤ log (log 5) := by
    have he : exp ((2:ℕ)*1) ≤ (log 5)^5 := by
      rw [exp_natCast_mul]
      exact (pow_le_pow_left₀ (exp_pos _).le hu _).trans
        ((by norm_num : (11/4:ℝ)^2 ≤ (3/2)^5).trans (pow_le_pow_left₀ (by norm_num) h₁ _))
    have h := log_le_log (exp_pos _) he
    rw [log_exp,log_pow] at h
    norm_num at h
    linarith
  refine ⟨h₁,h₂,h₃,?_⟩
  have he : (log 5)^2 ≤ exp 1 := (pow_le_pow_left₀ (by linarith) h₂ _).trans
    ((by norm_num : (13/8:ℝ)^2 ≤ 27/10).trans hl)
  have h := log_le_log (pow_pos (by linarith : 0 < log 5) 2) he
  rw [log_pow,log_exp] at h
  norm_num at h
  linarith

theorem thresholds5 :
    9 ≤ exp (4*log 5*log (log 5)) ∧ exp (4*log 5*log (log 5)) < 45 ∧
    exp (2*(4*log 5*log (log 5))) < 829 := by
  obtain ⟨hl,hu,hl',hu'⟩ := log_bounds5
  let z := 4*log 5*log (log 5)
  have hlow : 1+1+2/5 ≤ z := by
    unfold z
    linarith [mul_le_mul hl hl' (by norm_num) (by linarith)]
  have hhigh : 2*(2*z) ≤ (13:ℕ)*1 := by
    unfold z
    norm_num
    linarith [mul_le_mul hu hu' (by linarith) (by norm_num)]
  have he : exp (2*z) < 829 := by
    have h := exp_le_exp.mpr hhigh
    rw [two_mul,exp_add,exp_natCast_mul] at h
    have hp := h.trans (pow_le_pow_left₀ (exp_pos _).le
      (by linarith [exp_one_lt_d9] : exp 1 ≤ 11/4) _)
    nlinarith
  refine ⟨le_trans ?_ (exp_le_exp.mpr hlow),?_,he⟩
  · rw [exp_add,exp_add]
    have h : (27/10:ℝ)^2 ≤ exp 1*exp 1 := by nlinarith [exp_one_gt_d9]
    linarith [mul_le_mul h (add_one_le_exp (2/5)) (by norm_num) (by positivity)]
  change exp z < 45
  rw [two_mul,exp_add] at he
  nlinarith

set_option maxRecDepth 8192 in
theorem orders_far5 : goodPrime 0 829 ∧ axis 829 5 = 9 ∧
    goodPrime 0 1171 ∧ axis 1171 5 = 45 := by
  have h₁ : axis 829 5 = 9 := by
    rw [axis_prime (by norm_num) (by decide)]
    exact (hasOrder_iff.mp (by decide : HasOrder 829 5 9)).2
  have h₂ : axis 1171 5 = 45 := by
    rw [axis_prime (by norm_num) (by decide)]
    exact (hasOrder_iff.mp (by decide : HasOrder 1171 5 45)).2
  have h₉ : Smooth 0 9 := by
    rw [Smooth,show 9 = 3^2 by decide,Nat.primeFactors_prime_pow (by decide) Nat.prime_three]
    exact singleton_subset_iff.mpr (Precision.primes_iff.mpr ⟨by decide,by decide⟩)
  refine ⟨⟨by norm_num,by decide,h₁.symm ▸ h₉⟩,h₁,⟨by norm_num,by decide,?_⟩,h₂⟩
  rw [h₂,Smooth,show 45 = 5*9 by decide,Nat.primeFactors_mul (by decide) (by decide),
    Nat.Prime.primeFactors (by decide : Nat.Prime 5)]
  exact union_subset (singleton_subset_iff.mpr (Precision.primes_iff.mpr ⟨by decide,by decide⟩)) h₉

theorem far5 :
    (∀ p ∈ ({829,1171} : Finset ℕ), goodPrime 0 p ∧
      exp (2*(4*log 5*log (log 5))) < p) ∧
    (∑ p ∈ ({829} : Finset ℕ), 1/(p:ℝ)) ≤ 3 ∧
    (∑ p ∈ ({1171} : Finset ℕ), 1/(p:ℝ)) ≤ 3648 * exp 28 := by
  obtain ⟨h₁,h₂,h₃⟩ := thresholds5
  obtain ⟨ha,he,hb,hf⟩ := orders_far5
  refine ⟨?_,far_low (n := 0) (z := 4*log 5*log (log 5)) _ ?_,
    far_high (n := 0) (by norm_num; linarith [log_bounds5.1]) _ ?_⟩
  · intro p hp
    simp only [mem_insert,mem_singleton] at hp
    rcases hp with rfl|rfl
    · exact ⟨ha,by norm_num; exact h₃⟩
    exact ⟨hb,by norm_num; linarith⟩
  · intro p hp
    obtain rfl := mem_singleton.mp hp
    exact ⟨ha,by norm_num; exact h₃,by rw [he]; norm_num; exact h₁⟩
  intro p hp
  obtain rfl := mem_singleton.mp hp
  exact ⟨hb,by rw [hf]; norm_num; exact h₂⟩

theorem tilt45 :
    1 < Tail.mass (log 5) 45 ∧
    (∑ p ∈ (45:ℕ).primeFactors, log p / p) ≤ 2*log 5 ∧
    tiltLog (log 5) 45 ≤ 28*log 5*Tail.mass (log 5) 45 ∧
    Tail.mass (log 5) 45 ≤ 114*exp 28*log 5 := by
  have h : ∀ p ∈ (45:ℕ).primeFactors, p ≤ 5 := by
    intro p hp
    have hh := orders_far5.2.2.1.2.2
    rw [orders_far5.2.2.2] at hh
    exact (Precision.primes_iff.mp (hh hp)).2
  refine ⟨?_,?_,?_,?_⟩
  · have hsub : ({1,3}:Finset ℕ) ⊆ (45:ℕ).divisors := by
      intro d hd
      simp only [mem_insert,mem_singleton] at hd
      rcases hd with rfl|rfl <;> exact Nat.mem_divisors.mpr ⟨by decide,by decide⟩
    refine lt_of_lt_of_le ?_ (sum_le_sum_of_subset_of_nonneg (f := tilt (log 5)) hsub
      (fun _ _ _ => tilt_nn ..))
    rw [sum_insert (by decide : (1:ℕ) ∉ ({3}:Finset ℕ)),sum_singleton]
    simp only [tilt,Nat.cast_one,log_one,zero_div,exp_zero,div_one]
    exact lt_add_of_pos_right _ (by positivity)
  · simpa using prime_log (by decide : 0 < 5) (45:ℕ).primeFactors
      (fun p hp => ⟨Nat.prime_of_mem_primeFactors hp,h p hp⟩)
  · simpa using tilt_log_le (by decide : 1 < 5) h
  simpa using mass_bound (by decide : 1 < 5) (by norm_num; linarith [log_bounds5.1]) h

end AC.Small
