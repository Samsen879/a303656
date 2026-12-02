import Inert

namespace MovingOffset

/-- Exact finite p-adic valuation on an integer, expressed by divisibility. -/
def ExactPower (p e : Nat) (n : Int) : Prop :=
  (p : Int)^e ∣ n ∧ ¬ (p : Int)^(e+1) ∣ n

instance (p e : Nat) (n : Int) : Decidable (ExactPower p e n) := by
  unfold ExactPower
  infer_instance

theorem exactPower_iff_factor (p e : Nat) (hp : 1 < p) (n : Int) :
    ExactPower p e n ↔ ∃ k : Int, n = (p : Int)^e*k ∧ ¬(p : Int) ∣ k := by
  have hp0 : (p : Int) ≠ 0 := by omega
  have he0 : (p : Int)^e ≠ 0 := Int.pow_ne_zero hp0
  constructor
  · rintro ⟨⟨k, hk⟩, hnext⟩
    refine ⟨k, hk, ?_⟩
    intro hd
    apply hnext
    rw [hk, Int.pow_succ]
    exact Int.mul_dvd_mul_left _ hd
  · rintro ⟨k, hk, hunit⟩
    refine ⟨⟨k, hk⟩, ?_⟩
    intro h
    rw [hk, Int.pow_succ] at h
    exact hunit (Int.dvd_of_mul_dvd_mul_left he0 h)

theorem exactPower_mul (p e f : Nat) (hp : 1 < p) (prime : PrimeByDivisors p)
    {a b : Int} (ha : ExactPower p e a) (hb : ExactPower p f b) :
    ExactPower p (e+f) (a*b) := by
  obtain ⟨x, hx, hxu⟩ := (exactPower_iff_factor p e hp a).mp ha
  obtain ⟨y, hy, hyu⟩ := (exactPower_iff_factor p f hp b).mp hb
  apply (exactPower_iff_factor p (e+f) hp (a*b)).mpr
  refine ⟨x*y, ?_, ?_⟩
  · rw [hx, hy, Int.pow_add]
    grind only
  · intro h
    have hd := Int.natCast_dvd_natCast.mp (Int.gcd_dvd_left (p : Int) x)
    have hg : Int.gcd (p : Int) x = 1 := by
      rcases prime _ hd with h1 | h2
      · exact h1
      · exact False.elim (hxu (h2 ▸ Int.gcd_dvd_right (p : Int) x))
    apply hyu
    have hleft := Int.dvd_gcd_mul_iff_dvd_mul.mpr h
    simpa [hg] using hleft

/-- Divide both rational norm coordinates by p^m to remove 2m from the target. -/
theorem rejectOddIntegralTarget (p : Nat) (hp : 1 < p) (A N : Int)
    (prime : PrimeByDivisors p) (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ A % (p : Int))
    (e : Nat) (hN : ExactPower p e N) (hodd : e % 2 = 1) :
    ¬ ∃ x y, Norm (A : Rat) (N : Rat) x y := by
  intro h
  obtain ⟨x, y, hxy⟩ := h
  obtain ⟨k, hk, hkUnit⟩ := (exactPower_iff_factor p e hp N).mp hN
  let m := e/2
  have he : e = m+m+1 := by dsimp [m]; omega
  have hpRat : 0 < (p : Rat) := Rat.natCast_pos.mpr (by omega)
  let s : Rat := (p : Rat)^m
  have hs : s ≠ 0 := by
    dsimp [s]
    exact Rat.ne_of_gt (Rat.pow_pos hpRat)
  have ht : (N : Rat) = s*s*(((p : Int)*k : Int) : Rat) := by
    rw [hk, he, Int.pow_succ, Int.pow_add]
    push_cast
    simp only [s]
    grind only
  have hscaled : Norm (A : Rat) (((p : Int)*k : Int) : Rat) (x/s) (y/s) := by
    unfold Norm at hxy ⊢
    have hx := Rat.div_mul_cancel (a := x) hs
    have hy := Rat.div_mul_cancel (a := y) hs
    have hmul : (s*s)*((x/s)^2-(A : Rat)*(y/s)^2) = (s*s)*(((p : Int)*k : Int) : Rat) := by
      calc
        _ = (x/s*s)^2-(A : Rat)*(y/s*s)^2 := by grind only
        _ = _ := by rw [hx, hy, hxy, ht]
    have hss : s*s ≠ 0 := by grind only
    grind only
  have hnext : ¬ (p : Int)^2 ∣ (p : Int)*k := by
    rw [Int.pow_succ, Int.pow_one]
    exact fun h => hkUnit (Int.dvd_of_mul_dvd_mul_left (by omega) h)
  exact rejectInert p hp A ((p : Int)*k) prime nonSquare
    (Int.dvd_mul_right _ _) hnext ⟨x/s, y/s, hscaled⟩

theorem rejectOddIntegerNorm (p : Nat) (hp : 1 < p) (A N : Int)
    (prime : PrimeByDivisors p) (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ A % (p : Int))
    (e : Nat) (hN : ExactPower p e N) (hodd : e % 2 = 1) :
    ¬ ∃ x y : Int, x^2 - A*y^2 = N := by
  rintro ⟨x,y,h⟩
  apply rejectOddIntegralTarget p hp A N prime nonSquare e hN hodd
  refine ⟨(x : Rat), (y : Rat), ?_⟩
  unfold Norm
  exact_mod_cast h

/-- Clear the target denominator by multiplying both coordinates by d.
The new integer target is n*d, so the valuation parities are identical. -/
theorem clearTargetDenominator (A n d : Int) (N x y : Rat)
    (repr : N*(d : Rat) = (n : Rat)) (h : Norm (A : Rat) N x y) :
    Norm (A : Rat) ((n*d : Int) : Rat) (x*(d : Rat)) (y*(d : Rat)) := by
  unfold Norm at h ⊢
  rw [Rat.intCast_mul]
  calc
    _ = (x^2 - (A : Rat)*y^2)*(d : Rat)^2 := by grind only
    _ = (N*(d : Rat))*(d : Rat) := by rw [h]; grind only
    _ = _ := by rw [repr]

/-- A fraction may be signed or unreduced. Oddness uses en+ed because
en-ed and en+ed have the same parity even for negative valuations. -/
structure OddCertificate where
  numerator : Int
  denominator : Int
  numeratorExponent : Nat
  denominatorExponent : Nat

def OddCertificate.Valid (c : OddCertificate) (p : Nat) (N : Rat) : Prop :=
  c.denominator ≠ 0 ∧ N*(c.denominator : Rat) = (c.numerator : Rat) ∧
  ExactPower p c.numeratorExponent c.numerator ∧
  ExactPower p c.denominatorExponent c.denominator ∧
  (c.numeratorExponent+c.denominatorExponent)%2 = 1

instance (c : OddCertificate) (p : Nat) (N : Rat) : Decidable (c.Valid p N) := by
  unfold OddCertificate.Valid
  infer_instance

def OddCertificate.check (c : OddCertificate) (p : Nat) (N : Rat) : Bool :=
  decide (c.Valid p N)

theorem OddCertificate.check_iff (c : OddCertificate) (p : Nat) (N : Rat) :
    c.check p N = true ↔ c.Valid p N := by
  simp [OddCertificate.check]

/-- The residue modulo p^(e+1) determines whether the valuation is e. -/
theorem exactPower_congr (p e : Nat) {a b : Int}
    (h : (p : Int)^(e+1) ∣ a-b) : ExactPower p e a ↔ ExactPower p e b := by
  have hd : (p : Int)^e ∣ a-b := by
    apply Int.dvd_trans _ h
    rw [Int.pow_succ]
    exact Int.dvd_mul_right _ _
  have he₁ := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd hd)
  have he₂ := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd h)
  simp only [ExactPower, Int.dvd_iff_emod_eq_zero, he₁, he₂]

theorem exactPower_unique (p e f : Nat) {n : Int}
    (he : ExactPower p e n) (hf : ExactPower p f n) : e = f := by
  have monotone (i j : Nat) (h : i ≤ j) : (p : Int)^i ∣ (p : Int)^j := by
    refine ⟨(p : Int)^(j-i), ?_⟩
    rw [← Int.pow_add, show i+(j-i)=j by omega]
  by_cases h : e = f
  · exact h
  · exfalso
    rcases Nat.lt_or_ge e f with hlt | hge
    · exact he.2 (Int.dvd_trans (monotone (e+1) f hlt) hf.1)
    · exact hf.2 (Int.dvd_trans (monotone (f+1) e (by omega)) he.1)

/-- Exact numerator and denominator exponents determine the same signed
valuation for any two presentations of a rational number. -/
theorem fractionExponent_invariant (p : Nat) (hp : 1 < p) (prime : PrimeByDivisors p)
    (N : Rat) (a b : OddCertificate)
    (ha : N*(a.denominator : Rat) = (a.numerator : Rat))
    (hb : N*(b.denominator : Rat) = (b.numerator : Rat))
    (hna : ExactPower p a.numeratorExponent a.numerator)
    (hda : ExactPower p a.denominatorExponent a.denominator)
    (hnb : ExactPower p b.numeratorExponent b.numerator)
    (hdb : ExactPower p b.denominatorExponent b.denominator) :
    (a.numeratorExponent : Int)-a.denominatorExponent =
      (b.numeratorExponent : Int)-b.denominatorExponent := by
  have hq : (a.numerator : Rat)*(b.denominator : Rat) =
      (b.numerator : Rat)*(a.denominator : Rat) := by
    rw [← ha, ← hb]
    grind only
  have he : a.numerator*b.denominator = b.numerator*a.denominator := by exact_mod_cast hq
  have hleft := exactPower_mul p _ _ hp prime hna hdb
  have hright := exactPower_mul p _ _ hp prime hnb hda
  rw [he] at hleft
  have hsum := exactPower_unique p _ _ hleft hright
  omega

theorem rejectOddRationalTarget (p : Nat) (hp : 1 < p) (A : Int) (N : Rat)
    (prime : PrimeByDivisors p) (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ A % (p : Int))
    (c : OddCertificate) (hc : c.Valid p N) :
    ¬ ∃ x y, Norm (A : Rat) N x y := by
  obtain ⟨_, repr, hn, hd, hodd⟩ := hc
  rintro ⟨x, y, hxy⟩
  have ht := exactPower_mul p c.numeratorExponent c.denominatorExponent hp prime hn hd
  apply rejectOddIntegralTarget p hp A _ prime nonSquare _ ht hodd
  exact ⟨_, _, clearTargetDenominator A c.numerator c.denominator N x y repr hxy⟩

theorem OddCertificate.reject (c : OddCertificate) (p : Nat) (hp : 1 < p) (A : Int) (N : Rat)
    (prime : PrimeByDivisors p) (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ A % (p : Int))
    (hc : c.check p N = true) :
    ¬ ∃ x y, Norm (A : Rat) N x y :=
  rejectOddRationalTarget p hp A N prime nonSquare c ((c.check_iff p N).mp hc)

/-- Any rational coefficient can be written as an integer times a rational
square. The inert hypothesis is taken on that integer representative. -/
theorem rejectOddRationalCoefficient (p : Nat) (hp : 1 < p) (D : Int) (A N s : Rat)
    (hA : A = (D : Rat)*s^2) (prime : PrimeByDivisors p)
    (nonSquare : ∀ r : Int, r^2 % (p : Int) ≠ D % (p : Int))
    (c : OddCertificate) (hc : c.check p N = true) :
    ¬ ∃ x y, Norm A N x y := by
  rintro ⟨x,y,hxy⟩
  apply c.reject p hp D N prime nonSquare hc
  refine ⟨x, s*y, ?_⟩
  unfold Norm at hxy ⊢
  rw [hA] at hxy
  calc
    _ = x^2 - ((D : Rat)*s^2)*y^2 := by grind only
    _ = N := hxy

end MovingOffset
