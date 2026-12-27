module

public import A303656lean.Rough

/-! An Euler-product upper bound in finite form. Removing an entire
p-primary component costs at most exp(2/p), including repeated powers. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Grid Finset

open Limit Precision Quad Romanoff
open scoped Classical

open Real

variable {N p T : ℕ}

theorem strip (N : ℕ) (hp : p.Prime) :
    p * (∑ d ∈ N.divisors with p ∣ d, 1/(d:ℝ)) ≤ weight N := by
  let s := N.divisors.filter (fun d => p ∣ d)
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
  have ht : (∑ x ∈ s.image (· / p), 1/(x:ℝ)) ≤ weight N :=
    sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)
  rw [sum_image hi] at ht
  refine le_trans ?_ ht
  rw [mul_sum]
  apply le_of_eq
  apply sum_congr rfl
  intro d hd
  obtain ⟨hd,he⟩ := mem_filter.mp hd
  obtain ⟨x,rfl⟩ := he
  have hn : (p:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hp.ne_zero
  rw [Nat.mul_div_cancel_left _ hp.pos,Nat.cast_mul,mul_one_div,mul_comm (p:ℝ) (x:ℝ)]
  field_simp

theorem weight_drop (hn : N ≠ 0) (hp : p.Prime) :
    weight N ≤ exp (2/p) * weight (ordCompl[p] N) := by
  let s := N.divisors.filter fun d => ¬p ∣ d
  have hs : s ⊆ (ordCompl[p] N).divisors := by
    intro d hd
    obtain ⟨hd,he⟩ := mem_filter.mp hd
    refine Nat.mem_divisors.mpr ⟨?_,(Nat.ordCompl_pos p hn).ne'⟩
    apply ((hp.coprime_iff_not_dvd.mpr he).symm.pow_right (N.factorization p)).dvd_of_dvd_mul_left
    rw [Nat.ordProj_mul_ordCompl_eq_self]
    exact Nat.dvd_of_mem_divisors hd
  have h₁ : (∑ d ∈ s, 1/(d:ℝ)) ≤ weight (ordCompl[p] N) :=
    sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)
  have h₂ : (∑ d ∈ N.divisors with p ∣ d, 1/(d:ℝ)) + (∑ d ∈ s, 1/(d:ℝ)) = weight N :=
    sum_filter_add_sum_filter_not _ _ _
  have h₃ : 2 ≤ (p:ℝ) := by exact_mod_cast hp.two_le
  have h₄ : (p:ℝ)*weight N - weight N ≤ p*weight (ordCompl[p] N) := by
    rw [← h₂]
    linarith [strip N hp,mul_le_mul_of_nonneg_left h₁ (Nat.cast_nonneg p : (0:ℝ) ≤ p)]
  have hh : weight N ≤ 2 * weight (ordCompl[p] N) := by
    apply le_of_mul_le_mul_left _ (by linarith : 0 < (p:ℝ)-1)
    nlinarith [weight_nn (ordCompl[p] N)]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (add_one_le_exp (2/(p:ℝ))) (weight_nn _))
  rw [add_mul,one_mul,div_mul_eq_mul_div,← sub_le_iff_le_add,le_div_iff₀ (by linarith)]
  linarith

end AC.Tail
