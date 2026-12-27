module

public import A303656lean.Expectation

/-! The limiting density and the distinction between the two directions of absolute continuity on the support. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

def density (x : Zhat) := limit x / Real.pi

theorem density_nonneg (x : Zhat) : 0 ≤ density x := div_nonneg (limit_nonneg x) Real.pi_pos.le

theorem density_L2 (h : Convergence) : MemLp density 2 H := by
  unfold density
  simp only [div_eq_mul_inv]
  exact h.1.mul_const _

theorem density_mean (h : Convergence) : (∫ x, density x ∂H) = 1 := by
  unfold density
  rw [integral_div,h.2.1,div_self Real.pi_ne_zero]

theorem rho_withDensity (h : Convergence) :
    rho = H.withDensity (fun x => ENNReal.ofReal (density x)) := by
  have he : ∀ s ∈ residueEvents, rho s = H.withDensity (fun x => ENNReal.ofReal (density x)) s := by
    rintro s ⟨q,hs⟩
    have hm : MeasurableSet s := classes_le q _ hs
    have hi : Integrable density H := (density_L2 h).integrable (by norm_num)
    rw [withDensity_apply _ hm,
      ← ofReal_integral_eq_lintegral_ofReal hi.restrict (Eventually.of_forall density_nonneg)]
    unfold density
    rw [integral_div,limit_setIntegral h hs,mul_div_cancel_left₀ _ Real.pi_ne_zero,
      measureReal_def,ENNReal.ofReal_toReal (measure_ne_top _ _)]
  exact ext_of_generate_finite residueEvents residue_Borel residue_pi he (he _ all_event)

theorem K_measurable : MeasurableSet K := Measure.isClosed_support.measurableSet

theorem rho_zero (h : Convergence) (s : Set Zhat) :
    rho s = 0 ↔ H (zeroSetᶜ ∩ s) = 0 := by
  have hm := (density_L2 h).aestronglyMeasurable.aemeasurable.ennreal_ofReal
  rw [rho_withDensity h,withDensity_apply_eq_zero' hm]
  have he : {x | ENNReal.ofReal (density x) ≠ 0} = zeroSetᶜ := by
    ext x
    change (ENNReal.ofReal (density x) ≠ 0) ↔ limit x ≠ 0
    rw [Ne,ENNReal.ofReal_eq_zero,not_le,density,div_pos_iff_of_pos_right Real.pi_pos]
    exact ⟨fun hp => hp.ne',fun hn => lt_of_le_of_ne' (limit_nonneg x) hn⟩
  rw [he]

theorem rho_ac_support (h : Convergence) : rho ≪ H.restrict K := by
  intro s hs
  rw [Measure.restrict_apply' K_measurable] at hs
  refine (rho_zero h s).mpr (measure_mono_null ?_ hs)
  intro x hx
  exact ⟨hx.2,by by_contra hn; exact hx.1 (off_support_zero hn)⟩

theorem support_ac_iff (h : Convergence) : H.restrict K ≪ rho ↔ ZeroLaw := by
  rw [zeroLaw_on_K]
  constructor
  · intro ha
    have hz : rho zeroSet = 0 := (rho_zero h _).mpr (by simp)
    rw [← Measure.restrict_apply' K_measurable]
    exact ha hz
  intro hz s hs
  rw [Measure.restrict_apply' K_measurable]
  have ht := (rho_zero h _).mp hs
  refine measure_mono_null ?_ (measure_union_null ht hz)
  intro x hx
  by_cases hx' : x ∈ zeroSet
  · exact Or.inr ⟨hx',hx.2⟩
  exact Or.inl ⟨hx',hx.1⟩

end AC.Limit
