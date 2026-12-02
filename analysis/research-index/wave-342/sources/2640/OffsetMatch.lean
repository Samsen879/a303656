import OrientedOffset

open MovingOffset.ClockLift

namespace MovingOffset

theorem congruentSquareSign11 (x y : Int) (h : Congruent 11 (x^2) (y^2)) :
    Congruent 11 x y ∨ Congruent 11 (-x) y := by
  obtain ⟨r,hr⟩ := finResidue x (by decide : 0 < 11)
  obtain ⟨s,hs⟩ := finResidue y (by decide : 0 < 11)
  have hy : Congruent 11 y (s.val : Int) := by
    rw [hs]
    exact Int.dvd_self_sub_emod
  have hx : Congruent 11 x (r.val : Int) := by
    rw [hr]
    exact Int.dvd_self_sub_emod
  have hfin : ∀ r s : Fin 11, Congruent 11 ((r.val : Int)^2) ((s.val : Int)^2) →
      Congruent 11 (r.val : Int) (s.val : Int) ∨ Congruent 11 (-(r.val : Int)) (s.val : Int) := by
    decide +kernel
  have hs12 := (hx.pow 2).symm.trans (h.trans (hy.pow 2))
  rcases hfin r s hs12 with h | h
  · exact Or.inl (hx.trans (h.trans hy.symm))
  · exact Or.inr (hx.neg.trans (h.trans hy.symm))

theorem normalizedNorm_sign11 (a b x y : Int)
    (hn : x^2-11*y^2 = h91V (h91D a b) b) :
    Congruent 11 (10*x) (h91RealBase a b) ∨
      Congruent 11 (10*(-x)) (h91RealBase a b) := by
  have hzero := h91IntegerIdentity a b 0
  rw [Int.mul_zero, Int.add_zero] at hzero
  have h : Congruent 11 ((10*x)^2) ((h91RealBase a b)^2) := by
    exact ⟨100*y^2-h91IntegerValue a b 0,by grind only⟩
  have hsign := congruentSquareSign11 (10*x) (h91RealBase a b) h
  rwa [← Int.mul_neg] at hsign

theorem Oriented31.V_mod31 {a b : Int} {j : Nat} (h : Oriented31 a b j) (hj : 0 < j) :
    Congruent 31 (h91V (h91D a b) b) (100*b^4) := by
  let d := h91D a b
  show (31 : Int) ∣ h91V d b - 100*b^4
  rw [show h91V d b - 100*b^4 = d*(36*b^2+5*d) by unfold h91V; grind only]
  exact Int.dvd_mul_of_dvd_left (h.d_dvd hj)

theorem Oriented31.V_unit31 {a b : Int} {j : Nat} (h : Oriented31 a b j) (hj : 0 < j) :
    ¬ (31 : Int) ∣ h91V (h91D a b) b := by
  obtain ⟨r,hr⟩ := inverse31 b h.unit_b
  have hpow := hr.pow 4
  have hm : Congruent 31 ((100*b^4)*(9*r^4)) (1 : Int) := by
    have hm' := (Congruent.refl 31 900).mul hpow
    have hh : (100*b^4)*(9*r^4)=900*(b*r)^4 := by grind only
    rw [hh]
    have hb : Congruent 31 (900*(b*r)^4) 900 := by simpa only [Int.one_pow, Int.mul_one] using hm'
    exact hb.trans (by decide)
  intro hv
  have hdiv : (31 : Int) ∣ (100*b^4)*(9*r^4) :=
    Int.dvd_mul_of_dvd_left ((h.V_mod31 hj).dvd_iff.mp hv)
  exact (by decide : ¬ (31 : Int) ∣ (1 : Int)) (hm.dvd_iff.mp hdiv)

/-- The local target of #2605, expressed without division in the residue ring. -/
theorem Oriented31.targetAtD {a b : Int} {j : Nat} (h : Oriented31 a b j) :
    ∃ P : Int × Int, Congruent (h91D a b) (10*P.1) (h91RealBase a b) ∧
      Congruent (h91D a b) (pairNorm 11 P) (h91V (h91D a b) b) := by
  let d := h91D a b
  let V := h91V d b
  obtain ⟨Y,hY⟩ := h.squareRootAtD
  obtain ⟨t,ht⟩ := inverse31_power 10 (by decide) (2*j)
  rw [← h.d_power] at ht
  let P : Int × Int := (t*h91RealBase a b,t*Y)
  have hR := ht.mul (Congruent.refl d (h91RealBase a b))
  have hI := ht.mul (Congruent.refl d Y)
  rw [Int.mul_assoc, Int.one_mul] at hR hI
  refine ⟨P,hR,?_⟩
  have hNorm := (hR.pow 2).sub ((Congruent.refl d 11).mul ((hI.pow 2).trans hY))
  have hn := h91IntegerIdentity a b 0
  rw [Int.mul_zero,Int.add_zero] at hn
  have hpoly : 100*pairNorm 11 P = (10*P.1)^2-11*(10*P.2)^2 := by unfold pairNorm; grind only
  have hc : Congruent d (100*pairNorm 11 P) (100*V) := by
    rw [hpoly]
    change Congruent d ((10*P.1)^2-11*(10*P.2)^2) (100*h91V (h91D a b) b)
    rw [← hn]
    exact hNorm
  have hg : Int.gcd d 100 = 1 := by
    dsimp [d]
    rw [h.d_power]
    exact Int.gcd_pow_left_of_gcd_eq_one (by decide : Int.gcd 31 100=1)
  have hh : d ∣ 100*(pairNorm 11 P - V) := by rw [Int.mul_sub]; exact hc
  simpa only [hg,Int.natCast_one,Int.one_mul] using Int.dvd_gcd_mul_iff_dvd_mul.mpr hh

/-- Matching the local residue and the real coordinate modulo 11 suffices. -/
theorem Oriented31.offsetFromMatched {a b : Int} {j : Nat} (h : Oriented31 a b j)
    (x y : Int) (hn : x^2-11*y^2 = h91V (h91D a b) b)
    (h₁ : Congruent 11 (10*x) (h91RealBase a b))
    (h₂ : Congruent (h91D a b) (10*x) (h91RealBase a b)) :
    h91IntegerValue a b (integralOffsetFromNorm a b x) = (10*y)^2 :=
  integralOffsetFromNorm_spec a b x y hn (h.combineResidues x h₁ h₂)

end MovingOffset
