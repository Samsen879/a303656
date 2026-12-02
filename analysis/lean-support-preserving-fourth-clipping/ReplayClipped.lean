import ClippedControls

open ClippedFourth ClippedFourth.Controls

private def printRow (name : String) (values : Rat × Rat × Rat × Rat × Rat × Rat) : IO Unit := do
  let (a, d3, r4, y, fourth, tail) := values
  IO.println s!"{name} | {a} | {d3} | {r4} | {y} | {fourth} | {tail}"

def main : IO Unit := do
  let mixedRow := row mixed cap
  let uncappedRow := row mixed (5 / 2)
  let singleRow := row single cap
  let zeroRow := row zeros cap
  let half := R4 single + (1 / 2) * (cap * D3 single)
  let clipped := Y single cap ^ 4
  if mixedRow ≠ (2, 7 / 2, 87 / 8, 3 / 2, 129 / 8, 43 / 4) ||
      uncappedRow ≠ (2, 7 / 2, 87 / 8, 2, 157 / 8, 157 / 20) ||
      singleRow ≠ (3 / 2, 27 / 8, 0, 3 / 2, 81 / 16, 27 / 8) ||
      A single ^ 3 ≠ D3 single + R4 single / 1 ||
      zeroRow ≠ (0, 0, 0, 0, 0, 0) || half ≠ 81 / 32 || clipped ≠ 81 / 16 ||
      ¬ (half < clipped) then
    throw (IO.userError "Clipped fourth-moment replay failed")
  IO.println "Fixture | A | D3 | R4 | Y | fourth-moment bound | tail expression"
  printRow "Mixed at B=3/2" mixedRow
  printRow "Mixed at B=5/2" uncappedRow
  printRow "Singleton at the cap" singleRow
  printRow "Zeros" zeroRow
  IO.println s!"Half-coefficient countercontrol: {half} < {clipped}"
