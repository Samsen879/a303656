import Std

namespace D13Height

/-- A certificate for the integer floor of a square root. -/
def SquareFloor (n r : Nat) : Prop := r^2 ≤ n ∧ n < (r+1)^2

theorem squareFloor_le {x n r : Nat} (root : SquareFloor n r) :
    x^2 ≤ n ↔ x ≤ r := by
  constructor
  · intro hx
    by_cases h : x ≤ r
    · exact h
    · have above := Nat.pow_le_pow_left (show r+1 ≤ x by omega) 2
      exact False.elim (Nat.not_le_of_lt root.2 (Nat.le_trans above hx))
  · intro hx
    exact Nat.le_trans (Nat.pow_le_pow_left hx 2) root.1

private theorem signed_square_le {n r : Nat} (root : SquareFloor n r) (t : Int) :
    t^2 ≤ (n : Int) ↔ -(r : Int) ≤ t ∧ t ≤ (r : Int) := by
  rw [← Int.natAbs_pow_two, ← Int.natCast_pow, Int.ofNat_le, squareFloor_le root]
  omega

theorem min_trace (a b A R u : Nat) (product : a*b = A)
    (trace : 26*u = 169*a^2+b^2+R) : R+26*A ≤ 26*u := by
  have square : 0 ≤ (13*(a : Int)-b)^2 := Int.pow_nonneg_of_even (by decide)
  have eq : (13*(a : Int)-b)^2 = 169*(a : Int)^2+(b : Int)^2-26*(a : Int)*b := by
    grind only
  have productInt := congrArg (fun n : Nat => (n : Int)) product
  have traceInt := congrArg (fun n : Nat => (n : Int)) trace
  simp only [Int.natCast_add, Int.natCast_mul, Int.natCast_pow] at productInt traceInt
  rw [eq] at square
  apply Int.ofNat_le.mp
  simp only [Int.natCast_add, Int.natCast_mul]
  have scaled := congrArg (fun z : Int => 26*z) productInt
  grind only

def delta (A W : Nat) : Nat := W^2-676*A^2

private theorem delta_nonnegative {A W : Nat} (h : 26*A ≤ W) : 676*A^2 ≤ W^2 := by
  have w := Nat.pow_le_pow_left h 2
  have eq : (26*A)^2 = 676*A^2 := by grind only
  simpa only [eq] using w

private theorem root_lt_W {A W D : Nat} (positive : 0 < A) (guard : 26*A ≤ W)
    (disc : SquareFloor (delta A W) D) : D < W := by
  have Wpos : 0 < W := by omega
  have h : 0 < 676*A^2 := Nat.mul_pos (by decide) (Nat.pow_pos positive)
  have strict : delta A W < W^2 := Nat.sub_lt (Nat.pow_pos Wpos) h
  exact (Nat.pow_lt_pow_iff_left (by decide : (2 : Nat) ≠ 0)).mp
    (Nat.lt_of_le_of_lt disc.1 strict)

private theorem square_band (W D n q : Nat) (DleW : D ≤ W)
    (disc : SquareFloor n D) :
    (338*(q : Int)-W)^2 ≤ (n : Int) ↔ W-D ≤ 338*q ∧ 338*q ≤ W+D := by
  calc
    _ ↔ -(D : Int) ≤ 338*(q : Int)-W ∧ 338*(q : Int)-W ≤ (D : Int) :=
      signed_square_le disc _
    _ ↔ (↑(W-D) : Int) ≤ (↑(338*q : Nat) : Int) ∧
        (↑(338*q : Nat) : Int) ≤ (↑(W+D) : Int) := by
      simp only [Int.natCast_sub DleW, Int.natCast_add, Int.natCast_mul]
      omega
    _ ↔ _ := by simp only [Int.ofNat_le]

/-- The quartic gate itself, before imposing the divisor or orientation gate. -/
theorem quartic_clip (a A W D : Nat) (guard : 26*A ≤ W)
    (disc : SquareFloor (delta A W) D) :
    169*a^4+A^2 ≤ W*a^2 ↔ W-D ≤ 338*a^2 ∧ 338*a^2 ≤ W+D := by
  have eq : (338*(a : Int)^2-W)^2-(delta A W : Int) =
      676*(169*(a : Int)^4+(A : Int)^2-(W : Int)*(a : Int)^2) := by
    simp only [delta, Int.natCast_sub (delta_nonnegative guard), Int.natCast_pow, Int.natCast_mul]
    grind only
  have DleW : D ≤ W :=
    (Nat.pow_le_pow_iff_left (by decide : (2 : Nat) ≠ 0)).mp
      (Nat.le_trans disc.1 (Nat.sub_le _ _))
  calc
    _ ↔ ((↑(169*a^4+A^2 : Nat) : Int) ≤ (↑(W*a^2 : Nat) : Int)) := Int.ofNat_le.symm
    _ ↔ 676*(169*(a : Int)^4+(A : Int)^2-(W : Int)*(a : Int)^2) ≤ 0 := by
      simp only [Int.natCast_add, Int.natCast_mul, Int.natCast_pow]
      omega
    _ ↔ (338*(a : Int)^2-W)^2 ≤ (delta A W : Int) := by rw [← eq]; omega
    _ ↔ _ := by
      simpa only [Int.natCast_pow] using square_band W D (delta A W) (a^2) DleW disc

/-- Clear the positive square of the divisor. -/
theorem discriminant_clip (a b A W D : Nat) (ha : 0 < a)
    (product : a*b = A) (guard : 26*A ≤ W) (disc : SquareFloor (delta A W) D) :
    169*a^2+b^2 ≤ W ↔ W-D ≤ 338*a^2 ∧ 338*a^2 ≤ W+D := by
  have sq := congrArg (fun n : Nat => n^2) product
  have eq : (169*a^2+b^2)*a^2 = 169*a^4+A^2 := by grind only
  calc
    _ ↔ (169*a^2+b^2)*a^2 ≤ W*a^2 :=
      (Nat.mul_le_mul_right_iff (Nat.pow_pos ha)).symm
    _ ↔ 169*a^4+A^2 ≤ W*a^2 := by rw [eq]
    _ ↔ _ := quartic_clip a A W D guard disc

theorem endpoint_clip (a W D lo hi : Nat) (small : D < W)
    (lowerRoot : SquareFloor ((W-D-1)/338) lo)
    (upperRoot : SquareFloor ((W+D)/338) hi) :
    (W-D ≤ 338*a^2 ∧ 338*a^2 ≤ W+D) ↔ lo+1 ≤ a ∧ a ≤ hi := by
  have low : (W-D-1)/338 < a^2 ↔ lo+1 ≤ a := by
    have h := squareFloor_le (x := a) lowerRoot
    omega
  have divLow := Nat.div_lt_iff_lt_mul (x := W-D-1) (y := a^2)
    (by decide : 0 < (338 : Nat))
  have divHigh := Nat.le_div_iff_mul_le (x := a^2) (y := W+D)
    (by decide : 0 < (338 : Nat))
  rw [Nat.mul_comm (a^2) 338] at divLow divHigh
  have high := squareFloor_le (x := a) upperRoot
  omega

theorem quartic_interval (a A W D lo hi : Nat) (hA : 0 < A) (guard : 26*A ≤ W)
    (disc : SquareFloor (delta A W) D)
    (lowerRoot : SquareFloor ((W-D-1)/338) lo)
    (upperRoot : SquareFloor ((W+D)/338) hi) :
    169*a^4+A^2 ≤ W*a^2 ↔ lo+1 ≤ a ∧ a ≤ hi :=
  (quartic_clip a A W D guard disc).trans
    (endpoint_clip a W D lo hi (root_lt_W hA guard disc) lowerRoot upperRoot)

theorem below_minimum (a b A R U V : Nat) (product : a*b = A)
    (trace : 26*U = 169*a^2+b^2+R) (cut : 26*V < R+26*A) : V < U := by
  have bound := min_trace a b A R U product trace
  omega

/-- The published strict-low, inclusive-high height band at fixed R. -/
theorem exact_height (a b A B R U V W D lo hi : Nat)
    (ha : 0 < a) (hA : 0 < A) (product : a*b = A)
    (trace : 26*U = 169*a^2+b^2+R)
    (bottom : 26*B < R+26*A) (top : R+26*A ≤ 26*V)
    (ceiling : SquareFloor (2*B^2+25) V) (width : W = 26*V-R)
    (disc : SquareFloor (delta A W) D)
    (lowerRoot : SquareFloor ((W-D-1)/338) lo)
    (upperRoot : SquareFloor ((W+D)/338) hi) :
    (25+B^2 < 25+U^2 ∧ 25+U^2 ≤ 2*(25+B^2)) ↔ lo+1 ≤ a ∧ a ≤ hi := by
  have hmin := min_trace a b A R U product trace
  have low : 25+B^2 < 25+U^2 := by
    have h : B < U := by omega
    have sq := Nat.pow_lt_pow_left h (by decide : (2 : Nat) ≠ 0)
    omega
  have guard : 26*A ≤ W := by omega
  have upper : 25+U^2 ≤ 2*(25+B^2) ↔ 169*a^2+b^2 ≤ W := by
    have sq := squareFloor_le (x := U) ceiling
    omega
  exact (and_iff_right low).trans (upper.trans
    ((discriminant_clip a b A W D ha product guard disc).trans
      (endpoint_clip a W D lo hi (root_lt_W hA guard disc) lowerRoot upperRoot)))

end D13Height

#print axioms D13Height.exact_height

namespace D13Height

/-- Fast proposal only. Every accepted endpoint requires a separate SquareFloor
    proof. An inaccurate seed or insufficient fuel cannot certify an endpoint. -/
def newton (n : Nat) : Nat → Nat → Nat
  | 0, g => g
  | fuel+1, g =>
    let t := (g+n/g)/2
    if t < g then newton n fuel t else g

def rootCandidate (n seedExponent : Nat) : Nat := newton n 32 (2^seedExponent)

end D13Height

#print axioms D13Height.quartic_interval
