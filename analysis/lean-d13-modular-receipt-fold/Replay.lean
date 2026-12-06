import Controls

open ClipLedger ReceiptFold ReceiptFold.Controls

def main : IO Unit := do
  let leftResidue := modProduct 35 (factors leftBlock)
  let rightResidue := modProduct 35 (factors rightBlock)
  let mergedResidue := modProduct 35 (factors merged)
  let accepted := reportUnit 35 4 mergedResidue original merged
  let sampleResidue := modProduct 35 (factors omitted)
  let sampleGcd := Nat.gcd sampleResidue 35
  let missing := reportUnit 35 4 sampleResidue original omitted
  let nonunitResidue := modProduct 35 (factors nonunitReceipts)
  let nonunitExact := checkWholeProduct 35 4 nonunitResidue original nonunitReceipts
  let rejected := reportUnit 35 4 nonunitResidue original nonunitReceipts
  let forged := reportUnit 35 4 11 original merged
  IO.println s!"Exact split/merge mod 35: {leftResidue} * {rightResidue} -> {mergedResidue}"
  IO.println s!"Complete unit report: {repr accepted}"
  IO.println s!"Omission: residue {sampleResidue}, gcd {sampleGcd}, report {repr missing}"
  IO.println s!"Nonunit: residue {nonunitResidue}, gcd {Nat.gcd nonunitResidue 35}, exact product {nonunitExact}, report {repr rejected}"
  IO.println s!"Forged coprime residue 11: {repr forged}"
  unless leftResidue == 2 && rightResidue == 3 && mergedResidue == 6 &&
      accepted == some 6 && sampleResidue == 6 && sampleGcd == 1 && missing.isNone &&
      nonunitResidue == 14 && Nat.gcd nonunitResidue 35 == 7 && nonunitExact &&
      rejected.isNone && forged.isNone do
    throw (IO.userError "unexpected modular receipt replay result")
