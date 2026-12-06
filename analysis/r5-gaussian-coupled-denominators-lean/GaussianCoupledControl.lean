import GaussianCoupled

namespace GaussianCoupledControl

open D13Descent (Integral Gaussian)
open GaussianExtract (nrm pMinus pPlus)
open GaussianCoupled

def a : Rat := 58/17
def d : Rat := 17/29
def t : Rat := 783/17
def goodS : Rat := 1060392/29
def badS : Rat := 1088986/29

private theorem gcd65Left : Int.gcd (nrm 8 1) 124752=1 := by decide +kernel
private theorem gcd65Right : Int.gcd (nrm 8 1) 27=1 := by decide +kernel

abbrev Chart (s : Rat) := Coupling ((nrm 8 1 : Rat)*a) t ((nrm 8 1 : Rat)*d) s

abbrev GoodOutputs (s : Rat) : Prop :=
  (pMinus 8 1 a s d t).integral ∧ (pPlus 8 1 a s d t).integral

theorem nontrivial_denominators :
    ((nrm 8 1 : Rat)*a).den=17 ∧ ((nrm 8 1 : Rat)*d).den=29 ∧
    goodS.den=29 ∧ t.den=17 ∧ ¬ 17 ∣ (65 : Nat) ∧ ¬ 29 ∣ (65 : Nat) := by
  decide +kernel

theorem products_and_norm_guards :
    a*goodS=(124752 : Int) ∧ d*t=(27 : Int) ∧
    Int.gcd (nrm 8 1) 124752=1 ∧ Int.gcd (nrm 8 1) 27=1 :=
  ⟨by decide +kernel,by decide +kernel,gcd65Left,gcd65Right⟩

private theorem cross : Integral (2*(a*d)) := ⟨4,by decide +kernel⟩

theorem positive_phase : GoodOutputs goodS := by
  apply (simultaneous_phase_test 8 1 (by decide) (by decide) (by decide)
    a goodS d t 1336967028 3351404 (by decide +kernel) (by decide +kernel)).mpr
  exact ⟨by decide +kernel,by decide +kernel,cross⟩

theorem actual_outputs :
    (pMinus 8 1 a goodS d t).re=(9961574 : Rat) ∧ (pMinus 8 1 a goodS d t).im=2556522 ∧
    (pPlus 8 1 a goodS d t).re=9961510 ∧ (pPlus 8 1 a goodS d t).im=2556774 := by
  decide +kernel

theorem positive_coupling : Chart goodS :=
  minus_forces_coupling 8 1 (by decide) a goodS d t
    ⟨124752,products_and_norm_guards.1.symm⟩
    ⟨27,products_and_norm_guards.2.1.symm⟩ positive_phase.1

theorem bad_coupling : Chart badS := by
  constructor
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · exact ⟨51301,by decide +kernel⟩
  · exact ⟨1410097181,by decide +kernel⟩
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel

theorem negative_phase :
    a*badS=(128116 : Int) ∧ Int.gcd (nrm 8 1) 128116=1 ∧ ¬ GoodOutputs badS := by
  refine ⟨by decide +kernel,by decide +kernel,?_⟩
  intro h
  have e := (simultaneous_phase_test 8 1 (by decide) (by decide) (by decide)
    a badS d t 1410045880 3442232 (by decide +kernel) (by decide +kernel)).mp h
  have bad : ¬ ((2*nrm 8 1^2) ∣ ((8 : Int)^2-1^2)*1410045880-2*8*1*3442232) :=
    by decide +kernel
  exact bad e.1

theorem norm_only_mutation : ¬ ((nrm 8 1 : Rat)*a).den ∣ (65 : Nat) := by
  rw [nontrivial_denominators.1]
  decide

theorem independent_trace_does_not_follow :
    ¬ Integral (2*(((nrm 8 1 : Rat)*a)^2+goodS^2)) := by
  intro h
  have f := (axis_trace_gate positive_coupling).mp h
  obtain ⟨n,hn⟩ := f.1
  have c := congrArg Rat.den hn
  rw [Rat.den_intCast,nontrivial_denominators.1] at c
  omega

#print axioms positive_phase
#print axioms positive_coupling
#print axioms bad_coupling
#print axioms negative_phase
#print axioms independent_trace_does_not_follow

end GaussianCoupledControl
