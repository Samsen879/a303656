module

public import A303656lean.KernelComparison

/-! The two orderings of a real shift pair of difference twelve.
The small cutoff omits a positive odd divisor and the larger one keeps it. -/

@[expose] public noncomputable section

namespace AC.Small

open Corr Quad Limit Finset Real

theorem diff12 :
    gap ((2,1),0,0) = 12 ∧ kappa 12 = 5/4 ∧ coeff 12 = 40/3 ∧
    headMass 3 12 = 4/3 ∧ tailMass 1 12 = 1/3 ∧ loss 1 4 = 3/2 := by
  have h₁ : kappa 12 = 5/4 := by
    rw [kappa,show 12 = 2^2*3 by decide,Nat.factorization_mul (by decide) (by decide),
      add_apply,Nat.factorization_pow_self Nat.prime_two,
      Nat.factorization_eq_zero_of_not_dvd (by decide : ¬2 ∣ 3)]
    norm_num
  have h₂ : headMass 3 12 = 4/3 := by
    rw [headMass,show smallDiv 3 12 = {1,3} by decide]
    norm_num
  refine ⟨by decide,h₁,?_,h₂,?_,?_⟩
  · rw [coeff_eq (by decide),h₁,head_split 3,h₂,tailMass,
      show tailDiv 3 12 = ∅ by decide]
    norm_num
  · rw [tailMass,show tailDiv 1 12 = {3} by decide]
    norm_num
  norm_num [loss]

theorem compare12 :
    17/6 ≤ ∑ j ∈ range 4, price 96 12 (2^j*3) ∧
    34/3 ≤ π^2 * kernel 96 2 14 ∧
    40/3 ≤ finiteMain (modulus 1 4) ((2,1),0,0) + 16*(1/3) + 3/2 ∧
    40/3 ≤ finiteMain (modulus 1 4) ((0,0),2,1) + 16*(1/3) + 3/2 := by
  obtain ⟨hg,hk,hc,hh,ht,hl⟩ := diff12
  have h₁ := price_sum (q := 96) (m := 12) (d := 3) (a := 4) (by decide)
    (by decide) (by decide)
  have h₂ := kernel_head (q := 96) (m := 12) (Y := 3) (a := 4) (x := 2) (y := 14)
    (by decide) (by
      intro d hd
      rw [show smallDiv 3 12 = {1,3} by decide] at hd
      simp only [mem_insert,mem_singleton] at hd
      rcases hd with rfl|rfl <;> decide) (by decide)
  have h₃ := compare_gap (Y := 1) (a := 4) (by decide) (by decide) ((2,1),0,0) (by decide)
  have h₄ := compare_gap (Y := 1) (a := 4) (by decide) (by decide) ((0,0),2,1) (by decide)
  rw [hg,hc,ht,hl] at h₃
  rw [show gap ((0,0),2,1) = 12 by decide,hc,ht,hl] at h₄
  rw [hk] at h₁
  rw [hk,hh] at h₂
  exact ⟨le_trans (by norm_num) h₁,le_trans (by norm_num) h₂,h₃,h₄⟩

end AC.Small
