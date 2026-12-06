import NestedParity
import AffineCycleChecks

namespace NestedParity.Padded823

open AffineCycle

def parent : Class := ⟨Native823.padded.a,Native823.padded.period⟩
def child : Class := ⟨Native823.padded.lifted,Native823.padded.period*Native823.p⟩
def branch : Branch := ⟨823,3,parent,[child]⟩

theorem geometry :
    Nested branch.root branch.children ∧ Native823.paddedU-Native823.paddedL < child.period ∧
    lower child.period child.residue Native823.paddedL = 0 ∧
    upper child.period child.residue Native823.paddedU = -1 ∧
    branch.verdict Native823.padded.address = .exact 3 := by
  decide +kernel

theorem child_misses_padded {x : Int} (h : InWindow Native823.paddedL Native823.paddedU x) :
    ¬ child.contains x := by
  intro hx
  have hExists : ∃ k, Native823.paddedL ≤ k ∧ k ≤ Native823.paddedU ∧
      Congr child.period k child.residue := ⟨x,h.1,h.2,hx⟩
  have hcut := (interval_class_iff (by decide : 0 < child.period)).mp hExists
  rw [geometry.2.2.1,geometry.2.2.2.1] at hcut
  omega

/-- This branch leaves no unresolved physical index anywhere in the original padded cut. -/
theorem no_unresolved_in_padded {x : Int} (h : InWindow Native823.paddedL Native823.paddedU x) :
    ¬ branch.stuck x = true := by
  intro hu
  have he : branch.verdict x = .unresolved := of_decide_eq_true hu
  have hc := (unresolved_iff_terminal geometry.1).mp he
  exact child_misses_padded h hc

open AffineCycle.Quadratic

/-- Link the supplied physical valuation to the raw selected Pell quantity at depths three and four. -/
def ValuationSource (v : Int → Nat) (o : Int → Pair) : Prop :=
  ∀ j : Int,
    (3 ≤ v (parent.residue+parent.period*j) ↔
      Congr (Native823.depthScale Native823.padded) (W (o j).y) 0) ∧
    (4 ≤ v (parent.residue+parent.period*j) ↔
      Congr (Native823.modulus Native823.padded) (W (o j).y) 0)

private theorem parent_address {x : Int} (hx : parent.contains x) :
    ∃ j : Int, x = parent.residue+parent.period*j := by
  obtain ⟨j,hj⟩ := congr_iff_dvd.mp hx
  exact ⟨j,by omega⟩

private theorem padded_cycle {o : Int → Pair}
    (hOrbit : Native823.OrbitMatches Native823.padded o) (j : Int) :
    Congr (Native823.modulus Native823.padded) (W (o j).y)
      (Native823.depthScale Native823.padded*
        (Native823.padded.A+j*(Native823.padded.B-Native823.padded.A))) := by
  exact observable_from_samples (by decide) hOrbit
    ((W_congr (hOrbit 0).2).trans Native823.padded_samples.2.1)
    ((W_congr (hOrbit 1).2).trans Native823.padded_samples.2.2.1) j

private theorem depth_three {o : Int → Pair}
    (hOrbit : Native823.OrbitMatches Native823.padded o) (j : Int) :
    Congr (Native823.depthScale Native823.padded) (W (o j).y) 0 := by
  have hc := congr_iff_dvd.mp (padded_cycle hOrbit j)
  have hh : Native823.depthScale Native823.padded ∣ Native823.modulus Native823.padded :=
    Int.dvd_mul_left _ _
  have hv := Int.dvd_add (Int.dvd_trans hh hc)
    (Int.dvd_mul_right (Native823.depthScale Native823.padded)
      (Native823.padded.A+j*(Native823.padded.B-Native823.padded.A)))
  apply congr_iff_dvd.mpr
  rw [Int.sub_zero]
  have he : W (o j).y =
      (W (o j).y-Native823.depthScale Native823.padded*
        (Native823.padded.A+j*(Native823.padded.B-Native823.padded.A)))+
        Native823.depthScale Native823.padded*(Native823.padded.A+j*(Native823.padded.B-Native823.padded.A)) :=
    by omega
  rw [he]
  exact hv

private theorem child_iff_depth_four {o : Int → Pair}
    (hOrbit : Native823.OrbitMatches Native823.padded o) (j : Int) :
    child.contains (parent.residue+parent.period*j) ↔ Congr (Native823.modulus Native823.padded) (W (o j).y) 0 := by
  have hF (i : Int) : Congr (Native823.p*Native823.depthScale Native823.padded) (W (o i).y)
      (Native823.depthScale Native823.padded*(Native823.padded.A+i*(Native823.padded.B-Native823.padded.A))) :=
    padded_cycle hOrbit i
  change child.contains (parent.residue+parent.period*j) ↔
    Congr (Native823.p*Native823.depthScale Native823.padded) (W (o j).y) 0
  rw [affine_lift_iff (by decide) Native823.padded_samples.2.2.2.1 hF]
  let digitValue := digit Native823.p Native823.padded.A Native823.padded.inverse
  have hResidue : child.residue = parent.residue+parent.period*digitValue := by decide +kernel
  have hPeriod : child.period = parent.period*Native823.p := rfl
  change Congr child.period (parent.residue+parent.period*j) child.residue ↔ j%Native823.p = digitValue
  rw [hResidue,hPeriod,congr_iff_dvd, show parent.residue+parent.period*j-
      (parent.residue+parent.period*digitValue) = parent.period*(j-digitValue) by grind,
    Int.mul_dvd_mul_iff_left (by decide : parent.period ≠ 0)]
  change Native823.p ∣ j-digitValue ↔ _
  rw [← congr_iff_dvd]
  change j%Native823.p = digitValue%Native823.p ↔ _
  rw [show digitValue%Native823.p = digitValue by
    unfold digitValue digit
    exact Int.emod_emod _ _]

/-- Discharge the local certificate contract from the previous signed affine theorem. -/
theorem calibrated {v : Int → Nat} {o : Int → Pair}
    (hOrbit : Native823.OrbitMatches Native823.padded o) (hSource : ValuationSource v o) :
    Calibrated v branch.depth branch.root branch.children := by
  refine ⟨?_,?_,?_⟩
  · intro x hx
    obtain ⟨j,rfl⟩ := parent_address hx
    exact (hSource j).1.mpr (depth_three hOrbit j)
  · intro x hx
    obtain ⟨j,rfl⟩ := parent_address hx
    exact (child_iff_depth_four hOrbit j).trans (hSource j).2.symm
  · intro x hx
    have hP : parent.contains x := refines_subset geometry.1.1 hx
    obtain ⟨j,rfl⟩ := parent_address hP
    exact (hSource j).2.mpr ((child_iff_depth_four hOrbit j).mp hx)

/-- The real archived point belongs to the odd depth-three shell. -/
theorem archived_depth_three {v : Int → Nat} {o : Int → Pair}
    (hOrbit : Native823.OrbitMatches Native823.padded o) (hSource : ValuationSource v o) :
    v Native823.padded.address = 3 :=
  (verdict_correct (calibrated hOrbit hSource)).2.1 3 geometry.2.2.2.2

end NestedParity.Padded823
