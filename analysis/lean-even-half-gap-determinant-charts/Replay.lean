import Controls

open EvenHalfGap EvenHalfGap.Controls

def main : IO UInt32 := do
  if signed19.length != 64 ||
      signed19.countP (fun p => decide p.sumDiff.even) != 32 ||
      signed19.countP (fun p => decide p.sumDiff.odd) != 32 ||
      (oddForward at19Odd).val != ⟨0,-1,2,5⟩ ||
      (evenForward at19Even).val != ⟨1,-1,-2,3⟩ ||
      point 2 at6.val != 6 || (evenForward at6).val.frob != 2 ||
      lowerLabels.map shift != [28,28] ||
      (labelled28.map transport).map Prod.fst != [(1,2),(3,0)] then
    IO.eprintln "REJECT even-half-gap arithmetic"
    return 1
  IO.println "PASS both chart formulas and the exact lower endpoint"
  IO.println "PASS n=19 signed images: 32 even and 32 odd"
  IO.println "PASS separate native labels (1,2) and (3,0) for shift 28"
  return 0
