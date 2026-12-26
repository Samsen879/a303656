-- Run at the Lake root with lake env lean code/ModelEval.lean
import A303656lean.ModelExample

open AC AC.Local AC.Small

/-- Unnormalised norm tables and the exact eventual terms, exponent zero included. -/
def inspectPower (p k : ℕ) [NeZero p] : IO Unit := do
  let zs := (List.range (p^k)).map fun a => number (a : ZMod (p^k))
  IO.println s!"B {p} {k} {zs}"
  for b in [3, 5] do
    let us := (List.range 56).map fun x => (term p k b x).val
    IO.println s!"T {b} {us}"

def inspectProfiles : IO Unit := do
  for k in List.range 7 do inspectPower 2 k
  for k in List.range 5 do inspectPower 3 k
  for k in [1,2] do
    inspectPower 5 k
  for k in [1,2] do
    inspectPower 7 k
  inspectPower 19 1
  for x in List.range 4 do
    for y in List.range 2 do
      let vs := (List.range 120).map fun a => tab120 a x y
      IO.println s!"S {x} {y} {vs}"
  IO.println s!"F {(List.range 120).map (fun a => num120 a)}"

#eval inspectProfiles
