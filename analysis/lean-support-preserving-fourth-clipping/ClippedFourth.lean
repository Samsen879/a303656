import Std

namespace ClippedFourth

/-- Each list occurrence contributes a nonnegative rational. -/
def Nonnegative (xs : List Rat) : Prop := ∀ x ∈ xs, 0 ≤ x

def moment (xs : List Rat) (k : Nat) : Rat := (xs.map (fun x => x ^ k)).sum

def A (xs : List Rat) : Rat := xs.sum

def D3 (xs : List Rat) : Rat := moment xs 3

def R4 (xs : List Rat) : Rat := A xs ^ 4 - moment xs 4

def Y (xs : List Rat) (B : Rat) : Rat := min (A xs) B

theorem total_nonneg (xs : List Rat) (h : Nonnegative xs) : 0 ≤ A xs := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons x xs ih =>
    exact Rat.add_nonneg (h x List.mem_cons_self)
      (ih (fun y hy => h y (List.mem_cons_of_mem x hy)))

theorem contribution_le_total (xs : List Rat) (h : Nonnegative xs) (x : Rat) (hx : x ∈ xs) :
    x ≤ A xs := by
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    have ht : Nonnegative ys := fun z hz => h z (List.mem_cons_of_mem y hz)
    change x ≤ y + A ys
    rcases List.mem_cons.mp hx with rfl | hx
    · have := total_nonneg ys ht
      grind
    · have := ih ht hx
      have := h y List.mem_cons_self
      grind

theorem moment_nonneg (xs : List Rat) (h : Nonnegative xs) (k : Nat) :
    0 ≤ moment xs k := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons x xs ih =>
    exact Rat.add_nonneg (Rat.pow_nonneg (h x List.mem_cons_self))
      (ih (fun y hy => h y (List.mem_cons_of_mem x hy)))

/-- A common upper bound on the entries controls the step between moments. -/
theorem moment_succ_le (xs : List Rat) (h : Nonnegative xs) (C : Rat)
    (hC : ∀ x ∈ xs, x ≤ C) (k : Nat) : moment xs (k + 1) ≤ C * moment xs k := by
  induction xs with
  | nil => simp [moment, Rat.le_refl]
  | cons x xs ih =>
    have bound := Rat.mul_le_mul_of_nonneg_left (hC x List.mem_cons_self)
      (Rat.pow_nonneg (n := k) (h x List.mem_cons_self))
    have rest := ih (fun y hy => h y (List.mem_cons_of_mem x hy))
      (fun y hy => hC y (List.mem_cons_of_mem x hy))
    change x ^ (k + 1) + moment xs (k + 1) ≤ C * (x ^ k + moment xs k)
    rw [Rat.pow_succ, Rat.mul_add, ← Rat.mul_comm (x ^ k) C]
    grind

theorem moment_le_total_pow (xs : List Rat) (h : Nonnegative xs) (k : Nat) :
    moment xs (k + 1) ≤ A xs ^ (k + 1) := by
  induction k with
  | zero => simp [moment, A, Rat.le_refl]
  | succ k ih =>
    calc
      moment xs (k + 1 + 1) ≤ A xs * moment xs (k + 1) :=
        moment_succ_le xs h (A xs) (contribution_le_total xs h) (k + 1)
      _ ≤ A xs * A xs ^ (k + 1) :=
        Rat.mul_le_mul_of_nonneg_left ih (total_nonneg xs h)
      _ = A xs ^ (k + 1 + 1) := by rw [Rat.pow_succ _ (k + 1), Rat.mul_comm]

theorem positive_iff (xs : List Rat) {B : Rat} (hB : 0 < B) :
    0 < Y xs B ↔ 0 < A xs := by
  unfold Y
  rw [Rat.min_def]
  split
  next => rfl
  next h =>
    have hA := Rat.not_le.mp h
    exact iff_of_true hB (by grind)

theorem residual_nonneg (xs : List Rat) (h : Nonnegative xs) : 0 ≤ R4 xs :=
  (Rat.le_iff_sub_nonneg _ _).mp (moment_le_total_pow xs h 3)

/-- The stronger cleared tail bound uses only that the multiplier does not exceed A. -/
theorem tail_cleared (xs : List Rat) (h : Nonnegative xs) {B : Rat} (hBA : B ≤ A xs) :
    B * A xs ^ 3 ≤ R4 xs + B * D3 xs := by
  have h3 : D3 xs ≤ A xs ^ 3 := moment_le_total_pow xs h 2
  have h4 : moment xs 4 ≤ A xs * D3 xs :=
    moment_succ_le xs h (A xs) (contribution_le_total xs h) 3
  have hgap := (Rat.le_iff_sub_nonneg _ _).mp h3
  have hscale := Rat.mul_le_mul_of_nonneg_right hBA hgap
  have hpow : A xs ^ 4 = A xs ^ 3 * A xs := Rat.pow_succ _ 3
  unfold R4
  grind

theorem tail_cube_le (xs : List Rat) (h : Nonnegative xs) {B : Rat}
    (hB : 0 < B) (ht : B < A xs) :
    A xs ^ 3 ≤ D3 xs + R4 xs / B := by
  apply (Lean.Grind.Field.IsOrdered.mul_le_mul_iff_of_pos_right hB).mp
  have hd := Rat.div_mul_cancel (a := R4 xs) (Rat.ne_of_gt hB)
  rw [Rat.add_mul, hd, Rat.mul_comm (A xs ^ 3) B,
    Rat.mul_comm (D3 xs) B, Rat.add_comm (B * D3 xs)]
  exact tail_cleared xs h (Rat.le_of_lt ht)

theorem clipped_fourth_le (xs : List Rat) (h : Nonnegative xs) {B : Rat} (hB : 0 < B) :
    Y xs B ^ 4 ≤ R4 xs + B * D3 xs := by
  unfold Y
  rw [Rat.min_def]
  split
  next hAB =>
    have h4 : moment xs 4 ≤ B * D3 xs :=
      moment_succ_le xs h B (fun x hx => Rat.le_trans (contribution_le_total xs h x hx) hAB) 3
    unfold R4
    grind
  next hAB =>
    have hBA := Rat.le_of_lt (Rat.not_le.mp hAB)
    have hpow : B ^ 3 ≤ A xs ^ 3 := by
      have pos := Rat.le_of_lt hB
      have posA := total_nonneg xs h
      have h2 : B * B ≤ A xs * A xs :=
        Rat.le_trans (Rat.mul_le_mul_of_nonneg_right hBA pos)
          (Rat.mul_le_mul_of_nonneg_left hBA posA)
      have h3 : B * B * B ≤ A xs * A xs * A xs :=
        Rat.le_trans (Rat.mul_le_mul_of_nonneg_right h2 pos)
          (Rat.mul_le_mul_of_nonneg_left hBA (Rat.mul_nonneg posA posA))
      simpa [Rat.pow_succ] using h3
    calc
      B ^ 4 = B * B ^ 3 := by rw [Rat.pow_succ, Rat.mul_comm]
      _ ≤ B * A xs ^ 3 := Rat.mul_le_mul_of_nonneg_left hpow (Rat.le_of_lt hB)
      _ ≤ R4 xs + B * D3 xs := tail_cleared xs h hBA

/-- Equality at a positive singleton cap makes the diagonal coefficient sharp. -/
theorem singleton_at_cap (B : Rat) :
    R4 [B] = 0 ∧ Y [B] B ^ 4 = R4 [B] + B * D3 [B] := by
  simp [A, D3, R4, Y, moment, Rat.min_def, Rat.add_zero, Rat.sub_eq_add_neg,
    Rat.add_neg_cancel, Rat.zero_add, Rat.le_refl, Rat.pow_succ _ 3, Rat.mul_comm]

theorem diagonal_coefficient_sharp {B c : Rat} (hB : 0 < B) (hc : c < 1) :
    R4 [B] + c * (B * D3 [B]) < Y [B] B ^ 4 := by
  obtain ⟨hr, he⟩ := singleton_at_cap B
  have h3 : 0 < D3 [B] := by
    simpa [D3, moment, Rat.add_zero] using Rat.pow_pos (n := 3) hB
  rw [he, hr, Rat.zero_add, Rat.zero_add]
  simpa only [Rat.one_mul] using Rat.mul_lt_mul_of_pos_right hc (Rat.mul_pos hB h3)

end ClippedFourth
