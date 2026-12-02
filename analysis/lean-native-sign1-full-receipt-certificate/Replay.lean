import FullProofs

open ClipLedger ReceiptFold D13FullData

def main : IO Unit := do
  let actual := D13Conditional.reportNativeUnit fullProduct original fullGroups
  let missing := D13Conditional.reportNativeUnit omittedProduct original omittedGroups
  let common := Nat.gcd fullProduct modulus
  let partialCommon := Nat.gcd omittedProduct modulus
  let coverOK := StockCover.checkCover NativeD13.stock stockEdges stockCover
  IO.println s!"Original (1,1): [0,{wholeEnd}), {fullGroups.length} original plan groups, exact whole report {actual == some fullProduct}"
  IO.println s!"Block 31 cover {coverOK}, certified order {order}, whole gcd {common}"
  IO.println s!"Missing clip {omittedId}: covered gcd {partialCommon}, whole report accepted {missing.isSome}"
  unless actual == some fullProduct && missing.isNone && common == 1 &&
      partialCommon == 1 && coverOK && fullGroups.length == 14 do
    throw (IO.userError "unexpected actual D13 whole-unit replay result")
