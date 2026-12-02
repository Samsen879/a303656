import Controls

open OddGapBridge EvenNorm OddGapBridge.Controls

def main : IO UInt32 := do
  if (halfRows lower1).map Occurrence.double != wholeRows lower1 ||
      (halfRows lower9).map Occurrence.double != wholeRows lower9 ||
      (wholeRows lower1).map Occurrence.half != halfRows lower1 ||
      (wholeRows lower9).map Occurrence.half != halfRows lower9 ||
      profile 6 (wholeRows lower1) != [4,0,2,0,4,0] ||
      profile 6 (wholeRows lower9) != [4,0,2,0,4,0] ||
      zeroLabels lower1 != [⟨1,2⟩,⟨3,0⟩] || zeroLabels lower9 != [⟨1,2⟩,⟨3,0⟩] then
    IO.eprintln "REJECT odd-gap doubling bridge"
    return 1
  IO.println "PASS native odd gaps 1 and 9 in (107/4,107/2]: 10 occurrences each"
  IO.println "PASS mod-3 counts [4,2,4] become [4,4,2]; all odd physical classes are empty"
  IO.println "PASS both shift-28 zero-norm labels are retained"
  return 0
