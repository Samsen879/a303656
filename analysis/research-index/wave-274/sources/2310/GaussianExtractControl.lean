import GaussianExtract

namespace GaussianExtractControl

open GaussianExtract
open D13Descent (Gaussian Integral)

private abbrev hasCoords (g : Gaussian) (r i : Rat) : Prop := g.re = r ∧ g.im = i

private theorem integral_at {g : Gaussian} (r i : Int) (h : hasCoords g r i) : g.integral :=
  ⟨⟨r,h.1.symm⟩,⟨i,h.2.symm⟩⟩

theorem norm65 : SquareFree (nrm 8 1) := by
  intro k h
  change (k : Int)^2 ∣ 65 at h
  have dvd : k^2 ∣ (65 : Nat) := by
    rw [← Int.ofNat_dvd]
    simpa only [Int.natCast_pow] using h
  have le := Nat.le_of_dvd (by decide : 0 < (65 : Nat)) dvd
  have small : k<9 := by
    by_cases hk : k<9
    · exact hk
    exact False.elim ((by decide : ¬ (81 : Nat) ≤ 65)
      (Nat.le_trans (Nat.pow_le_pow_left (by omega : 9 ≤ k) 2) le))
  have table : ∀ j : Fin 9, j.val^2 ∣ (65 : Nat) → j.val=1 := by decide +kernel
  exact table ⟨k,small⟩ dvd

theorem norm65_positive :
    hasCoords (center 8 1 2 164 1 77) 2 1 ∧
    hasCoords (pMinus 8 1 2 164 1 77) 46 78 ∧
    hasCoords (pPlus 8 1 2 164 1 77) (-18) 330 ∧
    ∃ ai si : Int, 0 < ai ∧ ai*si=328 ∧ (ai : Rat)=2 ∧ (si : Rat)=164 ∧
      (center 8 1 2 164 1 77).integral := by
  have hw : hasCoords (center 8 1 2 164 1 77) 2 1 := by decide +kernel
  have hm : hasCoords (pMinus 8 1 2 164 1 77) 46 78 := by decide +kernel
  have hp : hasCoords (pPlus 8 1 2 164 1 77) (-18) 330 := by decide +kernel
  exact ⟨hw,hm,hp,(squarefree_outputs_iff 8 1 norm65 (by decide) 2 164 1 77 328
    (by decide +kernel) (by decide) (by decide) (by decide)).mp
    ⟨integral_at 46 78 hm,integral_at (-18) 330 hp⟩⟩

-- Proper common factor 5, with the other prime of the composite norm absent.
theorem proper_bad_prime :
    ((2 : Rat)/5).den = Int.gcd 65 5 ∧
    ((2 : Rat)/5)*60 = 24 ∧
    (center 8 1 (2/5) 60 5 337).integral ∧
    (pMinus 8 1 (2/5) 60 5 337).integral ∧
    (pPlus 8 1 (2/5) 60 5 337).integral := by
  exact ⟨by decide +kernel,by decide +kernel,
    integral_at 2 1 (by decide +kernel),
    integral_at (-82) 166 (by decide +kernel),
    integral_at (-146) 418 (by decide +kernel)⟩

-- Releasing the partner t allows opposite axes to cancel at an off-norm prime.
theorem second_axis_boundary :
    ((2 : Rat)/17).den = 17 ∧ Int.gcd 65 18469 = 1 ∧
    ((2 : Rat)/17)*34 = 4 ∧ (17 : Rat)*(18469/17) = 18469 ∧
    (pMinus 8 1 (2/17) 34 17 (18469/17)).integral ∧
    (pPlus 8 1 (2/17) 34 17 (18469/17)).integral := by
  exact ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,
    integral_at 204 504 (by decide +kernel),
    integral_at 140 756 (by decide +kernel)⟩

-- Odd but nonprimitive orientation: a denominator survives even though d is a unit.
theorem imprimitive_boundary :
    Int.gcd (nrm 3 0) 1 = 1 ∧ Int.gcd 3 0 = 3 ∧
    ((2 : Rat)/3).den = 3 ∧ ((2 : Rat)/3)*6 = 4 ∧
    (pMinus 3 0 (2/3) 6 1 15).integral ∧
    (pPlus 3 0 (2/3) 6 1 15).integral := by
  exact ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,
    integral_at (-8) 4 (by decide +kernel),integral_at (-8) 16 (by decide +kernel)⟩

-- Parity is a gate for the center, independently of divisor recovery.
theorem parity_boundary :
    hasCoords (center 8 1 2 139 1 72) (1/2) (1/2) ∧
    (pMinus 8 1 2 139 1 72).integral ∧ (pPlus 8 1 2 139 1 72).integral ∧
    ¬ (center 8 1 2 139 1 72).integral := by
  have hm := integral_at 5 26 (by decide +kernel : hasCoords (pMinus 8 1 2 139 1 72) 5 26)
  exact ⟨by decide +kernel,hm,integral_at (-59) 278 (by decide +kernel),
    fun h => (by decide : ¬ (1 : Int)%2=72%2)
      ((center_parity_gate 8 1 (by decide) (by decide) 2 139 1 72 hm).mp h)⟩

theorem d13_original_center (a s d t : Rat) :
    center 3 (-2) a s d t = D13Descent.center a s d t := by
  unfold center D13Descent.center D13Descent.wRe D13Descent.wIm
  have nn : (nrm 3 (-2) : Rat) = 13 := by decide
  dsimp only
  rw [nn]
  have d26 : (2 : Rat)*13=26 := by decide +kernel
  rw [d26]
  congr 1 <;> apply congrArg (fun r : Rat => r/26) <;> grind only

theorem d13_original_products (a s d t : Rat) :
    pMinus 3 (-2) a s d t = D13Descent.pMinus a s d t ∧
    pPlus 3 (-2) a s d t = D13Descent.pPlus a s d t := by
  simp only [pMinus,pPlus,d13_original_center,D13Descent.pMinus,D13Descent.pPlus,
    D13Descent.center,D13Descent.product2]
  constructor <;> congr 1 <;> grind only

#print axioms norm65_positive
#print axioms proper_bad_prime
#print axioms second_axis_boundary
#print axioms imprimitive_boundary
#print axioms parity_boundary
#print axioms d13_original_products

end GaussianExtractControl
