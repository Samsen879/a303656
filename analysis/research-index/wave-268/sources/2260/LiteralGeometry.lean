import LiteralU

namespace LiteralGeometry

set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

/-- Both signed Gaussian norm identities, with the two half-sums made exact. -/
theorem normPair (a b d e u r B C : Int)
    (hu : 2*u = a^2+b^2+d^2+e^2)
    (hr : 2*r = b^2+d^2-a^2-e^2)
    (hB : a*b+d*e = B) (hC : d*e-a*b = C) :
    u^2 = r^2+(b*e-a*d)^2+B^2 ∧
    u^2 = r^2+(b*e+a*d)^2+C^2 := by
  have minus : (a^2+b^2+d^2+e^2)^2 =
      (b^2+d^2-a^2-e^2)^2 + 4*((b*e-a*d)^2+(a*b+d*e)^2) := by grind only
  have plus : (a^2+b^2+d^2+e^2)^2 =
      (b^2+d^2-a^2-e^2)^2 + 4*((b*e+a*d)^2+(d*e-a*b)^2) := by grind only
  rw [← hu, ← hr, hB] at minus
  rw [← hu, ← hr, hC] at plus
  constructor <;> grind only

open LiteralU (aa bb dd ee U)

def twiceR : Int := (bb : Int)^2+(dd : Int)^2-(aa : Int)^2-(ee : Int)^2
def R : Int := twiceR/2
def minusCoord : Int := (bb : Int)*ee-(aa : Int)*dd
def plusCoord : Int := (bb : Int)*ee+(aa : Int)*dd

theorem parity_and_positive :
    0 < bb ∧ 0 < ee ∧ (aa : Int) % 2 = (bb : Int) % 2 ∧
      (dd : Int) % 2 = (ee : Int) % 2 ∧ twiceR % 2 = 0 := by
  decide +kernel

private theorem balances :
    2*(U : Int) = (aa : Int)^2+(bb : Int)^2+(dd : Int)^2+(ee : Int)^2 ∧
    (aa : Int)*bb+(dd : Int)*ee = (LiteralU.B : Int) ∧
    (dd : Int)*ee-(aa : Int)*bb = (LiteralU.C : Int) := by
  obtain ⟨_, _, _, hl, hr, hu⟩ := LiteralU.exact_quotients
  have leftNat : bb * (2*aa) = LiteralU.B - LiteralU.C :=
    Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hl)
  have rightNat : ee * (2*dd) = LiteralU.B + LiteralU.C :=
    Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hr)
  have totalNat : U*2 = LiteralU.numerator :=
    Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hu)
  have leftInt := congrArg (fun n : Nat => (n : Int)) leftNat
  have rightInt := congrArg (fun n : Nat => (n : Int)) rightNat
  have totalInt := congrArg (fun n : Nat => (n : Int)) totalNat
  simp only [Int.natCast_mul, Int.natCast_sub LiteralU.signed_subtractions.1] at leftInt
  simp only [Int.natCast_mul, Int.natCast_add] at rightInt
  simp only [LiteralU.numerator, Int.natCast_mul, Int.natCast_add, Int.natCast_pow] at totalInt
  constructor
  · grind only
  · constructor <;> grind only

theorem literal_norms :
    (U : Int)^2 = R^2+minusCoord^2+(LiteralU.B : Int)^2 ∧
    (U : Int)^2 = R^2+plusCoord^2+(LiteralU.C : Int)^2 := by
  obtain ⟨hu,hB,hC⟩ := balances
  have half : R*2 = twiceR := Int.ediv_mul_cancel_of_emod_eq_zero parity_and_positive.2.2.2.2
  have hr : 2*R = twiceR := (Int.mul_comm ..).trans half
  exact normPair aa bb dd ee U R LiteralU.B LiteralU.C hu hr hB hC

private theorem squareAbs (v : Int) : ((v.natAbs^2 : Nat) : Int) = v^2 := by
  exact (Int.natCast_pow v.natAbs 2).trans (Int.natAbs_pow_two v)

private theorem naturalNorm (u h : Nat) (r s : Int)
    (eq : (u : Int)^2 = r^2+s^2+(h : Int)^2) :
    u^2 = r.natAbs^2+s.natAbs^2+h^2 := by
  apply Int.natCast_inj.mp
  rw [Int.natCast_add, Int.natCast_add, squareAbs, squareAbs, Int.natCast_pow, Int.natCast_pow]
  exact eq

theorem both_representations :
    25+U^2 = R.natAbs^2+minusCoord.natAbs^2+3^184756+5^2 ∧
    25+U^2 = R.natAbs^2+plusCoord.natAbs^2+3^45220+5^2 := by
  have first := naturalNorm U LiteralU.B R minusCoord literal_norms.1
  have second := naturalNorm U LiteralU.C R plusCoord literal_norms.2
  have headB : (LiteralU.B)^2 = 3^184756 := (Nat.pow_mul 3 92378 2).symm
  have headC : (LiteralU.C)^2 = 3^45220 := (Nat.pow_mul 3 22610 2).symm
  rw [headB] at first
  rw [headC] at second
  constructor <;> omega

/-- The minus coordinate really is negative before taking its square. -/
theorem signed_control :
    minusCoord < 0 ∧ R % 101 = 77 ∧ minusCoord % 101 = 18 ∧ plusCoord % 101 = 97 := by
  decide +kernel

theorem wrong_sign_does_not_match :
    25+U^2 ≠ R.natAbs^2+minusCoord.natAbs^2+3^45220+5^2 := by
  have cross : 3^45220 < (3 : Nat)^184756 := Nat.pow_lt_pow_right (by decide) (by decide)
  have first := both_representations.1
  omega

end LiteralGeometry

#print axioms LiteralGeometry.normPair
#print axioms LiteralGeometry.parity_and_positive
#print axioms LiteralGeometry.literal_norms
#print axioms LiteralGeometry.both_representations
#print axioms LiteralGeometry.wrong_sign_does_not_match
#print axioms LiteralGeometry.signed_control
