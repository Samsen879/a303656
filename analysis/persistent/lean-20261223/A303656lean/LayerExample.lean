module

public import A303656lean.LayerParity

/-! Concrete primitive classes and the separate parity contributions
at modulus twelve. -/

@[expose] public noncomputable section

namespace AC.Small

open Quad Finset Real

theorem sieve23 :
    primitiveFactor {3} = 8/9 ∧ 8 ≤ π^2 * primitiveFactor {3} ∧
    HasSum (sifted {2,3}) (π^2/9) ∧ sifted {2,3} 5 = 1/25 ∧ sifted {2,3} 9 = 0 := by
  have h : primitiveFactor {3} = 8/9 := by norm_num [primitiveFactor]
  have hs := sifted_sum {2,3} (by
    intro p hp
    simp only [mem_insert,mem_singleton] at hp
    rcases hp with rfl|rfl <;> decide)
  rw [show π^2 / 6 * primitiveFactor {2,3} = π^2 / 9 by
    norm_num [primitiveFactor]; ring] at hs
  refine ⟨h,primitive_lower {3} (by simp [Nat.prime_three]) (by decide),hs,?_,?_⟩ <;> norm_num [sifted]

theorem primitive12 :
    content (q := 12) (2,0) = 2 ∧
    4 ≤ (12:ℝ) * entry (q := 12) (2,0) 4 ∧
    cell {3} 2 true false (q := 12) (2,0) ∧
    avg (fun a : Plane 12 => bit (cell {3} 2 true false a)) = 1/18 ∧
    2 ≤ avg (fun a : Plane 12 => π^2 * 4 * bit (cell {3} 2 true false a)) := by
  have hc : content (q := 12) (2,0) = 2 := by decide
  have hd : 2 * 2 ∣ (12:ℕ+).val := by decide
  have hs : avoid 12 2 = {3} := by
    have h : Nat.primeFactors 6 = {2,3} := by
      rw [show 6 = 2*3 by decide,Nat.primeFactors_mul (by decide) (by decide),
        Nat.prime_two.primeFactors,Nat.prime_three.primeFactors]
      decide
    rw [avoid,show (12:ℕ+).val / 2 = 6 by decide,h]
    decide
  have hm := cell_avg (q := 12) hd true false _ (avoid_data (q := 12) hd)
  have hv := cell_value (q := 12) hd (true,false)
  rw [hs,sieve23.1] at hm
  rw [hs] at hv
  have he := entry_lower (q := 12) (m := 4) _ hc hd (by decide)
  refine ⟨hc,?_,?_,?_,?_⟩
  · norm_num at he
    exact he
  · simp only [cell,mem_singleton,forall_eq,both,tag]
    decide
  · norm_num at hm
    exact hm
  norm_num at hv
  exact hv

theorem prices12 :
    8/3 ≤ price 12 3 3 ∧ 4 ≤ price 12 4 1 ∧ 6 ≤ price 12 4 2 ∧
    10 ≤ π^2 * kernel 12 0 4 := by
  have h₁ := price_odd (q := 12) (r := 3) (m := 3) (by decide)
    (by decide) (by decide) (by decide)
  have h₂ := price_first (q := 12) (r := 1) (m := 4) (by decide) (by decide)
    (by decide) (by decide)
  have h₃ := price_later (q := 12) (r := 2) (m := 4) (by decide) (by decide) (by decide)
  have h₄ := sum_price 12 4 {1,2} (x := 0) (y := 4) (by decide)
  norm_num at h₁ h₂ h₃ h₄
  exact ⟨h₁,h₂,h₃,by linarith⟩

end AC.Small
