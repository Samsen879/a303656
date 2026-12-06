import NativeProofs

open ClipLedger D13Native

def main : IO Unit := do
  let prefixOk := wholeCertificate prefixEnd original reported
  let full := wholeCertificate wholeEnd original reported
  let omission := wholeCertificate prefixEnd original omitted
  IO.println s!"Archived prefix [0,{prefixEnd}): {prefixOk}"
  IO.println s!"Full endpoint [0,{wholeEnd}): {full}"
  IO.println s!"Missing archived clip {omittedId}: {omission}"
  unless prefixOk && !full && !omission do
    throw (IO.userError "unexpected interval-ledger result")
