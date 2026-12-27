module

public import A303656lean.VMoments
public import A303656lean.MartingaleExample

/-! A nonconstant test of the moment identity using f₁₂₀ and its projections. -/

@[expose] public noncomputable section

namespace AC.Small

open Limit MeasureTheory Filter Topology

theorem window120 :
    FirstAt (profile 120) 24 ∧
    Tendsto (empirical (progression (profile 120) 120 50)) atTop (𝓝 (Real.pi * (7/1800))) ∧
    Tendsto (empirical (fun n => (profile 120 n)^2)) atTop (𝓝 (Real.pi^2 * (107/96))) ∧
    Tendsto (empirical (errorAt (profile 120) 1)) atTop (𝓝 (Real.pi^2 * (11/96))) ∧
    0 < Real.pi^2 * (11/96) := by
  have hs : second 120 = Real.pi^2 * (107/96) := profinite120.2.2.2
  refine ⟨first_profile (by decide),?_,hs ▸ second_periodic 120,?_,by positivity⟩
  · have h := first_profile (q := 120) (d := 120) (by decide) 50
    rw [residue,Local.f,rho_cylinder,law120.1] at h
    norm_num at h
    convert h using 2; ring
  have h := profile_error (d := 1) (q := 120) (by decide)
  rw [← difference (d := 1) (q := 120) (by decide),projection120.2.2.2.2] at h
  exact h

end AC.Small
