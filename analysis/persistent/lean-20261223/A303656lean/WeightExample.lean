module

public import A303656lean.Weight
public import A303656lean.Periodic

@[expose] public noncomputable section

namespace AC.Small

open Limit MeasureTheory Filter Topology
open scoped Classical

theorem W_values :
    r2 0 = 1 ∧ r2 1 = 4 ∧ W 2 = 1 ∧ W 3 = 4 ∧ W 6 = 3 ∧
    ¬ IntCRT.exceptional 2 := by
  have h₂ : W 2 = 1 := by
    rw [W,show totalR 2 = 1 by decide,show (domain 2).card = 1 by decide]
    norm_num
  refine ⟨by decide,by decide,h₂,?_,?_,?_⟩
  · rw [W,show totalR 3 = 4 by decide,show (domain 3).card = 1 by decide]
    norm_num
  · rw [W,show totalR 6 = 9 by decide,show (domain 6).card = 3 by decide]
    norm_num
  rw [← W_zero (by decide),h₂]
  exact one_ne_zero

def oneModThree (r : ZMod 3) : ℝ := if r = 1 then 1 else 0

theorem closed_three :
    empirical (fun n => oneModThree n) 2 = 1/2 ∧
    Tendsto (empirical (fun n => oneModThree n)) atTop (𝓝 (1/3)) := by
  constructor
  · rw [empirical,show Finset.Icc (2:ℕ) (2*2) = {2,3,4} by decide]
    norm_num [oneModThree]
    decide
  have hp := periodic 3 oneModThree
  have he : (∫ x, oneModThree (proj 3 x) ∂H) = 1/3 := by
    refine (proj_integral 3 oneModThree).trans ?_
    change AC.avg oneModThree = 1/3
    simp [AC.avg,oneModThree,ZMod.card]
  rw [he] at hp
  exact hp

end AC.Small
