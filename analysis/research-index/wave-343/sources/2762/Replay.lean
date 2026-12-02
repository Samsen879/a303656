import Controls

open EvenNorm EvenNorm.Controls

def main : IO UInt32 := do
  let h := halfRows.map view
  let w := wholeRows.map view
  if h != [(1,2,0,0),(3,0,0,0),(0,0,2,3)] ||
     w != [(1,2,0,0),(3,0,0,0),(0,0,1,5)] ||
     squareSum evenProfile != 469 || evenProfile != halfProfile ||
     indices.map (2*·) != directEvenPhysical then
    IO.eprintln "REJECT finite transfer"
    return 1
  IO.println "PASS m=14 to n=28 with two separately labelled zero-norm pairs"
  IO.println "PASS X=107/4 maps 13 even addresses to m=14..26 with squared-count sum 469"
  return 0
