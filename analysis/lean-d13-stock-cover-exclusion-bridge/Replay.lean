import Controls

open ReceiptFold StockCover StockCover.Controls

def main : IO Unit := do
  let cover31 := checkCover table edges [31]
  let cover3033 := checkCover table edges [30, 33]
  let cover30 := checkCover table edges [30]
  let blocked31 := reportUnit (combinedModulus table [31]) 1 0 [clip] [candidateReceipt [31]]
  let blocked3033 := reportUnit (combinedModulus table [30, 33]) 1 5 [clip] [candidateReceipt [30, 33]]
  let missedUnit := reportUnit (combinedModulus table [30]) 1 1 [clip] [candidateReceipt [30]]
  let clearUnit := reportUnit (combinedModulus table [31]) 1 1 [clip] [clearReceipt]
  IO.println s!"Cover [31]: {cover31}, candidate report {repr blocked31}, clear report {repr clearUnit}"
  IO.println s!"Cover [30,33]: {cover3033}, candidate report {repr blocked3033}"
  IO.println s!"Cover [30]: {cover30}, same candidate report {repr missedUnit}"
  unless cover31 && cover3033 && !cover30 && blocked31.isNone && blocked3033.isNone &&
      missedUnit == some 1 && clearUnit == some 1 do
    throw (IO.userError "unexpected stock-cover replay result")
