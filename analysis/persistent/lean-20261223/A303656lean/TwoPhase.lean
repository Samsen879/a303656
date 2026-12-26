module

public import A303656lean.TwoMass

/-! L2 at 2, with explicit finite cylinders for the CRT argument. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid Finset

theorem red_value {d n : ℕ} (h : d ∣ n) (c : Parity) (a b : ℕ) :
    red h (value n c a b) = value d c a b := by
  change ZMod.castHom h (ZMod d) _ = _
  simp only [value,map_add,map_mul,map_pow,map_ofNat]

theorem Supports2.mono {k l : ℕ} {A : ℤ} {c : Parity}
    (h : Supports2 k A c) (hl : l ≤ k) : Supports2 l A c := by
  obtain ⟨a,b,hab⟩ := h
  have hr := lower_rep (Nat.pow_dvd_pow 2 hl) ((beta_pos_iff _).mp hab)
  rw [map_sub,red_int,red_value] at hr
  exact ⟨a,b,(beta_pos_iff _).mpr hr⟩

theorem OrbitPeriod.congr {p b e k a a' : ℕ} (h : OrbitPeriod p b e)
    (ha : a ≡ a' [MOD p^(k-e)]) :
    (b : ZMod (p^k))^a = (b : ZMod (p^k))^a' :=
  pow_eq_pow_of_modEq ha ((h k _).mpr (dvd_refl _))

theorem two_congr {k a a' b b' : ℕ} (c : Parity)
    (ha : a ≡ a' [MOD 2^(k-3)]) (hb : b ≡ b' [MOD 2^(k-3)]) :
    value (2^k) c a b = value (2^k) c a' b' := by
  have h₁ : (9 : ZMod (2^k))^a = 9^a' := period9.congr ha
  have h₂ : (25 : ZMod (2^k))^b = 25^b' := period25_two.congr hb
  rw [value,value,h₁,h₂]

theorem support2_cylinder {k : ℕ} {A : ℤ} {c : Parity} (h : Supports2 k A c) :
    ∃ a₀ b₀ : ℕ, ∀ a b : ℕ, a ≡ a₀ [MOD 2^(k-3)] → b ≡ b₀ [MOD 2^(k-3)] →
      0 < beta ((A : ZMod (2^k)) - value (2^k) c a b) := by
  obtain ⟨a₀,b₀,he⟩ := h
  exact ⟨a₀,b₀,fun _ _ ha hb => by rw [two_congr c ha hb]; exact he⟩

theorem two_uniform {k : ℕ} (hk : 3 ≤ k) (c : Parity) (a : ℕ) (z : ZMod (2^k)) :
    ((2^k:ℕ):ℝ) * avg (fun b : ZMod (2^(k-3)) => bit (value (2^k) c a b.val = z)) =
      ((2^3:ℕ):ℝ) * bit (red (Nat.pow_dvd_pow 2 hk) z = center 8 c) := by
  refine coset_atom (Nat.pow_dvd_pow 2 hk)
    (f := fun b : ZMod (2^(k-3)) => value (2^k) c a b.val)
    (a := center (2^3) c) ?_ (fun b => value_red hk le_rfl c a b.val) ?_ z
  · intro b b' he
    have hu : IsUnit ((5 : ZMod (2^k))^c.2.val) :=
      (cast_unit (by decide : Nat.Coprime 5 2) k).pow _
    unfold value at he
    apply orbit_inj hu (period25_two.order k)
    exact add_left_cancel he
  · rw [ZMod.card,← pow_add,Nat.add_sub_of_le hk]

theorem two_pattern (x : ZMod 8) :
    (x.val % 2 = 1 → ∃ i : Fin 2, ∀ c : Parity, ¬good8 (x - center 8 c) ↔ c.1 = i) ∧
    (x.val % 2 = 0 → ∃! c : Parity, ¬good8 (x - center 8 c)) := by
  revert x
  unfold ExistsUnique
  decide

theorem choose_two (A : ℤ) (j : Fin 2) : ∃ i : Fin 2, ∀ k : ℕ, Supports2 k A (i,j) := by
  obtain ⟨i,h⟩ := (by decide :
    ∀ (x : ZMod 8) (j : Fin 2), ∃ i : Fin 2, good8 (x - center 8 (i,j))) A j
  refine ⟨i,fun k => ?_⟩
  exact ((L2_two (le_max_left 3 k) A (i,j)).2.mpr h).mono (le_max_right ..)

end AC.Local
