import OffsetMatch
import UnitAction31

open MovingOffset.ClockLift MovingOffset.Unit31

namespace MovingOffset

/-- A norm-one residue acts transitively on two equal unit-norm fibres. -/
theorem matchUnitFibre31 (k : Nat) (P T : Int × Int) (N v : Int)
    (hn : pairNorm 11 P=N)
    (ht : Congruent ((31 : Int)^(k+1)) (pairNorm 11 T) N)
    (hunit : Congruent ((31 : Int)^(k+1)) (v*N) 1) :
    ∃ n : Nat, PairCongruent ((31 : Int)^(k+1))
      (pairMul 11 P (power 11 U n)) T := by
  let m := (31 : Int)^(k+1)
  let Q : Int × Int := (v*P.1,-(v*P.2))
  let R := pairMul 11 Q T
  have hQ : pairNorm 11 Q=v^2*N := by
    have h : pairNorm 11 Q=v^2*pairNorm 11 P := by dsimp [Q,pairNorm]; grind only
    rw [h,hn]
  have hR : Congruent m (pairNorm 11 R) 1 := by
    dsimp only [R]
    rw [pairNorm_mul,hQ]
    have h1 := (Congruent.refl m (v^2*N)).mul ht
    rw [show v^2*N*N=(v*N)^2 by grind only] at h1
    exact h1.trans (by simpa only [Int.one_pow] using hunit.pow 2)
  obtain ⟨n,hm⟩ := normOnePower k R hR
  have hPQ : pairMul 11 P Q=(v*N,0) := by
    apply Prod.ext
    · have he : (pairMul 11 P Q).1=v*pairNorm 11 P := by dsimp [pairMul,Q,pairNorm]; grind only
      rw [he,hn]
    · dsimp [pairMul,Q]
      grind only
  have hident : PairCongruent m (v*N,0) (1,0) :=
    ⟨hunit,Congruent.refl _ _⟩
  have h := pair_congr_mul 11 (congrRefl m P) hm
  change PairCongruent m (pairMul 11 P (power 11 U n)) (pairMul 11 P (pairMul 11 Q T)) at h
  rw [← mulAssoc,hPQ] at h
  have ht' := pair_congr_mul 11 hident (congrRefl m T)
  rw [oneMul] at ht'
  exact ⟨n,pair_congr_trans h ht'⟩

/-- The entire local-to-integral-offset upgrade. Only the integral
representation of V is supplied by the caller. -/
theorem Oriented31.upgradeFromIntegralNorm {a b : Int} {j : Nat}
    (h : Oriented31 a b j) (P : Int × Int)
    (hP : pairNorm 11 P=h91V (h91D a b) b) :
    ∃ w y : Int, h91IntegerValue a b w=y^2 := by
  let d := h91D a b
  let V := h91V d b
  by_cases hj : j=0
  · have hd : d=1 := by dsimp [d]; rw [h.d_power,hj]; decide
    rcases normalizedNorm_sign11 a b P.1 P.2 hP with hs | hs
    · have hbase : Congruent d (10*P.1) (h91RealBase a b) := by rw [hd]; simp [Congruent]
      exact ⟨_,_,h.offsetFromMatched P.1 P.2 hP hs hbase⟩
    · have hbase : Congruent d (10*(-P.1)) (h91RealBase a b) := by rw [hd]; simp [Congruent]
      have hn : (-P.1)^2-11*P.2^2=V := by unfold pairNorm at hP; grind only
      exact ⟨_,_,h.offsetFromMatched (-P.1) P.2 hn hs hbase⟩
  · have hj' : 0<j := by omega
    obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : 2*j≠0)
    have hd : d = (31 : Int)^(k+1) := by dsimp [d]; rw [h.d_power,hk]
    obtain ⟨T,hreal,hT⟩ := h.targetAtD
    obtain ⟨v,hv⟩ := inverse31_power V (h.V_unit31 hj') (k+1)
    have hvm : Congruent ((31 : Int)^(k+1)) (v*V) 1 := by simpa only [Int.mul_comm v V] using hv
    have hTm : Congruent ((31 : Int)^(k+1)) (pairNorm 11 T) V := hd ▸ hT
    obtain ⟨n,hn⟩ := matchUnitFibre31 k P T V v hP hTm hvm
    let W := pairMul 11 P (power 11 U n)
    have hWT : PairCongruent d W T := hd.symm ▸ hn
    have hW : pairNorm 11 W = V := by dsimp [W]; rw [pairNorm_mul,hP,unit_norm,Int.mul_one]
    have hrealW : Congruent d (10*W.1) (h91RealBase a b) :=
      ((Congruent.refl _ 10).mul hWT.1).trans hreal
    rcases normalizedNorm_sign11 a b W.1 W.2 hW with hs | hs
    · exact ⟨_,_,h.offsetFromMatched W.1 W.2 hW hs hrealW⟩
    · let W' := pairMul 11 W (signUnit k)
      have hsign : PairCongruent d (signUnit k) (1,0) := hd.symm ▸ signUnitAt31 k
      have hw' : PairCongruent d W' W := by
        have h' := pair_congr_mul 11 (congrRefl d W) hsign
        rwa [mulOne] at h'
      have hN' : pairNorm 11 W'=V := by dsimp [W']; rw [pairNorm_mul,hW,signUnit_norm,Int.mul_one]
      have hflip := (mulRealMod11 W (signUnit k)).trans
        ((Congruent.refl 11 W.1).mul (signUnit_real11 k))
      have hl : Congruent 11 (10*W'.1) (h91RealBase a b) := by
        have hh := (Congruent.refl 11 10).mul hflip
        rw [show W.1*(-1 : Int)=-W.1 by grind only] at hh
        exact hh.trans hs
      exact ⟨_,_,h.offsetFromMatched W'.1 W'.2 hN' hl
        (((Congruent.refl _ 10).mul hw'.1).trans hrealW)⟩

theorem h91IntegerValue_fixed_mod (a b w m : Int) (hd : m ∣ h91D a b) :
    Congruent m (h91IntegerValue a b w) (h91IntegerValue a b 0) := by
  let d := h91D a b
  unfold Congruent
  have he : h91IntegerValue a b w - h91IntegerValue a b 0 =
      d*(w*(22*a*b+11*d*w+2*h91H d b)) := by
    dsimp [h91IntegerValue,d]
    grind only
  rw [he]
  exact Int.dvd_mul_of_dvd_left hd

end MovingOffset
