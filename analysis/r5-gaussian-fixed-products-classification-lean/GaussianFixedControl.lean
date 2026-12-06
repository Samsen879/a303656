import GaussianFixed

namespace GaussianFixedControl

open GaussianFixed
open GaussianExtract (pMinus pPlus nrm)

theorem good_slot : Slots 13 52 9 1 5 26 39 2 3 := by
  constructor <;> decide +kernel

theorem good_phase : oriented 3 (-2) 1 5 26 39 2 3 :=
  ⟨114253,61,by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel⟩

theorem good_outputs :
    (pMinus 3 (-2) 130 (2/5) (3/5) 15).integral ∧
    (pPlus 3 (-2) 130 (2/5) (3/5) 15).integral := by
  have ea : (130 : Rat)=firstA 1 5 26 := by decide +kernel
  have es : (2/5 : Rat)=secondA 1 5 2 := by decide +kernel
  have ed : (3/5 : Rat)=firstS 13 1 5 39 := by decide +kernel
  have et : (15 : Rat)=secondS 1 5 3 := by decide +kernel
  rw [ea,es,ed,et]
  have norm : nrm 3 (-2)=13 := by decide
  have slot : Slots (nrm 3 (-2)) 52 9 1 5 26 39 2 3 := by rw [norm]; exact good_slot
  have out := (slots_output_iff 3 (-2) 52 9 1 5 26 39 2 3 (by decide) (by decide) (by decide)
    slot).mpr good_phase
  rw [norm] at out
  exact out

theorem good_exact :
    (pMinus 3 (-2) 130 (2/5) (3/5) 15).re= -43188 ∧
    (pMinus 3 (-2) 130 (2/5) (3/5) 15).im=101016 ∧
    (pPlus 3 (-2) 130 (2/5) (3/5) 15).re= -41316 ∧
    (pPlus 3 (-2) 130 (2/5) (3/5) 15).im=101796 := by decide +kernel

theorem bad_slot : Slots 13 52 9 1 5 13 3 4 39 := by
  constructor <;> decide +kernel

theorem bad_phase : ¬ oriented 3 (-2) 1 5 13 3 4 39 := by
  rintro ⟨L,R,hL,hR,p,_⟩
  change (169 : Int)^2+39^2=1^2*L at hL
  change (3 : Int)^2+4^2=5^2*R at hR
  have l : L=30082 := by omega
  have r : R=1 := by omega
  subst L
  subst R
  have e : ¬ (338 : Int) ∣ -3768669 := by decide +kernel
  exact e p

theorem bad_products_and_outputs :
    ((65 : Rat)*(4/5) = 52) ∧ ((3/65 : Rat)*195 = 9) ∧
    ¬ ((pMinus 3 (-2) 65 (4/5) (3/65) 195).integral ∧
      (pPlus 3 (-2) 65 (4/5) (3/65) 195).integral) := by
  refine ⟨by decide +kernel,by decide +kernel,?_⟩
  have ea : (65 : Rat)=firstA 1 5 13 := by decide +kernel
  have es : (4/5 : Rat)=secondA 1 5 4 := by decide +kernel
  have ed : (3/65 : Rat)=firstS 13 1 5 3 := by decide +kernel
  have et : (195 : Rat)=secondS 1 5 39 := by decide +kernel
  rw [ed,ea,es,et]
  have norm : nrm 3 (-2)=13 := by decide
  have slot : Slots (nrm 3 (-2)) 52 9 1 5 13 3 4 39 := by rw [norm]; exact bad_slot
  have test := slots_output_iff 3 (-2) 52 9 1 5 13 3 4 39 (by decide) (by decide) (by decide) slot
  rw [norm] at test
  exact fun h => bad_phase (test.mp h)

-- Exactly the winning integer allocation, but with E=1. Even the parity
-- of the original four factors is now correct. The orientation still fails.
theorem same_allocation_slot : Slots 13 52 9 1 1 26 39 2 3 := by
  constructor <;> decide +kernel

theorem same_allocation_rejected : ¬ oriented 3 (-2) 1 1 26 39 2 3 := by
  rintro ⟨L,R,hL,hR,p,_⟩
  change (338 : Int)^2+3^2=1^2*L at hL
  change (39 : Int)^2+2^2=1^2*R at hR
  have l : L=114253 := by omega
  have r : R=1525 := by omega
  subst L
  subst R
  have e : ¬ (338 : Int) ∣ -879864 := by decide +kernel
  exact e p

#print axioms same_allocation_rejected
#print axioms good_outputs
#print axioms good_exact
#print axioms bad_products_and_outputs

end GaussianFixedControl
