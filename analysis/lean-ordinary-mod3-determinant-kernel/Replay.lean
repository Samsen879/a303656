import Controls

open Mod3Twist Mod3Twist.Controls

def main : IO UInt32 := do
  if normProfile 1 != [16,4,4] || normProfile 2 != [16,4,4] ||
      profile 1 4 != [4,4,16] || profile 3 2 != [16,16,1] ||
      classCount 3 2 2 == naive 3 2 2 ||
      point 2 identityEndpoint != 4 || (forward (by decide) identityEndpoint).val.frob != 2 ||
      (forward (by decide) swapEndpoint).val != ⟨0,1,-1,0⟩ ||
      windowPoints.map physicalCheck != [false,true,false] ||
      windowPoints.map matrixCheck != windowPoints.map physicalCheck then
    IO.eprintln "REJECT determinant arithmetic"
    return 1
  IO.println "PASS both nonsingular Frobenius profiles [16, 4, 4]"
  IO.println "PASS singular shifts (2, 8) give [16, 16, 1], so residue 2 has 1 versus naive 4"
  IO.println "PASS both parity classes at the lower endpoint and the 123/4 open-closed window"
  return 0
