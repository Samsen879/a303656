module

public import A303656lean.L2Limit

/-! The σ-algebra of a fixed quotient and the corresponding exact integral identities. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Grid

@[instance_reducible] def classes (q : ℕ+) := MeasurableSpace.comap (proj q) ⊤

theorem classes_le (q : ℕ+) : classes q ≤ (inferInstance : MeasurableSpace Zhat) := by
  intro s hs
  obtain ⟨u,_,rfl⟩ := MeasurableSpace.measurableSet_comap.mp hs
  exact ((isOpen_discrete u).preimage (proj_continuous q)).measurableSet

theorem classes_mono {d q : ℕ+} (hd : d.val ∣ q.val) : classes d ≤ classes q := by
  exact MeasurableSpace.comap_le_comap_of_eq_comp (red hd) measurable_from_top
    (funext fun x => (x.property d q hd).symm)

theorem classes_iff (q : ℕ+) (s : Set Zhat) :
    MeasurableSet[classes q] s ↔ ∃ u, proj q ⁻¹' u = s := by
  rw [classes,MeasurableSpace.measurableSet_comap]
  exact ⟨fun ⟨u,_,h⟩ => ⟨u,h⟩, fun ⟨u,h⟩ => ⟨u,MeasurableSpace.measurableSet_top,h⟩⟩

theorem class_measurable (q : ℕ+) : StronglyMeasurable[classes q] (finite q) := by
  have hm : Measurable[classes q, ⊤] (proj q) := comap_measurable _
  exact (Measurable.comp (measurable_from_top (f := residue q)) hm).stronglyMeasurable

theorem finite_setIntegral {d q : ℕ+} (hd : d.val ∣ q.val) {s : Set Zhat}
    (hs : MeasurableSet[classes d] s) :
    (∫ x in s, finite q x ∂H) = Real.pi * rho.real s := by
  have hm : MeasurableSet s := classes_le d _ hs
  obtain ⟨u,rfl⟩ := (classes_iff d s).mp hs
  let g := u.indicator (1 : ZMod d.val → ℝ)
  have he (x : Zhat) : g (proj d x) = (proj d ⁻¹' u).indicator (1 : Zhat → ℝ) x := by
    by_cases hx : proj d x ∈ u <;> simp [g,hx]
  have ht (x : Zhat) : finite q x * g (proj d x) =
      (proj d ⁻¹' u).indicator (finite q) x := by
    by_cases hx : proj d x ∈ u <;> simp [g,hx]
  have h := test_dvd hd g
  simp_rw [ht,he,integral_indicator_one hm,integral_indicator hm] at h
  exact h

theorem along_integrable (i : ℕ) : Integrable (along i) H :=
  continuous_int (finite_continuous (fac i))

theorem norm_one (q : ℕ+) : eLpNorm (finite q) 1 H = ENNReal.ofReal Real.pi := by
  have h := (finite_L2 q).mono_exponent (by norm_num : (1:ENNReal) ≤ 2)
  rw [h.eLpNorm_eq_integral_rpow_norm one_ne_zero ENNReal.one_ne_top]
  have hp (x : Zhat) : 0 ≤ finite q x := Local.f_nonneg ..
  simp only [ENNReal.toReal_one,inv_one,Real.rpow_one,Real.norm_eq_abs,abs_of_nonneg (hp _),
    finite_mean]

theorem limit_setIntegral (h : Convergence) {q : ℕ+} {s : Set Zhat}
    (hs : MeasurableSet[classes q] s) :
    (∫ x in s, limit x ∂H) = Real.pi * rho.real s := by
  have he : Tendsto (fun i => eLpNorm (along i - limit) 1 (H.restrict s)) atTop (𝓝 0) := by
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h.2.2.2 (fun _ => bot_le)
    intro i
    exact (eLpNorm_mono_measure _ Measure.restrict_le_self).trans
      (eLpNorm_le_eLpNorm_of_exponent_le (by norm_num))
  have ht := tendsto_integral_of_L1' limit
    (Eventually.of_forall (fun i => (along_integrable i).restrict)) he
  refine tendsto_nhds_unique ht (tendsto_const_nhds.congr' ?_)
  filter_upwards [eventually_ge_atTop q.val] with j hj
  exact (finite_setIntegral (d := q) (q := fac j) (Nat.dvd_factorial q.property hj) hs).symm

end AC.Limit
