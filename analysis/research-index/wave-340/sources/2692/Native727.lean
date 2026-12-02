import NativeH91
import OddValuation

open MovingOffset MovingOffset.ClockLift MovingOffset.NativeH91

namespace A303656.Native727

abbrev p : Nat := 727
abbrev j : Nat := 99
abbrev n₀ : Nat := 581
abbrev L : Nat := 550341792
abbrev d : Int := (31 : Int)^(2*j)
abbrev first : Nat := 21
abbrev second : Nat := 169
abbrev capIndex : Nat := first + p*second
abbrev period : Nat := p^2

def address (k : Nat) : Nat := n₀+L*k

def V (k : Nat) : Int := target (coords j (address k))

private def anchor := raw j n₀
private def step := power 10 beta L

/-- Integer polynomial convenient for the clock Taylor law. It is 25 times native V. -/
def scaled (k : Nat) : Int := quarticClock 10 4 (36*d) (125*d^2) anchor step k

theorem nativeState (k : Nat) : state 10 anchor step k = raw j (address k) := by
  rw [state_eq_mul]
  unfold anchor step address raw
  rw [← power_mul, power_add]
  apply Prod.ext <;> simp only [pairMul] <;> grind only

theorem scaledNative (k : Nat) : scaled k = 25*V k := by
  unfold scaled quarticClock V target
  rw [nativeState, raw_second, discriminant]
  unfold evenQuartic h91V
  grind only

theorem nativeDiscriminant (k : Nat) :
    h91D (coords j (address k)).1 (coords j (address k)).2 = d := discriminant _ _

theorem nativePositive (k : Nat) : 0 < V k := by
  unfold V target
  rw [discriminant]
  let b := (coords j (address k)).2
  have hd : 0 < d := Int.pow_pos (by decide)
  have h2 : 0 ≤ b^2 := Int.pow_nonneg_of_even (by decide)
  have h4 : 0 ≤ b^4 := Int.pow_nonneg_of_even (by decide)
  have hfirst : 0 ≤ 100*b^4 := Int.mul_nonneg (by decide) h4
  have hmid : 0 ≤ 36*d*b^2 := Int.mul_nonneg (Int.mul_nonneg (by decide) (by omega)) h2
  have hlast : 0 < 5*d^2 := Int.mul_pos (by decide) (Int.pow_pos hd)
  change 0 < h91V d b
  unfold h91V
  omega

theorem prime727 : PrimeByDivisors p :=
  primeOfTrial p 27 (by decide) (by decide) (by decide +kernel)

def rawResidue (m : Int) (k : Nat) : Int × Int :=
  reducePair m (pairMul 10 (powerMod 10 m gamma j 64) (powerMod 10 m beta (address k) 64))

def residue (m : Int) (k : Nat) : Int :=
  evenQuartic 4 (36*d) (125*d^2) (rawResidue m k).2 % m

theorem rawResidueCorrect (m : Int) (k : Nat) (hk : address k < 2^64) :
    PairCongruent m (raw j (address k)) (rawResidue m k) :=
  rawMod 64 (by decide) hk

theorem residueCorrect (m : Int) (k : Nat) (hk : address k < 2^64) :
    Congruent m (scaled k) (residue m k) := by
  unfold scaled quarticClock residue
  rw [nativeState]
  exact (evenQuartic_congr (rawResidueCorrect m k hk).2 _ _ _).trans Int.dvd_self_sub_emod

theorem strideSeed : PairCongruent ((p : Int)^2) step (1+(p : Int)*0,(p : Int)*668) :=
  powerCert 10 _ beta L 64 _ (by decide) (by decide +kernel)

private def slope : Int := quarticSlope 4 (36*d) 0 668 anchor

theorem slopeResidue : Congruent (p : Int) slope 50 := by
  have h := quarticSlope_congr 4 (36*d) 0 668 (rawResidueCorrect (p : Int) 0 (by decide))
  have hsmall : Congruent (p : Int) (quarticSlope 4 (36*d) 0 668 (rawResidue (p : Int) 0)) 50 := by
    decide +kernel
  exact h.trans hsmall

theorem clockTaylor (e : Nat) : TaylorAt scaled p 1 e 50 :=
  (quarticClock_taylor p (by decide) 10 4 (36*d) (125*d^2) anchor step 0 668 strideSeed e).changeSlope
    slopeResidue

theorem residues :
    residue ((p : Int)^2) 0 = (p : Int)*404 ∧
    residue ((p : Int)^3) first = (p : Int)^2*274 ∧
    residue ((p : Int)^4) capIndex = (p : Int)^3*223 := by
  decide +kernel

private theorem initialResidue : Congruent ((p : Int)^2) (scaled 0) ((p : Int)*404) := by
  exact (residues.1 ▸ residueCorrect _ 0 (by decide))

private theorem liftedResidue : Congruent ((p : Int)^3) (scaled first) ((p : Int)^2*274) := by
  exact (residues.2.1 ▸ residueCorrect _ first (by decide))

private theorem capResidue : Congruent ((p : Int)^4) (scaled capIndex) ((p : Int)^3*223) := by
  exact (residues.2.2 ▸ residueCorrect _ capIndex (by decide))

theorem firstTwoDigits :
    liftDigit p 538 404 = first ∧ liftDigit p 538 274 = second ∧ capIndex = 122884 := by
  decide +kernel

theorem scaledRoot0 : RootClass scaled p 1 0 0 := by
  have h := initialResidue.reduceModulus (by decide : (p : Int) ∣ (p : Int)^2)
  have h0 : (p : Int)^1 ∣ scaled 0 := by
    rw [Int.pow_one]
    exact h.dvd_iff.mpr (Int.dvd_mul_right _ _)
  have hb := baseFromOrigin h0 (clockTaylor 0)
  exact ⟨by decide, fun t => ⟨fun _ => Nat.mod_one t, fun _ => hb t⟩⟩

theorem scaledRoot1 : RootClass scaled p 1 1 first := by
  have h := scaledRoot0.lift (by decide) (by decide : Congruent (p : Int) (50*538) 1)
    (clockTaylor 0 0) initialResidue
  rw [firstTwoDigits.1] at h
  exact h

theorem scaledRoot2 : RootClass scaled p 1 2 capIndex := by
  have h := scaledRoot1.lift (by decide) (by decide : Congruent (p : Int) (50*538) 1)
    (clockTaylor 1 first) liftedResidue
  rw [firstTwoDigits.2.1] at h
  exact h

private theorem cancel25 (e : Nat) (z : Int) :
    ((p : Int)^e ∣ 25*z) ↔ ((p : Int)^e ∣ z) := by
  have hg : Int.gcd ((p : Int)^e) 25 = 1 :=
    Int.gcd_pow_left_of_gcd_eq_one (by decide : Int.gcd (p : Int) 25=1)
  have h := Int.dvd_gcd_mul_iff_dvd_mul (k := (p : Int)^e) (n := 25) (m := z)
  rw [hg] at h
  simpa only [Int.natCast_one, Int.one_mul] using h.symm

theorem scaleDvd (e k : Nat) : ((p : Int)^e ∣ scaled k) ↔ ((p : Int)^e ∣ V k) := by
  rw [scaledNative]
  exact cancel25 e (V k)

theorem unscale {e r : Nat} (h : RootClass scaled p 1 e r) : RootClass V p 1 e r :=
  ⟨h.canonical, fun t => (scaleDvd (1+e) t).symm.trans (h.divides_iff t)⟩

theorem root0 : RootClass V p 1 0 0 := unscale scaledRoot0
theorem root1 : RootClass V p 1 1 first := unscale scaledRoot1
theorem root2 : RootClass V p 1 2 capIndex := unscale scaledRoot2

theorem denominatorUnit : Int.gcd (p : Int) (d^2) = 1 := by decide +kernel

private theorem removeNormalizedScale (e k : Nat) (r : Int)
    (h : Congruent ((p : Int)^e) (scaled k) (25*(d^2*r))) :
    Congruent ((p : Int)^e) (V k) (d^2*r) := by
  rw [scaledNative] at h
  unfold Congruent at h ⊢
  rw [← Int.mul_sub] at h
  exact (cancel25 e _).mp h

/-- These are exact residue statements for Q=V/d², encoded without division.
The two lower residues reproduce the published controls. -/
theorem normalizedResidues :
    Congruent ((p : Int)^2) (V 0) (d^2*((p : Int)*249)) ∧
    Congruent ((p : Int)^3) (V first) (d^2*((p : Int)^2*446)) ∧
    Congruent ((p : Int)^4) (V capIndex) (d^2*((p : Int)^3*294)) := by
  exact ⟨removeNormalizedScale 2 0 _ (initialResidue.trans (by decide +kernel)),
    removeNormalizedScale 3 first _ (liftedResidue.trans (by decide +kernel)),
    removeNormalizedScale 4 capIndex _ (capResidue.trans (by decide +kernel))⟩

theorem capExactThree : ExactPower p 3 (V capIndex) := by
  have hx : ExactPower p 3 (scaled capIndex) :=
    (exactPower_congr p 3 capResidue).mpr (by decide +kernel)
  exact ⟨(scaleDvd _ _).mp hx.1, fun h => hx.2 ((scaleDvd _ _).mpr h)⟩

theorem literalAddresses :
    address 0 = 581 ∧ address first = 11557178213 ∧ address capIndex = 67628200768709 := by
  decide +kernel

end A303656.Native727
