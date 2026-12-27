module

public import A303656lean.LemmaEight
public import A303656lean.PSExample

/-! Finite checks for the nonempty pieces of Lemma 8. They do not
supply the uniform published estimate used by the implication. -/

@[expose] public noncomputable section

namespace AC.Small

open Tail Local Real Finset

theorem exact31 : goodPrime 0 31 ∧ axis 31 5 = 3 ∧ 1/(31:ℝ) ≤ (4 + log 3)/3 := by
  have ha : axis 31 5 = 3 := by
    rw [axis_prime (by decide) (by decide)]
    exact (hasOrder_iff.mp (by decide : HasOrder 31 5 3)).2
  have hg : goodPrime 0 31 := ⟨by decide,by decide,by rw [ha]; exact old3⟩
  have h := exact_reciprocals (n := 0) (show 0 < 3 by decide) {31}
    (by simpa using And.intro hg ha)
  exact ⟨hg,ha,by simpa using h⟩

theorem far31 :
    exp (2*log 3) < (31:ℝ) ∧ (axis 31 5:ℝ) ≤ exp (log 3) ∧
      (∑ p ∈ ({31} : Finset ℕ), 1/(p:ℝ)) ≤ 3 := by
  have h₁ : exp (2*log 3) < (31:ℝ) := by
    rw [two_mul,exp_add,exp_log (by norm_num : (0:ℝ) < 3)]
    norm_num
  have h₂ : (axis 31 5:ℝ) ≤ exp (log 3) := by rw [exact31.2.1,exp_log (by norm_num)]; norm_num
  refine ⟨h₁,h₂,far_low (n := 0) (z := log 3) _ ?_⟩
  intro p hp
  obtain rfl := mem_singleton.mp hp
  exact ⟨exact31.1,by exact_mod_cast h₁,h₂⟩

set_option maxRecDepth 5000 in
theorem order257 : goodPrime 0 257 ∧ axis 257 5 = 256 := by
  have ha : axis 257 5 = 256 := by
    rw [axis_prime (by decide) (by decide)]
    exact (hasOrder_iff.mp (by decide : HasOrder 257 5 256)).2
  refine ⟨⟨by decide,by decide,?_⟩,ha⟩
  rw [ha,Smooth,show 256 = 2^8 by decide,Nat.primeFactors_prime_pow (by decide) Nat.prime_two]
  exact singleton_subset_iff.mpr (Precision.primes_iff.mpr ⟨by decide,by decide⟩)

theorem far257 :
    exp (4*log 5*log (log 5)) < (axis 257 5:ℝ) ∧
      (∑ p ∈ ({257} : Finset ℕ), 1/(p:ℝ)) ≤ 3648 * exp 28 := by
  have hu : log 5 ≤ 5/3 := by
    have h : (5:ℝ)^3 ≤ exp ((5:ℕ)*1) := by
      rw [exp_natCast_mul]
      exact (by norm_num : (5:ℝ)^3 ≤ (27/10)^5).trans
        (pow_le_pow_left₀ (by norm_num) (by linarith [exp_one_gt_d9] : 27/10 ≤ exp 1) 5)
    have h' := log_le_log (by norm_num : (0:ℝ) < 5^3) h
    rw [log_pow,log_exp] at h'
    norm_num at h'
    linarith
  have ht : 4*log 5*log (log 5) < 5 := by
    have hv := log_le_sub_one_of_pos (log_pos (by norm_num : (1:ℝ) < 5))
    have hf := log_five_seven.1
    nlinarith [mul_le_mul_of_nonneg_left (by linarith : log (log 5) ≤ 2/3)
      (show 0 ≤ log 5 by linarith)]
  have hp : exp (4*log 5*log (log 5)) < (axis 257 5:ℝ) := by
    rw [order257.2,Nat.cast_ofNat]
    apply (exp_lt_exp.mpr ht).trans
    rw [show (5:ℝ) = (5:ℕ)*1 by norm_num,exp_natCast_mul]
    exact lt_of_le_of_lt (pow_le_pow_left₀ (exp_pos _).le exp_one_lt_three.le _) (by norm_num)
  refine ⟨hp,far_high (n := 0) (by norm_num; linarith [log_five_seven.1]) _ ?_⟩
  intro p he
  obtain rfl := mem_singleton.mp he
  exact ⟨order257.1,by norm_num; exact hp⟩

theorem small_B :
    (∀ p ∈ ({7,31,257} : Finset ℕ), goodPrime 0 p) ∧
    (∑ p ∈ ({7,31,257} : Finset ℕ), 1/(p:ℝ)) ≤ witnessB 2 7 := by
  constructor
  · intro p hp
    simp only [mem_insert,mem_singleton] at hp
    rcases hp with rfl|rfl|rfl
    · exact ⟨by decide,by decide,orders7.2.2.2.2.1⟩
    · exact exact31.1
    · exact order257.1
  have h : 0 ≤ log (↑(anchor 7+5:ℕ)) := log_natCast_nonneg _
  simp only [witnessB,largeCharge,sum_insert (by decide : (7:ℕ) ∉ ({31,257}:Finset ℕ)),
    sum_insert (by decide : (31:ℕ) ∉ ({257}:Finset ℕ)),sum_singleton,Nat.cast_ofNat]
  linarith [exp_pos 28]

theorem band7 :
    shell (log 5) 7 = 0 ∧
    (∑ p ∈ ({7} : Finset ℕ), 1/(p:ℝ)) ≤ 768 * 2 * gap (log 5) 0 ∧
    exp (√(log (exp (exp 10 + 1)) * log (log (exp (exp 10 + 1))))) ≤ exp (exp 10) := by
  obtain ⟨h₅,h₇⟩ := log_five_seven
  have hl : 0 < log 5 := by linarith
  have he : log 5 ≤ 4 := by linarith [log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 5)]
  refine ⟨?_,band_charge (by norm_num) hl 0 _ ?_ ?_,ps_range le_rfl (by linarith) ?_⟩
  · rw [Tail.shell,Nat.cast_ofNat,Nat.floor_eq_zero]
    linarith
  · intro p hp
    obtain rfl := mem_singleton.mp hp
    norm_num [exp_log]
  · rw [card_singleton,Nat.cast_one,Nat.cast_zero,add_zero,exp_add,exp_log (by norm_num)]
    rw [← mul_div_assoc,le_div_iff₀ (by positivity)]
    nlinarith [exp_one_gt_two,mul_le_mul_of_nonneg_left exp_one_gt_two.le hl.le]
  rw [log_exp]
  linarith [exp_pos 10]

end AC.Small
