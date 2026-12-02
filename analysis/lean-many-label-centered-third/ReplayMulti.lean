import MultiControls

open MultiLabel MultiLabel.Controls
open SignedSupport (moment support)

def main : IO Unit := do
  if ¬ (three.map (first rows) = [4 / 3, 4 / 3, 4 / 3] ∧
      three.map (second rows) = [23 / 6, 7 / 2, 8 / 3] ∧
      three.map (fun i => moment (cell rows i) 3) = [34 / 3, 10, 20 / 3] ∧
      centeredThird three rows = 13 / 24 ∧ fineThird three rows = 613 / 24 ∧
      moment (whole rows) 3 = 28 ∧ four.map (share zeroAtom) = [0, 0, 0, 0] ∧
      support (cell rows 3) = 0 ∧ first rows 3 = 0 ∧ second rows 3 = 0 ∧
      centeredThird four rows = centeredThird three rows ∧
      fineThird four rows = fineThird three rows) then
    throw (IO.userError "Many-component exact replay failed")
  IO.println s!"Positive component first moments {three.map (first rows)}."
  IO.println s!"Distinct second moments {three.map (second rows)}."
  IO.println s!"Centered gain {centeredThird three rows}, fine third bound {fineThird three rows}, actual third {moment (whole rows) 3}."
  IO.println s!"Appending a zero component preserves the gain {centeredThird four rows}."
  IO.println "The weight-3 zero atom gives zero share to every component."
