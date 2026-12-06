import Controls

open PrimewiseOrder

def main : IO Unit := do
  let valid := checkStockCertificate 17 91 6 [2,3]
  let testsOnly := (powMod 17 12 91 == 1) && [3].all (passPrimeReduction 17 91 12)
  let missing := checkStockCertificate 17 91 12 [3]
  let full := checkStockCertificate 17 91 12 [2,2,3]
  let blockedByTwo := Nat.gcd (normalizedMinusOne 17 (12/2) 91) 91
  let correctWrap := normalizedMinusOne 91 1 91
  let truncated := powMod 91 1 91 - 1
  IO.println s!"Composite block 91, base 17, order 6, factors [2,3]: {valid}"
  IO.println s!"False order 12: unchecked [3] tests {testsOnly}, certified [3] {missing}, certified [2,2,3] {full}"
  IO.println s!"Missing q=2 gives gcd {blockedByTwo}"
  IO.println s!"Zero power residue: normalized predecessor {correctWrap}, truncated predecessor {truncated}"
  unless valid && testsOnly && !missing && !full && blockedByTwo == 91 &&
      correctWrap == 90 && truncated == 0 do
    throw (IO.userError "unexpected primewise order certificate result")
