import ProjectionData
import ProjectionArithmetic

namespace D13Block33

open D13J9 SmallerFactor ProjectionArithmetic

def signedProgression : Progression := ⟨signedLo, nativeStride, nativeCount⟩

theorem signed_window :
    ExactWindow signedProgression quotientLow quotientHigh nativeResidue :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel⟩

theorem signed_residue {e u : Nat} (hEq : e = scale*u)
    (hSign : e % 32 = 17) (hRoot : e % rootModulus = signedRoot) :
    u % nativeStride = nativeResidue := by
  have h32 : e % 32 = 7745708849 % 32 := hSign
  have h3 : e % rootModulus = 7745708849 % rootModulus := hRoot
  have hE := mod_lcm_eq_of_mod_eq h32 h3
  change e % nativeStride = 7745708849 at hE
  calc
    u % nativeStride = (32532108769 * scale * u) % nativeStride := by
      symm
      rw [Nat.mul_mod (32532108769 * scale), (by decide +kernel :
        (32532108769 * scale) % nativeStride = 1), Nat.one_mul, Nat.mod_mod]
    _ = (32532108769 * e) % nativeStride := by rw [hEq, Nat.mul_assoc]
    _ = (32532108769 * (e % nativeStride)) % nativeStride := (Nat.mul_mod_mod ..).symm
    _ = nativeResidue := by rw [hE]; decide +kernel

theorem signed_quotient_box {e u : Nat} (hEq : e = scale*u)
    (hPhysical : physicalLow ≤ e ∧ e ≤ physicalHigh)
    (hSign : e % 32 = 17) (hRoot : e % rootModulus = signedRoot) :
    signedLo ≤ u ∧ u ≤ signedHi ∧ u % nativeStride = nativeResidue := by
  obtain ⟨hLo, hHi⟩ := cut_to_quotient hEq hPhysical
  have hResidue := signed_residue hEq hSign hRoot
  obtain ⟨i, hi, he⟩ := signed_window.address_iff.mp ⟨hLo, hHi, hResidue⟩
  have hLast : signedProgression.term (nativeCount-1) = signedHi := by decide +kernel
  have hIndex : i ≤ nativeCount-1 := by
    change i < nativeCount at hi
    omega
  refine ⟨?_, ?_, hResidue⟩
  · rw [he]
    exact Nat.le_add_right _ _
  · rw [he, ← hLast]
    exact Nat.add_le_add_left (Nat.mul_le_mul_left _ hIndex) _

theorem prior_pivot_window :
    ExactWindow (branch .b31) floor (oldPivotFloor-1) (residue .b31) :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, by decide +kernel, by decide +kernel⟩

/-- External meaning of the authenticated block-31 progression exclusion. -/
def ClosedPivot (M31 : Nat) : Prop :=
  ∀ i < (branch .b31).count, ¬ ((branch .b31).term i ∣ M31)

theorem past_closed_pivot {M31 y : Nat} (hClosed : ClosedPivot M31) (hyFloor : floor ≤ y)
    (hyDiv : y ∣ M31) (hyMod : y % 93024 = 56849) : oldPivotFloor ≤ y := by
  by_cases hy : oldPivotFloor ≤ y
  · exact hy
  · have hb : y ≤ oldPivotFloor-1 := by omega
    obtain ⟨i, hi, he⟩ := prior_pivot_window.address_iff.mp ⟨hyFloor, hb, hyMod⟩
    exact False.elim (hClosed i hi (he ▸ hyDiv))

theorem cofactor_class {x y : Nat} (hx : x % outerStride = 1) (hy : y % 93024 = 56849)
    (hu : (x*y) % nativeStride = nativeResidue) : y % cofactorStride = cofactorResidue := by
  have hx27 : x % 27 = 1 := by
    rw [← Nat.mod_mod_of_dvd x (by decide +kernel : 27 ∣ outerStride), hx]
  have hu27 : (x*y) % 27 = 5 := by
    rw [← Nat.mod_mod_of_dvd (x*y) (by decide +kernel : 27 ∣ nativeStride), hu]
    decide +kernel
  have hy27 : y % 27 = 5 := by
    rwa [Nat.mul_mod, hx27, Nat.one_mul, Nat.mod_mod] at hu27
  have r27 : y % 27 = 242897 % 27 := hy27
  have rOld : y % 93024 = 242897 % 93024 := hy
  have hc := mod_lcm_eq_of_mod_eq rOld r27
  exact hc

theorem tightened_cofactor_floor {y : Nat} (hFloor : oldPivotFloor ≤ y)
    (hMod : y % cofactorStride = cofactorResidue) : cofactorFloor ≤ y := by
  rw [show cofactorFloor = roundUp oldPivotFloor cofactorResidue cofactorStride by decide +kernel]
  exact (roundUp_le_iff (by decide +kernel) hMod).mpr hFloor

theorem cofactor_and_gates {x y : Nat} (hx : x % outerStride = 1)
    (hy : y % cofactorStride = cofactorResidue) :
    (x*y) % 17 = x % 17 ∧ (x*y) % 19 = 1 := by
  have hY17 : y % 17 = 1 := by
    rw [← Nat.mod_mod_of_dvd y (by decide +kernel : 17 ∣ cofactorStride), hy]
    decide +kernel
  have hY19 : y % 19 = 1 := by
    rw [← Nat.mod_mod_of_dvd y (by decide +kernel : 19 ∣ cofactorStride), hy]
    decide +kernel
  have hX19 : x % 19 = 1 := by
    rw [← Nat.mod_mod_of_dvd x (by decide +kernel : 19 ∣ outerStride), hx]
  constructor
  · rw [Nat.mul_mod, hY17, Nat.mul_one, Nat.mod_mod]
  · rw [Nat.mul_mod, hX19, hY19]

end D13Block33
