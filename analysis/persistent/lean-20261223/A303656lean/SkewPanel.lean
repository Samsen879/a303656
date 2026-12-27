module

public import A303656lean.Ratio
public import A303656lean.EqualExample

/-! Two different order ratios in one top-5 row, including the nontrivial
support S = 9. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset AC.Ratio

set_option maxRecDepth 8000 in
def p271 : IP := ⟨271,by decide⟩
def skew' : Shape := ⟨9,5,by decide,by decide⟩
def uneven : Panel := {p31,p271}
theorem ne31 : p31 ≠ p271 := by decide

theorem skew'_reduced : skew'.reduced := by decide

set_option maxRecDepth 4000 in
theorem periods271 : p271.h = 15 ∧ p271.g = 27 := by
  exact checkPeriods p271 (by decide) (by decide)

theorem skew'_data :
    p271.grid.shape = skew' ∧ p271.grid.n = 3 ∧ p271.grid.D = 135 ∧
    p271.grid.H = 27 ∧ p271.grid.top = 5 ∧ p271.grid.rest 5 = 3 ∧
    p271.grid.remD 5 = 27 ∧ (p271.grid.primary 5).H = 5 := by
  obtain ⟨hs,hn⟩ := p271.grid.shape_unique (n := 3) skew'_reduced.2.2 periods271.1 periods271.2
  have hD : p271.grid.D = 135 := by rw [shape_D,hs,hn]; rfl
  have hp : Nat.Prime 5 := by decide
  have h₃ : Nat.Prime 3 := by decide
  have hr : p271.grid.remD 5 = 27 := by
    rw [remD_eq,hD]
    exact Nat.ordCompl_pow_mul_of_not_dvd 1 hp (by decide : ¬5 ∣ 27)
  refine ⟨hs,hn,hD,by rw [shape_H,hs,hn]; rfl,?_,?_,hr,?_⟩
  · rw [top_largest,hD,show 135 = 5^1 * 27 by decide,largest_pow_mul hp (by decide) (by decide),
      Ratio.largest,show 27 = 3^3 by decide,Nat.primeFactors_prime_pow (by decide) h₃]
    decide
  · rw [rest,hn,Nat.factorization_eq_zero_of_not_dvd (by decide : ¬5 ∣ 3)]
    rfl
  · apply Nat.mul_right_cancel (by decide : 0 < 27)
    rw [← hr,D_decompose _ hp,hD,hr]

theorem skew_low :
    skew.alpha 5 = 1 ∧ skew.beta 5 = 1 ∧ skew'.alpha 5 = 9 ∧ skew'.beta 5 = 1 ∧
    joint skew skew' 5 = 9 := by
  have h₁ : skew.alpha 5 = 1 := by simp [skew,Shape.alpha]
  have h₂ : skew.beta 5 = 1 := by
    simp [skew,Shape.beta,(by decide : Nat.Prime 5).factorization_self]
  have h₃ : skew'.alpha 5 = 9 := by
    simp [skew',Shape.alpha,Nat.factorization_eq_zero_of_not_dvd (by decide : ¬5 ∣ 9)]
  have h₄ : skew'.beta 5 = 1 := h₂
  exact ⟨h₁,h₂,h₃,h₄,by rw [joint,Shape.ablow,Shape.ablow,h₁,h₂,h₃,h₄]⟩

theorem skew_Gamma : Gamma skew skew' 5 3 3 = 9/4 := by
  obtain ⟨h₁,h₂,h₃,h₄,_⟩ := skew_low
  rw [Gamma,minGcd,Shape.ablow,Shape.ablow,h₁,h₂,h₃,h₄]
  norm_num [leftCoef,rightCoef,skew,skew',Shape.t,threeI,min_def]

theorem skew_cross :
    p31.grid.core p271.grid 5 = 4/405 ∧
    p31.grid.core p31.grid 5 = 4/225 ∧ p271.grid.core p271.grid 5 = 4/405 := by
  obtain ⟨hs,hn,_,_,_,hx,hr⟩ := shape31
  obtain ⟨ht,_,_,hT,_,hy,hr',hl⟩ := skew'_data
  have hH : p31.grid.H = 15 := by rw [shape_H,hs,hn]; rfl
  have hp : (p31.grid.primary 5).H = 5 := by
    rw [primary_H _ (by decide),shape31.2.2.1,Lines.fac15]
    rfl
  have hI : I 27 = 4/3 := by
    rw [show 27 = 3^3 by decide,I_pp (by decide) (by decide)]
    norm_num [schedC]
  have e := core_shape p31.grid p271.grid 5 (fun _ => 1)
  rw [hs,ht,hx,hy,skew_Gamma,atom,atom,hH,hT,hr,hr',hI,threeI] at e
  rw [core_diag,core_diag,hH,hT,hr,hr',hI,threeI,hp,hl]
  norm_num at e ⊢
  exact e

theorem uneven_data :
    (∀ p ∈ uneven, p.grid.D ≤ 135) ∧ (∀ p ∈ uneven, p.grid.top = 5) ∧
    tailBill uneven = 128/2025 := by
  obtain ⟨_,_,hD,_,ht,_,_,_⟩ := skew'_data
  obtain ⟨_,_,he,hq,_,_,_⟩ := shape31
  obtain ⟨h₁,h₂,h₃⟩ := skew_cross
  have he' := core_comm p271.grid p31.grid 5
  rw [tailBill_pairs,uneven]
  simp only [sum_insert (by simp [ne31] : p31 ∉ ({p271} : Panel)),sum_singleton,
    edge,hq,ht,h₁,h₂,h₃,he']
  norm_num [hD,he,hq,ht,κ,schedC]

end AC.Small
