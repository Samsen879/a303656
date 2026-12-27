module

public import A303656lean.OutputSupport
public import A303656lean.LimitExample

@[expose] public noncomputable section

namespace AC.Small

open Limit Local Grid Finset MeasureTheory

theorem beta12 :
    beta (1 : ZMod 12) = beta (1 : ZMod 4) * beta (1 : ZMod 3) ∧
    beta (1 : ZMod 12) = 8/3 ∧
    (∏ p ∈ Nat.primeFactors 12, beta (red (Nat.ordProj_dvd 12 p) 1)) = 8/3 := by
  have h : beta (1 : ZMod 12) = ∏ p ∈ Nat.primeFactors 12,
      beta (red (Nat.ordProj_dvd 12 p) 1) := beta_crt 12 1
  have h12 : beta (1 : ZMod 12) = 8/3 := by
    rw [beta_count,show (univ.filter (fun w : ZMod 12 × ZMod 12 =>
      w.1^2+w.2^2=1)).card = 32 by decide]
    norm_num
  have h4 : beta (1 : ZMod 4) = 2 := by
    rw [beta_count,show (univ.filter (fun w : ZMod 4 × ZMod 4 =>
      w.1^2+w.2^2=1)).card = 8 by decide]
    norm_num
  have h3 : beta (1 : ZMod 3) = 4/3 := by
    rw [beta_count,show (univ.filter (fun w : ZMod 3 × ZMod 3 =>
      w.1^2+w.2^2=1)).card = 4 by decide]
    norm_num
  rw [← h,h4,h3,h12]
  norm_num

theorem eventual120 :
    proj 120 (eventualPower 3 (embed 0)) = 81 ∧
    proj 120 (eventualPower 5 (embed 0)) = 25 ∧
    proj 120 (eventualPower 3 (embed 120)) = (3:ZMod 120)^120 := by
  have h (b : ℕ) (hm : 0 ≡ 120 [MOD axis 120 b]) :
      proj 120 (eventualPower b (embed 0)) = (b:ZMod 120)^120 := by
    rw [show (0:ℤ) = ((0:ℕ):ℤ) by rfl,power_embed]
    exact (powerAt_congr 120 b hm).trans (powerAt_eventual 120 b 120 (by decide))
  refine ⟨?_,?_,proj_power_large 120 3 120 (by decide)⟩
  · exact (h 3 (by rw [periods120.1]; decide)).trans (by decide)
  exact (h 5 (by rw [periods120.2]; decide)).trans (by decide)

theorem law120 :
    rho.real (cylinder 120 50) = 7/1800 ∧
    (∀ x : Zhat, 0 < rho (cylinder 120 (proj 120 x))) ∧
    (∃ x ∈ K, proj 120 x = 106 ∧ x ∉ finiteZeros) := by
  refine ⟨?_,?_,?_⟩
  · have h : F 120 50 = 120 * rho.real (cylinder 120 50) := by
      have he := rho_cylinder 120 50
      rw [show (50:ZMod (120:ℕ+).val).val = 50 by decide] at he
      norm_num at he
      exact he
    have he := (mul_left_cancel₀ Real.pi_ne_zero witness120.1 : F 120 50 = 7/15)
    rw [he] at h
    linarith
  · intro x
    exact pos_of_ne_zero (fun hz => (profinite120.2.1 x).ne' ((finite_zero_iff 120 x).mpr hz))
  let z : Inputs := ((embed 0,embed 0),embed 0,embed 0)
  have hk : output z ∈ K := K_eq_range.symm ▸ Set.mem_range_self _
  refine ⟨output z,hk,?_,by rw [support_finite]; exact fun h => h hk⟩
  change proj 120 (square (embed 0) + square (embed 0) +
    eventualPower 5 (embed 0) + eventualPower 3 (embed 0)) = 106
  rw [map_add,map_add,map_add,eventual120.1,eventual120.2.1]
  change ((0:ZMod 120)^2 + 0^2 + 25 + 81) = 106
  decide

end AC.Small
