import NativeH91
import CoupledClocks

open MovingOffset MovingOffset.ClockLift MovingOffset.NativeH91 MovingOffset.CoupledClocks

namespace H91Coupled2616

abbrev p : Nat := 199
abbrev q : Nat := 6367
abbrev L : Nat := 4760034221002200000
abbrev S : Nat := 157081129293072600000
abbrev J : Nat := 13*S
abbrev jStar : Nat := 136817663614266234600099
abbrev nStar : Nat := 10995679050515117110960
abbrev jStep : Nat := p*q*J
abbrev nStep : Nat := q*S
abbrev w₁ : Int := 145136801226917022041956472894336429954

def jAt (u : Nat) : Nat := jStar+jStep*u
def nAt (t : Nat) : Nat := nStar+nStep*t
def V (u t : Nat) : Int := target (coords (jAt u) (nAt t))
def F (u t : Nat) : Int := value w₁ (coords (jAt u) (nAt t))

theorem anchors : S=Nat.lcm L 99 ∧ jStar=99+J*67 ∧ nStar=35110960+S*70 ∧
    q+1=32*p ∧ jStar<jStep ∧ nStar<nStep := by decide +kernel

theorem anchorDigits :
    (101*67+197*70)%p=60 ∧ (160*67+112*70)%p=53 ∧
    ((101 : Int)*112-197*160)%199=90 ∧ (549*jStar+nStar)%(q+1)=671 := by decide

theorem address_of_residue (j n : Nat) (hj : j%jStep=jStar) (hn : n%nStep=nStar) :
    ∃ u t, j=jAt u ∧ n=nAt t := by
  have hJ := Nat.mod_add_div j jStep
  have hN := Nat.mod_add_div n nStep
  rw [hj] at hJ
  rw [hn] at hN
  exact ⟨j/jStep,n/nStep,hJ.symm,hN.symm⟩

def rawResidue (m : Int) (j n : Nat) : Int × Int :=
  reducePair m (pairMul 10 (powerMod 10 m gamma j 100) (powerMod 10 m beta n 100))

theorem rawResidue_correct (m : Int) (j n : Nat) (hj : j<2^100) (hn : n<2^100) :
    PairCongruent m (raw j n) (rawResidue m j n) := rawMod 100 hj hn

def coordsResidue (m : Int) (j n : Nat) : Int × Int :=
  let X := rawResidue (5*m) j n
  (X.1,X.2/5)

theorem coordsResidue_correct (m : Int) (j n : Nat) (hj : j<2^100) (hn : n<2^100) :
    PairCongruent m (coords j n) (coordsResidue m j n) := by
  have h := rawResidue_correct (5*m) j n hj hn
  have h5 : (5 : Int)∣(raw j n).2 := by rw [raw_second]; exact Int.dvd_mul_right _ _
  have hR : (5 : Int)∣(rawResidue (5*m) j n).2 :=
    (h.2.reduceModulus (Int.dvd_mul_right _ _)).dvd_iff.mp h5
  exact coords_congr m h hR

def targetResidue (m : Int) (j n : Nat) : Int := target (coordsResidue m j n)%m
def valueResidue (m : Int) (j n : Nat) : Int := value w₁ (coordsResidue m j n)%m

theorem targetResidue_correct (m : Int) (j n : Nat) (hj : j<2^100) (hn : n<2^100) :
    Congruent m (target (coords j n)) (targetResidue m j n) :=
  (target_congr (coordsResidue_correct m j n hj hn)).trans Int.dvd_self_sub_emod

theorem valueResidue_correct (m : Int) (j n : Nat) (hj : j<2^100) (hn : n<2^100) :
    Congruent m (value w₁ (coords j n)) (valueResidue m j n) :=
  (value_congr w₁ (coordsResidue_correct m j n hj hn)).trans Int.dvd_self_sub_emod

theorem clockN (j n k t : Nat) :
    raw j (n+k*t)=state 10 (raw j n) (power 10 beta k) t := by
  rw [state_eq_mul,← power_mul]
  have h := raw_shift j n 0 (k*t)
  rw [Nat.add_zero] at h
  have he : pairMul 10 (power 10 gamma 0) (power 10 beta (k*t)) = power 10 beta (k*t) := by
    change pairMul 10 (1,0) _ = _
    apply Prod.ext <;> simp [pairMul]
  rwa [he] at h

private theorem scaleOne (X : Int × Int) : scale 1 X=X := by
  apply Prod.ext <;> simp [scale]

theorem congr_cancel_scale {m k x y : Int} (hu : Int.gcd m k=1)
    (h : Congruent m (k*x) (k*y)) : Congruent m x y := by
  have hh : m∣k*(x-y) := by rw [Int.mul_sub]; exact h
  simpa only [hu,Int.natCast_one,Int.one_mul] using Int.dvd_gcd_mul_iff_dvd_mul.mpr hh

private def Dstar : Int := 31^(2*jStar)
private def Fp (t : Nat) : Int := 625*V 0 t
private def pClock : Nat → Int :=
  quarticClock 10 100 (900*Dstar) (3125*Dstar^2) (raw jStar nStar) (power 10 beta nStep)
private def pSlope : Int := quarticSlope 100 (900*Dstar) 0 2 (raw jStar nStar)

private theorem pIdentification : Fp=pClock := by
  funext t
  unfold Fp pClock quarticClock V
  change 625*target (coords jStar (nStar+nStep*t)) = _
  rw [← clockN]
  unfold target
  rw [discriminant,raw_second]
  change 625*h91V Dstar (coords jStar (nStar+nStep*t)).2 =
    evenQuartic 100 (900*Dstar) (3125*Dstar^2) (5*(coords jStar (nStar+nStep*t)).2)
  unfold h91V evenQuartic
  grind only

private theorem pTaylor : TaylorAt Fp p 1 0 pSlope := by
  rw [pIdentification]
  have hSeed : PairCongruent ((p : Int)^2) (power 10 beta nStep) (1+(p : Int)*0,(p : Int)*2) :=
    powerCert 10 ((p : Int)^2) beta nStep 100 _ (by decide) (by decide +kernel)
  exact quarticClock_taylor p (by decide) 10 100 (900*Dstar) (3125*Dstar^2)
    (raw jStar nStar) (power 10 beta nStep) 0 2 hSeed 0

private theorem Vp0 : Congruent ((p : Int)^2) (V 0 0) 0 := by
  have h := targetResidue_correct ((p : Int)^2) jStar nStar (by decide) (by decide)
  have hr : targetResidue ((p : Int)^2) jStar nStar=0 := by decide +kernel
  rwa [hr] at h

private theorem Vp1 : Congruent ((p : Int)^2) (V 0 1) (150*(p : Int)) := by
  have h := targetResidue_correct ((p : Int)^2) jStar (nStar+nStep) (by decide) (by decide)
  have hr : targetResidue ((p : Int)^2) jStar (nStar+nStep)=150*(p : Int) := by decide +kernel
  have he : nAt 1=nStar+nStep := by simp [nAt]
  unfold V
  rw [he]
  rwa [hr] at h

private theorem slopeResidue : Congruent (p : Int) pSlope (625*150) := by
  have h := (pTaylor 0 1).subtract (Congruent.refl ((p : Int)^2) (Fp 0))
  change Congruent ((p : Int)^2) (Fp 1-Fp 0)
    (Fp 0+(p : Int)^(1+0)*pSlope*1-Fp 0) at h
  rw [Nat.add_zero,Int.pow_one,Int.mul_one,
    show Fp 0+(p : Int)*pSlope-Fp 0=(p : Int)*pSlope by omega] at h
  have h₀ : Congruent ((p : Int)^2) (Fp 0) 0 := by
    unfold Fp
    simpa only [Int.mul_zero] using (Congruent.refl _ 625).mul Vp0
  have h₁ : Congruent ((p : Int)^2) (Fp 1) (625*(150*(p : Int))) :=
    (Congruent.refl _ 625).mul Vp1
  have h' := h.reverse.trans (h₁.subtract h₀)
  have hv : Congruent ((p : Int)^2) ((p : Int)*pSlope) ((p : Int)*(625*150)) := by
    rwa [Int.sub_zero,show (625 : Int)*(150*(p : Int))=(p : Int)*(625*150) by decide] at h'
  unfold Congruent at hv ⊢
  rw [Int.pow_succ,Int.pow_one,← Int.mul_sub] at hv
  exact Int.dvd_of_mul_dvd_mul_left (by decide) hv

theorem pAffine (u t : Nat) : Congruent ((p : Int)^2) (V u t) ((p : Int)*(150*(t : Int))) := by
  have h0 : Congruent ((p : Int)^2) (Fp 0) 0 := by
    unfold Fp
    simpa only [Int.mul_zero] using (Congruent.refl _ 625).mul Vp0
  have h := (pTaylor.changeSlope slopeResidue) 0 t
  simp only [Nat.pow_zero,Nat.one_mul,Nat.zero_add,Nat.add_zero,Int.pow_one] at h
  have h₁ := h.trans (h0.add (Congruent.refl _ ((p : Int)*(625*150)*(t : Int))))
  have h₂ : Congruent ((p : Int)^2) (625*V 0 t) (625*((p : Int)*(150*(t : Int)))) := by
    rw [Int.zero_add,show (p : Int)*(625*150)*(t : Int)=625*((p : Int)*(150*(t : Int))) by grind only] at h₁
    exact h₁
  have hv := congr_cancel_scale (by decide : Int.gcd ((p : Int)^2) 625=1) h₂
  have hg : PairCongruent (5*((p : Int)^2)) (power 10 gamma jStep) (1,0) :=
    powerCert 10 _ gamma jStep 100 _ (by decide) (by decide +kernel)
  have uj := coords_scaled_congr ((p : Int)^2) (1^u) (varyJ (j := jStar) (n := nAt t) hg u)
  have hp := target_congr uj
  rw [Int.one_pow,scaleOne] at hp
  exact hp.trans hv

private abbrev qScalar : Int := 56969276

theorem qFrozen (u k : Nat) :
    Congruent ((q : Int)^2) (V u (p*k)) ((q : Int)*(qScalar^(4*u)*3904)) := by
  have hj : PairCongruent (5*((q : Int)^2)) (power 10 gamma jStep) (qScalar,0) :=
    powerCert 10 _ gamma jStep 100 _ (by decide) (by decide +kernel)
  have hn : PairCongruent (5*((q : Int)^2)) (power 10 beta (p*nStep)) (1,0) :=
    powerCert 10 _ beta (p*nStep) 100 _ (by decide) (by decide +kernel)
  have hv := targetResidue_correct ((q : Int)^2) jStar nStar (by decide) (by decide)
  have hvalue : targetResidue ((q : Int)^2) jStar nStar=3904*(q : Int) := by decide +kernel
  rw [hvalue] at hv
  have h := target_congr (coords_scaled_congr ((q : Int)^2) (qScalar^u)
    (address_scalar_from_stride (j := jStar) (n := nStar) hn hj u k))
  rw [target_scale] at h
  have h' := h.trans ((Congruent.refl _ ((qScalar^u)^4)).mul hv)
  rw [← Int.pow_mul,show u*4=4*u by omega,
    show qScalar^(4*u)*(3904*(q : Int))=(q : Int)*(qScalar^(4*u)*3904) by grind only] at h'
  have hnAt : nAt (p*k)=nStar+(p*nStep)*k := by unfold nAt; rw [← Nat.mul_assoc,Nat.mul_comm nStep p]
  unfold V
  rw [hnAt]
  exact h'

theorem valuationCaps (u t : Nat) :
    (t%p≠0 → ExactPower p 1 (V u t)) ∧ (t%p=0 → ExactPower q 1 (V u t)) := by
  have hu : Int.gcd (q : Int) (qScalar^(4*u))=1 :=
    Int.gcd_pow_right_of_gcd_eq_one (by decide)
  have ha := (exactPower_unitScale q 0 3904 (qScalar^(4*u)) hu).mpr (by decide)
  have ha' : ¬ (q : Int) ∣ qScalar^(4*u)*3904 := by
    have hh := ha.2
    rwa [Int.pow_one] at hh
  apply cover (V u) p q 1 1 150 134 (qScalar^(4*u)*3904)
    (by decide) (by decide) (by decide) ha'
  · intro r
    rw [Int.pow_one]
    exact pAffine u r
  · intro k
    rw [Int.pow_one]
    exact qFrozen u k

end H91Coupled2616
