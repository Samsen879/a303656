import Unit31

open MovingOffset.ClockLift

namespace MovingOffset.Unit31

def conj (x : Int × Int) : Int × Int := (x.1,-x.2)
def neg (x : Int × Int) : Int × Int := (-x.1,-x.2)

theorem congrRefl (m : Int) (x : Int × Int) : PairCongruent m x x :=
  ⟨Congruent.refl _ _,Congruent.refl _ _⟩

theorem congrSymm {m : Int} {x y : Int × Int} (h : PairCongruent m x y) :
    PairCongruent m y x := ⟨h.1.symm,h.2.symm⟩

theorem mulAssoc (D : Int) (x y z : Int × Int) :
    pairMul D (pairMul D x y) z = pairMul D x (pairMul D y z) := by
  apply Prod.ext <;> simp only [pairMul] <;> grind only

theorem mulOne (D : Int) (x : Int × Int) : pairMul D x (1,0) = x := by
  apply Prod.ext <;> simp [pairMul]

theorem oneMul (D : Int) (x : Int × Int) : pairMul D (1,0) x = x := by
  apply Prod.ext <;> simp [pairMul]

theorem normConj (D : Int) (x : Int × Int) : pairNorm D (conj x) = pairNorm D x := by
  simp only [conj,pairNorm]
  grind only

theorem mulConj (D : Int) (x : Int × Int) : pairMul D x (conj x) = (pairNorm D x,0) := by
  apply Prod.ext <;> simp only [pairMul,conj,pairNorm] <;> grind only

theorem conjMul (D : Int) (x : Int × Int) : pairMul D (conj x) x = (pairNorm D x,0) := by
  apply Prod.ext <;> simp only [pairMul,conj,pairNorm] <;> grind only

theorem firstOrderPower (D q r c : Int) (t : Nat) :
    PairCongruent (q^2) (power D (1+q*r,q*c) t) (1+q*(t : Int)*r,q*(t : Int)*c) := by
  have h := firstOrderState q D (1,0) (1+q*r,q*c) r c
    (Congruent.refl _ _) (Congruent.refl _ _) t
  simpa only [Int.mul_one,Int.mul_zero,Int.add_zero,Int.zero_add] using h

theorem approxCoords (q : Int) (P : Int × Int) (h : PairCongruent q P (1,0)) :
    ∃ r c : Int, P = (1+q*r,q*c) := by
  obtain ⟨r,hr⟩ := h.1
  obtain ⟨c,hc⟩ := h.2
  refine ⟨r,c,?_⟩
  apply Prod.ext
  · change P.1-1=q*r at hr
    change P.1=1+q*r
    omega
  · change P.2-0=q*c at hc
    change P.2=q*c
    omega

theorem riseNearOne (D q : Int) (P : Int × Int) (hq : (31 : Int) ∣ q)
    (hP : PairCongruent q P (1,0)) :
    PairCongruent (31*q) (power D P 31) (1,0) := by
  obtain ⟨r,c,hr⟩ := approxCoords q P hP
  obtain ⟨a,ha⟩ := hq
  have hd : (31 : Int)*q ∣ q^2 := ⟨a,by rw [ha]; grind only⟩
  rw [hr]
  exact pair_congr_trans ((firstOrderPower D q r c 31).weaken hd)
    ⟨⟨r,by grind only⟩,⟨c,by grind only⟩⟩

theorem nearOneAll (D : Int) (P : Int × Int) (hP : PairCongruent 31 P (1,0)) (k : Nat) :
    PairCongruent ((31 : Int)^(k+1)) (power D P (31^k)) (1,0) := by
  induction k with
  | zero =>
    rw [Int.pow_one, Nat.pow_zero, power_one]
    exact hP
  | succ k ih =>
    have hq := pow31_dvd (k+1) (by omega)
    have h := riseNearOne D ((31 : Int)^(k+1)) _ hq ih
    rw [Nat.pow_succ,power_mul,Int.pow_succ,Int.mul_comm ((31 : Int)^(k+1)) 31]
    exact h

def signUnit (k : Nat) : Int × Int := power 11 (neg (power 11 U 16)) (31^k)

theorem signUnitAt31 (k : Nat) : PairCongruent ((31 : Int)^(k+1)) (signUnit k) (1,0) := by
  have h : PairCongruent 31 (neg (power 11 U 16)) (1,0) := by
    refine ⟨?_,?_⟩
    · simpa only [neg,Int.neg_neg] using seed16.1.neg
    · simpa only [neg,Int.neg_zero] using seed16.2.neg
  exact nearOneAll 11 _ h k

theorem signUnit_norm (k : Nat) : pairNorm 11 (signUnit k)=1 := by
  have h : pairNorm 11 (neg (power 11 U 16)) = 1 := by
    have hn := unit_norm 16
    simp only [neg,pairNorm] at hn ⊢
    grind only
  rw [signUnit,power_norm,h,Int.one_pow]

theorem mulRealMod11 (P Q : Int × Int) :
    Congruent 11 (pairMul 11 P Q).1 (P.1*Q.1) := ⟨P.2*Q.2,by simp only [pairMul]; grind only⟩

theorem powerRealMod11 (P : Int × Int) (n : Nat) :
    Congruent 11 (power 11 P n).1 (P.1^n) := by
  induction n with
  | zero => simpa only [power,state,Int.pow_zero] using Congruent.refl 11 1
  | succ n ih =>
    change Congruent 11 (pairMul 11 (power 11 P n) P).1 _
    rw [Int.pow_succ]
    exact (mulRealMod11 _ _).trans (ih.mul (Congruent.refl _ _))

theorem signUnit_real11 (k : Nat) : Congruent 11 (signUnit k).1 (-1) := by
  have h : Congruent 11 (neg (power 11 U 16)).1 (-1) := by
    have hn := (powerRealMod11 U 16).neg
    exact hn.trans (by decide +kernel)
  have he : (-1 : Int)^(31^k : Nat) = -1 := by
    induction k with
    | zero => decide
    | succ k ih => rw [Nat.pow_succ,Int.pow_mul,ih]; decide
  unfold signUnit
  have hp := (powerRealMod11 (neg (power 11 U 16)) (31^k)).trans (h.pow (31^k))
  rwa [he] at hp

theorem normOneBase (T : Int × Int) (h : Congruent 31 (pairNorm 11 T) 1) :
    ∃ n : Nat, PairCongruent 31 (power 11 U n) T := by
  obtain ⟨x,hx⟩ := finResidue T.1 (by decide : 0 < 31)
  obtain ⟨y,hy⟩ := finResidue T.2 (by decide : 0 < 31)
  let R : Int × Int := (x.val,y.val)
  have hr : PairCongruent 31 T R := by
    refine ⟨?_,?_⟩
    · change Congruent 31 T.1 (x.val : Int)
      rw [hx]
      exact Int.dvd_self_sub_emod
    · change Congruent 31 T.2 (y.val : Int)
      rw [hy]
      exact Int.dvd_self_sub_emod
  have hR := (pairNorm_congr 11 hr).symm.trans h
  have small : ∀ x y : Fin 31, Congruent 31 (pairNorm 11 (x.val,y.val)) 1 →
      ∃ k : Fin 32, powerMod 11 31 U k.val 5 = ((x.val : Int),(y.val : Int)) := by decide +kernel
  obtain ⟨k,hk⟩ := small x y hR
  have hkbound : k.val < 2^5 := k.isLt
  have hP := powerMod_correct 11 31 U k.val 5 hkbound
  rw [hk] at hP
  exact ⟨k.val,pair_congr_trans hP (congrSymm hr)⟩

private theorem nearOneDigit (q : Int) (hq0 : q ≠ 0) (hq : (31 : Int) ∣ q)
    (W : Int × Int) (hW : PairCongruent q W (1,0))
    (hn : Congruent (31*q) (pairNorm 11 W) 1) :
    ∃ c : Int, PairCongruent (31*q) W (1,q*c) := by
  obtain ⟨r,c,hr⟩ := approxCoords q W hW
  have hpoly : pairNorm 11 W-1=q*(2*r+q*(r^2-11*c^2)) := by
    rw [hr]
    simp only [pairNorm]
    grind only
  have hd : (31 : Int) ∣ 2*r+q*(r^2-11*c^2) := by
    unfold Congruent at hn
    rw [hpoly,Int.mul_comm 31 q] at hn
    exact Int.dvd_of_mul_dvd_mul_left hq0 hn
  have hh := Int.dvd_sub hd (Int.dvd_mul_of_dvd_left (c := r^2-11*c^2) hq)
  rw [Int.add_sub_cancel] at hh
  have hrdvd : (31 : Int) ∣ r := by
    simpa [show Int.gcd 31 2=1 by decide] using Int.dvd_gcd_mul_iff_dvd_mul.mpr hh
  obtain ⟨j,hj⟩ := hrdvd
  rw [hr]
  exact ⟨c,⟨j,by grind only⟩,Congruent.refl _ _⟩

private theorem stepDigit (q c : Int) (hq : (31 : Int) ∣ q) (P : Int × Int)
    (hP : PairCongruent (31*q) P (1,7*q)) :
    ∃ t : Nat, PairCongruent (31*q) (power 11 P t) (1,q*c) := by
  let z : Int := (9*c)%31
  let t := z.toNat
  have hz : 0≤z := Int.emod_nonneg _ (by decide)
  have htz : (t : Int)=z := Int.toNat_of_nonneg hz
  have hc : Congruent 31 (7*(t : Int)) c := by
    rw [htz]
    have h1 : Congruent 31 z (9*c) :=
      Congruent.symm (show Congruent 31 (9*c) z from Int.dvd_self_sub_emod)
    have h2 : Congruent 31 (7*(9*c)) c := ⟨2*c,by grind only⟩
    exact ((Congruent.refl 31 7).mul h1).trans h2
  obtain ⟨s,hs⟩ := hq
  have hh : (31 : Int)*q ∣ q^2 := ⟨s,by rw [hs]; grind only⟩
  have hm : PairCongruent (31*q) (power 11 (1+q*0,q*7) t) (1,q*(t : Int)*7) := by
    simpa only [Int.mul_zero,Int.add_zero] using (firstOrderPower 11 q 0 7 t).weaken hh
  have hp : PairCongruent (31*q) (power 11 P t) (power 11 (1+q*0,q*7) t) := by
    apply state_congr 11 (congrRefl _ (1,0))
    simpa only [Int.mul_zero,Int.add_zero,Int.mul_comm q 7] using hP
  obtain ⟨d,hd⟩ := hc
  have hi : PairCongruent (31*q) (1,q*(t : Int)*7) (1,q*c) :=
    ⟨Congruent.refl _ _,⟨d,by grind only⟩⟩
  exact ⟨t,pair_congr_trans hp (pair_congr_trans hm hi)⟩

/-- Explicit lifting proves the surjectivity needed in #2605 at every positive depth. -/
theorem normOnePower (k : Nat) (T : Int × Int)
    (hT : Congruent ((31 : Int)^(k+1)) (pairNorm 11 T) 1) :
    ∃ n : Nat, PairCongruent ((31 : Int)^(k+1)) (power 11 U n) T := by
  induction k generalizing T with
  | zero =>
    rw [Int.pow_one] at hT ⊢
    exact normOneBase T hT
  | succ k ih =>
    let q : Int := (31 : Int)^(k+1)
    have he : (31 : Int)^((k+1)+1)=31*q := by
      dsimp [q]; rw [Int.pow_succ,Int.mul_comm]
    rw [he] at hT ⊢
    have hq : (31 : Int)∣q := pow31_dvd _ (by omega)
    have hq0 : q≠0 := Int.pow_ne_zero (by decide)
    have hd : q∣31*q := Int.dvd_mul_left _ _
    obtain ⟨n,hn⟩ := ih T (hT.weaken hd)
    let P := power 11 U n
    let W := pairMul 11 (conj P) T
    have hnorm : pairNorm 11 P = 1 := unit_norm n
    have hW : PairCongruent q W (1,0) := by
      have h := pair_congr_mul 11 (congrRefl q (conj P)) (congrSymm hn)
      rw [conjMul,hnorm] at h
      exact h
    have hWnorm : Congruent (31*q) (pairNorm 11 W) 1 := by
      dsimp [W]
      rw [pairNorm_mul,normConj,hnorm,Int.one_mul]
      exact hT
    obtain ⟨c,hc⟩ := nearOneDigit q hq0 hq W hW hWnorm
    let m := 32*31^k
    have hU : PairCongruent (31*q) (power 11 U m) (1,7*q) := by
      rw [← he]
      exact stride_exact k
    obtain ⟨t,ht⟩ := stepDigit q c hq (power 11 U m) hU
    have hmatch := pair_congr_mul 11 (congrRefl (31*q) P) (pair_congr_trans ht (congrSymm hc))
    change PairCongruent (31*q) (pairMul 11 P (power 11 (power 11 U m) t))
      (pairMul 11 P (pairMul 11 (conj P) T)) at hmatch
    rw [← mulAssoc,mulConj,hnorm,oneMul,← power_mul] at hmatch
    exact ⟨n+m*t,by rw [power_add]; exact hmatch⟩

end MovingOffset.Unit31
