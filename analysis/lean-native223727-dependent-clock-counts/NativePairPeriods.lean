import NativePair
import FiniteClockCRT

open MovingOffset MovingOffset.ClockLift MovingOffset.NativeH91 MovingOffset.FiniteClocks

namespace A303656.Native223727

theorem returnMultiple {m : Int} {a : Nat} (h : Returns m a) (t : Nat) : Returns m (a*t) := by
  have hpow := power_congr 10 h t
  unfold Returns
  rw [power_onePair, ← power_mul] at hpow
  simpa only [Nat.mul_assoc] using hpow

theorem returnRemainder {m : Int} {a b : Nat} (ha : Returns m a) (hb : Returns m b) :
    Returns m (b%a) := by
  have he : W*b = W*(b%a) + W*(a*(b/a)) := by
    rw [← Nat.mul_add, Nat.mod_add_div]
  have hpower : PairCongruent m (power 10 beta (W*b)) (power 10 beta (W*(b%a))) := by
    rw [he, power_add]
    have h := pair_congr_mul 10 (pairRefl m (power 10 beta (W*(b%a)))) (returnMultiple ha (b/a))
    rwa [MovingOffset.NativeH91.pairMul_one] at h
  exact pair_congr_trans (pairReverse hpower) hb

theorem returnGcd {m : Int} (a b : Nat) (ha : Returns m a) (hb : Returns m b) :
    Returns m (Nat.gcd a b) := by
  by_cases hz : a=0
  · simpa [hz] using hb
  · rw [Nat.gcd_rec]
    exact returnGcd (b%a) a (returnRemainder ha hb) ha
termination_by a
decreasing_by exact Nat.mod_lt _ (by omega)

theorem forcedFactor {m : Int} {r K t : Nat} (prime : PrimeByDivisors r)
    (hfull : Returns m (r*K)) (hfail : ¬ Returns m K) (ht : Returns m t) : r ∣ t := by
  by_cases hn : r ∣ t
  · exact hn
  · exfalso
    let g := Nat.gcd (r*K) t
    have hg1 : g ∣ r*K := Nat.gcd_dvd_left _ _
    have hg2 : g ∣ t := Nat.gcd_dvd_right _ _
    have hc : Nat.gcd g r = 1 :=
      (primeCoprime prime (fun hd => hn (Nat.dvd_trans hd hg2))).symm
    have hd := (Nat.dvd_gcd_mul_iff_dvd_mul (k := g) (n := r) (m := K)).mpr hg1
    rw [hc, Nat.one_mul] at hd
    obtain ⟨z, hz⟩ := hd
    apply hfail
    rw [hz]
    exact returnMultiple (returnGcd _ _ hfull ht) z

private theorem p2 : PrimeByDivisors 2 := primeOfTrial 2 2 (by decide) (by decide) (by decide)
private theorem p7 : PrimeByDivisors 7 := primeOfTrial 7 3 (by decide) (by decide) (by decide)
private theorem p13 : PrimeByDivisors 13 := primeOfTrial 13 4 (by decide) (by decide) (by decide)
theorem prime223 : PrimeByDivisors p₁ := primeOfTrial p₁ 15 (by decide) (by decide) (by decide +kernel)
theorem prime727 : PrimeByDivisors p₂ := primeOfTrial p₂ 27 (by decide) (by decide) (by decide +kernel)

private theorem notReturned (m : Int) (k : Nat) (hk : W*k < 2^64)
    (h : returnCheck m k = false) : ¬ Returns m k := by
  intro ht
  have h' := (returnCheck_iff m k hk).mpr ht
  rw [h] at h'
  contradiction

theorem basePeriodExact (t : Nat) :
    (Returns (p₁ : Int) t ∧ Returns (p₂ : Int) t) ↔ basePeriod ∣ t := by
  have hfull1 : Returns (p₁ : Int) basePeriod := returnMultiple baseReturn223 13
  have hfull2 : Returns (p₂ : Int) basePeriod := returnMultiple baseReturn727 2
  constructor
  · rintro ⟨h1, h2⟩
    have h₂ : 2 ∣ t := forcedFactor (K := 91) p2 hfull1
      (notReturned _ _ (by decide) (by decide +kernel)) h1
    have h₇ : 7 ∣ t := forcedFactor (K := 26) p7 hfull2
      (notReturned _ _ (by decide) (by decide +kernel)) h2
    have h₁₃ : 13 ∣ t := forcedFactor (K := 14) p13 hfull2
      (notReturned _ _ (by decide) (by decide +kernel)) h2
    have h₁₄ := (show Nat.Coprime 2 7 by decide).mul_dvd_of_dvd_of_dvd h₂ h₇
    exact (show Nat.Coprime 14 13 by decide).mul_dvd_of_dvd_of_dvd h₁₄ h₁₃
  · rintro ⟨k, rfl⟩
    exact ⟨returnMultiple hfull1 k, returnMultiple hfull2 k⟩

theorem liftedPeriodExact (t : Nat) :
    (Returns ((p₁ : Int)^2) t ∧ Returns ((p₂ : Int)^2) t) ↔ liftedPeriod ∣ t := by
  have hfull1 : Returns ((p₁ : Int)^2) liftedPeriod := returnMultiple liftedReturn223 9451
  have hfull2 : Returns ((p₂ : Int)^2) liftedPeriod := returnMultiple liftedReturn727 446
  constructor
  · rintro ⟨h1, h2⟩
    have h₂ : 2 ∣ t := forcedFactor (K := 14753011) p2 hfull1
      (notReturned _ _ (by decide) (by decide +kernel)) h1
    have h₇ : 7 ∣ t := forcedFactor (K := 4215146) p7 hfull2
      (notReturned _ _ (by decide) (by decide +kernel)) h2
    have h₁₃ : 13 ∣ t := forcedFactor (K := 2269694) p13 hfull2
      (notReturned _ _ (by decide) (by decide +kernel)) h2
    have h223 : p₁ ∣ t := forcedFactor (K := 132314) prime223 hfull1
      (notReturned _ _ (by decide) (by decide +kernel)) h1
    have h727 : p₂ ∣ t := forcedFactor (K := 40586) prime727 hfull2
      (notReturned _ _ (by decide) (by decide +kernel)) h2
    have h₁₄ := (show Nat.Coprime 2 7 by decide).mul_dvd_of_dvd_of_dvd h₂ h₇
    have h182 := (show Nat.Coprime 14 13 by decide).mul_dvd_of_dvd_of_dvd h₁₄ h₁₃
    have h40586 := (show Nat.Coprime basePeriod p₁ by decide).mul_dvd_of_dvd_of_dvd h182 h223
    exact (show Nat.Coprime 40586 p₂ by decide).mul_dvd_of_dvd_of_dvd h40586 h727
  · rintro ⟨k, rfl⟩
    exact ⟨returnMultiple hfull1 k, returnMultiple hfull2 k⟩


/-- At a native address the initial pair has norm 31^(2j), a unit at
223 and 727. Thus a return of the translated state is exactly a stride return. -/
theorem nativeReturnIff (p e : Nat) (hu : Int.gcd (p : Int) 31=1) (c : Bool) (v t : Nat) :
    PairCongruent ((p : Int)^e) (rawAt c (v+t)) (rawAt c v) ↔ Returns ((p : Int)^e) t := by
  let X := rawAt c v
  let Y := step t
  let m := (p : Int)^e
  let Xc : Int × Int := (X.1,-X.2)
  have hs : rawAt c (v+t) = pairMul 10 X Y := by
    have he : N (v+t) = N v+W*t := by unfold N; grind only
    unfold X Y step rawAt
    rw [he]
    unfold raw
    rw [power_add]
    apply Prod.ext <;> simp only [pairMul] <;> grind only
  have hg0 : Int.gcd (p : Int) (d c)=1 := by
    unfold d
    exact Int.gcd_pow_right_of_gcd_eq_one hu
  have hg : Int.gcd m (d c)=1 := Int.gcd_pow_left_of_gcd_eq_one hg0
  have cancel (z : Int) (hz : m∣d c*z) : m∣z := by
    have hh := (Int.dvd_gcd_mul_iff_dvd_mul (k := m) (n := d c) (m := z)).mpr hz
    rw [hg, Int.natCast_one, Int.one_mul] at hh
    exact hh
  change PairCongruent m (rawAt c (v+t)) X ↔ PairCongruent m Y (1,0)
  rw [hs]
  constructor
  · intro h
    have hm := pair_congr_mul 10 (pairRefl m Xc) h
    have hN : pairNorm 10 X = d c := normAt c v
    have hL : pairMul 10 Xc (pairMul 10 X Y) = scale (d c) Y := by
      rw [← hN]
      apply Prod.ext <;> simp only [Xc,pairMul,scale,pairNorm] <;> grind only
    have hR : pairMul 10 Xc X = scale (d c) (1,0) := by
      rw [← hN]
      apply Prod.ext <;> simp only [Xc,pairMul,scale,pairNorm] <;> grind only
    rw [hL,hR] at hm
    constructor
    · apply cancel
      have hh := hm.1
      change m∣d c*Y.1 - d c*1 at hh
      rwa [Int.mul_sub]
    · apply cancel
      have hh := hm.2
      change m∣d c*Y.2 - d c*0 at hh
      rwa [Int.mul_sub]
  · intro h
    have hm := pair_congr_mul 10 (pairRefl m X) h
    rwa [MovingOffset.NativeH91.pairMul_one] at hm

theorem exactNativeCommonBase (c : Bool) (v t : Nat) :
    (PairCongruent (p₁ : Int) (rawAt c (v+t)) (rawAt c v) ∧
      PairCongruent (p₂ : Int) (rawAt c (v+t)) (rawAt c v)) ↔ basePeriod∣t := by
  have h1 := nativeReturnIff p₁ 1 (by decide) c v t
  have h2 := nativeReturnIff p₂ 1 (by decide) c v t
  rw [Int.pow_one] at h1 h2
  rw [h1,h2,basePeriodExact]

theorem exactNativeCommonLifted (c : Bool) (v t : Nat) :
    (PairCongruent ((p₁ : Int)^2) (rawAt c (v+t)) (rawAt c v) ∧
      PairCongruent ((p₂ : Int)^2) (rawAt c (v+t)) (rawAt c v)) ↔ liftedPeriod∣t := by
  rw [nativeReturnIff p₁ 2 (by decide), nativeReturnIff p₂ 2 (by decide), liftedPeriodExact]

end A303656.Native223727
