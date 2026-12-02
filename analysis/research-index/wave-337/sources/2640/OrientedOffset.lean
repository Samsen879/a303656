import H91TwoSquares
import Mod31

open MovingOffset.ClockLift

namespace MovingOffset

def h91IntegerValue (a b w : Int) : Int :=
  let d := h91D a b
  let u := a*b+w*d
  11*u^2+2*h91H d b*u-16*d^2

theorem h91IntegerValue_cast (a b w : Int) :
    (h91IntegerValue a b w : Rat) = (h91 a b).value (w : Rat) := by
  simp only [h91IntegerValue, h91, Conic.value, Conic.u]
  push_cast
  grind only

def h91RealBase (a b : Int) : Int := h91H (h91D a b) b+11*a*b

theorem h91IntegerIdentity (a b w : Int) :
    (h91RealBase a b + 11*h91D a b*w)^2-11*h91IntegerValue a b w =
      100*h91V (h91D a b) b := by
  unfold h91RealBase h91IntegerValue h91H h91V
  grind only

structure Oriented31 (a b : Int) (j : Nat) : Prop where
  primitive : Int.gcd a b = 1
  d_power : h91D a b = (31 : Int)^(2*j)
  oriented : Congruent 31 a (8*b)

theorem Oriented31.d_ne {a b : Int} {j : Nat} (h : Oriented31 a b j) :
    h91D a b ≠ 0 := by
  rw [h.d_power]
  exact Int.pow_ne_zero (by decide)

theorem Oriented31.unit_b {a b : Int} {j : Nat} (h : Oriented31 a b j) :
    ¬ (31 : Int) ∣ b := by
  intro hb
  have ha : (31 : Int) ∣ a :=
    h.oriented.dvd_iff.mpr (Int.dvd_mul_of_dvd_right hb)
  have hh := Int.dvd_coe_gcd ha hb
  rw [h.primitive] at hh
  exact (by decide : ¬(31 : Int) ∣ (1 : Int)) hh

theorem Oriented31.d_dvd {a b : Int} {j : Nat} (h : Oriented31 a b j) (hj : 0 < j) :
    (31 : Int) ∣ h91D a b := by rw [h.d_power]; exact pow31_dvd _ (by omega)

theorem Oriented31.zero_value_mod31 {a b : Int} {j : Nat}
    (h : Oriented31 a b j) (hj : 0 < j) (w : Int) :
    Congruent 31 (h91IntegerValue a b w) (10*b^4) := by
  let d := h91D a b
  let u := a*b+w*d
  have hd : Congruent 31 d 0 := by
    unfold Congruent
    rw [Int.sub_zero]
    exact h.d_dvd hj
  have hb := Congruent.refl 31 b
  have hu := (h.oriented.mul hb).add ((Congruent.refl 31 w).mul hd)
  have hH := ((Congruent.refl 31 100).mul (hb.mul hb)).add ((Congruent.refl 31 18).mul hd)
  have hh := (((Congruent.refl 31 11).mul (hu.mul hu)).add
    (((Congruent.refl 31 2).mul hH).mul hu)).sub ((Congruent.refl 31 16).mul (hd.mul hd))
  change Congruent 31 (h91IntegerValue a b w) (10*b^4)
  have ha : Congruent 31 (h91IntegerValue a b w) (2304*b^4) := by
    have hl : 11*(u*u)+2*(100*(b*b)+18*d)*u-16*(d*d) = h91IntegerValue a b w := by
      dsimp [h91IntegerValue, h91H, d, u]
      grind only
    have hr : 11*((8*b*b+w*0)*(8*b*b+w*0))+
        2*(100*(b*b)+18*0)*(8*b*b+w*0)-16*(0*0)=2304*b^4 := by grind only
    change Congruent 31 (11*(u*u)+2*(100*(b*b)+18*d)*u-16*(d*d)) _ at hh
    rwa [hl,hr] at hh
  exact ha.trans ⟨74*b^4,by grind only⟩

theorem Oriented31.squareRootAtD {a b : Int} {j : Nat} (h : Oriented31 a b j) :
    ∃ y : Int, Congruent (h91D a b) (y^2) (h91IntegerValue a b 0) := by
  by_cases hj : j=0
  · rw [h.d_power, hj]
    exact ⟨0,by simp [Congruent, Int.pow_zero]⟩
  · have hpos : 0 < j := by omega
    let y₀ : Int := 14*b^2
    have hs : Congruent 31 (y₀^2) (10*b^4) := ⟨6*b^4,by dsimp [y₀]; grind only⟩
    have hr := hs.trans (h.zero_value_mod31 hpos 0).symm
    obtain ⟨r,hi⟩ := inverse31 b h.unit_b
    have hiv : Congruent 31 (2*y₀*(10*r^2)) 1 := by
      have hsq := hi.mul hi
      have h₁ : Congruent 31 (b^2*r^2) 1 := by
        rwa [show b*r*(b*r)=b^2*r^2 by grind only, Int.one_mul] at hsq
      have h₁' := (Congruent.refl 31 280).mul h₁
      have h₂ : Congruent 31 (2*y₀*(10*r^2)) 280 := by
        rwa [show 280*(b^2*r^2)=2*y₀*(10*r^2) by dsimp [y₀]; grind only, Int.mul_one] at h₁'
      exact h₂.trans (by decide)
    obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : 2*j ≠ 0)
    obtain ⟨y,hy,_⟩ := squareLift31 _ _ hr ⟨_,hiv⟩ k
    exact ⟨y,by rw [h.d_power,hk]; exact hy⟩

def integralOffsetFromNorm (a b x : Int) : Int :=
  (10*x-h91RealBase a b)/(11*h91D a b)

/-- Sufficient certificate on the normalized coordinates, with no search. -/
theorem integralOffsetFromNorm_spec (a b x y : Int)
    (hn : x^2-11*y^2=h91V (h91D a b) b)
    (hc : Congruent (11*h91D a b) (10*x) (h91RealBase a b)) :
    h91IntegerValue a b (integralOffsetFromNorm a b x)=(10*y)^2 := by
  have h := Int.mul_ediv_cancel_of_dvd hc
  have hx : h91RealBase a b+11*h91D a b*integralOffsetFromNorm a b x=10*x := by
    unfold integralOffsetFromNorm
    omega
  have hn' := h91IntegerIdentity a b (integralOffsetFromNorm a b x)
  rw [hx] at hn'
  grind only

/-- Exact integer-offset criterion uses raw coordinates, without assuming 10 divides them. -/
theorem integerOffset_iff_rawNorm (a b : Int) :
    (∃ w y : Int, h91IntegerValue a b w=y^2) ↔
    ∃ x y : Int, x^2-11*y^2=100*h91V (h91D a b) b ∧
      Congruent (11*h91D a b) x (h91RealBase a b) := by
  constructor
  · rintro ⟨w,y,hw⟩
    have h := h91IntegerIdentity a b w
    rw [hw] at h
    exact ⟨_,_,h,⟨w,by grind only⟩⟩
  · rintro ⟨x,y,hn,⟨w,hw⟩⟩
    refine ⟨w,y,?_⟩
    have h := h91IntegerIdentity a b w
    have hx : h91RealBase a b+11*h91D a b*w=x := by omega
    rw [hx] at h
    omega

theorem Oriented31.combineResidues {a b : Int} {j : Nat} (h : Oriented31 a b j)
    (x : Int)
    (h₁ : Congruent 11 (10*x) (h91RealBase a b))
    (h₂ : Congruent (h91D a b) (10*x) (h91RealBase a b)) :
    Congruent (11*h91D a b) (10*x) (h91RealBase a b) := by
  let d := h91D a b
  obtain ⟨t,ht⟩ := h₂
  have hg : Int.gcd 11 d = 1 := by
    dsimp [d]
    rw [h.d_power]
    exact Int.gcd_pow_right_of_gcd_eq_one (by decide : Int.gcd 11 31 = 1)
  have hd : (11 : Int) ∣ d*t := ht ▸ h₁
  have hh := Int.dvd_gcd_mul_iff_dvd_mul.mpr hd
  have ht' : (11 : Int) ∣ t := by simpa [hg] using hh
  change (11*d) ∣ 10*x-h91RealBase a b
  rw [ht, Int.mul_comm 11 d]
  exact Int.mul_dvd_mul_left d ht'

theorem integerOffset_implies_twoSquares (a b : Int) (hd : h91D a b ≠ 0)
    (h : ∃ w y : Int, h91IntegerValue a b w=y^2) : TwoSquares (h91V (h91D a b) b) := by
  obtain ⟨w,y,hy⟩ := h
  have hcast := congrArg (fun n : Int => (n : Rat)) hy
  simp only [h91IntegerValue_cast, Rat.intCast_pow] at hcast
  exact h91Squares_of_offset a b hd hcast.symm

end MovingOffset
