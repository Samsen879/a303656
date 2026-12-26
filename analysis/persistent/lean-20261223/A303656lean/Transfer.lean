module

public import A303656lean.Threshold
public import Mathlib.Analysis.SpecificLimits.Basic

/-! From fixed-q arithmetic approximation and convergence of the factorial profiles to Lane V. No moving modulus or threshold in the arithmetic limit. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

theorem finite_L2 (q : ℕ+) : MemLp (finite q) 2 H :=
  (finite_continuous q).memLp_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem integral_sq {f : Zhat → ℝ} (h : MemLp f 2 H) :
    (∫ x, (f x)^2 ∂H) = (eLpNorm f 2 H).toReal^2 := by
  rw [h.eLpNorm_eq_integral_rpow_norm (by norm_num) (by simp)]
  have hn : 0 ≤ ∫ x, (f x)^2 ∂H := integral_nonneg fun _ => sq_nonneg _
  simp only [ENNReal.toReal_ofNat,Real.rpow_two,Real.norm_eq_abs,sq_abs,← one_div,
    ← Real.sqrt_eq_rpow]
  rw [ENNReal.toReal_ofReal (Real.sqrt_nonneg _),Real.sq_sqrt hn]

theorem energy_zero (h : Convergence) : Tendsto (fun j => energy (fac j)) atTop (𝓝 0) := by
  have hp := ((ENNReal.tendsto_toReal ENNReal.zero_ne_top).comp h.2.2.2).pow 2
  rw [ENNReal.toReal_zero,zero_pow (by decide : 2 ≠ 0)] at hp
  refine hp.congr fun j => ?_
  have hh := integral_sq ((finite_L2 (fac j)).sub h.1)
  simp only [Pi.sub_apply,Pi.sub_def] at hh
  refine hh.symm.trans ?_
  unfold energy
  simp_rw [sub_sq_comm (finite (fac j) _) (limit _)]

def cutoff (m : ℕ) : ℝ := 1/((m:ℝ)+1)

theorem cutoff_pos (m : ℕ) : 0 < cutoff m := by unfold cutoff; positivity

def tailSmall (m : ℕ) : Set Zhat := ⋃ j ≥ m, small (fac j) (cutoff m)

theorem tail_measurable (m : ℕ) : MeasurableSet (tailSmall m) :=
  MeasurableSet.iUnion fun _ => MeasurableSet.iUnion fun _ => small_measurable ..

theorem tail_antitone : Antitone tailSmall := by
  intro m n h x hx
  rcases Set.mem_iUnion₂.mp hx with ⟨j,hj,hxj⟩
  refine Set.mem_iUnion₂.mpr ⟨j,h.trans hj,le_trans (a := finite (fac j) x) hxj ?_⟩
  exact one_div_le_one_div_of_le (by positivity) (by gcongr)

theorem tail_zero (h : Convergence) : (⋂ m, tailSmall m) ≤ᵐ[H] zeroSet := by
  filter_upwards [h.2.2.1] with x hx
  intro hmem
  change limit x = 0
  by_contra hn
  have hp := half_pos (lt_of_le_of_ne' (limit_nonneg x) hn)
  have hh := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).eventually (gt_mem_nhds hp)
  obtain ⟨m,hm⟩ := eventually_atTop.mp
    ((hx.eventually (lt_mem_nhds (by linarith : limit x/2 < limit x))).and hh)
  obtain ⟨j,hj,hxj⟩ := Set.mem_iUnion₂.mp (Set.mem_iInter.mp hmem m)
  exact (not_lt.mpr (le_trans hxj (hm m le_rfl).2.le)) (hm j hj).1

theorem tail_mass (h : Convergence) :
    ∃ L ≤ H.real zeroSet, Tendsto (fun m => H.real (tailSmall m)) atTop (𝓝 L) := by
  refine ⟨H.real (⋂ m, tailSmall m),?_,?_⟩
  · exact ENNReal.toReal_mono (measure_ne_top _ _) (measure_mono_ae (tail_zero h))
  have ht := tendsto_measure_iInter_atTop (μ := H)
    (fun i => (tail_measurable i).nullMeasurableSet) tail_antitone ⟨0,measure_ne_top _ _⟩
  exact (ENNReal.tendsto_toReal (measure_ne_top _ _)).comp ht

theorem V_of_I3 (a : Convergence) (h : I3) : V := by
  obtain ⟨L,hL,hlim⟩ := tail_mass a
  refine le_trans (le_of_tendsto_of_tendsto tendsto_const_nhds hlim ?_) hL
  apply Eventually.of_forall
  intro m
  have ht := ((energy_zero a).div_const ((cutoff m)^2)).const_add (H.real (tailSmall m))
  rw [zero_div,add_zero] at ht
  refine le_of_tendsto_of_tendsto tendsto_const_nhds ht ?_
  filter_upwards [eventually_ge_atTop m] with j hj
  refine le_trans (I4a h (fac j) (cutoff_pos m)) (add_le_add ?_ le_rfl)
  exact measureReal_mono (Set.subset_iUnion₂_of_subset j hj (Set.Subset.refl _))

theorem chain_I3 (a : A2) (h : I3) (n : NoCover) : DensityZero := by
  exact chain a.2 (V_of_I3 a.1 h) n

end AC.Limit
