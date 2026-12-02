import Norm11Grid
import LocalObstruction

open MovingOffset.ClockLift

namespace MovingOffset.Norm11

private theorem zeroParity (a b : Int) (h : a^2-11*b^2=0) :
    (2 : Int) ∣ a ∧ (2 : Int) ∣ b := by
  obtain ⟨r,hr⟩ := finResidue a (by decide : 0 < 4)
  obtain ⟨s,hs⟩ := finResidue b (by decide : 0 < 4)
  have ha : Congruent 4 a (r.val : Int) := by rw [hr]; exact Int.dvd_self_sub_emod
  have hb : Congruent 4 b (s.val : Int) := by rw [hs]; exact Int.dvd_self_sub_emod
  have h₁ := (ha.pow 2).sub ((Congruent.refl 4 11).mul (hb.pow 2))
  rw [h] at h₁
  have hfin : ∀ r s : Fin 4, Congruent 4 (((r.val : Int)^2)-11*((s.val : Int)^2)) 0 →
      (2 : Int) ∣ (r.val : Int) ∧ (2 : Int) ∣ (s.val : Int) := by decide +kernel
  obtain ⟨ra,rb⟩ := hfin r s h₁.symm
  have hd : (2 : Int) ∣ (4 : Int) := by decide
  exact ⟨(ha.weaken hd).dvd_iff.mpr ra,(hb.weaken hd).dvd_iff.mpr rb⟩

private theorem zeroNorm11 (a b : Int) (h : a^2-11*b^2=0) : a=0 ∧ b=0 := by
  by_cases hb : b=0
  · have ha : a^2=0 := by rw [hb] at h; grind only
    have ha0 : a=0 := by
      by_cases hh : a=0
      · exact hh
      · exact False.elim (Int.pow_ne_zero hh ha)
    exact ⟨ha0,hb⟩
  · obtain ⟨⟨c,hc⟩,⟨d,hd⟩⟩ := zeroParity a b h
    have he : c^2-11*d^2=0 := by rw [hc,hd] at h; grind only
    have hd0 : d≠0 := by intro hzero; apply hb; rw [hd,hzero,Int.mul_zero]
    have hlt : d.natAbs<b.natAbs := by
      rw [hd,Int.natAbs_mul]
      have hpos := Int.natAbs_pos.mpr hd0
      change d.natAbs<2*d.natAbs
      omega
    exact False.elim (hd0 (zeroNorm11 c d he).2)
termination_by b.natAbs

/-- Norm-Euclidean denominator descent for the indefinite norm with D=11. -/
theorem integralOfCleared (N X Y : Int) (Z : Nat) (hZ : 0<Z)
    (hXY : X^2-11*Y^2=N*(Z : Int)^2) :
    ∃ x y : Int, x^2-11*y^2=N := by
  let z : Int := Z
  have hz0 : 0<z := by dsimp [z]; omega
  have hzne : z≠0 := by omega
  obtain ⟨a,b,⟨u,hu⟩,⟨v,hv⟩,hlo,hhi⟩ := euclideanRemainders X Y z Z hZ rfl
  have hx : X=z*u+a := by have h : X-a=z*u := hu; omega
  have hy : Y=z*v+b := by have h : Y-b=z*v := hv; omega
  have he : (z*u+a)^2-11*(z*v+b)^2=N*z^2 := by rw [← hx,← hy]; exact hXY
  let t := (a^2-11*b^2)/z
  let C := u^2-11*v^2-N
  have hres : a^2-11*b^2=z*t := by
    have hh : a^2-11*b^2=z*(N*z-z*(u^2-11*v^2)-2*(u*a-11*v*b)) := by grind only
    exact (Int.mul_ediv_cancel_of_dvd ⟨_,hh⟩).symm
  have hlin : z*C+2*(u*a-11*v*b)+t=0 := by
    apply (Int.mul_eq_mul_left_iff hzne).mp
    dsimp only [C]
    grind only
  by_cases ht : t=0
  · have hr : a^2-11*b^2=0 := by rw [hres,ht,Int.mul_zero]
    obtain ⟨ha,hb⟩ := zeroNorm11 a b hr
    have hC : C=0 := by
      apply (Int.mul_eq_mul_left_iff hzne).mp
      rw [ha,hb,ht] at hlin
      grind only
    exact ⟨u,v,by dsimp [C] at hC; omega⟩
  · rw [hres] at hlo hhi
    have hlarge : z*t<z*z := by
      rw [show z*z=z^2 by grind only]
      exact hhi
    have hsmall : z*(-z)<z*t := by
      rw [show z*(-z)=-(z^2) by grind only]
      exact hlo
    have htz : -z<t ∧ t<z := by
      constructor
      · by_cases h : -z<t
        · exact h
        · have hh := Int.mul_le_mul_of_nonneg_left (by omega : t≤-z) (by omega : 0≤z)
          omega
      · by_cases h : t<z
        · exact h
        · have hh := Int.mul_le_mul_of_nonneg_left (by omega : z≤t) (by omega : 0≤z)
          omega
    have hpos : 0<t.natAbs := Int.natAbs_pos.mpr ht
    have hlt : t.natAbs<Z := by
      dsimp [z] at htz
      by_cases h : 0≤t
      · have he := Int.eq_natAbs_of_nonneg h
        omega
      · have he := Int.ofNat_natAbs_of_nonpos (by omega : t≤0)
        omega
    have hs : ((t.natAbs : Int)^2)=t^2 := by
      simpa only [Int.pow_succ,Int.pow_zero,Int.one_mul] using Int.natAbs_mul_self' t
    have hn : (u*t+a*C)^2-11*(v*t+b*C)^2=N*(t.natAbs : Int)^2 := by
      rw [hs]
      have hL : 2*(u*a-11*v*b)+z*C=-t := by omega
      calc
        _ = t^2*(u^2-11*v^2)+t*C*(2*(u*a-11*v*b)+z*C) := by grind only
        _ = _ := by rw [hL]; dsimp only [C]; grind only
    exact integralOfCleared N (u*t+a*C) (v*t+b*C) t.natAbs hpos hn
termination_by Z

theorem integralOfRational {N : Int} {x y : Rat} (h : Norm 11 (N : Rat) x y) :
    ∃ X Y : Int, X^2-11*Y^2=N := by
  obtain ⟨X,Y,Z,hZ,hXY⟩ := clearDenominators 11 N h
  exact integralOfCleared N X Y Z hZ hXY

end MovingOffset.Norm11
