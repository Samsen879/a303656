module

public import A303656lean.Martingale
public import A303656lean.OutputDensity
public import A303656lean.OutputExample
public import A303656lean.TransferExample

@[expose] public noncomputable section

namespace AC.Small

open Limit MeasureTheory Filter Topology
open scoped MeasureTheory

theorem projection120 :
    (H[finite 120 | classes 24] =ᵐ[H] finite 24) ∧
    (H[along 5 | levels 4] =ᵐ[H] along 4) ∧
    (∫ x in cylinder 120 50, finite 720 x ∂H) = Real.pi * (7/1800) ∧
    second 1 = Real.pi^2 ∧
    (∫ x, (finite 120 x - finite 1 x)^2 ∂H) = Real.pi^2 * (11/96) := by
  have : Subsingleton (ZMod (1:ℕ+).val) := inferInstanceAs (Subsingleton (ZMod 1))
  have hc (x : Zhat) : finite 1 x = Real.pi := by
    have he (y : Zhat) : finite 1 y = finite 1 x :=
      congrArg (residue 1) (Subsingleton.elim _ _)
    have hm := finite_mean 1
    simp_rw [he,integral_const,probReal_univ,one_smul] at hm
    exact hm
  have h₁ : second 1 = Real.pi^2 := by simp [second,hc]
  refine ⟨cond_finite (by decide),along_cond (by decide),?_,h₁,?_⟩
  · have ha : MeasurableSet[classes 120] (cylinder 120 50) :=
      (classes_iff _ _).mpr ⟨{50},rfl⟩
    rw [finite_setIntegral (d := 120) (q := 720) (by decide) ha,law120.1]
  rw [difference (d := 1) (q := 120) (by decide),h₁,show second 120 = _ from profinite120.2.2.2]
  ring

theorem convergence_point :
    ∃ x : Zhat, proj 120 x = 50 ∧ finite 120 x = low ∧
      Tendsto (fun j => along j x) atTop (𝓝 (limit x)) := by
  have h := (cylinder_pos 120 50).ne'
  by_contra! hn
  apply h
  refine measure_mono_null ?_ (ae_iff.mp along_ae)
  intro x hx ht
  apply hn x hx _ ht
  change proj 120 x = 50 at hx
  rw [finite,hx,show (50:ZMod (120:ℕ+).val).val = 50 by decide]
  exact witness120.1

end AC.Small
