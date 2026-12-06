import Proofs

open ReceiptFold D13NativeFold

def main : IO Unit := do
  let product := modProduct modulus (factors coveredGroups)
  let omitted := modProduct modulus (factors omittedGroups)
  let gcd := Nat.gcd product modulus
  let omitGcd := Nat.gcd omitted modulus
  let prefixOk := (reportUnit modulus prefixEnd coveredProduct original coveredGroups).isSome
  let wholeOk := (reportUnit modulus wholeEnd coveredProduct original coveredGroups).isSome
  let omittedPrefixOk := (reportUnit modulus prefixEnd omittedProduct original omittedGroups).isSome
  let omittedWholeOk := (reportUnit modulus wholeEnd omittedProduct original omittedGroups).isSome
  IO.println s!"Covered [0,{prefixEnd}): {coveredGroups.length} groups, residue matches {product == coveredProduct}, gcd {gcd}, prefix report {prefixOk}"
  IO.println s!"Whole [0,{wholeEnd}) report: {wholeOk}"
  IO.println s!"Omit {omittedId}: residue matches {omitted == omittedProduct}, changed {omitted != product}, gcd {omitGcd}, prefix report {omittedPrefixOk}, whole report {omittedWholeOk}"
  unless product == coveredProduct && omitted == omittedProduct && omitted != product &&
      gcd == 1 && omitGcd == 1 && prefixOk && !wholeOk && !omittedPrefixOk && !omittedWholeOk do
    throw (IO.userError "unexpected native-group fold result")
