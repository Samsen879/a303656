import MarkedClock

open MovingOffset MovingOffset.ClockLift MovingOffset.NativeH91 MovingOffset.CoupledClocks

namespace H91Coupled2616

private def rawTarget (X : Int × Int) : Int :=
  let d := pairNorm 10 X
  evenQuartic 100 (900*d) (3125*d^2) X.2

private theorem rawTarget_scale (c : Int) (X : Int × Int) :
    rawTarget (scale c X)=c^4*rawTarget X := by
  simp only [rawTarget,pairNorm,evenQuartic,scale]
  grind only

private theorem rawTarget_congr {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (rawTarget X) (rawTarget Y) := by
  have hd : Congruent m (pairNorm 10 X) (pairNorm 10 Y) :=
    (h.1.raisePow 2).subtract ((Congruent.refl m 10).mul (h.2.raisePow 2))
  have hyy := h.2.mul h.2
  have h₁ := ((Congruent.refl m 100).mul hyy).mul hyy
  have h₂ := ((Congruent.refl m 900).mul hd).mul hyy
  have h₃ := (Congruent.refl m 3125).mul (hd.raisePow 2)
  exact (h₁.add h₂).add h₃

private theorem rawTarget_scaled (j n : Nat) :
    rawTarget (raw j n)=625*target (coords j n) := by
  unfold rawTarget pairNorm target evenQuartic h91V h91D
  rw [raw_second]
  change (100*(5*(coords j n).2*(5*(coords j n).2))*(5*(coords j n).2*(5*(coords j n).2)) +
    900*((coords j n).1^2-10*(5*(coords j n).2)^2)*(5*(coords j n).2*(5*(coords j n).2))+
    3125*((coords j n).1^2-10*(5*(coords j n).2)^2)^2) = _
  grind only

private abbrev smallBase : Int × Int := (1603,2981)
private abbrev smallStep : Int × Int := (3548,5554)

private def smallAt (t : Nat) : Int × Int :=
  reducePair (q : Int) (pairMul 10 smallBase (powerMod 10 (q : Int) smallStep t 8))

private theorem smallAt_correct (t : Nat) :
    PairCongruent (q : Int) (raw jStar (nAt t)) (smallAt (t%p)) := by
  have hbase := rawResidue_correct (q : Int) jStar nStar (by decide) (by decide)
  rw [show rawResidue (q : Int) jStar nStar=smallBase by decide +kernel] at hbase
  have hstep : PairCongruent (q : Int) (power 10 beta nStep) smallStep :=
    powerCert 10 (q : Int) beta nStep 100 _ (by decide) (by decide +kernel)
  have hpstep : PairCongruent (q : Int) (power 10 beta (p*nStep)) (1,0) :=
    powerCert 10 (q : Int) beta (p*nStep) 100 _ (by decide) (by decide +kernel)
  have hN : nAt t = nAt (t%p)+(p*nStep)*(t/p) := by
    have he := Nat.mod_add_div t p
    unfold nAt
    calc
      nStar+nStep*t = nStar+nStep*(t%p+p*(t/p)) := by rw [he]
      _ = _ := by rw [Nat.mul_add, Nat.add_assoc, ← Nat.mul_assoc,
        Nat.mul_comm nStep p]
  rw [hN]
  have hper := varyN_period (j := jStar) (n := nAt (t%p)) hpstep (t/p)
  have hs := state_congr 10 hbase hstep (t%p)
  change PairCongruent (q : Int) (state 10 (raw jStar nStar) (power 10 beta nStep) (t%p))
    (state 10 smallBase smallStep (t%p)) at hs
  rw [← clockN,state_eq_mul 10 smallBase] at hs
  have hk : t%p<2^8 := by
    have hb := Nat.mod_lt t (by decide : 0<p)
    exact Nat.lt_trans hb (by decide)
  have hpow := powerMod_correct 10 (q : Int) smallStep (t%p) 8 hk
  exact pair_congr_trans hper (pair_congr_trans hs
    (pair_congr_trans (pair_congr_mul 10 (pairRefl _ smallBase) hpow) (pair_congr_reduce _ _)))

set_option maxHeartbeats 0 in
set_option maxRecDepth 5000 in
private theorem nonzeroDigit_table :
    ∀ t : Fin p, t.val≠0 → ¬ (q : Int)∣rawTarget (smallAt t.val) := by decide +kernel

/-- The 6367 entry of the nonzero-digit row really is valuation zero. -/
theorem qUnitOnNonzero (u t : Nat) (ht : t%p≠0) : ExactPower q 0 (V u t) := by
  have hg : PairCongruent (q : Int) (power 10 gamma jStep) (3727,0) :=
    powerCert 10 (q : Int) gamma jStep 100 _ (by decide) (by decide +kernel)
  have hj := varyJ (j := jStar) (n := nAt t) hg u
  have hm := scale_congr (c := (3727 : Int)^u) (smallAt_correct t)
  have h := rawTarget_congr (pair_congr_trans hj hm)
  rw [rawTarget_scale,rawTarget_scaled] at h
  change Congruent (q : Int) (625*V u t) (((3727 : Int)^u)^4*rawTarget (smallAt (t%p))) at h
  have hudvd : ¬ (q : Int)∣rawTarget (smallAt (t%p)) :=
    nonzeroDigit_table ⟨t%p,Nat.mod_lt t (by decide)⟩ ht
  have hgcd : Int.gcd (q : Int) (((3727 : Int)^u)^4)=1 :=
    Int.gcd_pow_right_of_gcd_eq_one (Int.gcd_pow_right_of_gcd_eq_one (by decide))
  refine ⟨by rw [Int.pow_zero]; exact Int.one_dvd _,?_⟩
  rw [Int.pow_one]
  intro hv
  have hp := h.dvd_iff.mp (Int.dvd_mul_of_dvd_right hv)
  have hb := Int.dvd_gcd_mul_iff_dvd_mul.mpr hp
  exact hudvd (by simpa only [hgcd,Int.natCast_one,Int.one_mul] using hb)

private theorem pPrime : PrimeByDivisors p :=
  primeOfTrial p 15 (by decide) (by decide) (by decide +kernel)

private theorem qPrime : PrimeByDivisors q :=
  primeOfTrial q 80 (by decide) (by decide) (by decide +kernel)

private theorem pInert (r : Int) : r^2%(p : Int) ≠ (11 : Int)%(p : Int) :=
  noRootOfBlock p 11 (by decide) 8 (by decide) (by decide +kernel) r

set_option maxHeartbeats 0 in
set_option maxRecDepth 6000 in
private theorem qInert (r : Int) : r^2%(q : Int) ≠ (11 : Int)%(q : Int) :=
  noRootOfBlock q 11 (by decide) 13 (by decide) (by decide +kernel) r

def AtNative (j n : Nat) : Prop :=
  ∃ w y : Rat, Ordinate (h91 (coords j n).1 (coords j n).2) w y

theorem markedExclusion (u t : Nat) : ¬ AtNative (jAt u) (nAt t) := by
  rintro ⟨w,y,hy⟩
  have hn := h91_forward _ _ hy
  by_cases ht : t%p=0
  · exact rejectOddIntegralTarget q (by decide) 11 (V u t)
      qPrime qInert 1 ((valuationCaps u t).2 ht) (by decide) ⟨_,_,hn⟩
  · exact rejectOddIntegralTarget p (by decide) 11 (V u t)
      pPrime pInert 1 ((valuationCaps u t).1 ht) (by decide) ⟨_,_,hn⟩

theorem exclusionOfResidue (j n : Nat) (hj : j%jStep=jStar) (hn : n%nStep=nStar) :
    ¬ AtNative j n := by
  obtain ⟨u,t,rfl,rfl⟩ := address_of_residue j n hj hn
  exact markedExclusion u t

abbrev escapeDigit : Nat := 475*p
abbrev escapeN : Nat := nStar+S*escapeDigit
def escapeV : Int := target (coords jStar escapeN)

theorem escapeAddress : escapeN=14859089425478202632110960 ∧
    escapeN%S=nStar%S ∧ escapeN%nStep≠nStar := by decide

theorem escapeEven199 : ExactPower p 2 escapeV := by
  have h := targetResidue_correct ((p : Int)^3) jStar escapeN (by decide) (by decide)
  have hv : targetResidue ((p : Int)^3) jStar escapeN=(p : Int)^2*182 := by decide +kernel
  rw [hv] at h
  exact exactOfResidue p 2 (by decide) _ 182 h (by decide)

theorem escapeEven6367 : ExactPower q 2 escapeV := by
  have h := targetResidue_correct ((q : Int)^3) jStar escapeN (by decide) (by decide)
  have hv : targetResidue ((q : Int)^3) jStar escapeN=(q : Int)^2*687 := by decide +kernel
  rw [hv] at h
  exact exactOfResidue q 2 (by decide) _ 687 h (by decide)

theorem anchorEven199 : ExactPower p 2 (V 0 0) := by
  have h := targetResidue_correct ((p : Int)^3) jStar nStar (by decide) (by decide)
  have hv : targetResidue ((p : Int)^3) jStar nStar=(p : Int)^2*190 := by decide +kernel
  rw [hv] at h
  exact exactOfResidue p 2 (by decide) _ 190 h (by decide)

example : ExactPower q 1 (V 0 0) := (valuationCaps 0 0).2 (by decide)
example : ExactPower p 1 (V 0 1) := (valuationCaps 0 1).1 (by decide)
example : ExactPower q 0 (V 0 1) := qUnitOnNonzero 0 1 (by decide)

end H91Coupled2616
