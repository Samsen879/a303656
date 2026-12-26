module

public import A303656lean.TwoPhase

@[expose] public noncomputable section

namespace AC.Small

open Local Grid

theorem two_periods :
    orderOf (9 : ZMod (2^6)) = 8 ∧ orderOf (25 : ZMod (2^6)) = 8 ∧
    orderOf (25 : ZMod (3^4)) = 27 := by
  exact ⟨period9.order 6,period25_two.order 6,period25_three.order 4⟩

theorem two_counts :
    number (1 : ZMod 8) = 16 ∧ number (3 : ZMod 8) = 0 ∧
    0 < beta (1 : ZMod 8) ∧ beta (3 : ZMod 8) = 0 := by
  refine ⟨by decide,by decide,(beta8_pos _).mpr (by decide),?_⟩
  rw [beta_number,show number (3 : ZMod 8) = 0 by decide]
  norm_num

theorem two_high :
    mass2 5 3 (0,0) = 2 ∧ Supports2 5 3 (0,0) ∧
    mass2 5 5 (0,0) = 0 ∧ ¬ Supports2 5 5 (0,0) := by
  have h := L2_two (by decide : 3 ≤ 5) 3 (0,0)
  have g := L2_two (by decide : 3 ≤ 5) 5 (0,0)
  refine ⟨?_,h.2.mpr (by decide),?_,fun e => (by decide : ¬good8 ((5:ℤ) - center 8 (0,0))) (g.2.mp e)⟩
  · rw [h.1,show table8 ((3:ℤ) - center 8 (0,0)) = 2 by decide]
    norm_num
  · rw [g.1,show table8 ((5:ℤ) - center 8 (0,0)) = 0 by decide]
    norm_num

theorem two_shallow :
    Supports2 1 5 (0,0) ∧ ¬ Supports2 2 5 (0,0) ∧ Supports2 2 4 (0,0) := by
  refine ⟨((L2_two_low 5 (0,0)).2.2 1 le_rfl).2,?_,(L2_two_low _ _).2.1.mpr (by decide)⟩
  rw [(L2_two_low _ _).2.1]
  decide

theorem two_coset :
    avg (fun b : ZMod (2^(5-3)) =>
      beta (((3:ℤ) : ZMod (2^5)) - value (2^5) (0,0) 1 b.val)) = 2 ∧
    32 * avg (fun b : ZMod (2^(5-3)) =>
      bit (value (2^5) (0,0) 1 b.val = 10)) = 8 := by
  constructor
  · rw [mass2_fixed,← mass2_eq]
    exact two_high.1
  · have h := two_uniform (by decide : 3 ≤ 5) (0,0) 1 10
    rw [bit_of (by decide : red (Nat.pow_dvd_pow 2 (by decide : 3 ≤ 5)) 10 = center 8 (0,0))] at h
    norm_num at h
    exact h

theorem two_cylinder :
    ∃ a₀ b₀ : ℕ, ∀ a b : ℕ, a ≡ a₀ [MOD 4] → b ≡ b₀ [MOD 4] →
      0 < beta (((3:ℤ) : ZMod (2^5)) - value (2^5) (0,0) a b) := by
  exact support2_cylinder two_high.2.1

theorem two_rows :
    (∀ c : Parity, ¬good8 ((5:ZMod 8) - center 8 c) ↔ c.1 = 0) ∧
    (∀ c : Parity, ¬good8 ((4:ZMod 8) - center 8 c) ↔ c = (0,1)) ∧
    ∃ i : Fin 2, ∀ k, Supports2 k 5 (i,1) := by
  exact ⟨by decide,by decide,choose_two 5 1⟩

end AC.Small
