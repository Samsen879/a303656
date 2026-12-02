import NativePairCounts

open A303656.Native223727 MovingOffset.ValuationShells

def rootLabels (c : Bool) : List Nat :=
  (List.range basePeriod).filter (fun v => root223 c (v%q₁) && root727 c (v%q₂))

def localCounts (c : Bool) : Nat × Nat :=
  (countPrefix (q₁*p₁) (gate223 c), countPrefix (q₂*p₂) (gate727 c))

def residueCounts (c : Bool) : List Nat :=
  (rootLabels c).map (fun r => countPrefix (p₁*p₂) (fun k => jointGate c (r+basePeriod*k)))

def main : IO Unit := do
  let a := localCounts true
  let b := localCounts false
  let r := residueCounts true
  let s := residueCounts false
  let marginal := (a.1*(liftedPeriod/(q₁*p₁)), a.2*(liftedPeriod/(q₂*p₂)))
  let witness := (residue ((p₁ : Int)^2) true 49, residue ((p₂ : Int)^2) true 49)
  if (rootLabels true, rootLabels false, a, b, r, s, marginal, witness) !=
      ([49,140], [], (444,726), (444,726), [161172,161172], [], (4196244,323796), (21408,294435)) then
    throw (IO.userError "Unexpected native two-clock replay")
  if r.sum*liftedPeriod != 7*(marginal.1*marginal.2) ||
      !(decide (s.sum*liftedPeriod < marginal.1*marginal.2)) then
    throw (IO.userError "Unexpected marginal-product countercontrol")
  IO.println s!"Common native state periods at p and p^2 = {basePeriod} / {liftedPeriod}"
  IO.println s!"Joint base classes for u = 7 and u = 1 = {rootLabels true} / {rootLabels false}"
  IO.println s!"Local valuation-one counts, 223 / 727 = {a}"
  IO.println s!"Common-block marginal counts on either row = {marginal}"
  IO.println s!"Joint counts by compatible base class = {r}"
  IO.println s!"Common-block joint counts for u = 7 and u = 1 = {r.sum} / {s.sum}"
  IO.println s!"Native witness j = {J true}, n = {N 49}, scaled residues = {witness}"
  IO.println "Both finite marginal-product countercontrols passed"
