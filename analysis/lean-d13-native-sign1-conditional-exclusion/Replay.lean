import PartialControl
import SyntheticControl

open ClipLedger ReceiptFold D13Conditional

def main : IO Unit := do
  let covered := Nat.gcd PublishedD13.coveredProduct NativeBlock31.modulus
  let manifest := clips publishedReport
  let prefixOK := checkCoverage PublishedD13.prefixEnd manifest
  let whole := reportNativeUnit PublishedD13.coveredProduct manifest publishedReport
  let small := reportUnit 7 4 1 [Synthetic.group] Synthetic.reported
  IO.println s!"#2852 archive: [0,{PublishedD13.prefixEnd}), covered gcd {covered}, prefix coverage {prefixOK}"
  IO.println s!"Published whole gcd {repr PublishedD13.wholeGcd}; whole [0,{PublishedD13.wholeEnd}) report {repr whole}"
  IO.println s!"Separate synthetic whole report: {repr small}"
  unless covered == 1 && prefixOK && PublishedD13.wholeGcd.isNone && whole.isNone && small == some 1 do
    throw (IO.userError "unexpected conditional-exclusion replay result")
