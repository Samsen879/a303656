import QuadraticClockLift
import H91Clock199

open MovingOffset MovingOffset.ClockLift H91Clock199

namespace H91Depth199

def scaledV (t : Nat) : Int := 625*V t

private theorem scaledV_clock :
    scaledV = quarticClock 10 100 (900*d) (3125*d^2) (native n₀) stride := by
  funext t
  exact target_scale t

private theorem strideSeed : PairCongruent (199^2 : Int) stride (1+199*0,199*197) := by
  have h := powerMod_correct 10 (199^2 : Int) beta S 68 (by decide)
  have hv : powerMod 10 (199^2 : Int) beta S 68 = (1+199*0,199*197) := by decide +kernel
  rwa [hv] at h

private def derivative : Int := quarticSlope 100 (900*d) 0 197 (native n₀)

private theorem rawTaylor (e : Nat) : TaylorAt scaledV 199 1 e derivative := by
  rw [scaledV_clock]
  exact quarticClock_taylor 199 (by decide) 10 100 (900*d) (3125*d^2)
    (native n₀) stride 0 197 strideSeed e

/-- Calibrate the derivative modulo 199 against the previously verified first digit. -/
private theorem derivativeResidue : Congruent 199 derivative 178 := by
  have h := (rawTaylor 0 0 1).subtract (Congruent.refl (199^2 : Int) (scaledV 0))
  change Congruent (199^2 : Int) (scaledV 1-scaledV 0)
    (scaledV 0+(199 : Int)^(1+0)*derivative*1-scaledV 0) at h
  rw [show (199 : Int)^(1+0)=199 by decide] at h
  rw [show scaledV 0+199*derivative*1-scaledV 0=199*derivative by grind only] at h
  have h' := (affine199 1).subtract (affine199 0)
  change Congruent (199^2 : Int) (scaledV 1-scaledV 0)
    (199*(82+178*(↑(1 : Nat) : Int))-199*(82+178*(↑(0 : Nat) : Int))) at h'
  rw [show (199 : Int)*(82+178*(↑(1 : Nat) : Int))-199*(82+178*(↑(0 : Nat) : Int)) =
      199*178 by decide] at h'
  have hboth := h.reverse.trans h'
  unfold Congruent at hboth ⊢
  rw [Int.pow_succ, Int.pow_one,← Int.mul_sub] at hboth
  exact Int.dvd_of_mul_dvd_mul_left (by decide) hboth

theorem actualTaylor (e : Nat) : TaylorAt scaledV 199 1 e 178 :=
  (rawTaylor e).changeSlope derivativeResidue

theorem actualBase : ∀ t : Nat, (199 : Int)^1 ∣ scaledV t := by
  apply baseFromOrigin _ (actualTaylor 0)
  have h : Congruent 199 (scaledV 0) (199*(82+178*(↑(0 : Nat) : Int))) :=
    (affine199 0).reduceModulus (by decide : (199 : Int)∣39601)
  rw [Int.pow_one]
  exact h.dvd_iff.mpr (Int.dvd_mul_right _ _)

theorem scaledRootClass (e : Nat) : ∃ r, RootClass scaledV 199 1 e r :=
  rootClassThrough scaledV 199 1 e 178 180 (by decide) (by decide)
    actualBase (fun k _ => actualTaylor k) e (Nat.le_refl e)

theorem scaleDvd (e t : Nat) :
    ((199 : Int)^e ∣ scaledV t) ↔ ((199 : Int)^e ∣ V t) := by
  have hg : Int.gcd ((199 : Int)^e) 625=1 :=
    Int.gcd_pow_left_of_gcd_eq_one (by decide : Int.gcd 199 625=1)
  have h := Int.dvd_gcd_mul_iff_dvd_mul (k := (199 : Int)^e) (n := 625) (m := V t)
  simpa [hg,scaledV] using h.symm

theorem toUnscaled {e r : Nat} (h : RootClass scaledV 199 1 e r) :
    RootClass V 199 1 e r :=
  ⟨h.canonical, fun t => (scaleDvd (1+e) t).symm.trans (h.divides_iff t)⟩

theorem actualRootClass (e : Nat) : ∃ r, RootClass V 199 1 e r := by
  obtain ⟨r,hr⟩ := scaledRootClass e
  exact ⟨r,toUnscaled hr⟩

theorem actualPositive (t : Nat) : 0 < V t := by
  unfold V
  rw [discriminant]
  have hd : 0<d := Int.pow_pos (by decide)
  have hb2 : 0≤(b t)^2 := Int.pow_nonneg_of_even (by decide)
  have hb4 : 0≤(b t)^4 := Int.pow_nonneg_of_even (by decide)
  have hfirst : 0≤100*(b t)^4 := Int.mul_nonneg (by decide) hb4
  have hmid : 0≤36*d*(b t)^2 := Int.mul_nonneg (Int.mul_nonneg (by decide) (by omega)) hb2
  have hlast : 0<5*d^2 := Int.mul_pos (by decide) (Int.pow_pos hd)
  unfold h91V
  omega

def reducedRaw (m : Int) (t fuel : Nat) : Int × Int :=
  reducePair m (pairMul 10 (powerMod 10 m gamma j 7) (powerMod 10 m beta (n₀+S*t) fuel))

theorem reducedRaw_correct (m : Int) (t fuel : Nat) (h : n₀+S*t<2^fuel) :
    PairCongruent m (raw t) (reducedRaw m t fuel) := by
  have hg := powerMod_correct 10 m gamma j 7 (by decide)
  have hb := powerMod_correct 10 m beta (n₀+S*t) fuel h
  rw [raw_eq_native,native]
  exact pair_congr_trans (pair_congr_mul 10 hg hb) (pair_congr_reduce _ _)

private theorem phi_congr {m d d' x x' : Int} (hd : Congruent m d d')
    (hx : Congruent m x x') : Congruent m (phi d x) (phi d' x') := by
  have hxx := hx.mul hx
  have hdd := hd.raisePow 2
  have hfirst := ((Congruent.refl m 100).mul hxx).mul hxx
  have hsecond := ((Congruent.refl m 900).mul hd).mul hxx
  have hthird := (Congruent.refl m 3125).mul hdd
  exact (hfirst.add hsecond).add hthird

def scaledResidue (m : Int) (t fuel : Nat) : Int :=
  phi (d % m) (reducedRaw m t fuel).2 % m

theorem scaledResidue_correct (m : Int) (t fuel : Nat) (h : n₀+S*t<2^fuel) :
    Congruent m (scaledV t) (scaledResidue m t fuel) := by
  have hsmall := reducedRaw_correct m t fuel h
  have hd : Congruent m d (d%m) := Int.dvd_self_sub_emod
  have hs := phi_congr hd hsmall.2
  have hh : Congruent m (phi (d % m) (reducedRaw m t fuel).2) (scaledResidue m t fuel) :=
    Int.dvd_self_sub_emod
  unfold scaledV
  rw [target_scale]
  exact hs.trans hh

/-- Certify the canonical next root from the finite modular replay at the previous root. -/
theorem liftFromResidue (e r : Nat) (a : Int) (fuel : Nat) (h : n₀+S*r < 2^fuel)
    (hr : RootClass scaledV 199 1 e r)
    (hv : scaledResidue ((199 : Int)^(1+e+1)) r fuel = (199 : Int)^(1+e)*a) :
    RootClass scaledV 199 1 (e+1) (r+199^e*liftDigit 199 180 a) := by
  have ha := scaledResidue_correct ((199 : Int)^(1+e+1)) r fuel h
  rw [hv] at ha
  exact hr.lift (by decide) (by decide) (actualTaylor e r) ha

end H91Depth199
