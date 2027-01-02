module

public import A303656lean.LayerPrice

/-! The base layer has two admissible parities for odd differences
and one for even differences. Higher layers have three or none. -/

@[expose] public noncomputable section

namespace AC.Quad

open Finset

variable {q : ℕ+} {m r : ℕ}

theorem tag_square {x : ℕ} {b : Bool} (hr : ¬2 ∣ r) (h : tag r b x) :
    x^2 ≡ b.toNat [MOD 2] := by
  have he : 2 ∣ x ↔ b = false := by
    rw [← h.2]
    exact ⟨fun hx => (Nat.prime_two.coprime_iff_not_dvd.mpr hr).mul_dvd_of_dvd_of_dvd hx h.1,
      fun hx => (dvd_mul_right 2 r).trans hx⟩
  rw [Nat.ModEq,Nat.pow_mod]
  cases b
  · rw [Nat.dvd_iff_mod_eq_zero.mp (he.mpr rfl)]
    decide
  have hn : ¬2 ∣ x := fun hd => Bool.noConfusion (he.mp hd)
  rw [show x % 2 = 1 by omega]
  decide

theorem allowed_odd (q : ℕ+) (hr : ¬2 ∣ r) (hm : r ∣ m)
    (u v : Bool) (hne : (u,v) ≠ (false,false))
    (he : m ≡ u.toNat + v.toNat [MOD 2]) : allowed q m r (u,v) := by
  refine ⟨hne,fun a h => ?_⟩
  rw [← Nat.modEq_and_modEq_iff_modEq_mul (Nat.prime_two.coprime_iff_not_dvd.mpr hr)]
  refine ⟨he.trans ((tag_square hr h.1).add (tag_square hr h.2.1)).symm,?_⟩
  exact hm.modEq_zero_nat.trans (dvd_add (dvd_pow h.1.1 (by decide : 2 ≠ 0))
    (dvd_pow h.2.1.1 (by decide : 2 ≠ 0))).modEq_zero_nat.symm

theorem allowed_even (q : ℕ+) (hr : 2 ∣ r) (hm : 2*r ∣ m)
    (w : Bool × Bool) (hne : w ≠ (false,false)) : allowed q m r w := by
  refine ⟨hne,fun a h => ?_⟩
  have hsq {x : ℕ} (hx : r ∣ x) : 2*r ∣ x^2 := by
    rw [sq]
    exact Nat.mul_dvd_mul (hr.trans hx) hx
  exact hm.modEq_zero_nat.trans (dvd_add (hsq h.1.1) (hsq h.2.1.1)).modEq_zero_nat.symm

theorem price_odd (hq : 2*r ∣ q.val) (hr : ¬2 ∣ r) (hm : r ∣ m) (ho : ¬2 ∣ m) :
    8/(r:ℝ) ≤ price q m r := by
  let s : Finset (Bool × Bool) := {(true,false),(false,true)}
  have he : m ≡ 1 [MOD 2] := by unfold Nat.ModEq; omega
  have h : ∀ w ∈ s, allowed q m r w := by
    intro w hw
    simp only [s,mem_insert,mem_singleton] at hw
    rcases hw with rfl|rfl
    · exact allowed_odd q hr hm _ _ (by decide) he
    exact allowed_odd q hr hm _ _ (by decide) he
  refine le_trans ?_ (price_lower hq s h)
  rw [show s.card = 2 by decide,Nat.cast_ofNat]
  exact le_of_eq (by ring)

theorem price_first (hq : 2*r ∣ q.val) (hr : ¬2 ∣ r) (hm : r ∣ m) (he : 2 ∣ m) :
    4/(r:ℝ) ≤ price q m r := by
  have h := allowed_odd q hr hm true true (by decide)
    (he.modEq_zero_nat.trans (by decide))
  simpa using price_lower hq {(true,true)} (m := m) (by simpa using h)

theorem price_later (hq : 2*r ∣ q.val) (hr : 2 ∣ r) (hm : 2*r ∣ m) :
    12/(r:ℝ) ≤ price q m r := by
  let s : Finset (Bool × Bool) := {(true,true),(false,true),(true,false)}
  have h : ∀ w ∈ s, allowed q m r w := by
    intro w hw
    apply allowed_even q hr hm
    intro he
    rw [he] at hw
    exact (by decide : (false,false) ∉ s) hw
  refine le_trans ?_ (price_lower hq s h)
  rw [show s.card = 3 by decide,Nat.cast_ofNat]
  exact le_of_eq (by ring)

end AC.Quad
