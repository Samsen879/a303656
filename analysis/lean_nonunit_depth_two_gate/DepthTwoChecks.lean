import DepthTwo
import NativeDepthTwo

namespace NativeDepthTwo

open ReceiverTable

def table : List Int :=
  pullbackTable 17 E0 (eTable 17 ⟨numeratorResidue, 0, lowerResidue, upperResidue⟩)

def signedResidues (i : Int) : Int × Int :=
  let t := numeratorResidue*i
  (radicand lowerResidue t % 17, radicand upperResidue t % 17)

def clearedResidues (w : Int) : Int × Int :=
  let j := numeratorResidue
  ((lowerResidue*(w*w)-j*j)%17, (upperResidue*(w*w)-j*j)%17)

def sampleChecks (s : Sample) : Prop :=
  s.u = s.base + stride*s.index ∧
  0 ≤ s.index ∧ s.index < s.count ∧ lo ≤ s.u ∧ s.u ≤ hi ∧ s.u%323 = s.lane ∧
  s.e = E*s.u ∧ s.e%289 = 0 ∧ s.e%4913 ≠ 0 ∧ Inverse 17 (E0*s.u) s.inverse ∧
  signedResidues s.inverse = s.expected ∧
  clearedResidues (E0*s.u) =
    (s.expected.1*(E0*s.u)^2%17, s.expected.2*(E0*s.u)^2%17) ∧
  s.u%17 ∈ table

instance (s : Sample) : Decidable (sampleChecks s) :=
  inferInstanceAs (Decidable (_ ∧ _))

set_option maxRecDepth 8192

theorem published_table :
    E = 289*E0 ∧ E%4913 ≠ 0 ∧ nMod17Cubed = 289 ∧
    table = recordedAllowed ∧ recordedAllowed = [2,3,4,5,12,13,14,15] := by
  decide +kernel

theorem published_samples :
    sampleChecks sample20 ∧ sampleChecks sample39 ∧
    sample20.u%17 = 3 ∧ sample39.u%17 = 5 ∧
    sample20.expected = (1,9) ∧ sample39.expected = (0,8) ∧
    clearedResidues (E0*sample20.u) = (8,4) ∧ clearedResidues (E0*sample39.u) = (0,4) := by
  decide +kernel

/-- Assumptions on coefficients describe the original receiver, not properties of p² cancellation. -/
theorem original_row_gate {u e g h N N0 k i c₁ c₂ x y : Int}
    (he : e = E*u) (hN : N = 289*N0) (hq : N = e*k)
    (hi : Inverse 17 (E0*u) i)
    (hj : Congruent 17 (g*N0) numeratorResidue)
    (ha : Congruent 17 c₁ lowerResidue) (hb : Congruent 17 c₂ upperResidue)
    (hx : x*x = radicand c₁ (g*k-h*e)) (hy : y*y = radicand c₂ (g*k-h*e)) :
    u%17 ∈ recordedAllowed := by
  rw [← published_table.2.2.2.1]
  have he' : e = (17*17)*(E0*u) := by
    rw [he, published_table.1]
    ac_rfl
  exact DepthTwo.actual_squares_pullback (p := 17) (by decide) he' hN hq hi hj ha hb hx hy

def wrongDepthOne (s : Sample) : Int × Int :=
  let w := E0*s.u
  let t := numeratorResidue*s.inverse-linearResidue*w
  (lowerResidue%17, radicand dividedUpperResidue t%17)

private theorem nonsquare {x : Int} (h : squareCheck 17 x = false) : ¬ SquareMod 17 x := by
  intro hs
  have ht := (squareCheck_spec (by decide : 0 < 17)).mpr hs
  rw [h] at ht
  contradiction

/-- Misusing the depth-one formula at these genuine depth-two controls rejects them. -/
theorem depth_one_mismatch :
    sample20.u%17 ∈ table ∧ sample39.u%17 ∈ table ∧
    wrongDepthOne sample20 = (9,14) ∧ wrongDepthOne sample39 = (9,14) ∧
    ¬ SquareMod 17 14 :=
  ⟨by decide +kernel, by decide +kernel, by decide +kernel,
    by decide +kernel, nonsquare (by decide +kernel)⟩

/-- Local class u=1 using the native coefficients. The nonunit clearing accepts two zeros. -/
theorem unguarded_clearing_mismatch :
    (1 : Int) ∉ table ∧ Inverse 17 E0 13 ∧ signedResidues 13 = (5,13) ∧ ¬ SquareMod 17 5 ∧
    clearedGate 17 ⟨289*numeratorResidue,linearResidue,lowerResidue,upperResidue⟩ E ∧
    ¬ ∃ i, Inverse 17 E i := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, nonsquare (by decide +kernel), ⟨?_,?_⟩,
    no_inverse_of_zero (by decide) (by decide +kernel)⟩
  · exact ⟨0, by decide +kernel⟩
  · exact ⟨0, by decide +kernel⟩

end NativeDepthTwo

namespace DepthTwo

open ReceiverTable

/-- A small exact integer quotient and both exact squares, independent of the projected points. -/
theorem exact_integer_control :
    SquareMod 17 (330626*(2*2)-6*6) ∧ SquareMod 17 (330629*(2*2)-6*6) :=
  actual_squares_reduced_cleared (p := 17) (e := 578) (w := 2) (N := 1734) (N0 := 6)
    (k := 3) (g := 1) (h := 1) (i := 9) (x := 1) (y := 2)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

end DepthTwo

#print axioms DepthTwo.exact_quotient
#print axioms DepthTwo.trace_normalized
#print axioms DepthTwo.trace_mod_p
#print axioms DepthTwo.radicand_mod_p
#print axioms DepthTwo.unit_cleared_iff_actual
#print axioms DepthTwo.reduced_cleared_residue
#print axioms DepthTwo.reduced_cleared_iff_table
#print axioms DepthTwo.reduced_cleared_iff_actual
#print axioms DepthTwo.actual_squares_reduced_cleared
#print axioms DepthTwo.cleared_coeff_congr
#print axioms DepthTwo.actual_squares_pullback
#print axioms DepthTwo.exact_integer_control
#print axioms NativeDepthTwo.published_table
#print axioms NativeDepthTwo.published_samples
#print axioms NativeDepthTwo.original_row_gate
#print axioms NativeDepthTwo.depth_one_mismatch
#print axioms NativeDepthTwo.unguarded_clearing_mismatch
