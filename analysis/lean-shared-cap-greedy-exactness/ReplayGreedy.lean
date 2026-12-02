import GreedyControls

open SharedCap SharedCap.GreedyControls

private def check (rows : List Row) (Q t value : Rat) (masses : List Rat) : Bool :=
  let f := greedy rows Q
  decide (f.rows.map Row.mass = masses ∧ f.threshold = t ∧
    totalLoss f.rows = value ∧ thresholdBound rows Q t = value)

def main : IO Unit := do
  if !(check base (13 / 50) 2 (99 / 100) [3 / 25, 11 / 100, 3 / 100, 0] &&
      check base (1 / 2) 0 (113 / 100) [3 / 25, 11 / 100, 1 / 10, 1 / 10] &&
      check base 0 5 0 [0, 0, 0, 0] &&
      check tied (2 / 5) 3 (8 / 5) [1 / 5, 3 / 20, 1 / 20, 0]) then
    throw (IO.userError "Greedy shared-cap replay failed")
  IO.println "Interior cutoff: threshold 2, optimum 99/100."
  IO.println "Cap above sum: fill 43/100, threshold 0, optimum 113/100."
  IO.println "Zero cap: zero fill, threshold 5, optimum 0."
  IO.println "Tied cutoff: threshold 3, optimum 8/5."
