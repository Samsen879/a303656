import Cover2616

open MovingOffset MovingOffset.ClockLift MovingOffset.NativeH91 MovingOffset.CoupledClocks

namespace H91Coupled2616

def coarseN (t : Nat) : Nat := nStar+S*t
def coarseV (u t : Nat) : Int := target (coords (jAt u) (coarseN t))
def coarseF (u t : Nat) : Int := value w₁ (coords (jAt u) (coarseN t))

/-- A root and a unit certificate are stronger than the original odd
square-class gate. The modulus and the literal offset are unchanged. -/
def SquareUnit (m v : Int) : Prop :=
  ∃ r b : Int, Congruent m v (r^2) ∧ Congruent m (v*b) 1

abbrev oddPanel : List Int := [3,7,11,13,19,31,41,43,59,103,9438893953]

structure OriginalPanel (v f : Int) : Prop where
  gate11 : ExactPower 11 0 v
  gate23 : ExactPower 23 0 v
  gate47 : ExactPower 47 0 v
  twoPart : f%128=36
  fivePart : f%3125=1846
  oddSquares : ∀ m : Int, m∈oddPanel → SquareUnit m f

theorem OriginalPanel.twoSquarePart {v f : Int} (h : OriginalPanel v f) :
    ExactPower 2 2 f ∧ (f/4)%8=1 := by
  have hmod : Congruent 128 f 36 :=
    congruent_iff_remainder.mpr (by rw [h.twoPart]; decide)
  constructor
  · have hr : Congruent ((2 : Int)^3) f ((2 : Int)^2*9) :=
      hmod.reduceModulus (by decide)
    exact exactOfResidue 2 2 (by decide) f 9 hr (by decide)
  · obtain ⟨k,hk⟩ := hmod
    have he : f=36+128*k := by omega
    rw [he,show (128 : Int)*k=(32*k)*4 by omega]
    rw [Int.add_mul_ediv_right _ _ (by decide)]
    change (9+32*k)%8=1
    omega

theorem OriginalPanel.fiveUnitClass {v f : Int} (h : OriginalPanel v f) :
    f%5=1 := by
  have hmod : Congruent 3125 f 1846 :=
    congruent_iff_remainder.mpr (by rw [h.fivePart]; decide)
  have h' := hmod.reduceModulus (by decide : (5 : Int)∣3125)
  exact (congruent_iff_remainder.mp h').trans (by decide)

instance (m : Int) (P Q : Int × Int) : Decidable (PairCongruent m P Q) := by
  unfold PairCongruent
  infer_instance

private def scalarCertificate (m c : Int) : Prop :=
  let X := rawResidue (5*m) jStar nStar
  let G := powerMod 10 (5*m) gamma jStep 100
  powerMod 10 (5*m) beta S 100=(1,0) ∧
    PairCongruent (5*m) (pairMul 10 X G) (scale c X)

instance (m c : Int) : Decidable (scalarCertificate m c) := by
  unfold scalarCertificate
  infer_instance

private theorem coarseScalar (m c : Int) (hc : scalarCertificate m c) (u t : Nat) :
    PairCongruent m (coords (jAt u) (coarseN t)) (scale (c^u) (coords jStar nStar)) := by
  obtain ⟨hN,hE⟩ := hc
  have hn : PairCongruent (5*m) (power 10 beta S) (1,0) :=
    powerCert 10 _ beta S 100 _ (by decide) hN
  have hX := rawResidue_correct (5*m) jStar nStar (by decide) (by decide)
  have hG := powerMod_correct 10 (5*m) gamma jStep 100 (by decide)
  have hj := pair_congr_trans (pair_congr_mul 10 hX hG)
    (pair_congr_trans hE (scale_congr (c := c) (pairReverse hX)))
  exact coords_scaled_congr m (c^u) (address_scalar hn hj u t)

private theorem targetAnchor (m x : Int) (h : targetResidue m jStar nStar=x) :
    Congruent m (target (coords jStar nStar)) x := by
  have h₁ := targetResidue_correct m jStar nStar (by decide) (by decide)
  rwa [h] at h₁

private theorem valueAnchor (m x : Int) (h : valueResidue m jStar nStar=x) :
    Congruent m (value w₁ (coords jStar nStar)) x := by
  have h₁ := valueResidue_correct m jStar nStar (by decide) (by decide)
  rwa [h] at h₁

private theorem targetRow (m c x : Int) (hc : scalarCertificate m c)
    (hx : targetResidue m jStar nStar=x) (u t : Nat) :
    Congruent m (coarseV u t) ((c^u)^4*x) := by
  have h := target_congr (coarseScalar m c hc u t)
  rw [target_scale] at h
  exact h.trans ((Congruent.refl _ ((c^u)^4)).mul (targetAnchor m x hx))

private theorem valueRow (m c x : Int) (hc : scalarCertificate m c)
    (hx : valueResidue m jStar nStar=x) (u t : Nat) :
    Congruent m (coarseF u t) ((c^u)^4*x) := by
  have h := value_congr w₁ (coarseScalar m c hc u t)
  rw [value_scale] at h
  exact h.trans ((Congruent.refl _ ((c^u)^4)).mul (valueAnchor m x hx))

private theorem unitTargetRow (m : Nat) (c x : Int)
    (hc : scalarCertificate m c) (hx : targetResidue m jStar nStar=x)
    (hcx : Int.gcd (m : Int) c=1) (hunit : ¬(m : Int)∣x) (u t : Nat) :
    ExactPower m 0 (coarseV u t) := by
  have h := targetRow (m : Int) c x hc hx u t
  have hu : Int.gcd (m : Int) ((c^u)^4)=1 :=
    Int.gcd_pow_right_of_gcd_eq_one (Int.gcd_pow_right_of_gcd_eq_one hcx)
  have hx : ExactPower m 0 x := by
    unfold ExactPower
    rw [Int.pow_zero,Int.pow_one]
    exact ⟨Int.one_dvd _,hunit⟩
  have hh : Congruent ((m : Int)^(0+1)) (coarseV u t) ((c^u)^4*x) := by
    rw [Nat.zero_add,Int.pow_one]
    exact h
  exact (exactPower_congr m 0 hh).mpr ((exactPower_unitScale m 0 x _ hu).mpr hx)

private theorem sameValueRow (m a : Int) (hc : scalarCertificate m 1)
    (hx : valueResidue m jStar nStar=a) (ha : a%m=a) (u t : Nat) :
    coarseF u t%m=a := by
  have h := valueRow m 1 a hc hx u t
  rw [Int.one_pow,Int.one_pow,Int.one_mul] at h
  exact (congruent_iff_remainder.mp h).trans ha

private theorem squareRow (m c z ic iv a : Int) (hc : scalarCertificate m c)
    (hx : valueResidue m jStar nStar=a) (hsq : Congruent m a (z^2))
    (hi : Congruent m (c*ic) 1) (hv : Congruent m (a*iv) 1) (u t : Nat) :
    SquareUnit m (coarseF u t) := by
  let l := c^u
  let k := ic^u
  have hlk : Congruent m (l*k) 1 := by
    have h := hi.raisePow u
    rwa [Int.mul_pow,Int.one_pow] at h
  have hF := valueRow m c a hc hx u t
  refine ⟨l^2*z,k^4*iv,?_,?_⟩
  · have hs := hF.trans ((Congruent.refl m (l^4)).mul hsq)
    have he : l^4*z^2=(l^2*z)^2 := by grind only
    rwa [he] at hs
  · have hs := hF.mul (Congruent.refl m (k^4*iv))
    have he : l^4*a*(k^4*iv)=(l*k)^4*(a*iv) := by grind only
    change Congruent m (coarseF u t*(k^4*iv)) (l^4*a*(k^4*iv)) at hs
    rw [he] at hs
    have hUnit := (hlk.raisePow 4).mul hv
    rw [Int.one_pow,Int.one_mul] at hUnit
    exact hs.trans hUnit

/-- All original gates are preserved, even on the coarse n-step S. -/
theorem earlierPanelCoarse (u t : Nat) : OriginalPanel (coarseV u t) (coarseF u t) := by
  refine ⟨unitTargetRow 11 1 4 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) u t,
    unitTargetRow 23 1 2 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) u t,
    unitTargetRow 47 191 12 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) u t,
    sameValueRow 128 36 (by decide +kernel) (by decide +kernel) (by decide) u t,
    sameValueRow 3125 1846 (by decide +kernel) (by decide +kernel) (by decide) u t,?_⟩
  intro m hm
  simp only [oddPanel,List.mem_cons,List.not_mem_nil,or_false] at hm
  rcases hm with h|h|h|h|h|h|h|h|h|h|h
  all_goals subst m
  · exact squareRow 3 1 1 1 1 1 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 7 1 3 1 4 2 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 11 1 3 1 5 9 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 13 1 5 1 12 12 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 19 1 5 1 16 6 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 31 1 2 1 8 4 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 41 1 5 1 23 25 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 43 1 6 1 6 36 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 59 186 7 46 53 49 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 103 61 30 76 61 76 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t
  · exact squareRow 9438893953 38615368521 6809219534 4218327154 2020308475 9239003485 (by decide +kernel) (by decide +kernel)
      (by decide) (by decide) (by decide) u t

theorem earlierPanelMarked (u t : Nat) : OriginalPanel (V u t) (F u t) := by
  have h : coarseN (q*t)=nAt t := by unfold coarseN nAt nStep; rw [← Nat.mul_assoc,Nat.mul_comm S q]
  have hs := earlierPanelCoarse u (q*t)
  unfold coarseV coarseF at hs
  rwa [h] at hs

theorem pSquareOnZero (u t : Nat) (ht : t%p=0) : (p : Int)^2 ∣ V u t := by
  have h := pAffine u t
  have hp : (p : Int)∣(t : Int) := Int.natCast_dvd_natCast.mpr (Nat.dvd_of_mod_eq_zero ht)
  have hp' : (p : Int)∣150*(t : Int) := Int.dvd_mul_of_dvd_right hp
  apply h.dvd_iff.mpr
  rw [Int.pow_succ,Int.pow_one]
  exact Int.mul_dvd_mul_left _ hp'

theorem markedValuationTable (u t : Nat) :
    (t%p≠0 → ExactPower p 1 (V u t) ∧ ExactPower q 0 (V u t)) ∧
    (t%p=0 → (p : Int)^2 ∣ V u t ∧ ExactPower q 1 (V u t)) :=
  ⟨fun ht => ⟨(valuationCaps u t).1 ht,qUnitOnNonzero u t ht⟩,
   fun ht => ⟨pSquareOnZero u t ht,(valuationCaps u t).2 ht⟩⟩

/-- The complete marked product residue class with the retained original panel. -/
theorem completeMarked (j n : Nat) (hj : j%jStep=jStar) (hn : n%nStep=nStar) :
    OriginalPanel (target (coords j n)) (value w₁ (coords j n)) ∧ ¬ AtNative j n := by
  obtain ⟨u,t,rfl,rfl⟩ := address_of_residue j n hj hn
  exact ⟨earlierPanelMarked u t,markedExclusion u t⟩

/-- The real coarser address passes both parity gates and the earlier panel. -/
theorem coarseEscape :
    OriginalPanel escapeV (value w₁ (coords jStar escapeN)) ∧
    ExactPower p 2 escapeV ∧ ExactPower q 2 escapeV :=
  ⟨earlierPanelCoarse 0 escapeDigit,escapeEven199,escapeEven6367⟩

#print axioms MovingOffset.CoupledClocks.cover
#print axioms MovingOffset.NativeH91.address_scalar
#print axioms H91Coupled2616.pAffine
#print axioms H91Coupled2616.qFrozen
#print axioms H91Coupled2616.markedValuationTable
#print axioms H91Coupled2616.earlierPanelCoarse
#print axioms H91Coupled2616.OriginalPanel.twoSquarePart
#print axioms H91Coupled2616.OriginalPanel.fiveUnitClass
#print axioms H91Coupled2616.completeMarked
#print axioms H91Coupled2616.coarseEscape

end H91Coupled2616
