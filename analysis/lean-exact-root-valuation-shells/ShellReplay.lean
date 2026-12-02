import ShellControls

open MovingOffset.ValuationShells ValuationShellControls

def main : IO Unit := do
  let shellOne := countWindow 0 9 (exactPower row 3 1)
  let shellTwo := countWindow 0 9 (exactPower row 3 2)
  let cap := countWindow 0 9 (atLeast row 3 3)
  let capTruncated := countWindow 0 8 (atLeast row 3 3)
  let firstExtended := countWindow 0 10 (exactPower row 3 1)
  let firstWithoutLower := countWindow 1 8 (exactPower row 3 1)
  let firstShifted := countWindow 1 9 (exactPower row 3 1)
  let terminalValues := (row 8, alternateRow 8)
  if (shellOne, shellTwo, cap, capTruncated, firstExtended, firstWithoutLower, firstShifted, terminalValues) !=
      (6, 2, 1, 0, 7, 5, 6, (0, 27)) then
    throw (IO.userError "Unexpected finite shell count")
  IO.println s!"[0,9) shell 1 / shell 2 / cap = {shellOne} / {shellTwo} / {cap}"
  IO.println s!"[0,8) cap = {capTruncated}"
  IO.println s!"[0,10) / [1,9) / [1,10) shell 1 = {firstExtended} / {firstWithoutLower} / {firstShifted}"
  IO.println s!"Equal root data through cap, terminal values = {terminalValues}"
