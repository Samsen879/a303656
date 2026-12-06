import TruncationControls

open MovingOffset.ValuationShells MovingOffset.PeriodicTruncation TruncationControls

def main : IO Unit := do
  let P := fixture.period
  let lower := fixture.lower select
  let A := countPrefix P lower
  let K := countPrefix P fixture.cap
  let left := (remainder P lower 12, fixture.capPrefix (12%P))
  let right := (remainder P lower 45, fixture.capPrefix (45%P))
  let within := (countWindow 12 33 lower, countWindow 12 33 observed, countWindow 12 33 fixture.cap)
  let extendedCap := countWindow 12 34 fixture.cap
  let zeroEndpoints := (countWindow 12 23 observed, countWindow 12 24 observed)
  let delta := (P : Int) * (countWindow 12 33 observed : Int) - (33 : Int) * (A : Int)
  if (P, A, K, left, right, within, extendedCap, zeroEndpoints, delta, value 35) !=
      (36, 4, 2, (1, 1), (0, 0), (3, 4, 1), 2, (3, 4), 12, 0) then
    throw (IO.userError "Unexpected root-fiber truncation control result")
  IO.println s!"Period / lower mass / cap mass = {P} / {A} / {K}"
  IO.println s!"Left and right endpoint corrections (lower, cap) = {left} / {right}"
  IO.println s!"[12,45) lower / actual / cap = {within}, scaled deviation = {delta}"
  IO.println s!"[12,46) cap = {extendedCap}"
  IO.println s!"[12,35) / [12,36) actual = {zeroEndpoints}, value at 35 = {value 35}"
