import WeightedControls

open MovingOffset.WeightedClocks WeightedProfileControls

def main : IO Unit := do
  let direct := sumRange 24 raw
  let byRow := aggregateMass shared classWeight clocks
  let byProfile := sumRange 3 (fun p => profileMultiplicity shared classWeight label p * profile p)
  let repeated := sumRange 72 raw
  let noncoprimeDirect := sumRange 4 (addressWeight 1 unitWeight repeatedClocks)
  let noncoprimeProduct := aggregateMass 1 unitWeight repeatedClocks
  if (direct, byRow, byProfile, repeated, noncoprimeDirect, noncoprimeProduct) !=
      (72, 72, 72, 216, 2, 1) then
    throw (IO.userError "Weighted clock controls produced unexpected totals")
  IO.println s!"Coprime control, direct / by exact row / by profile = {direct} / {byRow} / {byProfile}"
  IO.println s!"Three complete blocks = {repeated}"
  IO.println s!"Noncoprime control, direct / marginal product = {noncoprimeDirect} / {noncoprimeProduct}"
