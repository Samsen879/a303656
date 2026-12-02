import EngineAlgebra

namespace CompositeInterpolationControls

open CompositeInterpolation
open InterpolationDenominators (Shift)

def rightShift : Shift := ⟨2, 2, 2, 4⟩

def values35 (i : Int) : Int := if i = 0 then 10 else if i = 1 then 28 else 19
def inverseFactorial35 (i : Nat) : Int := if i = 2 then 18 else 1
def inverseBatch35 (k : Nat) : Int := if k = 0 then 29 else if k = 1 then 17 else if k = 2 then 18 else 6

/-- Use the general theorem on both outputs of an actual-shaped right shift modulo 5*7. -/
theorem valid_shift_mod35 {j : Nat} (hj : j < 2) :
    Cong 35 (shiftFormula rightShift j 9 values35 inverseFactorial35 inverseBatch35)
      (progression 2 3 2 (2 + 4*j)) := by
  rw [show (2 + 4*j : Int) = 1 * (rightShift.alpha + rightShift.lambda*j) by simp [rightShift]]
  apply shift_formula_progression (s := rightShift) (g := 1) hj
  · intro i hi
    obtain ⟨n, hn, rfl⟩ := List.mem_map.mp hi
    change n ∈ List.range 3 at hn
    have hlt := List.mem_range.mp hn
    have hs : n = 0 ∨ n = 1 ∨ n = 2 := by omega
    rcases hs with rfl | rfl | rfl <;> decide +kernel
  · intro k hk
    change k ≤ 2 at hk
    have hs : k = 0 ∨ k = 1 ∨ k = 2 := by omega
    rcases hs with rfl | rfl | rfl <;> decide +kernel
  · decide +kernel
  · intro k hk
    change k < 4 at hk
    have hs : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by omega
    rcases hs with rfl | rfl | rfl | rfl <;> decide +kernel

theorem valid_output_values :
    shiftFormula rightShift 0 9 values35 inverseFactorial35 inverseBatch35 % 35 = 18 ∧
    shiftFormula rightShift 1 9 values35 inverseFactorial35 inverseBatch35 % 35 = 5 ∧
    progression 2 3 2 6 % 35 = 5 := by decide +kernel

/-- The factorial and scale are units mod 15, but denominator 6 has no modular inverse. -/
theorem nonunit_target :
    Cong 15 (factorial 2 * 8) 1 ∧ Cong 15 (4 * 4) 1 ∧ ¬ IsUnitMod 15 6 := by
  refine ⟨by decide +kernel, by decide +kernel, ?_⟩
  intro ⟨u, hu⟩
  change (15 : Int) ∣ 6*u-1 at hu
  obtain ⟨k, hk⟩ := hu
  omega

def values15 (i : Int) : Int := if i = 0 then 10 else if i = 1 then 13 else 4
def inverseFactorial15 (i : Nat) : Int := if i = 2 then 8 else 1
def badBatch15 (k : Nat) : Int := if k = 1 then 7 else if k = 2 then 8 else 0

/-- Substituting zero for the missing inverses returns 0, whereas the product is 10. -/
theorem nonunit_formula_fails :
    shiftFormula rightShift 1 4 values15 inverseFactorial15 badBatch15 % 15 = 0 ∧
    progression 2 3 2 6 % 15 = 10 := by decide +kernel

end CompositeInterpolationControls

#print axioms CompositeInterpolation.degree_const
#print axioms CompositeInterpolation.degree_weaken
#print axioms CompositeInterpolation.degree_add
#print axioms CompositeInterpolation.degree_scale
#print axioms CompositeInterpolation.degree_sub
#print axioms CompositeInterpolation.degree_affine_mul
#print axioms CompositeInterpolation.congr_iff_emod
#print axioms CompositeInterpolation.cancel_unit
#print axioms CompositeInterpolation.zero_on_nodes
#print axioms CompositeInterpolation.factors_erase
#print axioms CompositeInterpolation.interpolation
#print axioms CompositeInterpolation.basis_at_scaled_node
#print axioms CompositeInterpolation.inverse_power
#print axioms CompositeInterpolation.barycentric_correct
#print axioms CompositeInterpolation.degree_progression
#print axioms CompositeInterpolation.translated_progression
#print axioms CompositeInterpolation.nodal_factorial
#print axioms CompositeInterpolation.factorial_inverse_step
#print axioms CompositeInterpolation.factorial_weight_inverse
#print axioms CompositeInterpolation.batch_inverse_step
#print axioms CompositeInterpolation.rolling_factor_step
#print axioms CompositeInterpolation.shift_index
#print axioms CompositeInterpolation.shift_formula_progression
#print axioms CompositeInterpolation.progression_split
#print axioms CompositeInterpolation.stage_double
#print axioms CompositeInterpolationControls.valid_shift_mod35
#print axioms CompositeInterpolationControls.valid_output_values
#print axioms CompositeInterpolationControls.nonunit_target
#print axioms CompositeInterpolationControls.nonunit_formula_fails
#print axioms InterpolationDenominators.Shift.mem_batch_iff
#print axioms InterpolationDenominators.gcd_batch_iff
#print axioms InterpolationDenominators.units_iff_one_gcd
#print axioms InterpolationDenominators.units_of_divisor_floor
