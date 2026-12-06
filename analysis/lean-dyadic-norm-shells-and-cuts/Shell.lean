import Offset

namespace DyadicShell

open EvenNorm

def FourShell (r : Fin 4) (k : Nat) : Prop := k%4=r.val

theorem unique_shell (k : Nat) :
    ∃ r : Fin 4, FourShell r k ∧ ∀ s : Fin 4, FourShell s k → s=r := by
  refine ⟨⟨k%4,Nat.mod_lt _ (by decide)⟩,rfl,?_⟩
  intro s eq
  exact Fin.ext eq.symm

theorem norms_same_shell {left right : List Label} {h : Nat}
    (p : OffsetOccurrence left right) (valid : Valid h p) (gap : 4 ∣ h) (r : Fin 4) :
    FourShell r p.n ↔ p.l.pair.norm%4=r.val ∧ p.r.pair.norm%4=r.val := by
  have m := Nat.dvd_iff_mod_eq_zero.mp gap
  unfold FourShell
  rw [valid.1,valid.2]
  omega

theorem norm_not_three (p : Pair) : p.norm%4≠3 := by
  intro eq
  have r := OddGapBridge.odd_norm_mod_four p (by omega)
  omega

theorem norm_two_mod_eight (p : Pair) (two : p.norm%4=2) : p.norm%8=2 := by
  have even : 2 ∣ p.norm := Nat.dvd_iff_mod_eq_zero.mpr (by omega)
  have twice := p.twice_half_norm even
  have rem := OddGapBridge.odd_norm_mod_four p.half (by omega)
  omega

theorem shell_two_empty_at_four_mod_eight {left right : List Label} {h : Nat}
    (p : OffsetOccurrence left right) (valid : Valid h p) (gap : h%8=4) : p.n%4≠2 := by
  intro r
  have hl : p.l.pair.norm%4=2 := by have := valid.1; omega
  have hr : p.r.pair.norm%4=2 := by rw [valid.2,r]
  have a := norm_two_mod_eight p.l.pair hl
  have b := norm_two_mod_eight p.r.pair hr
  have l := valid.1
  have r' := valid.2
  omega

def countShell (xs : List α) (offset : α → Nat) (r : Fin 4) : Nat :=
  xs.countP (fun p => offset p%4==r.val)

def countEven (xs : List α) (offset : α → Nat) : Nat :=
  xs.countP (fun p => offset p%2==0)

def profile (xs : List α) (offset : α → Nat) : List Nat :=
  (List.finRange 4).map (countShell xs offset)

theorem partition_counts (xs : List α) (offset : α → Nat) :
    xs.length=countShell xs offset 0+countShell xs offset 1+
      countShell xs offset 2+countShell xs offset 3 := by
  induction xs with
  | nil => simp [countShell]
  | cons x xs ih =>
    have k : offset x%4=0 ∨ offset x%4=1 ∨ offset x%4=2 ∨ offset x%4=3 := by omega
    unfold countShell at *
    simp only [Fin.val_zero,Fin.val_one,show (2 : Fin 4).val=2 by rfl,
      show (3 : Fin 4).val=3 by rfl,List.countP_cons,List.length_cons] at *
    rcases k with h | h | h | h <;> simp [h] <;> omega

theorem even_counts (xs : List α) (offset : α → Nat) :
    countEven xs offset=countShell xs offset 0+countShell xs offset 2 := by
  induction xs with
  | nil => simp [countEven,countShell]
  | cons x xs ih =>
    have k : offset x%4=0 ∨ offset x%4=1 ∨ offset x%4=2 ∨ offset x%4=3 := by omega
    unfold countEven countShell at *
    simp only [List.countP_cons]
    rcases k with h | h | h | h
    · have h' : offset x%2=0 := by omega
      simp [h,h',ih] <;> omega
    · have h' : offset x%2=1 := by omega
      simp [h,h',ih]
    · have h' : offset x%2=0 := by omega
      simp [h,h',ih] <;> omega
    · have h' : offset x%2=1 := by omega
      simp [h,h',ih]

theorem shell_counts {left right : List Label} {h : Nat}
    (xs : List (OffsetOccurrence left right)) (valid : ∀ p ∈ xs, Valid h p) :
    let offset := fun p : OffsetOccurrence left right => p.n
    countShell xs offset 1=xs.length-countEven xs offset ∧
    countShell xs offset 2=countEven xs offset-countShell xs offset 0 ∧
    countShell xs offset 3=0 := by
  let offset := fun p : OffsetOccurrence left right => p.n
  have z : countShell xs offset 3=0 := by
    apply List.countP_eq_zero.mpr
    intro p mem
    have forbid := norm_not_three p.r.pair
    rw [(valid p mem).2] at forbid
    simpa [offset] using forbid
  have sum := partition_counts xs offset
  have even := even_counts xs offset
  change countShell xs offset 1=xs.length-countEven xs offset ∧
    countShell xs offset 2=countEven xs offset-countShell xs offset 0 ∧ countShell xs offset 3=0
  omega

end DyadicShell
