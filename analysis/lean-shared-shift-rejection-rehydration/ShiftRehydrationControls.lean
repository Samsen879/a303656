import ShiftRehydration

namespace ShiftRehydrationControls

open A303656Menu A303656Sparse ShiftRehydration

def left28 : Label := (1,2)
def right28 : Label := (3,0)
def shift2 : Label := (0,0)

def leftReason : Assignment := ⟨left28,3,1⟩
def rightReason : Assignment := ⟨right28,3,1⟩
def wrongDepth : Assignment := ⟨left28,3,3⟩

/-- At n=31 an invalid candidate is filtered before deduplication. One
    remaining numerical proof reissues distinct exact labels in input order. -/
theorem shift28_sharing :
    shift left28=28 ∧ shift right28=28 ∧ left28≠right28 ∧
    signedResidual 31 left28=3 ∧
    certifiedTable 31 [wrongDepth,leftReason,rightReason]=[leftReason] ∧
    rehydrate 31 [left28,right28,left28] [wrongDepth,leftReason,rightReason]=
      [(left28,some leftReason),(right28,some rightReason),(left28,some leftReason)] ∧
    verify 31 right28 leftReason=false ∧ verify 31 right28 rightReason=true := by decide

/-- The certified pair does not cover n=31. The uncovered shift-2 label
    actually represents that target, and remains after sparse pruning. -/
theorem mixed_31 :
    batch 31 [left28,right28] [leftReason]=true ∧
    coverageCheck 31 [left28,right28]=false ∧
    fullVerdict 31 [left28,right28] [leftReason]=false ∧
    rehydrate 31 [left28,right28,shift2] [leftReason]=
      [(left28,some leftReason),(right28,some rightReason),(shift2,none)] ∧
    keepUncertified 31 [left28,right28,shift2]
      (hydratedAssignments 31 [left28,right28,shift2] [leftReason])=[shift2] ∧
    Represents 31 := by
  exact ⟨by decide,by decide,by decide,by decide,by decide,⟨2,5,0,0,by decide⟩⟩

theorem zero_and_negative :
    signedResidual 28 left28=0 ∧ signedResidual 28 right28=0 ∧
    rehydrate 28 [left28,right28] [leftReason]=[(left28,none),(right28,none)] ∧
    rowPass 28 left28=true ∧ rowPass 28 right28=true ∧
    signedResidual 25 right28= -3 ∧ rehydrate 25 [right28] [leftReason]=[(right28,none)] := by decide

/-- Target 1 has an empty legal menu. It is outside the conjecture's n>1
    range and serves as a complete-coverage negative control. -/
theorem complete_empty_control :
    Covers 1 [] ∧ fullVerdict 1 [] []=true ∧ ¬ Represents 1 := by
  have hc : Covers 1 [] := by
    intro cd h
    change 3^cd.1+5^cd.2≤1 at h
    have h3 : 0<3^cd.1 := Nat.pow_pos (by decide)
    have h5 : 0<5^cd.2 := Nat.pow_pos (by decide)
    omega
  exact ⟨hc,by decide,with_coverage_rejects (offered:=[]) hc (by decide)⟩

/-- At the published #3532 seed, shift 2 is rejected and both genuine
    positive shift-28 labels remain under the same numerical table. -/
theorem native_positive_704 :
    keepUncertified 704 [shift2,left28,right28]
      (hydratedAssignments 704 [shift2,left28,right28] [⟨shift2,3,3⟩,leftReason])=
      [left28,right28] ∧
    (704:Nat)=10*10+24*24+shift left28 ∧
    (704:Nat)=10*10+24*24+shift right28 := by decide

end ShiftRehydrationControls

#print axioms ShiftRehydrationControls.shift28_sharing
#print axioms ShiftRehydrationControls.mixed_31
#print axioms ShiftRehydrationControls.zero_and_negative
#print axioms ShiftRehydrationControls.complete_empty_control
#print axioms ShiftRehydrationControls.native_positive_704
