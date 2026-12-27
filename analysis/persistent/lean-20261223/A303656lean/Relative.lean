module

public import A303656lean.PrimeFiltration

/-! The conditional Cauchy–Schwarz step in A2 (16) to (17).
The tangent parameter takes just finitely many values at each stage. This
allows the a.e. inequalities to be intersected before evaluating the parameter. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Finset

open Limit MeasureTheory Filter Topology
open scoped MeasureTheory

variable {g : Zhat → ℝ}

def mark (g : Zhat → ℝ) := {x | 0 < g x}.indicator (fun _ => (1:ℝ))

theorem mark_eq (g : Zhat → ℝ) (x : Zhat) :
    mark g x = if 0 < g x then 1 else 0 := by
  by_cases h : 0 < g x <;> simp [mark,h]

theorem mark_meas (hg : Measurable g) : StronglyMeasurable (mark g) :=
  (measurable_const.indicator (measurableSet_lt measurable_const hg)).stronglyMeasurable

theorem mark_int (hg : Measurable g) : Integrable (mark g) H :=
  (integrable_const 1).indicator (measurableSet_lt measurable_const hg)

theorem mark_rep (hg : MemLp g 2 H) : mark g =ᵐ[H] mark (hg.aestronglyMeasurable.mk g) := by
  filter_upwards [hg.aestronglyMeasurable.ae_eq_mk] with x hx
  rw [mark_eq,mark_eq,hx]

theorem mark_integrable (hg : MemLp g 2 H) : Integrable (mark g) H :=
  (mark_int hg.aestronglyMeasurable.measurable_mk).congr (mark_rep hg).symm

theorem mark_limit (hg : MemLp g 2 H) :
    ∀ᵐ x ∂H, Tendsto (fun n => H[mark g | past n] x) atTop (𝓝 (mark g x)) := by
  have hm : StronglyMeasurable[⨆ n, past n] (mark (hg.aestronglyMeasurable.mk g)) := by
    rw [past_full]
    exact mark_meas hg.aestronglyMeasurable.measurable_mk
  have he : ∀ᵐ x ∂H, ∀ n, H[mark g | past n] x = H[mark (hg.aestronglyMeasurable.mk g) | past n] x :=
    ae_all_iff.mpr (fun n => condExp_congr_ae (mark_rep hg))
  filter_upwards [(mark_int hg.aestronglyMeasurable.measurable_mk).tendsto_ae_condExp (ℱ := past) hm,
    he,mark_rep hg] with x hx he' he₀
  rw [he₀]
  exact hx.congr fun n => (he' n).symm

def sq (g : Zhat → ℝ) := fun x => (g x)^2

theorem tangent (hg : MemLp g 2 H) (hn : ∀ x, 0 ≤ g x) (t : ℝ) (n : ℕ) :
    ∀ᵐ x ∂H, 2*t * H[g | past n] x ≤ H[sq g | past n] x + t^2 * H[mark g | past n] x := by
  have hu : (2*t) • g ≤ᵐ[H] sq g + t^2 • mark g := by
    apply Eventually.of_forall
    intro x
    change 2*t * g x ≤ (g x)^2 + t^2 * mark g x
    rw [mark_eq]
    rcases (hn x).eq_or_lt with he|hp
    · simp [← he]
    rw [ite_eq_left hp,mul_one]
    nlinarith [sq_nonneg (g x - t)]
  have hi := (hg.integrable (by norm_num)).smul (2*t)
  have hj : Integrable (sq g) H := hg.integrable_sq
  have hk := (mark_integrable hg).smul (t^2)
  filter_upwards [condExp_mono (m := past n) hi (hj.add hk) hu,
    condExp_smul (μ := H) (2*t) g (past n),condExp_add hj hk (past n),
    condExp_smul (μ := H) (t^2) (mark g) (past n)] with x hx he hf hh
  rw [he,hf,Pi.add_apply,hh] at hx
  exact hx

theorem relative_algebra {c u v w : ℝ} (hc : 0 < c) (hu : 0 < u)
    (hv : v ≤ c*u^2) (h : 2*(c*u)*u ≤ v+(c*u)^2*w) : c⁻¹ ≤ w := by
  apply (mul_le_mul_iff_right₀ (sq_pos_of_pos (mul_pos hc hu))).mp
  have he : (c*u)^2 * c⁻¹ = c*u^2 := by field_simp
  rw [he]
  linarith only [hv,h]

end AC.Precision
