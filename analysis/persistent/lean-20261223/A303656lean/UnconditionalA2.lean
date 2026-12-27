module

public import A303656lean.LemmaEight
public import A303656lean.OrderMoment
public import A303656lean.Profinite

/-! A2 without any analytic input. The first proof factors through H_PS on
the corrected range. The global weak bound permits a simpler summation
over all shells and gives the numerical witness B = 38400. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Local Real Limit

theorem weak_uniform {x y : ℝ} (hy : 2 ≤ y) (hxy : y ≤ x) :
    ((psPrimes x y).card:ℝ) ≤ 50 * (256 * x * log y / (log x)^2) := by
  exact (weak_count hy hxy).trans_eq (by ring)

theorem weak_bound : WeakBound 50 2 := by
  intro x _ y hy _ hxy
  exact weak_uniform hy hxy

theorem H_PS_proved : H_PS := by
  exact ⟨50,by norm_num,2,weak_bound⟩

theorem all_bands {L : ℝ} {n k : ℕ} (hl : 0 < L) (hn : exp L = ↑(n+5:ℕ))
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p ∧ shell L p = k) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 38400 * gap L k := by
  rw [show (38400:ℝ) = 768 * 50 by norm_num]
  refine band_of_count (by norm_num) hl hn s hs fun _ => ?_
  have hy : 2 ≤ exp L := by rw [hn]; push_cast; linarith
  have h := weak_uniform hy (exp_le_exp.mpr
    (show L ≤ L+k+1 by linarith [Nat.cast_nonneg (α := ℝ) k]))
  rwa [log_exp,log_exp] at h

theorem primeTail : PrimeTail 38400 := by
  intro n s hs
  let L := log (↑(n+5:ℕ))
  have hl : 0 < L := log_pos (by push_cast; linarith)
  have he : exp L = ↑(n+5:ℕ) := exp_log (by positivity)
  rw [← sum_fiberwise_of_maps_to (fun p hp => mem_image_of_mem (shell L) hp)]
  refine le_trans ?_ (mul_le_of_le_one_right (by norm_num)
    (gap_sum hl (s.image (shell L))))
  rw [mul_sum]
  refine sum_le_sum fun k _ => all_bands hl he _ ?_
  intro p hp
  exact ⟨hs p (mem_filter.mp hp).1,(mem_filter.mp hp).2⟩

theorem A2_unconditional : A2 := by
  exact A2_of_L8 primeTail

theorem POS_iff_LP_unconditional : POS ↔ LP := by
  exact (POS_iff_LP_of_L8 primeTail).1

open MeasureTheory

theorem support_equiv : H.restrict K ≪ rho ∧ rho ≪ H.restrict K := by
  exact ⟨A2_iff_support.mp A2_unconditional,rho_ac_support A2_unconditional.1⟩

end AC.Tail
