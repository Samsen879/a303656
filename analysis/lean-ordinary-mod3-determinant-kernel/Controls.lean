import Residues

namespace Mod3Twist.Controls

def profile (H s : Int) : List Nat := digits.map (classCount H s)

theorem ordinaryExamples :
    profile 1 2 = [16,4,4] ∧ profile 1 4 = [4,4,16] ∧ profile (-1) 0 = [4,4,16] := by
  decide +kernel

/-- The naive shortcut extends the two-small-class formula to singular H. -/
def naive (H s j : Int) : Nat :=
  if j%3≠s%3 ∧ j%3≠(lowerShift s H)%3 then 16 else 4

theorem singularCounterexample :
    lowerShift 2 3 = 8 ∧ profile 3 2 = [16,16,1] ∧
      classCount 3 2 2 = 1 ∧ naive 3 2 2 = 4 ∧ classCount 3 2 2 ≠ naive 3 2 2 := by
  decide +kernel

def identityEndpoint : Gap 1 := ⟨⟨⟨1,1⟩,zeroVec⟩,by decide⟩

def swapEndpoint : Gap 1 := ⟨⟨⟨1,-1⟩,zeroVec⟩,by decide⟩

theorem endpointsInBothParityClasses :
    let f := (forward (by decide) identityEndpoint).val
    let g := (forward (by decide) swapEndpoint).val
    point 2 identityEndpoint = 4 ∧ point 2 swapEndpoint = 4 ∧
      f = ⟨1,0,0,1⟩ ∧ g = ⟨0,1,-1,0⟩ ∧ f.frob = 2 ∧ g.frob = 2 := by
  decide +kernel

theorem evenGapOutside :
    let p : SignedPair := ⟨⟨0,2⟩,zeroVec⟩
    p.gap = 4 ∧ ¬ p.sumDiff.toMatrix.parity := by
  decide +kernel

def windowPoints : List (Gap 1) :=
  [⟨⟨⟨0,2⟩,⟨1,1⟩⟩,by decide⟩,⟨⟨⟨1,3⟩,⟨2,2⟩⟩,by decide⟩,
   ⟨⟨⟨0,6⟩,⟨3,5⟩⟩,by decide⟩]

def physicalCheck (p : Gap 1) : Bool :=
  decide (123 < 4*point 26 p ∧ 4*point 26 p ≤ 246)

def matrixCheck (p : Gap 1) : Bool :=
  let m := (forward (by decide) p).val
  decide (radiusNumerator 26 1 123 4 < 4*m.frob ∧ 4*m.frob ≤ radiusNumerator 26 1 246 4)

theorem fractionalEndpoints :
    windowPoints.map (point 26) = [30,36,62] ∧
      windowPoints.map physicalCheck = [false,true,false] ∧
      windowPoints.map matrixCheck = windowPoints.map physicalCheck := by
  decide +kernel

theorem clippedCrossesLower :
    radiusNumerator 26 1 107 4-2*(4*1) = -10 ∧
      max 0 (radiusNumerator 26 1 214 4-2*(4*1)) -
        max 0 (radiusNumerator 26 1 107 4-2*(4*1)) = 204 ∧
      max 0 (214-4*lowerShift 26 1)-max 0 (107-4*lowerShift 26 1) = 102 := by
  decide +kernel

end Mod3Twist.Controls
