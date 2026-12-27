module

public import A303656lean.Criterion
public import Mathlib.NumberTheory.Multiplicity

/-! Exact periods of the generators in L2 via the lifting-the-exponent
formulas, including exponent zero and the shallow levels. -/

@[expose] public noncomputable section

namespace AC.Local

def OrbitPeriod (p b e : ℕ) : Prop :=
  ∀ k a : ℕ, (b : ZMod (p^k))^a = 1 ↔ p^(k-e) ∣ a

theorem shift_enat (k e : ℕ) (x : ℕ∞) :
    (k:ℕ∞) ≤ (e:ℕ∞) + x ↔ ((k-e:ℕ):ℕ∞) ≤ x := by
  by_cases h : e ≤ k
  · have he : (k:ℕ∞) = (e:ℕ∞) + ((k-e:ℕ):ℕ∞) := by
      rw [← ENat.natCast_add,Nat.add_sub_of_le h]
    rw [he,ENat.add_le_add_iff_left (by simp)]
  · have he := Nat.le_of_not_ge h
    have h' := ENat.natCast_le_natCast.mpr he
    rw [Nat.sub_eq_zero_of_le he,Nat.cast_zero]
    exact iff_of_true (h'.trans le_self_add) zero_le

theorem cast_pow_iff (p b k a : ℕ) :
    (b : ZMod (p^k))^a = 1 ↔
      (k:ℕ∞) ≤ emultiplicity (p:ℤ) ((b:ℤ)^a - 1^a) := by
  rw [← pow_dvd_iff_le_emultiplicity,← Nat.cast_pow (α := ℤ) p k,← ZMod.intCast_zmod_eq_zero_iff_dvd,
    Int.cast_sub,Int.cast_pow,Int.cast_natCast,one_pow,Int.cast_one,sub_eq_zero]

theorem two_period {b : ℕ} (hb : 4 ∣ (b:ℤ)-1)
    (ho : ¬ 2 ∣ (b:ℤ)) (h₃ : (2:ℤ)^3 ∣ (b:ℤ)-1) (h₄ : ¬(2:ℤ)^4 ∣ (b:ℤ)-1) :
    OrbitPeriod 2 b 3 := by
  intro k a
  have e : emultiplicity 2 ((b:ℤ)-1) = ((3:ℕ):ℕ∞) :=
    emultiplicity_eq_of_dvd_of_not_dvd h₃ h₄
  rw [cast_pow_iff,Nat.cast_ofNat,Int.two_pow_sub_pow' a hb ho,e,
    shift_enat,← pow_dvd_iff_le_emultiplicity]
  exact_mod_cast (Iff.rfl : 2^(k-3) ∣ a ↔ 2^(k-3) ∣ a)

theorem period9 : OrbitPeriod 2 9 3 := by
  exact two_period (by decide) (by decide) (by decide) (by decide)

theorem period25_two : OrbitPeriod 2 25 3 := by
  exact two_period (by decide) (by decide) (by decide) (by decide)

theorem period25_three : OrbitPeriod 3 25 1 := by
  intro k a
  have e : emultiplicity ((3:ℕ):ℤ) (((25:ℕ):ℤ)-1) = ((1:ℕ):ℕ∞) :=
    emultiplicity_eq_of_dvd_of_not_dvd (by decide) (by decide)
  rw [cast_pow_iff,Int.emultiplicity_pow_sub_pow (by decide : Nat.Prime 3)
    (by decide) (by decide : ((3:ℕ):ℤ) ∣ ((25:ℕ):ℤ)-1) (by decide) a,
    e,shift_enat,← pow_dvd_iff_le_emultiplicity]

theorem OrbitPeriod.order {p b e : ℕ} (h : OrbitPeriod p b e) (k : ℕ) :
    orderOf (b : ZMod (p^k)) = p^(k-e) := by
  exact Nat.dvd_antisymm (orderOf_dvd_iff_pow_eq_one.mpr ((h k _).mpr (dvd_refl _)))
    ((h k _).mp (pow_orderOf_eq_one _))

end AC.Local
