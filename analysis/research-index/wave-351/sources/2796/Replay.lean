import Controls

open FrobSwap FrobSwap.Controls JointCRT

def main : IO Unit := do
  for d in ([1,3] : List R4) do
    for t in [Pattern.diagonal,Pattern.antidiagonal] do
      let two := classes t d 2
      let six := classes t d 6
      unless two.length == 4 && six.length == 4 &&
          (two.map (flip t)).all six.contains && (six.map (flip t)).all two.contains do
        throw (IO.userError "parity-chart pairing failed")
  IO.println "PASS four classes of each Frobenius residue per type and odd determinant modulo 4"
  let oddPins : List M15 := [⟨1,0,0,3⟩,⟨3,0,0,1⟩]
  let lift := enumerate60 (matrices 4) oddPins
  let pick := fun (r : Nat) => lift.filter (fun m =>
    m.det == 33 && atFrob .diagonal 1 r (splitM60 m).1 && decide (locPrimitive (splitM60 m).2))
  let two := pick 2
  let six := pick 6
  unless two.length == 4 && six.length == 4 &&
      (two.map (flip60 .diagonal)).all six.contains &&
      (six.map (flip60 .diagonal)).all two.contains do
    throw (IO.userError "mod-60 CRT transfer failed")
  unless (flip .diagonal droppedParity).det == 3 &&
      !decide (locPrimitive (splitM60 nonprimitive).2) do
    throw (IO.userError "negative controls failed")
  IO.println "PASS mod-60 swap preserves the determinant and odd pins, including the primitive filter"
  unless labeledOffsets at28 == [((0,2),(1,2),28,0),((0,2),(3,0),28,0)] &&
      labeledOffsets at30 == [((0,2),(1,2),30,2),((0,2),(3,0),30,2)] &&
      frob8 matrix28 == 2 && frob8 matrix30 == 6 do
    throw (IO.userError "native offset mismatch")
  IO.println "PASS both shift-28 labels at offsets 0 and 2 for the native shifts 26 and 28"
