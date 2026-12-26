module

public import A303656lean.Persistence
public import A303656lean.LimitExample

@[expose] public noncomputable section

namespace AC.Small

open AC.Limit

theorem project120 :
    proj 120 (embed (-70)) = 50 ∧ proj 24 (embed (-70)) = 2 ∧
    (∀ x : Zhat, 0 < finite 24 x) ∧
    (∀ x : Zhat, 0 < finite 15 x) := by
  refine ⟨?_,?_,fun x => finite_pos_project (m := 24) (n := 120)
    (by decide) x (profinite120.2.1 x),fun x => finite_pos_project (m := 15) (n := 120)
    (by decide) x (profinite120.2.1 x)⟩
  · change ((-70:ℤ):ZMod 120) = 50
    decide
  · change ((-70:ℤ):ZMod 24) = 2
    decide

end AC.Small
