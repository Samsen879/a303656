import NativeH91
import ValuationShells

open MovingOffset MovingOffset.ClockLift MovingOffset.NativeH91 MovingOffset.ValuationShells

namespace A303656.Native223727

abbrev W : Nat := 1584
abbrev q₁ : Nat := 14
abbrev q₂ : Nat := 91
abbrev p₁ : Nat := 223
abbrev p₂ : Nat := 727
abbrev basePeriod : Nat := 182
abbrev liftedPeriod : Nat := basePeriod*p₁*p₂

def uIndex (compatible : Bool) : Nat := if compatible then 7 else 1
def J (compatible : Bool) : Nat := W*uIndex compatible
def N (v : Nat) : Nat := 31+W*v
def rawAt (compatible : Bool) (v : Nat) : Int × Int := raw (J compatible) (N v)
def V (compatible : Bool) (v : Nat) : Int := target (coords (J compatible) (N v))
def d (compatible : Bool) : Int := (31 : Int)^(2*J compatible)

def targetRaw (X : Int × Int) : Int := evenQuartic 4 (36*pairNorm 10 X) (125*(pairNorm 10 X)^2) X.2
def scaled (compatible : Bool) (v : Nat) : Int := targetRaw (rawAt compatible v)

theorem normAt (compatible : Bool) (v : Nat) :
    pairNorm 10 (rawAt compatible v) = d compatible := by
  have h := discriminant (J compatible) (N v)
  unfold rawAt pairNorm d
  rw [raw_second]
  change (raw (J compatible) (N v)).1^2 - 250*(coords (J compatible) (N v)).2^2 = _ at h
  have he : (raw (J compatible) (N v)).1^2 - 10*(5*(coords (J compatible) (N v)).2)^2 =
      (raw (J compatible) (N v)).1^2 - 250*(coords (J compatible) (N v)).2^2 := by grind only
  exact he.trans h

theorem scaledNative (compatible : Bool) (v : Nat) : scaled compatible v = 25*V compatible v := by
  unfold scaled targetRaw V target
  rw [normAt, discriminant]
  simp only [rawAt, raw_second]
  unfold evenQuartic h91V d
  grind only

def rawResidue (m : Int) (compatible : Bool) (v : Nat) : Int × Int :=
  reducePair m (pairMul 10 (powerMod 10 m gamma (J compatible) 64) (powerMod 10 m beta (N v) 64))

def residue (m : Int) (compatible : Bool) (v : Nat) : Int :=
  targetRaw (rawResidue m compatible v) % m

theorem rawCorrect (m : Int) (compatible : Bool) (v : Nat) (hb : N v < 2^64) :
    PairCongruent m (rawAt compatible v) (rawResidue m compatible v) :=
  rawMod 64 (by cases compatible <;> decide) hb

private theorem normCongr {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (pairNorm 10 X) (pairNorm 10 Y) :=
  (h.1.raisePow 2).subtract ((Congruent.refl m 10).mul (h.2.raisePow 2))

theorem rawTargetCongr {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (targetRaw X) (targetRaw Y) := by
  have hN := normCongr h
  unfold targetRaw evenQuartic
  have h := (((Congruent.refl m 4).mul (h.2.raisePow 4)).add
    (((Congruent.refl m 36).mul hN).mul (h.2.raisePow 2))).add
      ((Congruent.refl m 125).mul (hN.raisePow 2))
  have poly (T : Int × Int) : 4*(T.2*T.2)*(T.2*T.2) = 4*T.2^4 := by grind only
  have poly2 (T : Int × Int) : 36*pairNorm 10 T*(T.2*T.2) = 36*pairNorm 10 T*T.2^2 := by grind only
  rw [poly, poly, poly2, poly2]
  exact h

theorem residueCorrect (m : Int) (compatible : Bool) (v : Nat) (hb : N v < 2^64) :
    Congruent m (scaled compatible v) (residue m compatible v) :=
  (rawTargetCongr (rawCorrect m compatible v hb)).trans Int.dvd_self_sub_emod

theorem scaleDvd (p e : Nat) (compatible : Bool) (v : Nat) (hu : Int.gcd (p : Int) 25=1) :
    ((p : Int)^e ∣ scaled compatible v) ↔ ((p : Int)^e ∣ V compatible v) := by
  rw [scaledNative]
  have hg := Int.gcd_pow_left_of_gcd_eq_one (k := e) hu
  have h := Int.dvd_gcd_mul_iff_dvd_mul (k := (p : Int)^e) (n := 25) (m := V compatible v)
  rw [hg] at h
  simpa only [Int.natCast_one, Int.one_mul] using h.symm

def Returns (m : Int) (q : Nat) : Prop :=
  PairCongruent m (power 10 beta (W*q)) (1,0)

def returnCheck (m : Int) (q : Nat) : Bool :=
  let X := powerMod 10 m beta (W*q) 64
  decide (m ∣ X.1-1 ∧ m ∣ X.2-0)

theorem returnCheck_iff (m : Int) (q : Nat) (h : W*q < 2^64) :
    returnCheck m q = true ↔ Returns m q := by
  have hc := powerMod_correct 10 m beta (W*q) 64 h
  simp only [returnCheck, decide_eq_true_eq]
  change PairCongruent m (powerMod 10 m beta (W*q) 64) (1,0) ↔ Returns m q
  exact ⟨fun ht => pair_congr_trans hc ht, fun ht => pair_congr_trans (pairReverse hc) ht⟩

theorem baseReturn223 : Returns (p₁ : Int) q₁ :=
  (returnCheck_iff _ _ (by decide)).mp (by decide +kernel)
theorem baseReturn727 : Returns (p₂ : Int) q₂ :=
  (returnCheck_iff _ _ (by decide)).mp (by decide +kernel)
theorem liftedReturn223 : Returns ((p₁ : Int)^2) (q₁*p₁) :=
  (returnCheck_iff _ _ (by decide)).mp (by decide +kernel)
theorem liftedReturn727 : Returns ((p₂ : Int)^2) (q₂*p₂) :=
  (returnCheck_iff _ _ (by decide)).mp (by decide +kernel)

theorem scaledPeriod {m : Int} {q : Nat} (h : Returns m q) (compatible : Bool) (v : Nat) :
    Congruent m (scaled compatible v) (scaled compatible (v%q)) := by
  apply rawTargetCongr
  have he : N v = N (v%q)+(W*q)*(v/q) := by
    calc
      _ = N (v%q+q*(v/q)) := congrArg N (Nat.mod_add_div v q).symm
      _ = _ := by unfold N; rw [Nat.mul_add, Nat.mul_assoc, Nat.add_assoc]
  unfold rawAt
  rw [he]
  exact varyN_period h (v/q)

def root223 (compatible : Bool) (a : Nat) : Bool :=
  if compatible then a == 0 || a == 7 else a == 3 || a == 10

def root727 (compatible : Bool) (a : Nat) : Bool :=
  a == (if compatible then 49 else 46)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem base223Table :
    ∀ c : Bool, ∀ a : Fin q₁, ((p₁ : Int) ∣ residue (p₁ : Int) c a.val) ↔ root223 c a.val = true := by
  decide +kernel

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem base727Table :
    ∀ c : Bool, ∀ a : Fin q₂, ((p₂ : Int) ∣ residue (p₂ : Int) c a.val) ↔ root727 c a.val = true := by
  decide +kernel

private theorem boundedBase {q : Nat} (v : Nat) (hq : q ≤ 91) (h : v < q) : N v < 2^64 := by
  unfold N W
  omega

theorem root223_iff (c : Bool) (v : Nat) :
    ((p₁ : Int) ∣ V c v) ↔ root223 c (v%q₁) = true := by
  have hb : v % q₁ < q₁ := Nat.mod_lt _ (by decide)
  have h := (scaledPeriod baseReturn223 c v).trans (residueCorrect _ c _ (boundedBase _ (by decide) hb))
  have hv := (scaleDvd p₁ 1 c v (by decide))
  rw [Int.pow_one] at hv
  exact hv.symm.trans (h.dvd_iff.trans (base223Table c ⟨_,hb⟩))

theorem root727_iff (c : Bool) (v : Nat) :
    ((p₂ : Int) ∣ V c v) ↔ root727 c (v%q₂) = true := by
  have hb : v % q₂ < q₂ := Nat.mod_lt _ (by decide)
  have h := (scaledPeriod baseReturn727 c v).trans (residueCorrect _ c _ (boundedBase _ (by decide) hb))
  have hv := (scaleDvd p₂ 1 c v (by decide))
  rw [Int.pow_one] at hv
  exact hv.symm.trans (h.dvd_iff.trans (base727Table c ⟨_,hb⟩))

def step (q : Nat) : Int × Int := power 10 beta (W*q)

theorem affineSeed223 : PairCongruent ((p₁ : Int)^2) (step q₁)
    (1+(p₁ : Int)*0,(p₁ : Int)*66) :=
  powerCert 10 _ beta _ 64 _ (by decide) (by decide +kernel)

theorem affineSeed727 : PairCongruent ((p₂ : Int)^2) (step q₂)
    (1+(p₂ : Int)*0,(p₂ : Int)*389) :=
  powerCert 10 _ beta _ 64 _ (by decide) (by decide +kernel)

private theorem stateAt (c : Bool) (a q k : Nat) :
    state 10 (rawAt c a) (step q) k = rawAt c (a+q*k) := by
  have h : N (a+q*k) = N a + (W*q)*k := by unfold N; grind only
  rw [state_eq_mul]
  unfold step rawAt
  rw [← power_mul, h]
  unfold raw
  rw [power_add]
  apply Prod.ext <;> simp only [pairMul] <;> grind only

private theorem quarticAt (c : Bool) (a q k : Nat) :
    quarticClock 10 4 (36*d c) (125*(d c)^2) (rawAt c a) (step q) k = scaled c (a+q*k) := by
  unfold quarticClock scaled targetRaw
  rw [stateAt, normAt]

def slopeRaw (g : Int) (X : Int × Int) : Int :=
  quarticSlope 4 (36*pairNorm 10 X) 0 g X

private theorem slopeRawCongr {m g : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (slopeRaw g X) (slopeRaw g Y) := by
  have B := (Congruent.refl m 72).mul (normCongr h)
  have h' := ((Congruent.refl m g).mul h.1).mul
    (((Congruent.refl m 16).mul (h.2.raisePow 3)).add (B.mul h.2))
  have eq (T : Int × Int) : slopeRaw g T = (g*T.1)*(16*T.2^3+72*pairNorm 10 T*T.2) := by
    unfold slopeRaw quarticSlope
    grind only
  rwa [← eq, ← eq] at h'

/-- Finite first-digit certificate for an actual native quotient row. -/
theorem certifyDigit (c : Bool) (p q a b : Nat) (g f deriv inv : Int)
    (hp : 1<p) (hpOdd : p%2=1) (hu : Int.gcd (p : Int) 25=1) (hab : N a < 2^64)
    (seed : PairCongruent ((p : Int)^2) (step q) (1+(p : Int)*0,(p : Int)*g))
    (value : residue ((p : Int)^2) c a = (p : Int)*f)
    (slope : Congruent (p : Int) (slopeRaw g (rawResidue (p : Int) c a)) deriv)
    (unit : Congruent (p : Int) (deriv*inv) 1) (digit : liftDigit p inv f=b)
    (k : Nat) :
    exactPower (V c) p 1 (a+q*k) = true ↔ k%p≠b := by
  let F := fun t => scaled c (a+q*t)
  have hv := residueCorrect ((p : Int)^2) c a hab
  rw [value] at hv
  have hd := (slopeRawCongr (g := g) (rawCorrect (p : Int) c a hab)).trans slope
  unfold slopeRaw at hd
  rw [normAt] at hd
  have htaylor := (quarticClock_taylor p hpOdd 10 4 (36*d c) (125*(d c)^2)
    (rawAt c a) (step q) 0 g seed 0).changeSlope hd
  have he : quarticClock 10 4 (36*d c) (125*(d c)^2) (rawAt c a) (step q) = F :=
    funext (quarticAt c a q)
  rw [he] at htaylor
  have hv0 : Congruent ((p : Int)^2) (F 0) ((p : Int)*f) := by
    simpa only [F, Nat.mul_zero, Nat.add_zero] using hv
  have hb0 : (p : Int)^1 ∣ F 0 := by
    have h := hv0.reduceModulus (power_dvd_succ (p : Int) 1)
    exact h.dvd_iff.mpr (by rw [Int.pow_one]; exact Int.dvd_mul_right _ _)
  have hbase := baseFromOrigin hb0 htaylor
  have root : RootClass F p 1 0 0 :=
    ⟨by simp, fun t => ⟨fun _ => Nat.mod_one t, fun _ => hbase t⟩⟩
  have hnext := root.lift hp unit (htaylor 0) (show Congruent ((p : Int)^2) (F 0) ((p : Int)^1*f) by
    simpa only [Int.pow_one] using hv0)
  have hdiv := hnext.divides_iff k
  simp only [Nat.pow_zero, Nat.one_mul, Nat.zero_add, Nat.pow_one, digit] at hdiv
  change ((p : Int)^2 ∣ scaled c (a+q*k)) ↔ k%p=b at hdiv
  have hpdiv := (scaleDvd p 1 c (a+q*k) hu).mp (hbase k)
  rw [exactPower_iff, ← scaleDvd p 2 c (a+q*k) hu, hdiv]
  exact ⟨And.right, fun hn => ⟨hpdiv, hn⟩⟩

end A303656.Native223727
