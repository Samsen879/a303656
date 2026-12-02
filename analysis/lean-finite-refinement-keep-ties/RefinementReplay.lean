import RefinementControls

open FiniteRefinement FiniteRefinement.Control

def main (args : List String) : IO UInt32 := do
  let path := args.headD "fixture.csv"
  let input ← IO.FS.readFile path
  if input.toList != pinnedCSV.toList then
    IO.eprintln "REJECT fixture"
    return 1
  let out := run jobs
  if out.remaining.map Job.answer != expected ||
      out.reveals != 5 || out.spent != 7 || out.discarded != 1 || unresolved jobs != 8 then
    IO.eprintln "REJECT refinement result"
    return 1
  if (prune boundary).map Job.answer != expected ||
      (boundary.filter (weakKeep boundary)).map Job.answer != [closedA.answer] ||
      !(run [Z]).remaining.isEmpty then
    IO.eprintln "REJECT tie or zero-eligible control"
    return 1
  IO.println "PASS exact maxima [10, 20], with scores 3/6 and 2/4"
  IO.println "PASS unresolved mass 8 = 7 revealed + 1 pruned, in 5 reveals"
  IO.println "PASS weak cutoff drops exact tie 20; strict cutoff preserves it"
  IO.println "PASS zero eligible mass produces no result"
  return 0
