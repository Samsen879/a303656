import NativeData

namespace NativeD13Sign17

set_option maxRecDepth 5000

/-- Every step accepts exactly one child in the specified signed root branch. -/
def liftRoot (target height root : Nat) : Option Nat :=
  (List.range' 1 (height-1)).foldl (fun state level => state.bind fun r =>
    let p := 3^level
    match (List.range 3 |>.map (fun digit => r + digit*p) |>.filter
      (fun child => child*child % (3*p) == target % (3*p))) with
    | [child] => some child
    | _ => none) (some root)

theorem signed_lift :
    phase = 10 ∧ signClass = 17 ∧ phaseMod = 3^(2*phase+1) ∧ stepU = 32*phaseMod ∧
    (phaseSlope*phaseSlope*phaseTarget + 3^(2*phase)) % phaseMod = phaseSigma ∧
    liftRoot phaseTarget (2*phase+1) (signClass%3) = some phaseRoot ∧
    eClass % phaseMod = phaseRoot ∧ eClass % 96 = signClass ∧
    (uClass*factorE) % stepU = eClass ∧ firstU % stepU = uClass := by
  decide +kernel

def physicalE (i : Nat) : Nat := factorE*(firstU + stepU*i)

def rightPhase (e : Nat) : Bool :=
  let t := (phaseSlope * (e % phaseMod)) % phaseMod
  (e % 96 == signClass) && ((phaseSigma + phaseMod - t*t % phaseMod) % phaseMod == 3^(2*phase))

/-- Test completeness at both ends, and the signed residue of both admitted endpoints. -/
def checkEndpoints (first count : Nat) : Bool :=
  let last := first + stepU*(count-1)
  decide (stepU ≤ first ∧ 0 < count ∧ factorE*(first-stepU) < lowE ∧
    lowE ≤ factorE*first ∧ factorE*last ≤ highE ∧ highE < factorE*(last+stepU)) &&
    rightPhase (factorE*first) && rightPhase (factorE*last)

theorem endpoints_accepted : checkEndpoints firstU nativeSize = true := by
  decide +kernel

theorem endpoints_exact :
    factorE*(firstU-stepU) = expectedPrevE ∧ physicalE 0 = expectedFirstE ∧
    physicalE (nativeSize-1) = expectedLastE ∧ physicalE nativeSize = expectedNextE ∧
    (nativeSize+clipWidth-1)/clipWidth = expectedClips ∧ expectedClips = 16001 := by
  decide +kernel

private theorem physical_residue (m i : Nat) (h : m ∣ factorE*stepU) :
    physicalE i % m = physicalE 0 % m := by
  obtain ⟨d, hStride⟩ := h
  simp only [physicalE, Nat.mul_add, Nat.mul_zero, Nat.add_zero]
  rw [← Nat.mul_assoc, hStride, Nat.mul_assoc, Nat.add_mul_mod_self_left]

theorem signed_phase_at_index (i : Nat) : rightPhase (physicalE i) = true := by
  have h96 : 96 ∣ factorE*stepU := by decide +kernel
  have hPhase : phaseMod ∣ factorE*stepU := by decide +kernel
  have hFirst : rightPhase (physicalE 0) = true := by decide +kernel
  simpa only [rightPhase, physical_residue _ i h96, physical_residue _ i hPhase] using hFirst

theorem signed_index_in_window (i : Nat) (hi : i < nativeSize) :
    lowE ≤ physicalE i ∧ physicalE i ≤ highE ∧ rightPhase (physicalE i) = true := by
  have hLower : lowE ≤ factorE*firstU := by decide +kernel
  have hUpper : physicalE (nativeSize-1) ≤ highE := by decide +kernel
  have hLast : i ≤ nativeSize-1 := by omega
  exact ⟨Nat.le_trans hLower (Nat.mul_le_mul_left _ (Nat.le_add_right _ _)),
    Nat.le_trans (Nat.mul_le_mul_left _ (Nat.add_le_add_left (Nat.mul_le_mul_left _ hLast) _)) hUpper,
    signed_phase_at_index i⟩

/-- Mutate the first endpoint inward one whole stride and preserve the last and the sign. -/
theorem shifted_first_rejected :
    rightPhase (physicalE 1) = true ∧
    factorE*(firstU+stepU + stepU*(nativeSize-2)) = expectedLastE ∧
    checkEndpoints (firstU+stepU) (nativeSize-1) = false := by
  decide +kernel

end NativeD13Sign17
