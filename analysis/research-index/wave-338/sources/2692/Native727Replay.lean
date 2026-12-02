import Native727Counts

open A303656.Native727 MovingOffset.ValuationShells MovingOffset.PeriodicTruncation

def main : IO Unit := do
  let lower := row.lower select
  let shellOne := countPrefix period lower
  let shellTwo := countPrefix period (row.shell 1)
  let cap := countPrefix period row.cap
  let full := countPrefix period firstPeriodMask
  let ends := (countPrefix capIndex firstPeriodMask, countPrefix (capIndex+1) firstPeriodMask)
  let quotients := (residue ((p : Int)^2) 0 / (p : Int),
    residue ((p : Int)^3) first / (p : Int)^2, residue ((p : Int)^4) capIndex / (p : Int)^3)
  if (shellOne, shellTwo, cap, full, ends, quotients) !=
      (527802, 726, 1, 527803, (122715, 122716), (404, 274, 223)) then
    throw (IO.userError "Unexpected native 727 shell replay")
  IO.println s!"Fixed native row j = {j}, n = {n₀} + {L}*k"
  IO.println s!"Lift digits = {first}, {second}, cap index = {capIndex}, cap native n = {address capIndex}"
  IO.println s!"25*V residue quotients at the three witnesses = {quotients}"
  IO.println s!"First block k in [0,{period})"
  IO.println s!"Exact valuation one / two / cap = {shellOne} / {shellTwo} / {cap}"
  IO.println s!"True odd count = {full}"
  IO.println s!"Odd counts ending at k = {capIndex} and k = {capIndex+1} = {ends}"
