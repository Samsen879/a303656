import Native823Data

namespace Native823

open AffineCycle AffineCycle.Quadratic

def p : Int := 823
def depthScale (s : Seed) : Int := p^s.e
def modulus (s : Seed) : Int := p*depthScale s
def increment (s : Seed) : Pair := ⟨(s.step.x-1)/depthScale s, s.step.y/depthScale s⟩
def model (s : Seed) (j : Int) : Pair := advance 250 (depthScale s) s.base (increment s) j
def jAt (s : Seed) : Int := (s.address-s.a)/s.period

def OrbitMatches (s : Seed) (o : Int → Pair) : Prop :=
  ∀ j, PairCong (modulus s) (o j) (model s j)

private theorem cycle_from_seed {s : Seed} {o : Int → Pair}
    (he : 1 ≤ s.e)
    (h0 : Congr (modulus s) (W (model s 0).y) (depthScale s*s.A))
    (h1 : Congr (modulus s) (W (model s 1).y) (depthScale s*s.B))
    (hOrbit : OrbitMatches s o) (j : Int) :
    Congr (modulus s) (W (o j).y) (depthScale s*(s.A+j*(s.B-s.A))) := by
  have hh : modulus s ∣ depthScale s*depthScale s := by
    unfold modulus depthScale
    rw [← Int.pow_succ']
    exact depth_square_zero p he
  exact observable_from_samples hh hOrbit
    ((W_congr (hOrbit 0).2).trans h0) ((W_congr (hOrbit 1).2).trans h1) j

theorem reversal_geometry :
    rootPeriod = 103 ∧ roots = [42,77] ∧ reversal.address = 324334167 ∧
    reversal.address%rootPeriod = 42 ∧ jAt reversal = 3148875 ∧ jAt reversal%p = 77 ∧
    digit p reversal.A reversal.inverse = 790 ∧ reversal.lifted = 81412 ∧
    modulus reversal = p*p ∧ W reversal.literal.y%modulus reversal = 434*p := by
  decide +kernel

theorem reversal_samples :
    reversal.step = near (depthScale reversal) (increment reversal) 1 ∧
    Congr (modulus reversal) (W (model reversal 0).y) (depthScale reversal*reversal.A) ∧
    Congr (modulus reversal) (W (model reversal 1).y) (depthScale reversal*reversal.B) ∧
    Congr p ((reversal.B-reversal.A)*reversal.inverse) 1 := by
  decide +kernel

/-- Authenticity of the reduced Pell orbit is the explicit source premise. -/
theorem reversal_exact_one {o : Int → Pair} (hOrbit : OrbitMatches reversal o) :
    let v := W (o (jAt reversal)).y
    Congr (p*p) v (434*p) ∧ p ∣ v ∧ ¬ p*p ∣ v := by
  have hc := cycle_from_seed (by decide) reversal_samples.2.1 reversal_samples.2.2.1
    hOrbit (jAt reversal)
  rw [show modulus reversal = p*p by decide +kernel] at hc
  have hr : Congr (p*p) (depthScale reversal*(reversal.A+jAt reversal*(reversal.B-reversal.A)))
      (434*p) := by decide +kernel
  have h := hc.trans hr
  exact ⟨h, exact_one_from_residue (by decide) (by decide : (434 : Int)%p ≠ 0)
    (by simpa only [Int.mul_comm p 434] using h)⟩

theorem padded_geometry :
    padded.address = -338825050 ∧ jAt padded = -5 ∧ jAt padded%p = 818 ∧
    padded.a = 9999385 ∧ padded.period = 69764887 ∧
    digit p padded.A padded.inverse = 11 ∧
    padded.a+padded.period*digit p padded.A padded.inverse = padded.lifted ∧
    padded.lifted = 777413142 ∧ padded.period*p = 57416502001 ∧
    lower (padded.period*p) padded.lifted paddedL = 0 ∧
    upper (padded.period*p) padded.lifted paddedU = -1 := by
  decide +kernel

theorem padded_samples :
    padded.step = near (depthScale padded) (increment padded) 1 ∧
    Congr (modulus padded) (W (model padded 0).y) (depthScale padded*padded.A) ∧
    Congr (modulus padded) (W (model padded 1).y) (depthScale padded*padded.B) ∧
    Congr p ((padded.B-padded.A)*padded.inverse) 1 ∧
    PairCong (modulus padded) padded.literal (model padded (-5)) ∧
    W padded.literal.y%depthScale padded = 0 ∧ W padded.literal.y%modulus padded = 165002763032 := by
  refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
  unfold PairCong
  decide +kernel

/-- The signed padded address has exact depth three under the same source premise. -/
theorem padded_exact_depth {o : Int → Pair} (hOrbit : OrbitMatches padded o) :
    let v := W (o (jAt padded)).y
    depthScale padded ∣ v ∧ ¬ modulus padded ∣ v := by
  have hc := cycle_from_seed (by decide) padded_samples.2.1 padded_samples.2.2.1
    hOrbit (jAt padded)
  have hr : Congr (modulus padded) (depthScale padded*(padded.A+jAt padded*(padded.B-padded.A)))
      (depthScale padded*296) := by decide +kernel
  exact exact_scale_from_residue (by decide) (by decide : (296 : Int)%p ≠ 0) (hc.trans hr)

/-- No depth-four hit from this particular archived depth-three parent in the padded cut. -/
theorem padded_child_empty {o : Int → Pair} (hOrbit : OrbitMatches padded o) :
    ¬ ∃ j : Int, paddedL ≤ padded.a+padded.period*j ∧ padded.a+padded.period*j ≤ paddedU ∧
      Congr (modulus padded) (W (o j).y) 0 := by
  have hCycle := cycle_from_seed (by decide) padded_samples.2.1 padded_samples.2.2.1 hOrbit
  exact (lift_window_empty_iff (by decide) (by decide) (by decide) padded_samples.2.2.2.1 hCycle).mpr
    (by decide +kernel)

end Native823

namespace AffineCycle.Checks

theorem signed_and_depth_zero :
    signedPow 76 (-74) (-4)%125 = 76 ∧ (76 : Int)^4%125 = 51 ∧
    ¬ Congr 5 (signedPow 2 0 2) (1+2) := by
  decide +kernel

theorem nonunit_duplicates :
    Congr 25 (5*(0+0*5)) 0 ∧ Congr 25 (5*(0+1*5)) 0 ∧ ¬ ∃ i : Int, Congr 5 (5*i) 1 := by
  refine ⟨by decide,by decide,?_⟩
  rintro ⟨i,hi⟩
  have h := Int.emod_eq_zero_of_dvd (Int.dvd_mul_right (5 : Int) i)
  unfold Congr at hi
  rw [h] at hi
  contradiction

private def simple (j : Int) : Int := 5*(2+j*1)

theorem signed_endpoint_control :
    (∃ j : Int, (-7 : Int) ≤ 1+4*j ∧ 1+4*j ≤ -7 ∧ Congr 25 (simple j) 0) ∧
    ¬ ∃ j : Int, (-6 : Int) ≤ 1+4*j ∧ 1+4*j ≤ 12 ∧ Congr 25 (simple j) 0 := by
  have h (j : Int) : Congr (5*5) (simple j) (5*(2+j*1)) := rfl
  have hi : Congr 5 (1*1) 1 := by decide
  refine ⟨(lift_window_iff (by decide) (by decide) (by decide) hi h).mpr (by decide +kernel),
    (lift_window_empty_iff (by decide) (by decide) (by decide) hi h).mpr (by decide +kernel)⟩

end AffineCycle.Checks

#print axioms AffineCycle.congr_iff_dvd
#print axioms AffineCycle.depth_square_zero
#print axioms AffineCycle.affine_mul
#print axioms AffineCycle.inverse_near_one
#print axioms AffineCycle.signedPow_square_zero
#print axioms AffineCycle.signedPow_depth
#print axioms AffineCycle.unit_affine_zero
#print axioms AffineCycle.affine_lift_iff
#print axioms AffineCycle.unique_canonical_lift
#print axioms AffineCycle.affine_from_samples
#print axioms AffineCycle.interval_coordinates
#print axioms AffineCycle.interval_class_iff
#print axioms AffineCycle.lift_window_iff
#print axioms AffineCycle.lift_window_empty_iff
#print axioms AffineCycle.exact_scale_from_residue
#print axioms AffineCycle.exact_one_from_residue
#print axioms AffineCycle.Quadratic.near_mul
#print axioms AffineCycle.Quadratic.near_inverse
#print axioms AffineCycle.Quadratic.signed_near
#print axioms AffineCycle.Quadratic.y_cycle
#print axioms AffineCycle.Quadratic.W_affine
#print axioms AffineCycle.Quadratic.observable_from_samples
#print axioms Native823.reversal_geometry
#print axioms Native823.reversal_samples
#print axioms Native823.reversal_exact_one
#print axioms Native823.padded_geometry
#print axioms Native823.padded_samples
#print axioms Native823.padded_exact_depth
#print axioms Native823.padded_child_empty
#print axioms AffineCycle.Checks.signed_and_depth_zero
#print axioms AffineCycle.Checks.nonunit_duplicates
#print axioms AffineCycle.Checks.signed_endpoint_control
