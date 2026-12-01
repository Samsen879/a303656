import Std

namespace OriginalD13

def norm (x y : Int) : Int := x^2+y^2

def xNumerator (a b d e : Int) : Int := 3*b+2*e-13*(3*a+2*d)
def yNumerator (a b d e : Int) : Int := -2*b+3*e-13*(-2*a+3*d)

theorem coordinate_gate (a b d e : Int) :
    ((26 : Int) ∣ xNumerator a b d e) ∧ ((26 : Int) ∣ yNumerator a b d e) ↔
    a%2 = b%2 ∧ d%2 = e%2 ∧ b%13 = (8*e)%13 := by
  simp only [xNumerator, yNumerator, Int.dvd_iff_emod_eq_zero]
  omega

theorem original_identity (a b d e B C x y U : Int)
    (left : 2*a*b = B-C) (right : 2*d*e = B+C)
    (hx : 26*x = xNumerator a b d e) (hy : 26*y = yNumerator a b d e)
    (hU : U = B+2*norm x y) :
    2*norm x y = U-B ∧
    2*norm (x+3*a) (y-2*a) = U-C ∧
    2*norm (x+2*d) (y+3*d) = U+C ∧
    2*norm (x+3*a+2*d) (y-2*a+3*d) = U+B ∧
    26*U = 169*a^2+b^2+169*d^2+e^2 := by
  unfold xNumerator at hx
  unfold yNumerator at hy
  unfold norm at hU ⊢
  have p : 2*(3*x-2*y) = b-13*a := by omega
  have q : 2*(2*x+3*y) = e-13*d := by omega
  have traceSq : (2*(3*x-2*y))^2+(2*(2*x+3*y))^2 = 52*(x^2+y^2) := by
    grind only
  rw [p,q] at traceSq
  have expandA : (x+3*a)^2+(y-2*a)^2 =
      x^2+y^2+a*(2*(3*x-2*y))+13*a^2 := by grind only
  have expandD : (x+2*d)^2+(y+3*d)^2 =
      x^2+y^2+d*(2*(2*x+3*y))+13*d^2 := by grind only
  have expandBoth : (x+3*a+2*d)^2+(y-2*a+3*d)^2 =
      x^2+y^2+a*(2*(3*x-2*y))+13*a^2+d*(2*(2*x+3*y))+13*d^2 := by
    grind only
  rw [p] at expandA
  rw [q] at expandD
  rw [p,q] at expandBoth
  refine ⟨by omega, ?_, ?_, ?_, ?_⟩
  · rw [expandA]
    grind only
  · rw [expandD]
    grind only
  · rw [expandBoth]
    grind only
  · grind only

/-- Opposite doubled norm values produce the two-square remainder. -/
theorem offset_norm (x y z w U H : Int)
    (low : 2*norm x y = U-H) (high : 2*norm z w = U+H) :
    U^2-H^2 = norm (2*(x*z-y*w)) (2*(x*w+y*z)) := by
  have eq : (U-H)*(U+H) = (2*norm x y)*(2*norm z w) := by rw [low, high]
  unfold norm at eq ⊢
  grind only

theorem cross_trace (a a0 b b0 U U0 T : Int)
    (prod : a*b = a0*b0)
    (current : 26*U = 169*a^2+b^2+T)
    (anchor : 26*U0 = 169*a0^2+b0^2+T) :
    26*a^2*(U-U0) = (a^2-a0^2)*(169*a^2-b0^2) := by
  have products : (a*b)^2 = (a0*b0)^2 := congrArg (· ^ 2) prod
  have expanded : a^2*b^2 = a0^2*b0^2 := by grind only
  have diff : 26*(U-U0) = 169*a^2+b^2-(169*a0^2+b0^2) := by omega
  have scaled := congrArg (fun z : Int => a^2*z) diff
  grind only

private theorem cancel13 (k : Nat) (x y : Int) (unit : ¬ (13 : Int) ∣ y) :
    (13 : Int)^k ∣ x*y ↔ (13 : Int)^k ∣ x := by
  have cop : Nat.gcd 13 y.natAbs = 1 := by
    apply Nat.gcd_eq_one_iff.mpr
    intro c d13 dy
    have tested : ∀ t : Fin 14, (t.val ∣ 13) → t.val = 1 ∨ t.val = 13 := by decide
    rcases tested ⟨c, Nat.lt_succ_of_le (Nat.le_of_dvd (by decide) d13)⟩ d13 with one | same
    · exact one
    · change c = 13 at same
      rw [same] at dy
      exact False.elim (unit (Int.ofNat_dvd_left.mpr dy))
  have cn : Nat.Coprime (13^k) y.natAbs := Nat.gcd_pow_left_of_gcd_eq_one cop
  have transfer (z : Int) : (13 : Int)^k ∣ z ↔ (13 : Nat)^k ∣ z.natAbs := by
    simpa only [Int.natCast_pow] using (Int.ofNat_dvd_left (n := 13^k) (z := z))
  rw [transfer, transfer, Int.natAbs_mul]
  exact ⟨Nat.Coprime.dvd_of_dvd_mul_right cn, fun h => Nat.dvd_mul_right_of_dvd h _⟩

private theorem unitMul {x y : Int} (ux : ¬ (13 : Int) ∣ x) (uy : ¬ (13 : Int) ∣ y) :
    ¬ (13 : Int) ∣ x*y := by
  have h := cancel13 1 x y uy
  simpa only [Int.pow_one] using (fun d => ux (h.mp d))

theorem normalized_trace (s s0 b b0 U U0 T : Int)
    (prod : s*b = s0*b0)
    (current : 26*U = 28561*s^2+b^2+T)
    (anchor : 26*U0 = 28561*s0^2+b0^2+T) :
    26*s^2*(U-U0) = (s^2-s0^2)*(28561*s^2-b0^2) := by
  have products : (s*b)^2 = (s0*b0)^2 := congrArg (· ^ 2) prod
  have expanded : s^2*b^2 = s0^2*b0^2 := by grind only
  have diff : 26*(U-U0) = 28561*s^2+b^2-(28561*s0^2+b0^2) := by omega
  have scaled := congrArg (fun z : Int => s^2*z) diff
  grind only

/-- With a = 13*s and a0 = 13*s0, the original physical phase is
    s % 13 = s0 % 13 = 10. Any common nonzero phase gives the same result. -/
theorem trace_rigidity (s s0 b b0 U U0 T : Int) (k : Nat)
    (prod : s*b = s0*b0)
    (current : 26*U = 28561*s^2+b^2+T)
    (anchor : 26*U0 = 28561*s0^2+b0^2+T)
    (phase : s%13 = s0%13) (us : ¬ (13 : Int) ∣ s) (ub : ¬ (13 : Int) ∣ b0) :
    (13 : Int)^k ∣ U-U0 ↔ (13 : Int)^(k+1) ∣ s-s0 := by
  have unitLeft : ¬ (13 : Int) ∣ 2*s^2 := by
    have unitS2 : ¬ (13 : Int) ∣ s^2 := by
      simpa only [Int.pow_succ, Int.pow_zero, Int.one_mul] using unitMul us us
    exact unitMul (by decide) unitS2
  have unitSum : ¬ (13 : Int) ∣ s+s0 := by
    rw [Int.dvd_iff_emod_eq_zero] at us ⊢
    rw [Int.add_emod, ← phase]
    have lo := Int.emod_nonneg s (by decide : (13 : Int) ≠ 0)
    have hi := Int.emod_lt_of_pos s (by decide : (0 : Int) < 13)
    omega
  have unitRight : ¬ (13 : Int) ∣ 28561*s^2-b0^2 := by
    intro d
    have lead : (13 : Int) ∣ 28561*s^2 := ⟨2197*s^2, by grind only⟩
    have h := Int.dvd_sub lead d
    rw [show 28561*s^2-(28561*s^2-b0^2) = b0*b0 by grind only] at h
    exact unitMul ub ub h
  have relate : ((U-U0)*(2*s^2))*13 = ((s-s0)*(s+s0))*(28561*s^2-b0^2) := by
    calc
      _ = 26*s^2*(U-U0) := by grind only
      _ = (s^2-s0^2)*(28561*s^2-b0^2) := normalized_trace s s0 b b0 U U0 T prod current anchor
      _ = _ := by grind only
  calc
    ((13 : Int)^k ∣ U-U0) ↔ ((13 : Int)^k ∣ (U-U0)*(2*s^2)) :=
      (cancel13 k _ _ unitLeft).symm
    _ ↔ ((13 : Int)^(k+1) ∣ ((U-U0)*(2*s^2))*13) := by
      rw [Int.pow_succ]
      exact (Int.mul_dvd_mul_iff_right (by decide)).symm
    _ ↔ ((13 : Int)^(k+1) ∣ ((s-s0)*(s+s0))*(28561*s^2-b0^2)) := by rw [relate]
    _ ↔ ((13 : Int)^(k+1) ∣ (s-s0)*(s+s0)) := cancel13 (k+1) _ _ unitRight
    _ ↔ ((13 : Int)^(k+1) ∣ s-s0) := cancel13 (k+1) _ _ unitSum

theorem threePowerUnit (m : Nat) : ¬ (13 : Int) ∣ (3 : Int)^m := by
  induction m with
  | zero => decide
  | succ k ih =>
    rw [Int.pow_succ]
    exact unitMul ih (by decide)

/-- The original coordinate joins force the common phase and the unit
    needed by trace_rigidity, given a single unit anchor. -/
theorem oriented_trace_rigidity (s s0 b b0 d e B U U0 : Int) (k : Nat)
    (prod : s*b = s0*b0) (sum : (13*s0)*b0+d*e = B)
    (unitB : ¬ (13 : Int) ∣ B) (unitAnchor : ¬ (13 : Int) ∣ s0)
    (join : ((26 : Int) ∣ xNumerator (13*s) b d e) ∧
            ((26 : Int) ∣ yNumerator (13*s) b d e))
    (join0 : ((26 : Int) ∣ xNumerator (13*s0) b0 d e) ∧
             ((26 : Int) ∣ yNumerator (13*s0) b0 d e))
    (current : 26*U = 28561*s^2+b^2+(169*d^2+e^2))
    (anchor : 26*U0 = 28561*s0^2+b0^2+(169*d^2+e^2)) :
    (13 : Int)^k ∣ U-U0 ↔ (13 : Int)^(k+1) ∣ s-s0 := by
  have phaseB := ((coordinate_gate _ _ _ _).mp join).2.2
  have phaseB0 := ((coordinate_gate _ _ _ _).mp join0).2.2
  have ub : ¬ (13 : Int) ∣ b0 := by
    intro h
    have h8 : (13 : Int) ∣ 8*e :=
      Int.dvd_iff_emod_eq_zero.mpr (phaseB0 ▸ Int.dvd_iff_emod_eq_zero.mp h)
    have he : (13 : Int) ∣ e := by
      rw [Int.mul_comm] at h8
      simpa only [Int.pow_one] using (cancel13 1 e 8 (by decide)).mp h8
    have hde := Int.dvd_trans he (Int.dvd_mul_left d e)
    have hab : (13 : Int) ∣ (13*s0)*b0 := ⟨s0*b0, by grind only⟩
    exact unitB (sum ▸ Int.dvd_add hab hde)
  have db : (13 : Int) ∣ b0-b :=
    Int.dvd_iff_emod_eq_zero.mpr
      (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp (phaseB0.trans phaseB.symm))
  have productDiff : (13 : Int) ∣ (s-s0)*b0 := by
    rw [show (s-s0)*b0 = s*(b0-b) by grind only]
    exact Int.dvd_trans db (Int.dvd_mul_left s (b0-b))
  have ds : (13 : Int) ∣ s-s0 := by
    simpa only [Int.pow_one] using (cancel13 1 (s-s0) b0 ub).mp productDiff
  have phase := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.dvd_iff_emod_eq_zero.mp ds)
  have us : ¬ (13 : Int) ∣ s := by
    rw [Int.dvd_iff_emod_eq_zero] at unitAnchor ⊢
    rwa [phase]
  exact trace_rigidity s s0 b b0 U U0 (169*d^2+e^2) k prod current anchor phase us ub

/-- Read the normalized factor ratio modulo 13^k by cross multiplication.
    The denominator n and the anchor s0 are both units at 13. -/
theorem ratio_precision (s s0 m n : Int) (k : Nat)
    (ratio : n*s = m*s0)
    (anchorUnit : ¬ (13 : Int) ∣ s0) (denomUnit : ¬ (13 : Int) ∣ n) :
    (13 : Int)^k ∣ s-s0 ↔ (13 : Int)^k ∣ m-n := by
  have eq : (s-s0)*n = (m-n)*s0 := by grind only
  calc
    _ ↔ (13 : Int)^k ∣ (s-s0)*n := (cancel13 k _ _ denomUnit).symm
    _ ↔ (13 : Int)^k ∣ (m-n)*s0 := by rw [eq]
    _ ↔ _ := cancel13 k _ _ anchorUnit

end OriginalD13

#print axioms OriginalD13.coordinate_gate
#print axioms OriginalD13.original_identity
#print axioms OriginalD13.cross_trace
#print axioms OriginalD13.trace_rigidity
#print axioms OriginalD13.oriented_trace_rigidity
#print axioms OriginalD13.ratio_precision
#print axioms OriginalD13.offset_norm
