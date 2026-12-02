import Controls

open SingularLift

def main : IO UInt32 := do
  if rawProfile3 != [1,16,16] || liftableProfile3 != [0,16,16] ||
      vectorProfile9 != [9,12,12,0,12,12,0,12,12] ||
      normProfile9 3 != expected9 || normProfile9 6 != expected9 ||
      (normProfile9 3).sum != 864 || (normProfile9 6).sum != 864 ||
      first3.val != ⟨0,1,6,0⟩ || first6.val != ⟨0,1,3,0⟩ then
    IO.eprintln "REJECT singular lift tables"
    return 1
  IO.println "PASS raw mod-3 counts [1, 16, 16]; liftable [0, 16, 16]"
  IO.println "PASS det 3 and 6 mod 9 each have 864 lifts with norm bins [0, 144, 144, 0, 144, 144, 0, 144, 144]"
  IO.println "PASS affine controls for both targets with a negative cofactor"
  return 0
