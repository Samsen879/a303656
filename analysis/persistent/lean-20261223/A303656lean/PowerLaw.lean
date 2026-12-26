module

public import A303656lean.Stabilize
public import A303656lean.Profinite
public import Mathlib.Topology.LocallyConstant.Basic

/-! The two measures in A2 Proposition 13. Their finite densities are
calculated from the very same shared exponents as in F7. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Grid Finset

open Limit MeasureTheory Filter Topology

def powerSum (z : Duo) := eventualPower 3 z.1 + eventualPower 5 z.2

theorem continuous_powerSum : Continuous powerSum :=
  ((continuous_eventualPower 3).comp continuous_fst).add
    ((continuous_eventualPower 5).comp continuous_snd)

def mu : Measure Zhat := (H.prod H).map powerSum

instance : IsProbabilityMeasure mu := by
  rw [isProbabilityMeasure_iff,mu,Measure.map_apply continuous_powerSum.measurable
    MeasurableSet.univ,Set.preimage_univ,measure_univ]

def law (s : Bool) : Measure Zhat := if s then rho else mu

instance (s : Bool) : IsProbabilityMeasure (law s) := by
  cases s
  · exact inferInstanceAs (IsProbabilityMeasure mu)
  exact inferInstanceAs (IsProbabilityMeasure rho)

theorem sum_integral (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, g (proj q x) ∂mu) =
      avg (fun i : ZMod (axis q.val 3) => avg (fun j : ZMod (axis q.val 5) =>
        g (powerAt q 3 i.val + powerAt q 5 j.val))) := by
  have hc : Continuous (fun x => g (proj q x)) := (continuous_of_discreteTopology (f := g)).comp (proj_continuous q)
  rw [mu,integral_map continuous_powerSum.measurable.aemeasurable hc.aestronglyMeasurable]
  simp only [powerSum,map_add]
  exact integral_pair (period q 3) (period q 5)
    (fun i j => g (powerAt q 3 i.val + powerAt q 5 j.val))

theorem two_mass (q : ℕ+) (s : Bool) (a : ZMod q.val) :
    two q 3 5 s a = q.val * (law s).real (cylinder q a) := by
  cases s
  · have he : (cylinder q a).indicator (1 : Zhat → ℝ) =
        (fun x => bit (proj q x = a)) := by
      ext x
      change _ = bit (x ∈ cylinder q a)
      by_cases hx : x ∈ cylinder q a <;> simp [bit,hx]
    change _ = q.val * mu.real (cylinder q a)
    rw [← integral_indicator_one (μ := mu) (cylinder_open q a).measurableSet,he,
      sum_integral q (fun r => bit (r=a)),two,powerMean,← avg_mul]
    apply avg_congr
    intro i
    rw [single,powerMean,← avg_mul]
    apply avg_congr
    intro j
    simp only [test,Bool.false_eq_true,ite_false,sub_sub,sub_eq_zero]
    rw [eq_comm (a := a)]
  exact (two_value q a).trans (rho_cylinder q a)

def profile (q : ℕ+) (s : Bool) := fun x => two q 3 5 s (proj q x)

theorem profile_nn (q : ℕ+) (s : Bool) (x : Zhat) : 0 ≤ profile q s x := by
  rw [profile,two_mass]
  exact mul_nonneg (Nat.cast_nonneg _) measureReal_nonneg

theorem profile_local (q : ℕ+) (s : Bool) : IsLocallyConstant (profile q s) := by
  rw [IsLocallyConstant.iff_eventually_eq]
  intro x
  filter_upwards [(cylinder_open q (proj q x)).mem_nhds (show x ∈ cylinder q (proj q x) from rfl)]
    with y hy
  exact congrArg (two q 3 5 s) hy

theorem profile_value (q : ℕ+) : profile q true = fun x => finite q x / Real.pi := by
  funext x
  rw [profile,two_value,finite,f,mul_div_cancel_left₀ _ Real.pi_ne_zero]

theorem profile_test (q : ℕ+) (s : Bool) (g : ZMod q.val → ℝ) :
    (∫ x, profile q s x * g (proj q x) ∂H) = ∫ x, g (proj q x) ∂(law s) := by
  have hp : (q.val:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr q.property.ne'
  refine (integral_projection H q (fun a => two q 3 5 s a * g a)).trans ?_
  rw [integral_projection (law s) q g]
  apply sum_congr rfl
  intro i _
  rw [two_mass,cylinder_mass]
  field_simp

theorem profile_measure (q : ℕ+) (s : Bool) {t : Set Zhat}
    (ht : MeasurableSet[classes q] t) :
    (∫ x in t, profile q s x ∂H) = (law s).real t := by
  have hm : MeasurableSet t := classes_le _ _ ht
  obtain ⟨u,rfl⟩ := (classes_iff q t).mp ht
  let g := u.indicator (1 : ZMod q.val → ℝ)
  have he (x : Zhat) : g (proj q x) = (proj q ⁻¹' u).indicator (1 : Zhat → ℝ) x := by
    by_cases hx : proj q x ∈ u <;> simp [g,hx]
  have hu (x : Zhat) : profile q s x * g (proj q x) =
      (proj q ⁻¹' u).indicator (profile q s) x := by
    by_cases hx : proj q x ∈ u <;> simp [g,hx]
  have h := profile_test q s g
  simp_rw [hu,he,integral_indicator_one hm,integral_indicator hm] at h
  exact h

end AC.Precision
