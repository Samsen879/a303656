import Std

namespace PackedConvolution

/-- Little-endian positional packing of nonnegative coefficients. -/
def pack (base : Nat) : List Nat → Nat
  | [] => 0
  | a :: as => a + base * pack base as

/-- Finite coefficients are extended by zero outside the list. -/
def coeff : List Nat → Nat → Nat
  | [], _ => 0
  | a :: _, 0 => a
  | _ :: as, k + 1 => coeff as k

def addCoeffs : List Nat → List Nat → List Nat
  | [], ys => ys
  | xs, [] => xs
  | a :: as, b :: bs => (a + b) :: addCoeffs as bs

/-- Shift and add the rows of the ordinary convolution. -/
def convolve : List Nat → List Nat → List Nat
  | [], _ => []
  | a :: as, ys => addCoeffs (ys.map (a * ·)) (0 :: convolve as ys)

private theorem length_addCoeffs (xs ys : List Nat) :
    (addCoeffs xs ys).length = max xs.length ys.length := by
  induction xs generalizing ys with
  | nil => simp [addCoeffs]
  | cons a as ih =>
    cases ys with
    | nil => simp [addCoeffs]
    | cons b bs =>
      simp only [addCoeffs, List.length_cons, ih]
      omega

/-- For nonempty operands the ordinary convolution occupies the expected number of slots. -/
theorem length_convolve {xs ys : List Nat} (hx : 0 < xs.length) (hy : 0 < ys.length) :
    (convolve xs ys).length = xs.length + ys.length - 1 := by
  induction xs with
  | nil => simp at hx
  | cons a as ih =>
    simp only [convolve, length_addCoeffs, List.length_map, List.length_cons]
    cases as with
    | nil =>
      simp only [convolve, List.length_nil]
      omega
    | cons b bs =>
      have hTail := ih (by simp)
      simp only [List.length_cons] at hTail ⊢
      rw [hTail]
      omega

/-- The ordinary diagonal sum, with zero padding. -/
def diagonal (xs ys : List Nat) (k : Nat) : Nat :=
  ((List.range (k + 1)).map (fun i => coeff xs i * coeff ys (k - i))).sum

theorem pack_add (base : Nat) (xs ys : List Nat) :
    pack base (addCoeffs xs ys) = pack base xs + pack base ys := by
  induction xs generalizing ys with
  | nil => simp [addCoeffs, pack]
  | cons a as ih =>
    cases ys with
    | nil => simp [addCoeffs, pack]
    | cons b bs =>
      simp only [addCoeffs, pack, ih, Nat.mul_add]
      ac_rfl

theorem pack_scale (base a : Nat) (xs : List Nat) :
    pack base (xs.map (a * ·)) = a * pack base xs := by
  induction xs with
  | nil => simp [pack]
  | cons b bs ih =>
    simp only [List.map_cons, pack, ih, Nat.mul_add, Nat.mul_left_comm base a]

theorem pack_convolve (base : Nat) (xs ys : List Nat) :
    pack base (convolve xs ys) = pack base xs * pack base ys := by
  induction xs with
  | nil => simp [convolve, pack]
  | cons a as ih =>
    simp only [convolve, pack_add, pack_scale, pack, Nat.zero_add, ih, Nat.add_mul, Nat.mul_assoc]

private theorem coeff_add (xs ys : List Nat) (k : Nat) :
    coeff (addCoeffs xs ys) k = coeff xs k + coeff ys k := by
  induction xs generalizing ys k with
  | nil => simp [addCoeffs, coeff]
  | cons a as ih =>
    cases ys with
    | nil => simp [addCoeffs, coeff]
    | cons b bs =>
      cases k with
      | zero => rfl
      | succ k => exact ih bs k

private theorem coeff_scale (a : Nat) (xs : List Nat) (k : Nat) :
    coeff (xs.map (a * ·)) k = a * coeff xs k := by
  induction xs generalizing k with
  | nil => simp [coeff]
  | cons b bs ih =>
    cases k with
    | zero => rfl
    | succ k => exact ih k

private theorem convolve_head (a : Nat) (as ys : List Nat) :
    coeff (convolve (a :: as) ys) 0 = a * coeff ys 0 := by
  simp [convolve, coeff_add, coeff_scale, coeff]

private theorem convolve_succ (a : Nat) (as ys : List Nat) (k : Nat) :
    coeff (convolve (a :: as) ys) (k+1) =
      a * coeff ys (k+1) + coeff (convolve as ys) k := by
  simp only [convolve, coeff_add, coeff_scale, coeff]

theorem coeff_convolve (xs ys : List Nat) (k : Nat) :
    coeff (convolve xs ys) k = diagonal xs ys k := by
  induction xs generalizing k with
  | nil =>
    simp only [diagonal, convolve, coeff, Nat.zero_mul]
    have hZero (l : List Nat) : (l.map (fun _ => 0 : Nat → Nat)).sum = 0 := by
      induction l <;> simp_all
    exact (hZero _).symm
  | cons a as ih =>
    cases k with
    | zero => simp [convolve_head, diagonal, coeff]
    | succ k =>
      rw [convolve_succ, ih]
      unfold diagonal
      rw [List.range_succ_eq_map (n := k+1)]
      simp only [List.map_cons, List.sum_cons, List.map_map, Function.comp_def,
        coeff, Nat.sub_zero, Nat.succ_sub_succ_eq_sub]

private theorem reverse_range (k : Nat) :
    (List.range (k + 1)).reverse = (List.range (k + 1)).map (k - ·) := by
  apply List.ext_getElem
  · simp
  · intro j hj hMap
    have hj' : j < k+1 := by simpa using hj
    simp only [List.getElem_reverse, List.getElem_map, List.getElem_range, List.length_range]
    omega

theorem diagonal_comm (xs ys : List Nat) (k : Nat) :
    diagonal xs ys k = diagonal ys xs k := by
  unfold diagonal
  rw [← List.sum_reverse_nat ((List.range (k+1)).map (fun i => coeff xs i * coeff ys (k-i))),
    ← List.map_reverse, reverse_range, List.map_map]
  congr 1
  apply List.map_congr_left
  intro i hi
  have hil : i ≤ k := by have := List.mem_range.mp hi; omega
  have he : k-(k-i) = i := by omega
  simp only [Function.comp_def, he, Nat.mul_comm]

private theorem coeff_le {xs : List Nat} {cap : Nat} (h : ∀ a ∈ xs, a ≤ cap) (k : Nat) :
    coeff xs k ≤ cap := by
  induction xs generalizing k with
  | nil => exact Nat.zero_le cap
  | cons a as ih =>
    cases k with
    | zero => exact h a List.mem_cons_self
    | succ k => exact ih (fun b hb => h b (List.mem_cons_of_mem _ hb)) k

private theorem convolution_bound_left {xs ys : List Nat} {capX capY : Nat}
    (hx : ∀ a ∈ xs, a ≤ capX) (hy : ∀ b ∈ ys, b ≤ capY) (k : Nat) :
    coeff (convolve xs ys) k ≤ xs.length * (capX * capY) := by
  induction xs generalizing k with
  | nil => simp [convolve, coeff]
  | cons a as ih =>
    have ha := hx a List.mem_cons_self
    have hTail : ∀ b ∈ as, b ≤ capX := fun b hb => hx b (List.mem_cons_of_mem _ hb)
    rw [List.length_cons, Nat.succ_mul]
    cases k with
    | zero =>
      rw [convolve_head]
      exact Nat.le_trans (Nat.mul_le_mul ha (coeff_le hy 0)) (Nat.le_add_left _ _)
    | succ k =>
      rw [convolve_succ, Nat.add_comm]
      exact Nat.add_le_add (ih hTail k) (Nat.mul_le_mul ha (coeff_le hy (k+1)))

theorem diagonal_bound {xs ys : List Nat} {capX capY : Nat}
    (hx : ∀ a ∈ xs, a ≤ capX) (hy : ∀ b ∈ ys, b ≤ capY) (k : Nat) :
    diagonal xs ys k ≤ min xs.length ys.length * (capX * capY) := by
  have hLeft := convolution_bound_left hx hy k
  rw [coeff_convolve] at hLeft
  have hRight := convolution_bound_left hy hx k
  rw [coeff_convolve, ← diagonal_comm xs ys, Nat.mul_comm capY capX] at hRight
  rcases Nat.le_total xs.length ys.length with h | h
  · simpa only [Nat.min_eq_left h] using hLeft
  · simpa only [Nat.min_eq_right h] using hRight

def digit (base value k : Nat) : Nat := (value / base^k) % base

theorem digit_pack {base : Nat} (hBase : 0 < base) {xs : List Nat}
    (hBound : ∀ a ∈ xs, a < base) (k : Nat) :
    digit base (pack base xs) k = coeff xs k := by
  induction xs generalizing k with
  | nil => simp [pack, digit, coeff]
  | cons a as ih =>
    have ha := hBound a List.mem_cons_self
    cases k with
    | zero => simp [digit, pack, coeff, Nat.mod_eq_of_lt ha]
    | succ k =>
      simp only [digit, pack, coeff, Nat.pow_succ', ← Nat.div_div_eq_div_mul,
        Nat.add_mul_div_left _ _ hBase, Nat.div_eq_of_lt ha, Nat.zero_add]
      exact ih (fun b hb => hBound b (List.mem_cons_of_mem _ hb)) k

private theorem mem_coeff_exists {xs : List Nat} {a : Nat} (ha : a ∈ xs) :
    ∃ k, coeff xs k = a := by
  induction xs with
  | nil => simp at ha
  | cons b bs ih =>
    rcases List.mem_cons.mp ha with rfl | ht
    · exact ⟨0, rfl⟩
    · obtain ⟨k, hk⟩ := ih ht
      exact ⟨k+1, hk⟩

theorem convolution_digits {base : Nat} {xs ys : List Nat} {capX capY : Nat}
    (hx : ∀ a ∈ xs, a ≤ capX) (hy : ∀ b ∈ ys, b ≤ capY)
    (hWidth : min xs.length ys.length * (capX * capY) < base) :
    ∀ a ∈ convolve xs ys, a < base := by
  intro a ha
  obtain ⟨i, hi⟩ := mem_coeff_exists ha
  rw [← hi, coeff_convolve]
  exact Nat.lt_of_le_of_lt (diagonal_bound hx hy i) hWidth

/-- An explicit uniform bound strictly below the packing radix precludes all carries. -/
theorem digit_convolution {base : Nat} {xs ys : List Nat} {capX capY : Nat}
    (hx : ∀ a ∈ xs, a ≤ capX) (hy : ∀ b ∈ ys, b ≤ capY)
    (hWidth : min xs.length ys.length * (capX * capY) < base) (k : Nat) :
    digit base (pack base xs * pack base ys) k = diagonal xs ys k := by
  have hBase : 0 < base := Nat.lt_of_le_of_lt (Nat.zero_le _) hWidth
  rw [← pack_convolve, ← coeff_convolve]
  exact digit_pack hBase (convolution_digits hx hy hWidth) k

end PackedConvolution
