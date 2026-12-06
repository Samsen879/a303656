import NativeOverlap

open ConditionalBounds A303656.NativeOverlap

namespace NativeOverlapControls

def upstreamPayload : String := "head a962fdba303747689836ced0a79daef45cc52710\ncell 1584 0 31\nrows 7 1\noriginal 223 224 123 31 81 143 193\nprojected 223 14 11 0:223/224 7:223/224\noriginal 727 728 318 31 333 395 697\nprojected 727 91 45 0:727/728\nreduced 223 7 4 0:223/224\nreduced 727 7 3 0:727/9464\n"
def validText : String := "0:12728353/14839552:12728353/14839552\n1:224397/264992:224397/264992\n2:25294585/29679104:25294585/29679104\n"
def forgedText : String := "0:0/1:12728352/14839552\n1:224397/264992:224397/264992\n2:25294585/29679104:25294585/29679104\n"
def changedOriginal : OriginalClock := {original223 with labels := [31,82,143,193]}
def changedPayload : String := "head a962fdba303747689836ced0a79daef45cc52710\ncell 1584 0 31\nrows 7 1\noriginal 223 224 123 31 82 143 193\nprojected 223 14 11 0:223/224 7:223/224\noriginal 727 728 318 31 333 395 697\nprojected 727 91 45 0:727/728\nreduced 223 7 4 0:223/224\nreduced 727 7 3 0:727/9464\n"

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem exportIdentity : words upstreamPayload = pinnedWords := by
  decide +kernel

theorem originalLabelTamper :
    project changedOriginal 1 = projected223 ∧
    modelMatches changedPayload = false ∧ verifyNative changedPayload validText = false := by
  decide +kernel

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem validBoundControl : verifyNative upstreamPayload validText = true := by
  have bind : modelMatches upstreamPayload = true := beq_iff_eq.mpr exportIdentity
  have bounds : verifyCertificate model branches validText = true := by decide +kernel
  simp only [verifyNative, bind, bounds, Bool.and_self]

set_option maxRecDepth 12000 in
set_option maxHeartbeats 0 in
theorem forgedBoundControl :
    parseCertificate forgedText =
      some [⟨0,⟨0,1⟩,⟨12728352,14839552⟩⟩,
            ⟨1,⟨224397,264992⟩,⟨224397,264992⟩⟩,
            ⟨2,⟨25294585,29679104⟩,⟨25294585,29679104⟩⟩] ∧
    (12728352/14839552 : Rat) < conditional model branch7 ∧
    verifyNative upstreamPayload forgedText = false := by
  have h : verifyCertificate model branches forgedText = false := by decide +kernel
  exact ⟨by decide +kernel, by decide +kernel, by simp [verifyNative, h]⟩

def nested : BoundTree Atom :=
  .fork rowPick
    (.fork (fun a => a.phase==0) (.leaf (8737/2119936) (8737/2119936)) (.leaf 1 1))
    (.leaf (224397/264992) (224397/264992))

theorem nestedValid : nested.Valid model parent := by
  simp only [nested, BoundTree.Valid]
  decide +kernel

theorem nestedRecombinationControl : unionValue ≤ conditional model parent ∧
    conditional model parent ≤ unionValue := by
  have checked := nested.recombineBounds model parent nestedValid
  have low : (nested.totals model parent).1 / model.mass parent.eligible = unionValue := by
    decide +kernel
  have high : (nested.totals model parent).2 / model.mass parent.eligible = unionValue := by
    decide +kernel
  rw [low,high] at checked
  exact checked

end NativeOverlapControls

#print axioms ConditionalBounds.verifyCertificate_sound
#print axioms ConditionalBounds.splitEligible
#print axioms ConditionalBounds.splitSurviving
#print axioms ConditionalBounds.conditionalRecombine
#print axioms ConditionalBounds.BoundTree.recombineBounds
#print axioms A303656.NativeOverlap.literalProjection
#print axioms A303656.NativeOverlap.literalReduction
#print axioms A303656.NativeOverlap.projectionOnNativeBlock
#print axioms A303656.NativeOverlap.reductionOnEachPhase
#print axioms A303656.NativeOverlap.branchUnion
#print axioms A303656.NativeOverlap.rowMembership
#print axioms A303656.NativeOverlap.sourceAgreement
#print axioms A303656.NativeOverlap.nativeBranchValues
#print axioms A303656.NativeOverlap.nativeUnionByRecombination
#print axioms A303656.NativeOverlap.nativeUnionExclusion
#print axioms A303656.NativeOverlap.verifyNative_sound
#print axioms NativeOverlapControls.exportIdentity
#print axioms NativeOverlapControls.originalLabelTamper
#print axioms NativeOverlapControls.validBoundControl
#print axioms NativeOverlapControls.forgedBoundControl
#print axioms NativeOverlapControls.nestedRecombinationControl
