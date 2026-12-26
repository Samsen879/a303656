module

public import A303656lean.Obstruction
public import A303656lean.SmallPrimes

@[expose] public noncomputable section

namespace AC.Small

open Local

local instance : Fact (Nat.Prime 7) := ⟨by decide⟩
local instance : Fact (Nat.Prime 5) := ⟨by decide⟩

theorem odd_lifts :
    (∀ k : ℕ, 0 < beta (((-3:ℤ) : ZMod (7^k)))) ∧
    (∀ k : ℕ, 0 < beta (((125:ℤ) : ZMod (5^k)))) ∧
    (∀ k : ℕ, 0 < beta (((49:ℤ) : ZMod (7^k)))) := by
  exact ⟨beta_unit (by decide) (by decide),beta_split (by decide) (by decide) _,
    beta_even (t := 2) (by decide) (by decide) (by decide)⟩

theorem odd_threshold :
    0 < beta (((27:ℤ) : ZMod (3^3))) ∧ beta (((27:ℤ) : ZMod (3^4))) = 0 ∧
    0 < beta (((0:ℤ) : ZMod (3^4))) := by
  refine ⟨?_,(beta_inert (by decide : 3 % 4 = 3) _ _).mpr
    ⟨3,by decide,by decide,by decide⟩,?_⟩
  · rw [show ((27:ℤ) : ZMod (3^3)) = 0 by decide]
    exact beta_zero_residue
  · rw [Int.cast_zero]
    exact beta_zero_residue

theorem seven_point :
    beta (((9:ℤ) : ZMod (7^2)) - value (7^2) (0,0) 0 0) = 0 ∧
    p7.fibre (0,0) ((9:ℤ) : ZMod 7) ((0:ℕ),(0:ℕ)) ∧
    0 < beta (((51:ℤ) : ZMod (7^2)) - value (7^2) (0,0) 0 0) ∧
    p7.fibre (0,0) ((51:ℤ) : ZMod 7) ((0:ℕ),(0:ℕ)) := by
  have hz : beta (((9:ℤ) : ZMod (7^2)) - value (7^2) (0,0) 0 0) = 0 := by
    rw [← total_cast,← Int.cast_sub,beta_inert (by decide : 7 % 4 = 3)]
    exact ⟨1,by decide,by decide,by decide⟩
  refine ⟨hz,(bad_fibre p7 2 9 (0,0) 0 0 hz).2,?_,(p7.fibre_nat _ _ _ _).mpr
    (by change value 7 (0,0) 0 0 = ((51:ℤ) : ZMod 7); decide)⟩
  rw [show ((51:ℤ) : ZMod (7^2)) - value (7^2) (0,0) 0 0 = 0 by decide]
  exact beta_zero_residue

end AC.Small
