-- Run at the Lake root with lake env lean code/FibreEval.lean
import A303656lean.Slice
import A303656lean.SmallPrimes

open AC AC.Grid

/-- Search for the least positive exponent and verify it with the predicate
whose equivalence to orderOf is proved in AC.hasOrder_iff. -/
def getOrder (p b : ℕ) : ℕ :=
  ((List.range p).find? (fun n => decide (HasOrder p b n))).getD 0

def inspectGrid (p : ℕ) [NeZero p] (A : Grid) : IO Unit := do
  let support := (List.range (p+1)).filter fun j => decide (j ∈ A.primes)
  IO.println s!"G {p} {A.h} {A.g} {A.H} {A.top} {support}"
  for c in ([(0,0), (0,1), (1,0), (1,1)] : List Parity) do
    let row := s!"{p} {c.1.val} {c.2.val}"
    IO.println s!"W {row} {largest A p c} {A.size}"
    for z in List.range p do
      let mut pts := #[]
      for a in List.range A.h do
        for b in List.range A.g do
          if fibreOn A p c z (a,b) then pts := pts.push (a,b)
      IO.println s!"F {row} {z} {fibreSize A p c z} {pts.toList}"
      for k in support do
        let d := A.low k
        let B := A.primary k
        for a in List.range d.h do
          for b in List.range d.g do
            let N := sliceCard A d B (a,b) (fibreOn A p c z)
            IO.println s!"N {row} {z} {k} {a} {b} {d.h} {d.g} {B.h} {B.g} {N}"

def inspectModulus (p : ℕ) : IO Unit := do
  IO.println s!"I {p} {decide (Inert p)}"
  if hi : Inert p then
    letI : NeZero p := ⟨hi.1.ne_zero⟩
    let h := getOrder p 9
    let g := getOrder p 25
    if hh : 0 < h then
      if hg : 0 < g then
        inspectGrid p ⟨h,g,hh,hg⟩
      else throw (IO.userError "zero g")
    else throw (IO.userError "zero h")

#eval [2,3,5,7,15,19,27,31,37,43].forM inspectModulus
