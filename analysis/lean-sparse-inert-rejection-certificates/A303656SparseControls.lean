import A303656Sparse

namespace A303656SparseControls

open A303656Menu A303656Sparse

def left28 : Assignment := ⟨(1,2),3,1⟩
def right28 : Assignment := ⟨(3,0),3,1⟩

/-- Two equal shifts are still two separately keyed certificate rows. -/
theorem equal_shift_separate_labels :
    shift (1,2)=28 ∧ shift (3,0)=28 ∧
    findReason 31 (1,2) [left28]=some left28 ∧
    findReason 31 (3,0) [left28]=none ∧
    verifyRows 31 [(1,2),(3,0)] [left28]=false ∧
    verifyRows 31 [(1,2),(3,0)] [left28,right28]=true := by decide

theorem zero_and_negative_controls :
    signedResidual 28 (1,2)=0 ∧ signedResidual 28 (3,0)=0 ∧
    verify 28 (1,2) left28=false ∧ verify 28 (3,0) right28=false ∧
    rowPass 28 (1,2)=true ∧ rowPass 28 (3,0)=true ∧
    signedResidual 25 (1,2)= -3 ∧ verify 25 (1,2) left28=false := by decide

/-- An ordinary prime greater than 3 is admitted. An even, wrong or composite
    valuation certificate fails its own exact check. -/
theorem adverse_assignments :
    verify 87 (1,2) ⟨(1,2),59,1⟩=true ∧
    verify 37 (1,2) left28=false ∧
    verify 37 (1,2) ⟨(1,2),3,2⟩=false ∧
    verify 43 (1,2) ⟨(1,2),15,1⟩=false := by decide

def nativeRows : List Label := [(0,0),(1,2),(3,0)]
def nativeClaims : List Assignment := [⟨(0,0),3,3⟩,left28,right28]

/-- The #3532 7/42-layer seed at (u,v)=(10,4) has the original positive
    representation (10,24) at each shift-28 label. A sound rejection of
    shift 2 at that same target leaves both positive rows available. -/
theorem native_seed_unaffected :
    (704:Nat)=4+7*10^2 ∧ (704:Nat)=32+42*4^2 ∧
    (704:Nat)=10*10+24*24+shift (1,2) ∧ (704:Nat)=10*10+24*24+shift (3,0) ∧
    signedResidual 704 (0,0)=27*26 ∧
    verify 704 (0,0) ⟨(0,0),3,3⟩=true ∧
    keepUncertified 704 nativeRows nativeClaims=[(1,2),(3,0)] ∧
    checkRows 704 (keepUncertified 704 nativeRows nativeClaims)=true := by
  refine ⟨by decide,by decide,by decide,by decide,by decide,by decide,by decide,?_⟩
  have h : checkRows 704 nativeRows=true :=
    (checkRows_correct _ _).mpr ⟨(1,2),by decide,10,24,by decide⟩
  exact (keepUncertified_preserves 704 nativeRows nativeClaims).trans h

end A303656SparseControls

#print axioms A303656SparseControls.equal_shift_separate_labels
#print axioms A303656SparseControls.zero_and_negative_controls
#print axioms A303656SparseControls.adverse_assignments
#print axioms A303656SparseControls.native_seed_unaffected
