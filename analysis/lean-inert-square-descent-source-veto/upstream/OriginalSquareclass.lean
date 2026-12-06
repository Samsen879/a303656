import SquareclassTransfer

namespace OriginalSquareclass
open SquareclassTransfer

/-- This applies to the complete 7/42 layer, without an orbit premise. -/
theorem layer28_identity {n u v : Nat}
    (hr : n = 4+7*u^2) (hs : n = 32+42*v^2) :
    n = 28+u^2+(6*v)^2 := by
  have hn : n = 28+(1*u)^2+(6*v)^2 :=
    weightedTransferNat (a := 1) (b := 6) (m := 7)
      (r := 4) (s := 32) (A := 7) (B := 42)
      (by decide) (by decide) (by decide) (by decide) (by decide) hr hs
  simpa using hn

theorem label_shifts_28 : shift 1 2 = 28 ∧ shift 3 0 = 28 := by decide

theorem layer28_labels {n u v : Nat}
    (hr : n = 4+7*u^2) (hs : n = 32+42*v^2) :
    AtLabel n 1 2 ∧ AtLabel n 3 0 := by
  have h := layer28_identity hr hs
  exact ⟨⟨u, 6*v, h⟩, ⟨u, 6*v, h⟩⟩

def step (u v : Nat) : Nat × Nat := (5*u+12*v,2*u+5*v)

private theorem square_add (x y : Nat) :
    (x+y)^2 = x^2 + 2*(x*y) + y^2 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.add_mul, Nat.mul_add]
  rw [Nat.mul_comm y x]
  omega

theorem step_norm (u v : Nat) :
    (step u v).1^2 + 6*v^2 = u^2 + 6*(step u v).2^2 := by
  change (5*u+12*v)^2 + 6*v^2 = u^2 + 6*(2*u+5*v)^2
  rw [square_add (5*u) (12*v), square_add (2*u) (5*v)]
  simp only [Nat.mul_pow]
  have h₁ : (5*u)*(12*v) = 60*(u*v) := by
    calc
      _ = (5*12)*(u*v) := by ac_rfl
      _ = _ := rfl
  have h₂ : (2*u)*(5*v) = 10*(u*v) := by
    calc
      _ = (2*5)*(u*v) := by ac_rfl
      _ = _ := rfl
  rw [h₁,h₂]
  simp only [show (5:Nat)^2=25 by decide, show (12:Nat)^2=144 by decide,
    show (2:Nat)^2=4 by decide]
  omega

theorem step_preserves {u v : Nat} (h : u^2 = 6*v^2+4) :
    (step u v).1^2 = 6*(step u v).2^2+4 := by
  have hn := step_norm u v
  omega

theorem step_increases {u v : Nat} (hu : 0 < u) (hv : 0 < v) :
    u < (step u v).1 ∧ v < (step u v).2 := by
  unfold step
  constructor <;> omega

def orbit : Nat → Nat × Nat
  | 0 => (10,4)
  | j+1 => step (orbit j).1 (orbit j).2

def target (j : Nat) : Nat := 4+7*(orbit j).1^2

theorem orbit_pos (j : Nat) : 0 < (orbit j).1 ∧ 0 < (orbit j).2 := by
  induction j with
  | zero => decide
  | succ j ih =>
    obtain ⟨hu,hv⟩ := step_increases ih.1 ih.2
    exact ⟨Nat.lt_trans ih.1 hu,Nat.lt_trans ih.2 hv⟩

theorem orbit_invariant (j : Nat) : (orbit j).1^2 = 6*(orbit j).2^2+4 := by
  induction j with
  | zero => decide
  | succ j ih => exact step_preserves ih

theorem orbit_source_rows (j : Nat) :
    target j = 4+7*(orbit j).1^2 ∧ target j = 32+42*(orbit j).2^2 := by
  refine ⟨rfl,?_⟩
  have h := orbit_invariant j
  unfold target
  omega

theorem orbit_labels (j : Nat) : AtLabel (target j) 1 2 ∧ AtLabel (target j) 3 0 :=
  layer28_labels (orbit_source_rows j).1 (orbit_source_rows j).2

theorem target_grows (j : Nat) : target j < target (j+1) := by
  have h := step_increases (orbit_pos j).1 (orbit_pos j).2
  have hu : (orbit j).1 < (orbit (j+1)).1 := h.1
  have hp := Nat.pow_lt_pow_left hu (by decide : (2 : Nat) ≠ 0)
  unfold target
  omega

theorem target_strict_increase {i j : Nat} (h : i<j) : target i<target j := by
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases hEq : i=j
    · simpa [hEq] using target_grows j
    · exact Nat.lt_trans (ih (by omega)) (target_grows j)

theorem initial_values :
    target 0 = 704 ∧ target 1 = 67232 ∧ target 2 = 6586304 := by decide

private theorem impossible8 : ∀ a b : Fin 8, (a.val^2+b.val^2)%8 ≠ 6 := by decide
private theorem impossible9 : ∀ a b : Fin 9,
    (a.val^2+b.val^2)%9 ≠ 3 ∧ (a.val^2+b.val^2)%9 ≠ 6 := by decide

/-- Independent exact original-menu transfer control at n=16, with 3/6. -/
theorem different_layer_control :
    16 = 4+3*2^2 ∧ 16 = 10+6*1^2 ∧
    ¬ AtLabel 16 1 0 ∧ ¬ AtLabel 16 2 0 ∧ AtLabel 16 1 1 := by
  have eq : (16 : Nat) = 8+(1*2)^2+(2*1)^2 :=
    weightedTransferNat (a := 1) (b := 2) (m := 3)
      (r := 4) (s := 10) (A := 3) (B := 6)
      (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  have h12 : ¬TwoSquares 12 := noNormAtResidue (m := 9) (by decide)
     (fun a b => (impossible9 a b).1)
  have h6 : ¬TwoSquares 6 := noNormAtResidue (m := 9) (by decide)
     (fun a b => (impossible9 a b).2)
  exact ⟨by decide, by decide, missesLabel (by decide) h12,
    missesLabel (by decide) h6, ⟨1*2,2*1,eq⟩⟩

theorem n74_failed_premises_are_insufficient :
    ¬AtLabel 74 1 0 ∧ ¬AtLabel 74 3 1 ∧
    ¬AtLabel 74 1 2 ∧ ¬AtLabel 74 3 0 ∧ AtLabel 74 0 0 := by
  have n70 : ¬TwoSquares 70 := noNormAtResidue (m := 8) (by decide) impossible8
  have n42 : ¬TwoSquares 42 := noNormAtResidue (m := 9) (by decide)
    (fun a b => (impossible9 a b).2)
  have n46 : ¬TwoSquares 46 := noNormAtResidue (m := 8) (by decide) impossible8
  exact ⟨missesLabel (by decide) n70,missesLabel (by decide) n42,
    missesLabel (by decide) n46,missesLabel (by decide) n46,⟨6,6,by decide⟩⟩

theorem n74_not_exact_layer :
    ¬ ∃ u v : Nat, 74 = 4+7*u^2 ∧ 74 = 32+42*v^2 := by
  intro h
  obtain ⟨u,v,h₁,h₂⟩ := h
  exact n74_failed_premises_are_insufficient.2.2.1 (layer28_labels h₁ h₂).1

#eval [target 0,target 1,target 2]
#eval [shift 1 2,shift 3 0]
#eval [16-shift 1 0,16-shift 2 0,16-shift 1 1]
#eval [74-shift 1 0,74-shift 3 1,74-shift 1 2,74-shift 0 0]

#print axioms SquareclassTransfer.weightedTransfer
#print axioms SquareclassTransfer.weightedTransferNat
#print axioms OriginalSquareclass.label_shifts_28
#print axioms OriginalSquareclass.layer28_labels
#print axioms OriginalSquareclass.step_preserves
#print axioms OriginalSquareclass.step_increases
#print axioms OriginalSquareclass.orbit_source_rows
#print axioms OriginalSquareclass.orbit_labels
#print axioms OriginalSquareclass.target_strict_increase
#print axioms OriginalSquareclass.different_layer_control
#print axioms OriginalSquareclass.n74_failed_premises_are_insufficient
#print axioms OriginalSquareclass.n74_not_exact_layer

end OriginalSquareclass
