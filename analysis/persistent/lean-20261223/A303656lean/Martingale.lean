module

public import A303656lean.Expectation
public import Mathlib.Probability.Martingale.Convergence

/-! Doob convergence applies unconditionally to the factorial sequence in L¹-bounded form. The additional L² assertion is equivalent to bounding the finite second moments. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open scoped ENNReal MeasureTheory

theorem along_martingale : Martingale along levels H :=
  ⟨along_adapted,fun h => along_cond h⟩

theorem bounded_one : (⨆ j, eLpNorm (along j) 1 H) < ∞ := by
  refine lt_of_le_of_lt (b := ENNReal.ofReal Real.pi) (iSup_le fun j => ?_)
    ENNReal.ofReal_lt_top
  exact (norm_one (fac j)).le

theorem along_ae : ∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x)) := by
  filter_upwards [along_martingale.submartingale.exists_ae_tendsto_of_bdd bounded_one] with x hx
  obtain ⟨c,hc⟩ := hx
  exact (limit_agrees hc).symm ▸ hc

theorem limit_process : limit =ᵐ[H] levels.limitProcess along H := by
  filter_upwards [along_martingale.submartingale.ae_tendsto_limitProcess bounded_one] with x hx
  exact limit_agrees hx

theorem convergence_of_bound (b : SecondBound) : Convergence := by
  have h := along_martingale.submartingale.memLp_limitProcess (lp_bound b) (by norm_num)
  exact convergence_from_ae b ((memLp_congr_ae limit_process).mpr h) along_ae

theorem convergence_iff : Convergence ↔ SecondBound := by
  exact ⟨bounded_of_convergence,convergence_of_bound⟩

theorem A2_iff_bound_zero : A2 ↔ SecondBound ∧ H (zeroSet ∩ K) = 0 := by
  rw [A2,convergence_iff,zeroLaw_on_K]

theorem I4a_difference (b : SecondBound) (h : I3) (q : ℕ+) {τ : ℝ} (ht : 0 < τ) :
    limsup window atTop ≤ H.real (small q τ) + (C - second q) / τ^2 := by
  rw [← energy_eq (convergence_of_bound b)]
  exact I4a h q ht

theorem V_of_bound (b : SecondBound) (h : I3) : V := by
  exact V_of_I3 (convergence_of_bound b) h

end AC.Limit
