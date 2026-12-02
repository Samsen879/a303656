import Kernel

namespace D13Gaussian

def norm (x y : Int) : Int := x*x + y*y

def signedLeft (x y : Int) : Int := 2*(3*x - 2*y)

def signedHeight (x y : Int) : Int := 2*(2*x + 3*y)

/-- Original points z, z+(3-2i)a, z+(2+3i)d, and z+(3-2i)a+(2+3i)d. -/
structure Corners (B C U A S a b d t : Nat) (x y : Int) : Prop where
  minus : 2*A + C = B
  plus : 2*S = B + C
  axes : a*b = A
  cross : d*t = S
  baseNorm : 2*norm x y + B = U
  alongA : 2*norm (x+3*a) (y-2*a) + C = U
  alongD : 2*norm (x+2*d) (y+3*d) = (U : Int)+C
  opposite : 2*norm (x+3*a+2*d) (y-2*a+3*d) = (U : Int)+B

/-- The two oriented linear traces follow by subtracting the base norm
from each adjacent norm and cancelling its positive step. -/
theorem oriented_traces {B C U A S a b d t : Nat} {x y : Int}
    (ha : 0 < a) (hd : 0 < d) (h : Corners B C U A S a b d t x y) :
    signedLeft x y + 13*(a : Int) = b ∧ signedHeight x y + 13*(d : Int) = t := by
  have hA : (a : Int)*(b : Int) = A := by
    simpa only [Int.natCast_mul] using congrArg Int.ofNat h.axes
  have hS : (d : Int)*(t : Int) = S := by
    simpa only [Int.natCast_mul] using congrArg Int.ofNat h.cross
  have hMinus : (2 : Int)*(A : Int) + C = B := by
    simpa only [Int.natCast_mul, Int.natCast_add] using congrArg Int.ofNat h.minus
  have hPlus : (2 : Int)*(S : Int) = (B : Int)+C := by
    simpa only [Int.natCast_mul, Int.natCast_add] using congrArg Int.ofNat h.plus
  have h0 := h.baseNorm
  have h1 := h.alongA
  have h2 := h.alongD
  have haDiff : norm (x+3*a) (y-2*a) - norm x y = (a : Int)*(signedLeft x y + 13*a) := by
    unfold norm signedLeft
    grind only
  have hdDiff : norm (x+2*d) (y+3*d) - norm x y = (d : Int)*(signedHeight x y + 13*d) := by
    unfold norm signedHeight
    grind only
  constructor
  · apply Int.eq_of_mul_eq_mul_left (a := (a : Int)) (by omega)
    rw [←haDiff, hA]
    omega
  · apply Int.eq_of_mul_eq_mul_left (a := (d : Int)) (by omega)
    rw [←hdDiff, hS]
    omega

/-- The signed square identities use the norm-13 rotation and the axis product. -/
theorem oriented_square_identities {B C U A S a b d t : Nat} {x y : Int}
    (ha : 0 < a) (hd : 0 < d) (h : Corners B C U A S a b d t x y) :
    signedLeft x y * signedLeft x y + signedHeight x y * signedHeight x y =
       ((26*(U-B) : Nat) : Int) ∧
    ((b : Int)+13*a)*((b : Int)+13*a) + signedHeight x y * signedHeight x y =
       ((26*(U-B)+52*A : Nat) : Int) := by
  have hNorm : 0 ≤ norm x y := by
    unfold norm
    rw [←Int.natAbs_mul_self (a := x), ←Int.natAbs_mul_self (a := y)]
    omega
  have hu : B ≤ U := by have h0 := h.baseNorm; omega
  have hSigma : ((26*(U-B) : Nat) : Int) = 52*norm x y := by
    rw [Int.natCast_mul, Int.ofNat_sub hu]
    have h0 := h.baseNorm
    omega
  have hRotation :
      signedLeft x y * signedLeft x y + signedHeight x y * signedHeight x y =
        52*norm x y := by
    unfold signedLeft signedHeight norm
    grind only
  have hA : (a : Int)*(b : Int) = A := by
    simpa only [Int.natCast_mul] using congrArg Int.ofNat h.axes
  have hl := (oriented_traces ha hd h).1
  have hs : ((b : Int)+13*a)*((b : Int)+13*a) =
       signedLeft x y * signedLeft x y + 52*(A : Int) := by
    have ht : signedLeft x y = (b : Int)-13*a := by omega
    rw [ht, ←hA]
    grind only
  refine ⟨hRotation.trans hSigma.symm, ?_⟩
  rw [Int.natCast_add, hSigma, hs, Int.natCast_mul]
  omega

/-- Cancel the positive complementary block; coprimality then provides the
quotient multiplier of G before any height equations are assumed. -/
theorem quotient_from_products {H G N e d t S : Nat}
    (hH : 0 < H) (hG : 0 < G) (hc : G.Coprime e)
    (hd : d = H*e) (hs : S = (H*G)*N) (hdt : d*t = S) :
    ∃ k : Nat, t = G*k ∧ k*e = N := by
  have hReduced : e*t = G*N := by
    apply Nat.eq_of_mul_eq_mul_left hH
    simpa only [hd, hs, Nat.mul_assoc] using hdt
  obtain ⟨k, hk⟩ := hc.dvd_of_dvd_mul_left (show G ∣ e*t from ⟨N, hReduced⟩)
  refine ⟨k, hk, Nat.eq_of_mul_eq_mul_left hG ?_⟩
  calc
    G*(k*e) = e*(G*k) := by ac_rfl
    _ = G*N := by rw [←hk, hReduced]

theorem signed_phase_coprime (e n : Nat) (hPhase : e % 96 = 1) :
    (3^n).Coprime e := by
  have h3 : e % 3 = 1 := by
    rw [←Nat.mod_mod_of_dvd e (show 3 ∣ 96 by decide), hPhase]
  have hc : Nat.Coprime 3 e := by
    show Nat.gcd 3 e = 1
    rw [Nat.gcd_rec, h3]
    decide
  exact hc.pow_left n

/-- The cover's original global positive head bound fixes the sign at every
exponent in the closed window. -/
theorem positive_height_from_upper {G N H e upper k : Nat}
    (hUpper : e ≤ upper) (hHead : 13*H*(upper*upper) < G*N)
    (hq : k*e = N) : 13*H*e < G*k := by
  have hs : 13*H*(e*e) ≤ 13*H*(upper*upper) :=
    Nat.mul_le_mul_left _ (Nat.mul_le_mul hUpper hUpper)
  apply Nat.lt_of_mul_lt_mul_right (a := e)
  rw [Nat.mul_assoc (13*H) e e, Nat.mul_assoc G k e, hq]
  exact Nat.lt_of_le_of_lt hs hHead

/-- Forward bridge at the sign-1 row. In the fixed arithmetic G=3^22610,
e=F*u, sigma=26*(U-B), and upper is the exact physical upper endpoint. -/
theorem witnesses_from_signed_gaussian {B C U A S a b d t H n N F u upper : Nat} {x y : Int}
    (ha : 0 < a) (hd : 0 < d) (hH : 0 < H)
    (corner : Corners B C U A S a b d t x y)
    (hSplit : d = H*(F*u)) (hStock : S = (H*3^n)*N)
    (hPhase : (F*u) % 96 = 1) (hUpper : F*u ≤ upper)
    (hHead : 13*H*(upper*upper) < 3^n*N) :
    ∃ k T L M : Nat, t = 3^n*k ∧ 0 < T ∧
      D13Gate19.Equations F (3^n) N H (26*(U-B)) A u k T L M := by
  obtain ⟨k, hk, hq⟩ := quotient_from_products hH (Nat.pow_pos (by decide))
    (signed_phase_coprime _ _ hPhase) hSplit hStock corner.cross
  have ht := positive_height_from_upper hUpper hHead hq
  let T := 3^n*k - 13*H*(F*u)
  have hT : 0 < T := by dsimp [T]; omega
  have hBalance : T + 13*H*(F*u) = 3^n*k := by dsimp [T]; omega
  have hTrace := (oriented_traces ha hd corner).2
  have hCast : (T : Int) = signedHeight x y := by
    rw [hSplit, hk] at hTrace
    have hb : ((T+13*H*(F*u) : Nat) : Int) = ((3^n*k : Nat) : Int) :=
      congrArg (fun v : Nat => (v : Int)) hBalance
    simp only [Int.natCast_add, Int.natCast_mul] at hb hTrace
    change (T : Int) + 13*(H : Int)*((F : Int)*(u : Int)) = _ at hb
    rw [Int.mul_assoc] at hb
    omega
  obtain ⟨hL, hM⟩ := oriented_square_identities ha hd corner
  refine ⟨k, T, (signedLeft x y).natAbs, b+13*a, hk, hT, ⟨hq, hBalance, ?_, ?_⟩⟩
  · apply Int.ofNat_inj.mp
    rw [Int.natCast_add, Int.natAbs_mul_self, Int.natCast_mul, hCast]
    exact hL
  · apply Int.ofNat_inj.mp
    simpa only [Int.natCast_add, Int.natCast_mul, hCast] using hM

end D13Gaussian
