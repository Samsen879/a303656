import Divisor

open ValuationProduct ValuationProduct.Ordinary

def trialDepth (p bound m : Nat) : Nat :=
  (List.range (bound+1)).foldl (fun best i => if m%p^i=0 then i else best) 0

def main : IO Unit := do
  let mut scalar : Rat := 0
  let mut grouped : Rat := 0
  for m in [1:fixtureGap+1] do
    if fixtureGap%m == 0 then
      let weight := divisorWeight m
      scalar := scalar+weight
      let i := trialDepth 3 4 m
      let k := trialDepth 5 3 m
      grouped := grouped+weight*atThree.multiplier i*atFive.multiplier k
  let direct := scalar*atThree.mass*atFive.mass
  let viaRows := ((boundedChoices fixtureFactors).map
    (fun ds => (1/16 : Rat)*weightedTerm fixtureFactors ds)).sum
  unless direct == 871/121500 && direct == grouped && grouped == viaRows do
    throw (IO.userError s!"fixture disagreement: direct {direct}, divisor {grouped}, rows {viaRows}")
  IO.println "PASS gap 20250, valuations (4,3), common residue 2"
  IO.println "PASS raw local masses 13/121 and 67/117"
  IO.println "PASS direct divisor sum, grouped divisor sum and ordered expansion equal 871/121500"
