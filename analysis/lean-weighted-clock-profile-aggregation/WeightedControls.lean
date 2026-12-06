import WeightedProfiles

open MovingOffset.WeightedClocks

namespace WeightedProfileControls

def shared : Nat := 4

def firstTable (r : Nat) : Nat :=
  if r / 4 = (r % 4) % 2 then r % 4 + 1 else 0

def secondTable (r : Nat) : Nat :=
  if r / 4 ≤ (r % 4) % 3 then 2 else 0

def firstClock : ClockProfile := ClockProfile.ofAbsolute shared 2 (by decide) firstTable

def secondClock : ClockProfile := ClockProfile.ofAbsolute shared 3 (by decide) secondTable

def clocks : List ClockProfile := [firstClock, secondClock]

def classWeight (a : Nat) : Nat :=
  if a % 2 = 0 then 2 else a

def label (a : Nat) : Nat :=
  if a = 0 then 0 else if a = 2 then 2 else 1

def profile (p : Nat) : Nat :=
  if p = 0 then 2 else if p = 1 then 8 else 18

-- This enumerator indexes absolute tables of periods 8 and 12 directly.
def raw (k : Nat) : Nat :=
  classWeight (k % 4) * (firstTable (k % 8) * secondTable (k % 12))

theorem coprime : clocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus) := by
  decide +kernel

theorem rawIdentified (k : Nat) : raw k = addressWeight shared classWeight clocks k := by
  simp only [raw, addressWeight, jointWeight, clocks, List.map_cons, List.map_nil,
    List.foldr_cons, List.foldr_nil, Nat.mul_one]
  change _ = classWeight (k % 4) *
    ((ClockProfile.ofAbsolute 4 2 (by decide) firstTable).weight (k % 4) ((k / 4) % 2) *
      (ClockProfile.ofAbsolute 4 3 (by decide) secondTable).weight (k % 4) ((k / 4) % 3))
  rw [ClockProfile.ofAbsolute_apply 4 2 k (by decide) (by decide) firstTable,
      ClockProfile.ofAbsolute_apply 4 3 k (by decide) (by decide) secondTable]

private theorem labelCertificate :
    ∀ a : Fin 4, label a.val < 3 ∧ profileMass clocks a.val = profile (label a.val) := by
  decide +kernel

theorem positiveControl :
    sumRange 24 raw = aggregateMass shared classWeight clocks ∧
    aggregateMass shared classWeight clocks = 72 ∧
    sumRange 3 (fun p => profileMultiplicity shared classWeight label p * profile p) = 72 ∧
    (List.range 3).map (profileMultiplicity shared classWeight label) = [2, 4, 2] := by
  have direct := weightedProfileAggregationFrom shared (by decide) classWeight clocks coprime raw
    (fun k _ => rawIdentified k)
  have grouped := weightedProfileAggregationGrouped shared (by decide) classWeight clocks coprime
    3 label profile (fun a ha => (labelCertificate ⟨a,ha⟩).1)
    (fun a ha => (labelCertificate ⟨a,ha⟩).2)
  have h72 : aggregateMass shared classWeight clocks = 72 := by decide +kernel
  exact ⟨direct, h72, grouped.symm.trans
    ((weightedProfileAggregation shared (by decide) classWeight clocks coprime).trans h72),
    by decide +kernel⟩

theorem threeBlocksControl : sumRange 72 raw = 216 := by
  have h := weightedCompleteBlocks shared (by decide) classWeight clocks coprime 3
  change sumRange 72 (addressWeight shared classWeight clocks) = _ at h
  rw [show aggregateMass shared classWeight clocks = 72 from positiveControl.2.1] at h
  exact (sumRange_congr (fun k _ => rawIdentified k)).trans h

def evenClock : ClockProfile := ⟨2, by decide, fun _ b => if b = 0 then 1 else 0⟩

def repeatedClocks : List ClockProfile := [evenClock, evenClock]

def unitWeight (_ : Nat) : Nat := 1

/-- Both noncoprime clocks read the same digit. Their "even" gates agree
on the entire window and so the marginal-product mass is wrong. -/
theorem noncoprimeCounterexample :
    ¬ repeatedClocks.Pairwise (fun c d => Nat.Coprime c.modulus d.modulus) ∧
    sumRange 4 (addressWeight 1 unitWeight repeatedClocks) = 2 ∧
    aggregateMass 1 unitWeight repeatedClocks = 1 ∧
    sumRange 4 (addressWeight 1 unitWeight repeatedClocks) ≠
      aggregateMass 1 unitWeight repeatedClocks := by
  decide +kernel

end WeightedProfileControls

#print axioms MovingOffset.WeightedClocks.sumRange_affine
#print axioms MovingOffset.WeightedClocks.sharedQuotientResidue
#print axioms MovingOffset.WeightedClocks.rowMass
#print axioms MovingOffset.WeightedClocks.weightedProfileAggregation
#print axioms MovingOffset.WeightedClocks.weightedProfileAggregationFrom
#print axioms MovingOffset.WeightedClocks.weightedProfileAggregationGrouped
#print axioms MovingOffset.WeightedClocks.weightedCompleteBlocks
#print axioms WeightedProfileControls.positiveControl
#print axioms WeightedProfileControls.threeBlocksControl
#print axioms WeightedProfileControls.noncoprimeCounterexample
