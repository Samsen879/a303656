import NativePruningFixtures

open ConditioningSelection ConditionalBounds
open A303656.NativeOverlap NativeOverlapControls A303656.NativePruning

namespace A303656.NativePruning.Controls

set_option maxRecDepth 12000
set_option maxHeartbeats 0

def row7Wide : Entry := ⟨branch7,claim7⟩
def row1Wide : Entry := ⟨branch1,claim1⟩
def unionWide : Entry := ⟨parent,claimWide⟩

/-- A simultaneous assignment reaching the tie boundary of the accepted wide
certificate. The exact native union value is lower. -/
def possibleTie (e : Entry) : Rat := if e.index == 1 then value1 else value7

theorem wideEndpoint :
    (band .conditional unionWide).hi = (band .conditional row7Wide).lo ∧
      exactScore .conditional unionWide < exactScore .conditional row7Wide := by
  decide +kernel

theorem widePossibleTie :
    row7Wide.index ∈ winners .conditional wideClaims ∧
      unionWide.index ∈ winners .conditional wideClaims := by
  have poolEq : pool wideClaims = [row7Wide,row1Wide,unionWide] := rfl
  have enclosed : ∀ e ∈ pool wideClaims, (band .conditional e).Contains (possibleTie e) := by
    intro e mem
    rw [poolEq] at mem
    simp only [List.mem_cons, List.not_mem_nil, or_false] at mem
    rcases mem with rfl | rfl | rfl <;> unfold Interval.Contains <;> decide +kernel
  have bound : ∀ e ∈ pool wideClaims, possibleTie e ≤ value7 := by
    intro e mem
    rw [poolEq] at mem
    simp only [List.mem_cons, List.not_mem_nil, or_false] at mem
    rcases mem with rfl | rfl | rfl <;> decide +kernel
  have left : row7Wide ∈ pool wideClaims := by rw [poolEq]; exact List.mem_cons_self
  have right : unionWide ∈ pool wideClaims := by rw [poolEq]; simp
  exact ⟨keepPossible possibleTie enclosed left (fun e he => bound e he),
    keepPossible possibleTie enclosed right (fun e he => bound e he)⟩

def phaseSlice (r : Nat) : Branch Atom := restrict branch7 (fun a => a.phase == r)
def point (i : Nat) (v : Fraction) : Claim := ⟨i,v,v⟩
def slices := [phaseSlice 1, phaseSlice 2, phaseSlice 0]
def sliceClaims := [point 0 ⟨1,1⟩, point 1 ⟨1,1⟩, point 2 ⟨8737,2119936⟩]

/-- The typed native model supplies two distinct full-survival phases in row 7. -/
theorem actualPhaseTie :
    conditional model (phaseSlice 1) = 1 ∧ conditional model (phaseSlice 2) = 1 ∧
    conditional model (phaseSlice 0) = 8737/2119936 ∧
    (CertifiedPruning.prune Entry.eligible (band .conditional) (entries slices sliceClaims)).map
      Entry.index = [0,1] := by
  decide +kernel

theorem actualPhaseIntervalsCertified : AllBounds model 0 slices sliceClaims :=
  (checkAll_iff _ _ _ _).mp (by decide +kernel)

private theorem addressMod16 (u v : Nat) :
    ((original223.slope*(j₀+width*u)+(n₀+width*v)) % original223.modulus) % 16 = 15 := by
  change ((123*(0+1584*u)+(31+1584*v)) % 224) % 16 = 15
  rw [Nat.mod_mod_of_dvd _ (by decide : 16 ∣ 224)]
  have wide (t : Nat) : (1584*t)%16 = 0 :=
    Nat.mod_eq_zero_of_dvd ⟨99*t,Nat.mul_assoc 16 99 t⟩
  rw [Nat.zero_add, Nat.add_mod (123*(1584*u)) (31+1584*v) 16,
    Nat.mul_mod 123 (1584*u) 16, wide u, Nat.mul_zero, Nat.zero_mod,
    Nat.add_mod 31 (1584*v) 16, wide v]

theorem changedLabelWeights :
    project changedOriginal 1 = projected223 ∧
    ∀ c : Bool, ∀ v : Fin commonPeriod,
      originalWeight changedOriginal (selectedRow c) v.val =
        originalWeight original223 (selectedRow c) v.val := by
  refine ⟨originalLabelTamper.1,?_⟩
  intro c v
  let address := (original223.slope*(j₀+width*selectedRow c)+(n₀+width*v.val)) % original223.modulus
  have residue : address % 16 = 15 := addressMod16 (selectedRow c) v.val
  have not81 : address ≠ 81 := by intro h; rw [h] at residue; contradiction
  have not82 : address ≠ 82 := by intro h; rw [h] at residue; contradiction
  change (if ([31,82,143,193] : List Nat).contains address then oddWeight 223 else 0) =
    (if ([31,81,143,193] : List Nat).contains address then oddWeight 223 else 0)
  simp [not81, not82]

theorem rejectChangedIdentity (mode : Mode) (cert : String) :
    verify mode changedPayload cert = none := by
  have bad : exactSource changedPayload = false := by decide +kernel
  simp [verify, bad]

theorem rejectForged (mode : Mode) :
    verify mode upstreamPayload forgedText = none := by
  simp [verify, forgedBoundControl.2.2]

end A303656.NativePruning.Controls
