import NativePruning

open ConditioningSelection ConditionalBounds
open A303656.NativeOverlap NativeOverlapControls A303656.NativePruning

namespace A303656.NativePruning.Controls

set_option maxRecDepth 12000
set_option maxHeartbeats 0

def claim7 : Claim := ⟨0,⟨12728353,14839552⟩,⟨12728353,14839552⟩⟩
def claim1 : Claim := ⟨1,⟨224397,264992⟩,⟨224397,264992⟩⟩
def claimUnion : Claim := ⟨2,⟨25294585,29679104⟩,⟨25294585,29679104⟩⟩
def exactClaims := [claim7,claim1,claimUnion]

def wideText : String :=
  "0:12728353/14839552:12728353/14839552\n1:224397/264992:224397/264992\n2:25294585/29679104:12728353/14839552\n"
def claimWide := {claimUnion with upper := claim7.upper}
def wideClaims := [claim7,claim1,claimWide]

theorem parseControls :
    parseCertificate validText = some exactClaims ∧ parseCertificate wideText = some wideClaims := by
  decide +kernel

def table : List (Nat × Rat × Rat × Rat × Rat) :=
  (pool exactClaims).map (fun e =>
    (e.index,model.mass e.branch.eligible,model.mass e.branch.survives,
      exactScore .conditional e,exactScore .gross e))

private theorem exactMass (b : Branch Atom) (positive : 0 < model.mass b.eligible) :
    model.mass b.survives = conditional model b * model.mass b.eligible :=
  (Rat.div_mul_cancel (Rat.ne_of_gt positive)).symm

theorem nativeTable :
    table = [(0,7,12728353/2119936,12728353/14839552,12728353/29679104),
      (1,7,224397/37856,224397/264992,224397/529984),
      (2,14,25294585/2119936,25294585/29679104,25294585/29679104)] := by
  obtain ⟨hp,h7,h1⟩ := nativeBranchUnionMass
  have p7 : 0 < model.mass branch7.eligible := by rw [h7]; decide
  have p1 : 0 < model.mass branch1.eligible := by rw [h1]; decide
  change [(0,model.mass branch7.eligible,model.mass branch7.survives,
      conditional model branch7,model.mass branch7.survives / grossMass),
    (1,model.mass branch1.eligible,model.mass branch1.survives,
      conditional model branch1,model.mass branch1.survives / grossMass),
    (2,model.mass parent.eligible,model.mass parent.survives,
      conditional model parent,model.mass parent.survives / grossMass)] = _
  unfold grossMass
  rw [exactMass branch7 p7, exactMass branch1 p1, exactMass parent grossMass_pos,
    nativeBranchValues.1, nativeBranchValues.2.1, nativeUnionByRecombination, h7, h1, hp]
  decide +kernel

private theorem wideValid : verifyNative upstreamPayload wideText = true := by
  have ⟨_,nn,cs,hparse,valid⟩ := verifyNative_sound _ _ validBoundControl
  rw [parseControls.1] at hparse
  cases hparse
  have old := valid.2.2.2.2.2.1
  have wide : AllBounds model 0 branches wideClaims := by
    refine ⟨rfl,valid.2.1,rfl,valid.2.2.2.1,rfl,⟨old.1,by decide,old.2.2.1,old.2.2.2.1,?_⟩,trivial⟩
    rw [nativeUnionByRecombination]
    decide +kernel
  have bind : modelMatches upstreamPayload = true := beq_iff_eq.mpr exportIdentity
  have h := (verifyCertificate_iff model branches wideText).mpr ⟨nn,wideClaims,parseControls.2,wide⟩
  simp [verifyNative, bind, h]

theorem exactControls :
    verify .conditional upstreamPayload validText = some [0] ∧
    verify .gross upstreamPayload validText = some [2] := by
  simp only [verify, exactSource, beq_self_eq_true, validBoundControl, Bool.not_true,
    Bool.or_self, Bool.false_eq_true, ↓reduceIte, parseControls.1, Option.pure_def]
  decide +kernel

theorem wideControl :
    verify .conditional upstreamPayload wideText = some [0,2] ∧
    verify .gross upstreamPayload wideText = some [2] := by
  simp only [verify, exactSource, beq_self_eq_true, wideValid, Bool.not_true,
    Bool.or_self, Bool.false_eq_true, ↓reduceIte, parseControls.2, Option.pure_def]
  decide +kernel

end A303656.NativePruning.Controls
