import Std

namespace MovingOffset

/-- The ordinate equation is y² = A(s + dw)² + 2B(s + dw) + C over ℚ. -/
structure Conic where
  A : Rat
  B : Rat
  C : Rat
  s : Rat
  d : Rat

def Conic.u (q : Conic) (w : Rat) : Rat := q.s + q.d * w
def Conic.value (q : Conic) (w : Rat) : Rat :=
  q.A * (q.u w)^2 + 2 * q.B * q.u w + q.C
def Conic.target (q : Conic) : Rat := q.B^2 - q.A * q.C
def Conic.real (q : Conic) (w : Rat) : Rat := q.A * q.u w + q.B
def Conic.offset (q : Conic) (x : Rat) : Rat := ((x - q.B) / q.A - q.s) / q.d
def Ordinate (q : Conic) (w y : Rat) : Prop := y^2 = q.value w
def Norm (A N x y : Rat) : Prop := x^2 - A * y^2 = N

theorem completeSquare (q : Conic) (w y : Rat) :
    (q.real w)^2 - q.A * y^2 - q.target = q.A * (q.value w - y^2) := by
  simp only [Conic.real, Conic.target, Conic.value]
  grind only

theorem forward (q : Conic) {w y : Rat} (h : Ordinate q w y) :
    Norm q.A q.target (q.real w) y := by
  unfold Ordinate at h
  have id := completeSquare q w y
  unfold Norm
  grind only

theorem real_offset (q : Conic) (hA : q.A ≠ 0) (hd : q.d ≠ 0) (x : Rat) :
    q.real (q.offset x) = x := by
  unfold Conic.real Conic.u Conic.offset
  rw [Rat.mul_comm q.d, Rat.div_mul_cancel hd,
      show q.s + ((x - q.B) / q.A - q.s) = (x - q.B) / q.A by grind only,
      Rat.mul_comm q.A, Rat.div_mul_cancel hA]
  grind only

theorem offset_real (q : Conic) (hA : q.A ≠ 0) (hd : q.d ≠ 0) (w : Rat) :
    q.offset (q.real w) = w := by
  unfold Conic.offset Conic.real Conic.u
  rw [show q.A * (q.s + q.d * w) + q.B - q.B = (q.s + q.d * w) * q.A by grind only,
      Rat.mul_div_cancel hA, show q.s + q.d * w - q.s = w * q.d by grind only,
      Rat.mul_div_cancel hd]

theorem backward (q : Conic) (hA : q.A ≠ 0) (hd : q.d ≠ 0) {x y : Rat}
    (h : Norm q.A q.target x y) : Ordinate q (q.offset x) y := by
  have id := completeSquare q (q.offset x) y
  rw [real_offset q hA hd] at id
  unfold Norm at h
  unfold Ordinate
  grind only

theorem exists_iff_norm (q : Conic) (hA : q.A ≠ 0) (hd : q.d ≠ 0) :
    (∃ w y, Ordinate q w y) ↔ ∃ x y, Norm q.A q.target x y := by
  constructor
  · rintro ⟨w, y, h⟩
    exact ⟨q.real w, y, forward q h⟩
  · rintro ⟨x, y, h⟩
    exact ⟨q.offset x, y, backward q hA hd h⟩

theorem target_positive (q : Conic) (hA : 0 < q.A) (hC : q.C < 0) :
    0 < q.target := by
  unfold Conic.target
  have hp := (Rat.mul_neg_iff_of_pos_left hA).mpr hC
  have hs : 0 ≤ q.B ^ 2 := by
    rcases Rat.nonneg_total q.B with h | h
    · exact Rat.pow_nonneg h
    · have hs := Rat.pow_nonneg (n := 2) h
      grind only
  grind only

theorem norm_zero_square (r x y : Rat) :
    Norm (r^2) 0 x y ↔ x = r*y ∨ x = -(r*y) := by
  unfold Norm
  have id : x^2 - r^2*y^2 = (x-r*y)*(x+r*y) := by grind only
  rw [id]
  grind only

theorem norm_zero_nonsquare {A x y : Rat} (hA : ∀ r : Rat, r^2 ≠ A) :
    Norm A 0 x y ↔ x = 0 ∧ y = 0 := by
  unfold Norm
  constructor
  · intro h
    by_cases hy : y = 0
    · simp [hy] at h
      exact ⟨by grind only, hy⟩
    · have he : (x/y)*y = x := Rat.div_mul_cancel hy
      have hfactor : ((x/y)^2 - A) * y^2 = 0 := by
        calc
          ((x/y)^2 - A) * y^2 = ((x/y)*y)^2 - A*y^2 := by grind only
          _ = 0 := by rw [he, h]
      exact False.elim (hA (x/y) (by grind only))
  · rintro ⟨rfl, rfl⟩
    grind only

theorem constant (q : Conic) (hd : q.d = 0) (w y : Rat) :
    Ordinate q w y ↔ Ordinate q 0 y := by
  simp [Ordinate, Conic.value, Conic.u, hd]

theorem constant_of_zero_coefficients (q : Conic) (hA : q.A = 0) (hB : q.B = 0)
    (w y : Rat) : Ordinate q w y ↔ y^2 = q.C := by
  simp only [Ordinate, Conic.value, hA, hB]
  grind only

def Conic.linearOffset (q : Conic) (y : Rat) : Rat :=
  ((y^2 - q.C) / (2*q.B) - q.s) / q.d

theorem linear (q : Conic) (hA : q.A = 0) (hB : q.B ≠ 0) (hd : q.d ≠ 0) (w y : Rat) :
    Ordinate q w y ↔ w = q.linearOffset y := by
  have h2B : 2*q.B ≠ 0 := by grind only
  constructor
  · intro h
    unfold Ordinate Conic.value Conic.u at h
    rw [hA] at h
    unfold Conic.linearOffset
    rw [show y^2-q.C = (q.s+q.d*w)*(2*q.B) by grind only,
        Rat.mul_div_cancel h2B, show q.s+q.d*w-q.s = w*q.d by grind only,
        Rat.mul_div_cancel hd]
  · rintro rfl
    unfold Ordinate Conic.value Conic.u Conic.linearOffset
    rw [hA, Rat.mul_comm q.d, Rat.div_mul_cancel hd,
        show q.s+((y^2-q.C)/(2*q.B)-q.s) = (y^2-q.C)/(2*q.B) by grind only]
    rw [Rat.mul_comm (2*q.B), Rat.div_mul_cancel h2B]
    grind only

/-- The norm tag is guarded, so totalized division cannot manufacture an offset. -/
inductive Certificate where
  | offset (w y : Rat)
  | norm (x y : Rat)
  | integral (w y : Int)
  deriving Repr

def check (q : Conic) : Certificate → Bool
  | .offset w y => decide (y^2 = q.value w)
  | .norm x y => decide (q.A ≠ 0 ∧ q.d ≠ 0 ∧ x^2 - q.A*y^2 = q.target)
  | .integral w y => decide ((y : Rat)^2 = q.value (w : Rat))

def decoded (q : Conic) : Certificate → Rat × Rat
  | .offset w y => (w, y)
  | .norm x y => (q.offset x, y)
  | .integral w y => (w, y)

theorem check_offset (q : Conic) (w y : Rat) :
    check q (.offset w y) = true ↔ Ordinate q w y := by
  simp [check, Ordinate]

theorem check_norm (q : Conic) (x y : Rat) :
    check q (.norm x y) = true ↔ q.A ≠ 0 ∧ q.d ≠ 0 ∧ Norm q.A q.target x y := by
  simp [check, Norm]

theorem check_integral (q : Conic) (w y : Int) :
    check q (.integral w y) = true ↔ Ordinate q (w : Rat) (y : Rat) := by
  simp [check, Ordinate]

theorem check_sound (q : Conic) (c : Certificate) (h : check q c = true) :
    Ordinate q (decoded q c).1 (decoded q c).2 := by
  cases c with
  | offset w y => exact (check_offset q w y).mp h
  | integral w y => exact (check_integral q w y).mp h
  | norm x y =>
    obtain ⟨hA, hd, hn⟩ := (check_norm q x y).mp h
    exact backward q hA hd hn

theorem check_complete (q : Conic) :
    (∃ c, check q c = true) ↔ ∃ w y, Ordinate q w y := by
  constructor
  · rintro ⟨c, hc⟩
    exact ⟨(decoded q c).1, (decoded q c).2, check_sound q c hc⟩
  · rintro ⟨w, y, h⟩
    exact ⟨.offset w y, (check_offset q w y).mpr h⟩

end MovingOffset
