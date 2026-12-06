import D13
import LiteralCertificate

namespace LiteralD13Anchor

open OriginalD13
open SevenRows.Native (primeMark exponent inertPrime marks_prime inert_prime read_below_two)
open LiteralU (B C phi)

set_option maxRecDepth 25000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

def orders : List Nat :=
  [3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,2907,3672,
   3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342]

theorem factor_support :
    (orders ++ [918,1026] ++ LiteralU.rightOrders).all LiteralU.stock.contains = true := by
  decide +kernel

def aNumerator : Nat :=
  LiteralU.prod (orders.map phi) * (LiteralU.aur 918 true * LiteralU.aur 1026 true)

def aDenominator : Nat := 4*19*19441*25480398173*647*806238245474547206594600647
def a : Nat := 8*(aNumerator/aDenominator)
def dNumerator : Nat := 3^13*LiteralU.ddNumerator
def dDenominator : Nat := LiteralU.ddDenominator*5641553
def d : Nat := dNumerator/dDenominator
def b : Nat := ((B-C)/2)/a
def e : Nat := ((B+C)/2)/d

def xNum : Int := xNumerator a b d e
def yNum : Int := yNumerator a b d e
def x : Int := xNum/26
def y : Int := yNum/26
def u : Int := (B : Int)+2*norm x y
def U : Nat := u.toNat
def target : Nat := 25+U^2
def heightFloor : Nat := 25+B^2
def residue (j : Fin 7) : Nat := U^2-3^(exponent j)

theorem integer_inputs :
    aNumerator % aDenominator = 0 ∧ dNumerator % dDenominator = 0 ∧
    0 < a ∧ 0 < b ∧ 0 < d ∧ 0 < e ∧
    2*(a : Int)*b = (B : Int)-C ∧ 2*(d : Int)*e = (B : Int)+C ∧
    xNum % 26 = 0 ∧ yNum % 26 = 0 := by decide +kernel

theorem gaussian :
    2*norm x y = u-(B : Int) ∧
    2*norm (x+3*a) (y-2*a) = u-(C : Int) ∧
    2*norm (x+2*d) (y+3*d) = u+(C : Int) ∧
    2*norm (x+3*a+2*d) (y-2*a+3*d) = u+(B : Int) ∧
    26*u = 169*(a : Int)^2+(b : Int)^2+169*(d : Int)^2+(e : Int)^2 := by
  obtain ⟨_, _, _, _, _, _, left, right, xExact, yExact⟩ := integer_inputs
  have xx : 26*x = xNum := (Int.mul_comm ..).trans (Int.ediv_mul_cancel_of_emod_eq_zero xExact)
  have yy : 26*y = yNum := (Int.mul_comm ..).trans (Int.ediv_mul_cancel_of_emod_eq_zero yExact)
  exact original_identity a b d e B C x y u left right xx yy rfl

theorem u_cast : (U : Int) = u := by
  apply Int.toNat_of_nonneg
  have xx : 0 ≤ x^2 := Int.pow_nonneg_of_even (by decide)
  have yy : 0 ≤ y^2 := Int.pow_nonneg_of_even (by decide)
  unfold u norm
  omega

private theorem transfer_norm (h : Nat) (r s : Int) (hr : u^2-(h : Int)^2 = norm r s) :
    U^2 = r.natAbs^2+s.natAbs^2+h^2 := by
  apply Int.natCast_inj.mp
  simp only [Int.natCast_add, Int.natCast_pow, Int.natAbs_pow_two, u_cast]
  unfold norm at hr
  omega

theorem two_representations :
    (∃ r s : Nat, target = r^2+s^2+3^184756+5^2) ∧
    (∃ r s : Nat, target = r^2+s^2+3^45220+5^2) := by
  obtain ⟨minusB, minusC, plusC, plusB, _⟩ := gaussian
  have combine (h k : Nat) (v w z t : Int) (lo : 2*norm v w = u-(h : Int))
      (hi : 2*norm z t = u+(h : Int)) (head : h^2 = 3^k) :
      ∃ r s : Nat, target = r^2+s^2+3^k+5^2 := by
    let real := 2*(v*z-w*t)
    let imag := 2*(v*t+w*z)
    have eq := transfer_norm h real imag (offset_norm v w z t u h lo hi)
    refine ⟨real.natAbs, imag.natAbs, ?_⟩
    rw [head] at eq
    unfold target
    omega
  exact ⟨combine B 184756 _ _ _ _ minusB plusB (Nat.pow_mul 3 92378 2).symm,
    combine C 45220 _ _ _ _ minusC plusC (Nat.pow_mul 3 22610 2).symm⟩

theorem physical :
    B < U ∧ heightFloor < target ∧ target ≤ 2*heightFloor ∧
    17502*heightFloor ≤ 10000*target ∧ 10000*target < 17503*heightFloor ∧
    U%64 = 27 ∧ U%3 = 2 ∧ U%2^32 = 3368738971 ∧ U%13^4 = 19040 := by
  decide +kernel

theorem allocation :
    a%3 ≠ 0 ∧ a%16 = 8 ∧ a%169 = 130 ∧
    a%73 ≠ 0 ∧ b%73 = 0 ∧ a%956353 ≠ 0 ∧ b%956353 = 0 ∧ a%5301533 = 0 ∧
    (phi 323)%647 = 0 ∧ Nat.gcd a (phi 323) = phi 323/647 := by
  decide +kernel

theorem positive (j : Fin 7) : 3^(exponent j) < U^2 := by
  have h := (by decide : ∀ j : Fin 7, exponent j ≤ 92378*2) j
  calc
    _ ≤ 3^(92378*2) := Nat.pow_le_pow_right (by decide) h
    _ = B^2 := Nat.pow_mul 3 92378 2
    _ < U^2 := Nat.pow_lt_pow_left physical.1 (by decide)

private theorem read_transport (p q c : Nat) (h : U % p^2 = q) :
    SevenRows.Native.read U p c = SevenRows.Native.read q p c := by
  unfold SevenRows.Native.read
  rw [(Nat.pow_mod U 2 _).trans (congrArg (fun t : Nat => t^2 % p^2) h)]

def markedHead (i : Fin 7) : Nat :=
  #[1826, 844416, 59, 9703765, 2280, 313253501576, 11715344292239][i.val]!

def inertHead (i : Fin 6) : Nat := #[24, 53, 182, 150, 958, 728389639][i.val]!

theorem prime_heads :
    (∀ i : Fin 7, U%(primeMark i)^2 = markedHead i) ∧
    (∀ i : Fin 6, U%(inertPrime i)^2 = inertHead i) := by decide +kernel

def expected (i j : Fin 7) : Nat := if i.val < 5 then SevenRows.entry i j else 0

private theorem small_marked :
    ∀ i j : Fin 7, SevenRows.Native.read (markedHead i) (primeMark i) (exponent j) = expected i j := by
  decide +kernel

private theorem small_inert :
    ∀ (i : Fin 6) (j : Fin 7), SevenRows.Native.read (inertHead i) (inertPrime i) (exponent j) = 0 := by
  decide +kernel

private theorem valuation (p : Nat) (hp : PrimeValuation.Prime p) (j : Fin 7)
    (value : Nat) (h : SevenRows.Native.read U p (exponent j) = value) (hv : value < 2) :
    PrimeValuation.vp p (residue j) = value := by
  have v1 := PrimeValuation.dvd_iff_le hp.1 (Nat.sub_pos_of_lt (positive j)) (k := 1)
  have v2 := PrimeValuation.dvd_iff_le hp.1 (Nat.sub_pos_of_lt (positive j)) (k := 2)
  rw [Nat.pow_one] at v1
  exact (read_below_two (Nat.le_of_lt (positive j)) v1 v2 (h.symm ▸ hv)).trans h

theorem marked_valuations (i j : Fin 7) :
    PrimeValuation.vp (primeMark i) (residue j) = expected i j := by
  apply valuation _ (marks_prime i) j
  · exact (read_transport _ _ _ (prime_heads.1 i)).trans (small_marked i j)
  · exact (by decide : ∀ i j : Fin 7, expected i j < 2) i j

theorem inert_valuations (i : Fin 6) (j : Fin 7) :
    PrimeValuation.vp (inertPrime i) (residue j) = 0 :=
  valuation _ (inert_prime i).1 j 0
    ((read_transport _ _ _ (prime_heads.2 i)).trans (small_inert i j)) (by decide)

theorem inert_nondivides (i : Fin 6) (j : Fin 7) : ¬ inertPrime i ∣ residue j := by
  intro h
  have t := PrimeValuation.dvd_iff_le (k := 1) (inert_prime i).1.1 (Nat.sub_pos_of_lt (positive j))
  rw [Nat.pow_one, show U^2 - 3^(exponent j) = residue j by rfl, inert_valuations i j] at t
  exact (by decide : ¬ 1 ≤ 0) (t.mp h)

def isMarked (i : Fin 7) : Prop :=
  ∀ j : Fin 7, PrimeValuation.vp (primeMark i) (residue j) = SevenRows.entry i j

theorem exact_five (i : Fin 7) : isMarked i ↔ i.val < 5 := by
  constructor
  · intro pass
    by_cases h : i.val < 5
    · exact h
    · have cells : ∀ i : Fin 7, ¬ i.val < 5 → SevenRows.entry i 3 = 1 := by decide
      have eq := marked_valuations i 3
      rw [expected, if_neg h] at eq
      have bad := (pass 3).symm.trans eq
      rw [cells i h] at bad
      exact False.elim ((by decide : (1 : Nat) ≠ 0) bad)
  · intro h j
    simpa only [expected, if_pos h] using marked_valuations i j

def s0 : Nat := a/13

theorem normalized_anchor :
    13*(s0 : Int) = a ∧ s0%13 = 10 ∧ ¬ (13 : Int) ∣ (s0 : Int) := by
  decide +kernel

theorem lift_at_anchor (s b1 u1 : Int) (k : Nat)
    (product : s*b1 = (s0 : Int)*b)
    (join : ((26 : Int) ∣ xNumerator (13*s) b1 d e) ∧
      ((26 : Int) ∣ yNumerator (13*s) b1 d e))
    (trace : 26*u1 = 28561*s^2+b1^2+(169*(d : Int)^2+(e : Int)^2)) :
    (13 : Int)^k ∣ u1-u ↔ (13 : Int)^(k+1) ∣ s-(s0 : Int) := by
  obtain ⟨_, _, _, _, _, _, left, right, xx, yy⟩ := integer_inputs
  have baseJoin : ((26 : Int) ∣ xNumerator (13*(s0 : Int)) b d e) ∧
      ((26 : Int) ∣ yNumerator (13*(s0 : Int)) b d e) := by
    rw [normalized_anchor.1]
    exact ⟨Int.dvd_iff_emod_eq_zero.mpr xx, Int.dvd_iff_emod_eq_zero.mpr yy⟩
  have baseSum : (13*(s0 : Int))*b+(d : Int)*e = (B : Int) := by
    rw [normalized_anchor.1]
    grind only
  have baseTrace := gaussian.2.2.2.2
  rw [← normalized_anchor.1] at baseTrace
  have h : 26*u = 28561*(s0 : Int)^2+(b : Int)^2+(169*(d : Int)^2+(e : Int)^2) := by
    grind only
  exact oriented_trace_rigidity s s0 b1 b d e B u1 u k product baseSum
    (threePowerUnit 92378) normalized_anchor.2.2 join baseJoin trace h

theorem missing_647_matters :
    b%647 = 0 ∧ a*647*(b/647) = a*b ∧
    xNumerator (a*647 : Nat) (b/647 : Nat) d e % 26 = 14 ∧
    yNumerator (a*647 : Nat) (b/647 : Nat) d e % 26 = 8 := by
  decide +kernel

theorem wrong_y_sign :
    (2*(b : Int)+3*e-13*(-2*(a : Int)+3*d)) % 26 = 12 := by decide +kernel

end LiteralD13Anchor

#print axioms LiteralD13Anchor.gaussian
#print axioms LiteralD13Anchor.physical
#print axioms LiteralD13Anchor.allocation
#print axioms LiteralD13Anchor.marked_valuations
#print axioms LiteralD13Anchor.inert_nondivides
#print axioms LiteralD13Anchor.exact_five
#print axioms LiteralD13Anchor.missing_647_matters
#print axioms LiteralD13Anchor.two_representations
#print axioms LiteralD13Anchor.lift_at_anchor
