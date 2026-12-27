module

public import A303656lean.Beta

/-! All small norm table entries checked by reducing finite counts
inside Lean. No external arithmetic certificate is needed. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset

def number {n : ℕ} [NeZero n] (a : ZMod n) :=
  (univ.filter fun w : ZMod n × ZMod n => w.1^2+w.2^2 = a).card

def table8 (x : ZMod 8) : ℕ :=
  if x.val = 3 ∨ x.val = 6 ∨ x.val = 7 then 0
  else if x.val = 0 ∨ x.val = 4 then 1 else 2

def table4 (x : ZMod 4) : ℕ :=
  if x.val = 3 then 0 else if x.val = 1 then 2 else 1

def good8 (x : ZMod 8) : Prop := x.val ∉ ({3,6,7} : Finset ℕ)
instance (x : ZMod 8) : Decidable (good8 x) := by unfold good8; infer_instance

theorem table_entries :
    (∀ x : ZMod 1, number x = 1) ∧ (∀ x : ZMod 2, number x = 2) ∧
    (∀ x : ZMod 3, number x = if x = 0 then 1 else 4) ∧
    (∀ x : ZMod 4, number x = 4 * table4 x) ∧
    (∀ x : ZMod 8, number x = 8 * table8 x) := by
  decide

theorem table_eight :
    (List.range 8).map (fun i => table8 (i : ZMod 8)) = [1,2,2,0,1,2,0,0] ∧
    (List.range 4).map (fun i => table4 (i : ZMod 4)) = [1,2,1,0] := by
  decide

theorem beta_number {n : ℕ} [NeZero n] (a : ZMod n) :
    beta a = (number a:ℝ) / n := beta_count a

theorem beta1 (a : ZMod 1) : beta a = 1 := by
  rw [beta_number,table_entries.1]
  norm_num

theorem beta2 (a : ZMod 2) : beta a = 1 := by
  rw [beta_number,table_entries.2.1]
  norm_num

theorem beta3 (a : ZMod 3) : beta a = if a = 0 then 1/3 else 4/3 := by
  rw [beta_number,table_entries.2.2.1]
  split <;> norm_num

theorem beta4 (a : ZMod 4) : beta a = table4 a := by
  rw [beta_number,table_entries.2.2.2.1,Nat.cast_mul]
  norm_num

theorem beta8 (a : ZMod 8) : beta a = table8 a := by
  rw [beta_number,table_entries.2.2.2.2,Nat.cast_mul]
  norm_num

theorem beta8_pos (a : ZMod 8) : 0 < beta a ↔ good8 a := by
  rw [beta8,Nat.cast_pos]
  exact (by decide : ∀ x : ZMod 8, 0 < table8 x ↔ good8 x) a

theorem beta4_pos (a : ZMod 4) : 0 < beta a ↔ a.val ≠ 3 := by
  rw [beta4,Nat.cast_pos]
  exact (by decide : ∀ x : ZMod 4, 0 < table4 x ↔ x.val ≠ 3) a

end AC.Local
