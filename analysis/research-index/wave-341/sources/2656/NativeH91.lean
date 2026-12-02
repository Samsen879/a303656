import QuadraticClockLift
import H91

open MovingOffset.ClockLift

namespace MovingOffset.NativeH91

abbrev gamma : Int × Int := (7969,2520)
abbrev beta : Int × Int := (39480499,12484830)

def raw (j n : Nat) : Int × Int := pairMul 10 (power 10 gamma j) (power 10 beta n)
def coords (j n : Nat) : Int × Int := ((raw j n).1,(raw j n).2/5)
def scale (c : Int) (X : Int × Int) : Int × Int := (c*X.1,c*X.2)

theorem scale_congr {m c : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    PairCongruent m (scale c X) (scale c Y) :=
  ⟨(Congruent.refl m c).mul h.1,(Congruent.refl m c).mul h.2⟩

theorem pairReverse {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    PairCongruent m Y X := ⟨h.1.reverse,h.2.reverse⟩

theorem pairMul_one (D : Int) (P : Int × Int) : pairMul D P (1,0) = P := by
  apply Prod.ext <;> simp [pairMul]

theorem pairMul_scalar (D c : Int) (P : Int × Int) :
    pairMul D P (c,0) = scale c P := by
  apply Prod.ext <;> simp only [pairMul,scale] <;> grind only

theorem state_eigen (D m c : Int) (base g : Int × Int)
    (h : PairCongruent m (pairMul D base g) (scale c base)) (t : Nat) :
    PairCongruent m (state D base g t) (scale (c^t) base) := by
  induction t with
  | zero =>
    have he : scale (c^0) base = base := by apply Prod.ext <;> simp [scale]
    rw [he]
    exact pairRefl _ _
  | succ t ih =>
    have h₁ := pair_congr_mul D ih (pairRefl m g)
    have hl : pairMul D (scale (c^t) base) g = scale (c^t) (pairMul D base g) := by
      apply Prod.ext <;> simp only [pairMul,scale] <;> grind only
    have hr : scale (c^t) (scale c base) = scale (c^(t+1)) base := by
      rw [Int.pow_succ]
      apply Prod.ext <;> simp only [scale] <;> grind only
    rw [hl] at h₁
    have h₂ := scale_congr (c := c^t) h
    rw [hr] at h₂
    exact pair_congr_trans h₁ h₂

theorem power_congr (D : Int) {m : Int} {X Y : Int × Int}
    (h : PairCongruent m X Y) (e : Nat) :
    PairCongruent m (power D X e) (power D Y e) := state_congr D (pairRefl _ (1,0)) h e

theorem power_onePair (D : Int) (e : Nat) : power D (1,0) e = (1,0) := by
  induction e with
  | zero => rfl
  | succ e ih =>
    change pairMul D (power D (1,0) e) (1,0) = (1,0)
    rw [pairMul_one,ih]

theorem raw_shift (j n h k : Nat) :
    raw (j+h) (n+k) = pairMul 10 (raw j n)
      (pairMul 10 (power 10 gamma h) (power 10 beta k)) := by
  simp only [raw,power_add]
  apply Prod.ext <;> simp only [pairMul] <;> grind only

theorem address_scalar {m c : Int} {j n M K : Nat}
    (hn : PairCongruent m (power 10 beta K) (1,0))
    (he : PairCongruent m (pairMul 10 (raw j n) (power 10 gamma M)) (scale c (raw j n)))
    (u t : Nat) :
    PairCongruent m (raw (j+M*u) (n+K*t)) (scale (c^u) (raw j n)) := by
  have hN := power_congr 10 hn t
  rw [power_onePair,← power_mul] at hN
  have hX := pair_congr_mul 10 (pairRefl m (raw j n))
    (pair_congr_mul 10 (pairRefl m (power 10 gamma (M*u))) hN)
  rw [← raw_shift,pairMul_one] at hX
  have h := state_eigen 10 m c (raw j n) (power 10 gamma M) he u
  rw [state_eq_mul,← power_mul] at h
  exact pair_congr_trans hX h

theorem address_scalar_from_stride {m c : Int} {j n M K : Nat}
    (hn : PairCongruent m (power 10 beta K) (1,0))
    (hj : PairCongruent m (power 10 gamma M) (c,0)) (u t : Nat) :
    PairCongruent m (raw (j+M*u) (n+K*t)) (scale (c^u) (raw j n)) := by
  have h := pair_congr_mul 10 (pairRefl m (raw j n)) hj
  rw [pairMul_scalar] at h
  exact address_scalar hn h u t

theorem varyJ {m c : Int} {j n M : Nat}
    (hj : PairCongruent m (power 10 gamma M) (c,0)) (u : Nat) :
    PairCongruent m (raw (j+M*u) n) (scale (c^u) (raw j n)) := by
  have h := address_scalar_from_stride
    (show PairCongruent m (power 10 beta 0) (1,0) from pairRefl _ _) hj u 0 (j := j) (n := n)
  simpa only [Nat.mul_zero,Nat.add_zero] using h

theorem varyN_period {m : Int} {j n K : Nat}
    (hn : PairCongruent m (power 10 beta K) (1,0)) (t : Nat) :
    PairCongruent m (raw j (n+K*t)) (raw j n) := by
  have h := address_scalar_from_stride hn
    (show PairCongruent m (power 10 gamma 0) (1,0) from pairRefl _ _) 0 t (j := j) (n := n)
  have hs : scale ((1 : Int)^0) (raw j n) = raw j n := by
    apply Prod.ext <;> simp [scale]
  rwa [Nat.mul_zero,Nat.add_zero,hs] at h

theorem rawMod {m : Int} {j n : Nat} (fuel : Nat) (hj : j<2^fuel) (hn : n<2^fuel) :
    PairCongruent m (raw j n)
      (reducePair m (pairMul 10 (powerMod 10 m gamma j fuel) (powerMod 10 m beta n fuel))) :=
  pair_congr_trans (pair_congr_mul 10 (powerMod_correct 10 m gamma j fuel hj)
    (powerMod_correct 10 m beta n fuel hn)) (pair_congr_reduce _ _)

theorem powerCert (D m : Int) (g : Int × Int) (e fuel : Nat) (P : Int × Int)
    (he : e<2^fuel) (hv : powerMod D m g e fuel=P) : PairCongruent m (power D g e) P := by
  have h := powerMod_correct D m g e fuel he
  rwa [hv] at h

private theorem fifthCoefficients (X Y : Int × Int) (hx : (5 : Int)∣X.2) (hy : (5 : Int)∣Y.2) :
    (5 : Int)∣(pairMul 10 X Y).2 :=
  Int.dvd_add (Int.dvd_mul_of_dvd_right hy) (Int.dvd_mul_of_dvd_left hx)

private theorem fifthPower (P : Int × Int) (hp : (5 : Int)∣P.2) (n : Nat) :
    (5 : Int)∣(power 10 P n).2 := by
  induction n with
  | zero => exact Int.dvd_zero 5
  | succ n ih => exact fifthCoefficients _ _ ih hp

theorem raw_second (j n : Nat) : (raw j n).2=5*(coords j n).2 :=
  (Int.mul_ediv_cancel_of_dvd
    (fifthCoefficients _ _ (fifthPower gamma (by decide) j) (fifthPower beta (by decide) n))).symm

theorem coords_congr (m : Int) {j n : Nat} {P : Int × Int}
    (h : PairCongruent (5*m) (raw j n) P) (hP : (5 : Int)∣P.2) :
    PairCongruent m (coords j n) (P.1,P.2/5) := by
  have hm : m∣5*m := Int.dvd_mul_left _ _
  refine ⟨h.1.reduceModulus hm,?_⟩
  have hh : 5*m ∣ (raw j n).2-P.2 := h.2
  have he : P.2=5*(P.2/5) := (Int.mul_ediv_cancel_of_dvd hP).symm
  rw [raw_second,he,← Int.mul_sub] at hh
  exact Int.dvd_of_mul_dvd_mul_left (by decide) hh

theorem coords_scaled_congr (m c : Int) {j n J N : Nat}
    (h : PairCongruent (5*m) (raw j n) (scale c (raw J N))) :
    PairCongruent m (coords j n) (scale c (coords J N)) := by
  have hm : m∣5*m := Int.dvd_mul_left _ _
  refine ⟨h.1.reduceModulus hm,?_⟩
  have hh : 5*m ∣ (raw j n).2-c*(raw J N).2 := h.2
  rw [raw_second j n,raw_second J N] at hh
  rw [show (5 : Int)*(coords j n).2-c*(5*(coords J N).2) =
      5*((coords j n).2-c*(coords J N).2) by grind only] at hh
  exact Int.dvd_of_mul_dvd_mul_left (by decide) hh

theorem discriminant (j n : Nat) : h91D (coords j n).1 (coords j n).2=(31 : Int)^(2*j) := by
  have h : pairNorm 10 (raw j n)=(31 : Int)^(2*j) := by
    rw [raw,pairNorm_mul,power_norm,power_norm,show pairNorm 10 gamma=(31 : Int)^2 by decide,
      show pairNorm 10 beta=1 by decide,Int.one_pow,Int.mul_one,Int.pow_mul]
  unfold pairNorm at h
  rw [raw_second] at h
  unfold h91D
  exact (show (coords j n).1^2-250*(coords j n).2^2 = (raw j n).1^2-10*(5*(coords j n).2)^2 by
    change (raw j n).1^2-250*(coords j n).2^2 = _
    grind only).trans h

def target (X : Int × Int) : Int := h91V (h91D X.1 X.2) X.2
def value (w : Int) (X : Int × Int) : Int :=
  let d := h91D X.1 X.2
  let u := X.1*X.2+w*d
  11*u^2+2*h91H d X.2*u-16*d^2

theorem value_cast (w : Int) (P : Int × Int) :
    (value w P : Rat)=(h91 P.1 P.2).value (w : Rat) := by
  simp only [value,h91,Conic.value,Conic.u]
  push_cast
  grind only

theorem D_congr {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (h91D X.1 X.2) (h91D Y.1 Y.2) :=
  (h.1.raisePow 2).subtract ((Congruent.refl m 250).mul (h.2.raisePow 2))

theorem target_congr {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (target X) (target Y) := by
  have hd := D_congr h
  unfold target h91V
  exact (((Congruent.refl m 100).mul (h.2.raisePow 4)).add
    (((Congruent.refl m 36).mul hd).mul (h.2.raisePow 2))).add
    ((Congruent.refl m 5).mul (hd.raisePow 2))

theorem value_congr (w : Int) {m : Int} {X Y : Int × Int} (h : PairCongruent m X Y) :
    Congruent m (value w X) (value w Y) := by
  have hd := D_congr h
  have hu := (h.1.mul h.2).add ((Congruent.refl m w).mul hd)
  have hH := ((Congruent.refl m 100).mul (h.2.raisePow 2)).add ((Congruent.refl m 18).mul hd)
  exact (((Congruent.refl m 11).mul (hu.raisePow 2)).add
    (((Congruent.refl m 2).mul hH).mul hu)).subtract
    ((Congruent.refl m 16).mul (hd.raisePow 2))

theorem target_scale (c : Int) (P : Int × Int) : target (scale c P)=c^4*target P := by
  simp only [target,scale,h91V,h91D]
  grind only

theorem value_scale (w c : Int) (P : Int × Int) : value w (scale c P)=c^4*value w P := by
  simp only [value,scale,h91H,h91D]
  grind only

end MovingOffset.NativeH91
