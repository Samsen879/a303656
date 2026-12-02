import Mod31

open MovingOffset.ClockLift

namespace MovingOffset.Unit31

abbrev U : Int × Int := (10,3)

theorem power_mul (D : Int) (x : Int × Int) (n k : Nat) :
    power D x (n*k) = power D (power D x n) k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Nat.mul_succ,power_add,ih]
    rfl

def triangular : Nat → Int
  | 0 => 0
  | t+1 => triangular t+(t : Int)

theorem power_secondOrder (D q r c : Int) (t : Nat) :
    PairCongruent (q^3) (power D (1+q*r,q*c) t)
      (1+(t : Int)*q*r+triangular t*q^2*(r^2+D*c^2),
        (t : Int)*q*c+triangular t*q^2*(2*r*c)) := by
  induction t with
  | zero => exact ⟨by simp [power,state,triangular,Congruent],
      by simp [power,state,triangular,Congruent]⟩
  | succ t ih =>
    change PairCongruent (q^3) (pairMul D (power D (1+q*r,q*c) t) (1+q*r,q*c)) _
    have h := pair_congr_mul D ih
      (show PairCongruent (q^3) (1+q*r,q*c) (1+q*r,q*c) from
        ⟨Congruent.refl _ _, Congruent.refl _ _⟩)
    refine pair_congr_trans h ⟨?_,?_⟩
    · refine ⟨triangular t*((r^2+D*c^2)*r+D*(2*r*c)*c),?_⟩
      simp only [pairMul,triangular,Int.natCast_succ]
      grind only
    · refine ⟨triangular t*((r^2+D*c^2)*c+(2*r*c)*r),?_⟩
      simp only [pairMul,triangular,Int.natCast_succ]
      grind only

/-- At a positive 31-depth, 31 repetitions keep only the first-order term
at the next two digits. The quadratic coefficient binom(31,2) is a multiple of 31. -/
theorem raise31_firstOrder (D q r c : Int) (hq : (31 : Int) ∣ q) :
    PairCongruent (31^2*q) (power D (1+q*r,q*c) 31)
      (1+31*q*r,31*q*c) := by
  obtain ⟨s,hs⟩ := hq
  have hd : (31 : Int)^2*q ∣ q^3 := ⟨s^2,by rw [hs]; grind only⟩
  have h := (power_secondOrder D q r c 31).weaken hd
  have htri : triangular 31 = 465 := by decide
  rw [htri] at h
  refine pair_congr_trans h ⟨?_,?_⟩
  · refine ⟨15*s*(r^2+D*c^2),?_⟩
    change 1+(31 : Int)*q*r+465*q^2*(r^2+D*c^2)-(1+31*q*r) =
      (31 : Int)^2*q*(15*s*(r^2+D*c^2))
    rw [hs]
    grind only
  · refine ⟨15*s*(2*r*c),?_⟩
    change (31 : Int)*q*c+465*q^2*(2*r*c)-31*q*c =
      (31 : Int)^2*q*(15*s*(2*r*c))
    rw [hs]
    grind only

theorem unit_norm (n : Nat) : pairNorm 11 (power 11 U n)=1 := by
  rw [power_norm, show pairNorm 11 U=1 by decide,Int.one_pow]

theorem seed32 : PairCongruent 961 (power 11 U 32) (1,217) := by
  have h := powerMod_correct 11 961 U 32 6 (by decide)
  rwa [show powerMod 11 961 U 32 6 = (1,217) by decide +kernel] at h

theorem seed16 : PairCongruent 31 (power 11 U 16) (-1,0) := by
  have h := powerMod_correct 11 31 U 16 5 (by decide)
  rw [show powerMod 11 31 U 16 5 = (30,0) by decide +kernel] at h
  exact pair_congr_trans h (by unfold PairCongruent; decide)

theorem stride_exact (k : Nat) :
    PairCongruent ((31 : Int)^(k+2)) (power 11 U (32*31^k))
      (1, 7*(31 : Int)^(k+1)) := by
  induction k with
  | zero =>
    have hk : (31 : Int)^(0+2)=961 := by decide
    have hn : (32 : Nat)*31^0 = 32 := by decide
    have hi : 7*(31 : Int)^(0+1)=217 := by decide
    rw [hk,hn,hi]
    exact seed32
  | succ k ih =>
    let q : Int := (31 : Int)^(k+1)
    let P := power 11 U (32*31^k)
    have hp : (31 : Int) ∣ q := pow31_dvd _ (by omega)
    have he1 : (31 : Int)^(k+2) = 31*q := by
      dsimp [q]
      rw [Int.pow_succ]
      exact Int.mul_comm _ _
    have he2 : (31 : Int)^((k+1)+2) = 31^2*q := by
      dsimp [q]
      rw [show k+1+2=2+(k+1) by omega,Int.pow_add,show (31 : Int)^2=961 by decide]
    have hI : PairCongruent (31*q) P (1,7*q) := by
      change PairCongruent _ (power 11 U (32*31^k)) _
      rw [← he1]
      exact ih
    obtain ⟨r,hr⟩ := hI.1
    obtain ⟨c,hc⟩ := hI.2
    have hP : P = (1+q*(31*r), q*(7+31*c)) := by
      apply Prod.ext
      · change P.1=1+q*(31*r)
        grind only
      · change P.2=q*(7+31*c)
        grind only
    have hw := raise31_firstOrder 11 q (31*r) (7+31*c) hp
    rw [← hP] at hw
    have heN : 32*31^(k+1)=(32*31^k)*31 := by rw [Nat.pow_succ,Nat.mul_assoc]
    rw [heN,power_mul,he2,he1]
    refine pair_congr_trans hw ⟨?_,?_⟩
    · exact ⟨r,by grind only⟩
    · exact ⟨c,by grind only⟩

end MovingOffset.Unit31
