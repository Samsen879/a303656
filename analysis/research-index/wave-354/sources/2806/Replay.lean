import Controls

open LabelCube LabelCube.Controls

def main : IO Unit := do
  let p := nativeDirect 0 107 4
  let q := nativeDirect 107 214 4
  unless p == ⟨70,468,252⟩ && q == ⟨333,2460,2166⟩ &&
      p == nativeGrouped 0 107 4 && q == nativeGrouped 107 214 4 do
    throw (IO.userError s!"window replay disagrees: {repr p}, {repr q}")
  IO.println "PASS integer cuts (0,26] and (26,53] give (70,468,252) and (333,2460,2166)"
  let withAtom := sumParts (integerWindow 111 112 4) (fun n => grouped labels28 labelShift (rAt n))
  let withoutAtom := sumParts (integerWindow 112 113 4) (fun n => grouped labels28 labelShift (rAt n))
  unless labels28.map labelShift == [28,28] && withAtom.equal == 8 && withoutAtom.equal == 0 do
    throw (IO.userError "shift-28 label or endpoint control failed")
  IO.println "PASS two distinct shift-28 labels contribute eight ordered zero-norm choices at the included endpoint"
  let g := groupWeight native52 labelShift (rAt 52)
  unless 3*(g 2)^2*g 52 == 12 && 3*(g 52)^2*g 2 == 6 do
    throw (IO.userError "orientation control failed")
  IO.println "PASS native mixed orientations at n=52 contribute 12 and 6"
