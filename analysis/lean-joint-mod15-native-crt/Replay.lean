import Controls

open JointCRT JointCRT.Controls

def main : IO Unit := do
  let direct := matrices 15
  let counts := [direct.length,
    (direct.filter (jointFiber .even 0 0 0 onlyZero nonzero)).length,
    (direct.filter (jointFiber .odd 0 5 5 nonzero onlyZero)).length,
    (direct.filter (jointFiber .even 0 0 0 nonzero nonzero)).length]
  unless counts == [50625,80,16,0] do
    throw (IO.userError s!"unexpected direct residue counts {counts}")
  let primitiveCounts := (List.finRange 15).map (fun d =>
    (direct.filter (fun m => primitive (reduce3 d) (splitMatrix m).1 &&
      primitive (reduce5 d) (splitMatrix m).2)).length)
  unless primitiveCounts == List.replicate 15 2880 do
    throw (IO.userError s!"unexpected direct primitive counts {primitiveCounts}")
  IO.println "PASS direct mod-15 enumeration of 50625 matrices"
  IO.println "PASS native filtered fibers 80, 16, 0"
  IO.println "PASS 2880 matrices with locally nonzero top rows at each fixed determinant"
