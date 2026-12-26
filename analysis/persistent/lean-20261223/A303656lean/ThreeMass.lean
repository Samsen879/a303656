module

public import A303656lean.TwoPhase
public import A303656lean.Obstruction

/-! At 3 the first eventual power is zero. The remaining half-exponent
runs over a coset of the units congruent to 1 mod 3. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid

def power5 (j : Fin 2) (b : ℕ) : ℤ := 5 ^ (j.val + 2*b)

theorem power5_cast (n : ℕ) (j : Fin 2) (b : ℕ) :
    (power5 j b : ZMod n) = 5^j.val * 25^b := by
  rw [power5,Int.cast_pow,Int.cast_ofNat,pow_add,pow_mul]
  norm_num

theorem power5_three (j : Fin 2) (b : ℕ) : (power5 j b : ZMod 3) = 5^j.val := by
  rw [power5_cast,show (25 : ZMod 3) = 1 by decide,one_pow,mul_one]

def Matches (A : ℤ) (j : Fin 2) : Prop := (A:ZMod 3) = 5^j.val

instance (A : ℤ) (j : Fin 2) : Decidable (Matches A j) := by unfold Matches; infer_instance

def threeBeta (k : ℕ) (A : ℤ) (j : Fin 2) (b : ℕ) :=
  beta ((A - power5 j b : ℤ) : ZMod (3^k))

def mass3 (k : ℕ) (A : ℤ) (j : Fin 2) :=
  avg (fun b : ZMod (3^(k-1)) => threeBeta k A j b.val)

theorem mass3_eq {k : ℕ} (hk : 1 ≤ k) (A : ℤ) (j : Fin 2) :
    mass3 k A j = if Matches A j then 1/3 else 4/3 := by
  have hu : IsUnit ((5 : ZMod (3^k))^j.val) :=
    (cast_unit (by decide : Nat.Coprime 5 3) k).pow _
  have he := residual_mass 3 25 1 period25_three hu (A : ZMod (3^k))
  dsimp only at he
  simp only [mass3,threeBeta,Int.cast_sub,power5_cast]
  refine he.trans ?_
  rw [red_int,red_pow,show (5 : ZMod (3^k)) = ((5:ℕ) : ZMod (3^k)) from rfl,
    red_nat,min_eq_right hk]
  change beta ((A:ZMod 3) - 5^j.val) = _
  simp only [beta3,sub_eq_zero,Matches]

theorem three_safe {A : ℤ} {j : Fin 2} (h : ¬ Matches A j) (k b : ℕ) :
    0 < threeBeta k A j b := by
  apply beta_unit (by decide)
  rw [Int.cast_sub,power5_three,sub_ne_zero]
  exact h

theorem L2_three_safe {k : ℕ} (hk : 1 ≤ k) {A : ℤ} {j : Fin 2}
    (h : (3:ℤ) ∣ A ∨ ¬ Matches A j) :
    (∀ b : ℕ, 0 < threeBeta k A j b) ∧ mass3 k A j = 4/3 := by
  have hm : ¬ Matches A j := by
    rcases h with h|h
    · have he : (A:ZMod 3) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd A 3).mpr h
      exact fun e => pow_ne_zero j.val (by decide : (5:ZMod 3) ≠ 0) ((show (A:ZMod 3) = _ from e).symm.trans he)
    exact h
  exact ⟨three_safe hm k,by rw [mass3_eq hk,ite_eq_right hm]⟩

theorem choose_three (A : ℤ) : ∃ j : Fin 2, ¬ Matches A j :=
  (by decide : ∀ x : ZMod 3, ∃ j : Fin 2, x ≠ 5^j.val) A

theorem three_center {k : ℕ} (hk : 1 ≤ k) {A : ℤ} {j : Fin 2} (h : Matches A j) :
    ∃ b₀ : ZMod (3^(k-1)), (power5 j b₀.val : ZMod (3^k)) = A := by
  have hu : IsUnit ((5 : ZMod (3^k))^j.val) :=
    (cast_unit (by decide : Nat.Coprime 5 3) k).pow _
  have hn : 3^1 * 3^(k-1) = 3^k := by rw [← pow_add,Nat.add_sub_of_le hk]
  obtain ⟨b,hb⟩ := orbit_cover (Nat.pow_dvd_pow 3 hk) hn hu (period25_three.order k)
    (by rw [red_nat]; exact period25_three.shallow le_rfl) (A : ZMod (3^k)) (by
      rw [red_int,red_pow,show (5 : ZMod (3^k)) = ((5:ℕ) : ZMod (3^k)) from rfl,red_nat]
      exact h)
  exact ⟨b,by rw [power5_cast]; exact hb⟩

end AC.Local
