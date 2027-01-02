module

public import A303656lean.SieveDiagonal

/-! Counts for each congruence tested by the sieve on h*j+1. Keep both
sides of the rounding error since the coefficients can have either sign. -/

@[expose] public noncomputable section

namespace AC.Tail.Sieve

open Finset

def progression (h j : ℕ) := h * j + 1

theorem residue {h d : ℕ} (hd : 0 < d) (hc : h.Coprime d) :
    ∃ a < d, ∀ j, d ∣ progression h j ↔ j % d = a := by
  have : NeZero d := ⟨hd.ne'⟩
  let u := ZMod.unitOfCoprime h hc
  let v := (↑u⁻¹:ZMod d) * (-1)
  refine ⟨v.val,v.val_lt,fun j => ?_⟩
  have hv : (j:ZMod d) = v ↔ j % d = v.val := by
    rw [← ZMod.natCast_zmod_val v, ZMod.natCast_eq_natCast_iff]
    simp only [ZMod.natCast_zmod_val,Nat.ModEq,Nat.mod_eq_of_lt v.val_lt]
  rw [← hv,progression,← ZMod.natCast_eq_zero_iff,Nat.cast_add,Nat.cast_mul,Nat.cast_one]
  change (u:ZMod d) * (j:ZMod d) + 1 = 0 ↔ _
  rw [← eq_neg_iff_add_eq_zero,eq_comm,← u.inv_mul_eq_iff_eq_mul]
  exact eq_comm

theorem residue_card {d a : ℕ} (ha : a < d) (N : ℕ) :
    let s := (range N).filter fun j => j % d = a
    N/d ≤ s.card ∧ s.card ≤ N/d+1 := by
  intro s
  have hd : 0 < d := by omega
  constructor
  · rw [← card_range (N/d)]
    apply card_le_card_of_injOn (fun j => d*j + a)
    · intro j hj
      have h := Nat.mul_le_mul_left d (Nat.succ_le_of_lt (mem_range.mp hj))
      rw [Nat.mul_succ] at h
      have ht := Nat.mul_div_le N d
      exact mem_filter.mpr ⟨mem_range.mpr (by dsimp; omega),
        by rw [Nat.mul_add_mod_self_left,Nat.mod_eq_of_lt ha]⟩
    exact fun _ _ _ _ h => Nat.mul_left_cancel hd (Nat.add_right_cancel h)
  refine le_trans (b := (range (N/d+1)).card) ?_ (card_range ..).le
  apply card_le_card_of_injOn (fun j => j/d)
  · intro j hj
    exact mem_range.mpr (Nat.lt_succ_of_le
      (Nat.div_le_div_right (mem_range.mp (mem_filter.mp hj).1).le))
  intro i hi j hj he
  change i / d = j / d at he
  have hm := (mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm
  have h := Nat.mod_add_div i d
  rw [hm,he,Nat.mod_add_div] at h
  exact h.symm

theorem discrepancy {h d : ℕ} (hd : 0 < d) (hc : h.Coprime d) (N : ℕ) :
    |(∑ j ∈ range N, bit (d ∣ progression h j)) - (N:ℝ)/d| ≤ 1 := by
  obtain ⟨a,ha,he⟩ := residue hd hc
  have hs : (∑ j ∈ range N, bit (d ∣ progression h j)) =
      (((range N).filter fun j => j % d = a).card:ℝ) := by
    rw [← sum_boole]
    exact sum_congr rfl fun j _ => by by_cases hj : j % d = a <;> simp [he,hj]
  rw [hs,abs_le]
  obtain ⟨hl,hu⟩ := residue_card ha N
  have h₁ := (Nat.cast_le (α := ℝ)).mpr hl
  have h₂ := (Nat.cast_le (α := ℝ)).mpr hu
  rw [Nat.cast_add,Nat.cast_one] at h₂
  have h₃ : (N:ℝ)/d < (↑(N/d:ℕ):ℝ)+1 := by
    rw [div_lt_iff₀ (Nat.cast_pos.mpr hd)]
    exact_mod_cast (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self (N/d))
  have h₄ : (↑(N/d:ℕ):ℝ) ≤ (N:ℝ)/d := Nat.cast_div_le
  constructor <;> linarith

end AC.Tail.Sieve
