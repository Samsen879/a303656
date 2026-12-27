module

public import A303656lean.Profinite
public import A303656lean.MartingaleExample
public import A303656lean.RomanoffExample

@[expose] public noncomputable section

namespace AC.Small

open Limit Local Quad MeasureTheory Finset
open scoped MeasureTheory Classical

theorem kernel3 :
    kernel 3 0 0 = 11/9 ∧ kernel 3 0 1 = 8/9 ∧
    kernel 3 0 1 ≤ 2 * divSum 3 (1-0) := by
  have hu : (univ : Finset (ZMod 3)) = {0,1,2} := by decide
  have h₀ : beta (0:ZMod 3) = 1/3 := by rw [normCount3_eq]; norm_num [normCount3]
  have h₁ : beta (1:ZMod 3) = 4/3 := by rw [normCount3_eq]; norm_num [normCount3]
  have h₂ : beta (2:ZMod 3) = 4/3 := by
    rw [normCount3_eq]; norm_num [normCount3,show (2:ZMod 3) ≠ 0 by decide]
  have h0 : AC.avg (fun x : ZMod 3 => beta (x-0)*beta (x-0)) = 11/9 := by
    rw [AC.avg,ZMod.card,hu,sum_insert (by decide),sum_insert (by decide),sum_singleton]
    norm_num [h₀,h₁,h₂]
  have h1 : AC.avg (fun x : ZMod 3 => beta (x-0)*beta (x-1)) = 8/9 := by
    rw [AC.avg,ZMod.card,hu,sum_insert (by decide),sum_insert (by decide),sum_singleton]
    simp only [sub_zero,sub_self,show (0:ZMod 3) - 1 = 2 by decide,
      show (2:ZMod 3) - 1 = 1 by decide,h₀,h₁,h₂]
    norm_num
  exact ⟨h0,h1,kernel_le 3 0 1⟩

set_option maxRecDepth 8192 in
set_option maxHeartbeats 3000000 in
theorem linear12 :
    content (q := 12) (2,0) = 2 ∧ entry (q := 12) (2,0) 4 = 1/3 ∧
    12 * entry (q := 12) (2,0) 4 = 2 * (content (q := 12) (2,0):ℝ) := by
  have h : content (q := 12) (2,0) = 2 := by decide
  have he : entry (q := 12) (2,0) 4 = 1/3 := by
    let P := fun x : Plane 12 =>
      normForm (q := 12) ((2,0)+x) - normForm (q := 12) x = 4
    change AC.avg (fun x => bit (P x)) = 1/3
    rw [avg_bit P,show (univ.filter P).card = 48 by decide +kernel,
      show Fintype.card (Plane 12) = 144 by decide]
    norm_num
  exact ⟨h,he,by rw [h,he]; norm_num⟩

theorem positive_on_50 :
    (∫ x in cylinder 120 50, limit x ∂H) = Real.pi * (7/1800) ∧
    (∃ x ∈ K, proj 120 x = 50 ∧ 0 < limit x) ∧
    Real.pi^2 * (107/96) ≤ C := by
  have ha : MeasurableSet[classes 120] (cylinder 120 50) :=
    (classes_iff _ _).mpr ⟨{50},rfl⟩
  refine ⟨by rw [limit_setIntegral convergence ha,law120.1],?_,?_⟩
  · have hn : rho (cylinder 120 50) ≠ 0 := by
      intro h
      have hu := law120.1
      rw [measureReal_def,h,ENNReal.toReal_zero] at hu
      norm_num at hu
    have hs : (zeroSetᶜ ∩ cylinder 120 50).Nonempty := by
      by_contra hh
      apply hn
      rw [rho_zero convergence,Set.not_nonempty_iff_eq_empty.mp hh,measure_empty]
    obtain ⟨x,hx,hp⟩ := hs
    exact ⟨x,by by_contra h; exact hx (off_support_zero h),hp,
      lt_of_le_of_ne' (limit_nonneg x) hx⟩
  rw [← show second 120 = _ from profinite120.2.2.2,← sub_nonneg,← C_eq.2]
  exact integral_nonneg fun _ => sq_nonneg _

end AC.Small
