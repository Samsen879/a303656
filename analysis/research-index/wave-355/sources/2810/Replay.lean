import Controls

open LabelFourth LabelFourth.Fixture

def main : IO Unit := do
  let original := direct labels shift weight
  let byShift := grouped labels shift weight
  if original ≠ expected || byShift ≠ expected || byShift.total ≠ 20736 ||
      g 28 ≠ 5 || repeated28 ≠ 1200 || repeated8 ≠ 960 || orderedTwoPairs ≠ 7308 then
    throw (IO.userError "Fourth-power replay failed")
  IO.println s!"(4), (3,1), (2,2), (2,1,1), (1,1,1,1) = {repr byShift}"
  IO.println s!"Total = {byShift.total}. Two shift-28 labels contribute weight {g 28}."
  IO.println s!"Selected (2,1,1) count with repeated 28 = {repeated28}, repeated 8 = {repeated8}."
  IO.println s!"(2,2) count = {byShift.twoPairs}. Erroneous ordered-pair count = {orderedTwoPairs}."
