import FiniteRefinement

open ConditioningSelection

namespace FiniteRefinement.Control

structure InputRow where
  key : Nat
  seen : Bool
  weight : Nat
  hit : Bool

def rows : List InputRow :=
  [⟨10,true,1,true⟩, ⟨10,false,2,true⟩, ⟨10,false,1,false⟩, ⟨10,false,2,false⟩,
   ⟨20,true,1,true⟩, ⟨20,true,1,false⟩, ⟨20,false,1,false⟩, ⟨20,false,1,true⟩,
   ⟨30,true,4,false⟩, ⟨30,false,1,true⟩,
   ⟨40,false,0,true⟩, ⟨40,false,0,false⟩]

def bit (b : Bool) : String := if b then "1" else "0"

def render (r : InputRow) : String :=
  String.intercalate "," [toString r.key, bit r.seen, toString r.weight, bit r.hit]

def renderedCSV : String :=
  String.intercalate "\n" (["key,seen,weight,hit"] ++ rows.map render ++ [""])

def pinnedCSV : String :=
  "key,seen,weight,hit\n10,1,1,1\n10,0,2,1\n10,0,1,0\n10,0,2,0\n20,1,1,1\n20,1,1,0\n20,0,1,0\n20,0,1,1\n30,1,4,0\n30,0,1,1\n40,0,0,1\n40,0,0,0\n"

theorem fixtureBinding : renderedCSV.toList = pinnedCSV.toList := by decide +kernel

def importedJob (key : Nat) (r : Mass) : Job :=
  let chosen := rows.filter (fun x => x.key == key)
  let seen := chosen.filter (fun x => x.seen)
  let pending := chosen.filter (fun x => !x.seen)
  seed key (seen.map (fun x => (x.weight,x.hit))) (pending.map (fun x => (x.weight,x.hit))) r

def A := importedJob 10 ⟨2,5⟩
def B := importedJob 20 ⟨3,8⟩
def D := importedJob 30 ⟨0,0⟩
def Z := importedJob 40 ⟨2,7⟩

def jobs : List Job := [A,B,D,Z]

def expected : List Answer := [⟨10,3,6,⟨2,5⟩⟩, ⟨20,2,4,⟨3,8⟩⟩]

theorem modelTotals :
    jobs.map Job.answer = expected ++ [⟨30,1,5,⟨0,0⟩⟩, ⟨40,0,0,⟨2,7⟩⟩] := by decide +kernel

theorem modelResult :
    (run jobs).remaining.map Job.answer = expected ∧
      (run jobs).reveals = 5 ∧ (run jobs).spent = 7 ∧
      (run jobs).discarded = 1 ∧ unresolved jobs = 8 := by decide +kernel

theorem firstCut :
    (prune jobs).map Job.answer = expected ∧ D.interval.hi < B.interval.lo := by decide +kernel

theorem bothMaximum :
    A.score = (1/2 : Rat) ∧ B.score = (1/2 : Rat) ∧ D.score = (1/5 : Rat) := by decide +kernel

theorem zeroResult :
    Z.eligible = false ∧ (run [Z]).remaining.isEmpty = true ∧
      (run [Z]).reveals = 0 ∧ (run [Z]).spent = 0 ∧ (run [Z]).discarded = 0 := by decide +kernel

/-- The actual state reached after revealing all three atoms of A and the
first atom of B, with the dominated and degenerate jobs already pruned. -/
def afterReveals : Nat → List Job → List Job
  | 0, input => input
  | n+1, input =>
    match revealFirst (prune input) with
    | none => input
    | some u => afterReveals n u.after

def boundary : List Job := afterReveals 4 jobs

def closedA := seed 10 [(1,true),(2,true),(1,false),(2,false)] [] ⟨2,5⟩
def almostB := seed 20 [(1,true),(1,false),(1,false)] [(1,true)] ⟨3,8⟩

theorem boundaryReached :
    boundary.map (fun j => (j.answer,j.interval,atomMass j.pending)) =
      ([closedA,almostB] : List Job).map (fun j => (j.answer,j.interval,atomMass j.pending)) := by
  decide +kernel

/-- This deliberately unsound rival rule is used only to exhibit the tie failure. -/
def weakKeep (pool : List Job) (j : Job) : Bool :=
  j.eligible && pool.all (fun other =>
    other.key == j.key || !other.eligible || decide (other.interval.lo < j.interval.hi))

theorem weakTieCountercontrol :
    closedA.score = (1/2 : Rat) ∧ almostB.score = closedA.score ∧
      closedA.interval.lo = almostB.interval.hi ∧
      (prune boundary).map Job.answer = expected ∧
      (boundary.filter (weakKeep boundary)).map Job.answer = [closedA.answer] := by
  decide +kernel

end FiniteRefinement.Control
