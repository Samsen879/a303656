module

public import A303656lean.Box64
public import A303656lean.CorrExample
public import A303656lean.TieExample
public import A303656lean.ProfiniteExample

/-! Exact finite data for the main-term comparison, off-diagonal error
and unconditional mixed-moment lower bound. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Limit Window Corr Filter Topology Real

theorem box64 : box 64 = {(0,0),(1,0)} := by decide

theorem mean64 : mainAvg 64 = 2 ∧ tieMass 64 = 15 ∧ Corr.moment 64 (box 64) = 133/8 := by
  have he : ties 64 = {((0,0),(0,0)),((1,0),(1,0))} := by decide
  have h₁ : shift (0,0) = 2 := by decide
  have h₂ : shift (1,0) = 4 := by decide
  have h₃ : coeff 0 = 0 := by simp [coeff]
  have h₄ : corr 64 2 4 = 13/4 := (corr_comm ..).trans corr64_off
  refine ⟨?_,?_,?_⟩
  · rw [mainAvg,mean_box,pairBox,sum_product,box64]
    norm_num [gap,h₁,h₂,Nat.dist,h₃,parity_factor.2.1]
  · rw [tieMass,he,box64]
    norm_num [Corr.value,h₁,h₂,corr64_ties]
  rw [moment_eq,sum_product,box64]
  norm_num [Corr.value,h₁,h₂,corr64_off,h₄]
  linarith [corr64_ties]

theorem avg64 :
    (∀ z ∈ unequal 64, |Corr.value 64 z - Corr.scale 64 * coeff (gap z)| ≤ 13/16) ∧
    |Corr.moment 64 (box 64) - Corr.scale 64 * mainAvg 64| ≤ tieMass 64 + 13/16 ∧
    empirical (fun n => (W n)^2) 64 ≤
      2*(133/8) + 2*Corr.moment 64 (strip 64) := by
  have h : ∀ z ∈ unequal 64, |Corr.value 64 z - Corr.scale 64 * coeff (gap z)| ≤ 13/16 := by
    rw [show unequal 64 = {((1,0),(0,0)),((0,0),(1,0))} by decide]
    intro z hz
    simp only [mem_insert,mem_singleton] at hz
    have h₄ : corr 64 2 4 = 13/4 := (corr_comm ..).trans corr64_off
    rcases hz with rfl|rfl <;>
      norm_num [Corr.value,gap,shift,Nat.dist,Corr.scale,corr64_off,h₄,parity_factor.2.1]
  refine ⟨h,avg_error (by decide) (by norm_num) h,?_⟩
  have hh := weighted_bound (X := 64) (by decide) (by norm_num : (0:ℝ) < 1)
  norm_num [mean64.2.2] at hh ⊢
  exact hh

theorem finite64 :
    mean (pairBox 64) (fun z => tailMass 1 (gap z)) = 0 ∧
    5/4 ≤ mean (pairBox 64) (finiteMain (modulus 1 5)) ∧
    Tendsto (fun X => mean (pairBox X) (finiteMain 120)) atTop (𝓝 (π^2 * (107/96))) := by
  have hz : mean (pairBox 64) (fun z => tailMass 1 (gap z)) = 0 := by
    rw [mean_box,pairBox,sum_product,box64]
    norm_num [tailMass,gap,shift,Nat.dist,show tailDiv 1 0 = ∅ by decide,
      show tailDiv 1 2 = ∅ by decide]
  have h := main_bound (Y := 1) (a := 5) (X := 64) (by decide) (by decide) (by decide)
  rw [hz,mean64.1,loss] at h
  have ht := finiteMain_limit 120
  rw [show second 120 = _ from profinite120.2.2.2] at ht
  norm_num at h
  exact ⟨hz,by linarith,ht⟩

theorem mixed2 :
    empirical (fun n => (W n)^2) 2 = 93/8 ∧
    2 * empirical (fun n => W n * profile 120 n) 2 -
      empirical (fun n => (profile 120 n)^2) 2 ≤ 93/8 ∧
    Tendsto (empirical (fun n => W n * profile 120 n)) atTop (𝓝 (π^2 * (107/96))) ∧
    0 < energy 1 ∧
    ∀ᶠ X in atTop, π^2 < empirical (fun n => (W n)^2) X := by
  have h₄ : W 4 = 5/2 := by
    rw [W,show totalR 4 = 5 by decide,show (domain 4).card = 2 by decide]
    norm_num
  have he : empirical (fun n => (W n)^2) 2 = 93/8 := by
    rw [empirical,show Icc (2:ℕ) (2*2) = {2,3,4} by decide]
    norm_num [W_values.2.2.1,W_values.2.2.2.1,h₄]
  have hc : π^2 < C := lt_of_lt_of_le (by nlinarith [pi_pos]) positive_on_50.2.2
  have ht := first_mixed (first_W 120)
  rw [show second 120 = _ from profinite120.2.2.2] at ht
  refine ⟨he,(mixed_lower 120 2).trans_eq he,ht,?_,W_lower hc⟩
  rw [C_eq.2,projection120.2.2.2.1]
  exact sub_pos.mpr hc

end AC.Small
