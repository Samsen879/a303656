import ConditioningSelection

open ConditionalBounds ConditioningSelection

namespace SelectorControls

structure Atom where
  id : Nat
  w : Nat
  event : Bool
  a : Bool
  b : Bool
  c : Bool

def synthetic : Model Atom :=
  ⟨[⟨0,3,true,true,true,false⟩, ⟨1,1,false,true,false,false⟩,
    ⟨2,1,true,true,false,true⟩, ⟨3,2,false,false,true,false⟩,
    ⟨4,2,true,false,true,true⟩, ⟨5,5,false,false,false,true⟩,
    ⟨6,1,true,false,false,false⟩], fun a => (a.w : Rat)⟩

def parent : Branch Atom := ⟨fun _ => true, fun a => !a.event, fun _ => false⟩

def A : Proposal Atom := ⟨0,Atom.a,⟨⟨15/4,17/4⟩,⟨19/4,21/4⟩⟩⟩
def B : Proposal Atom := ⟨1,Atom.b,⟨⟨9/2,11/2⟩,⟨13/2,15/2⟩⟩⟩
def C : Proposal Atom := ⟨2,Atom.c,⟨⟨11/4,13/4⟩,⟨31/4,33/4⟩⟩⟩

def pinnedCSV : String := "atom,weight,event,a,b,c\n0,3,1,1,1,0\n1,1,0,1,0,0\n2,1,1,1,0,1\n3,2,0,0,1,0\n4,2,1,0,1,1\n5,5,0,0,0,1\n6,1,1,0,0,0\n"

def bit (x : Bool) : String := if x then "1" else "0"

def renderRow (a : Atom) : String :=
  String.intercalate "," [toString a.id,toString a.w,bit a.event,bit a.a,bit a.b,bit a.c]

def renderedCSV : String :=
  String.intercalate "\n" (["atom,weight,event,a,b,c"] ++ synthetic.atoms.map renderRow ++ [""])

theorem fixtureBinding : pinnedCSV.toList = renderedCSV.toList := by
  decide +kernel

def chosen : Option (Decision Atom) → Option (Nat × Mass)
  | some (.refine p r) => some (p.key,r)
  | _ => none

def separated : Option (Decision Atom) → Bool
  | some .separated => true
  | _ => false

theorem massControls :
    masses synthetic parent = ⟨7,15⟩ ∧
    masses synthetic (restrict parent Atom.a) = ⟨4,5⟩ ∧
    masses synthetic (restrict parent Atom.b) = ⟨5,7⟩ ∧
    masses synthetic (restrict parent Atom.c) = ⟨3,8⟩ ∧
    reserve synthetic parent Atom.b = ⟨2,8⟩ := by
  decide +kernel

theorem endpointControls :
    A.box.score = ⟨5/7,17/19⟩ ∧ B.box.score = ⟨3/5,11/13⟩ ∧ C.box.score = ⟨1/3,13/31⟩ ∧
    A.box.score.overlap B.box.score = true ∧ A.box.score.overlap C.box.score = false := by
  decide +kernel

theorem chooseControl : chosen (plan synthetic parent A [C,B]) = some (1,⟨2,8⟩) := by
  decide +kernel

theorem selectionWitness :
    plan synthetic parent A [C,B] = some (.refine B (reserve synthetic parent Atom.b)) := by
  have h : ready synthetic parent A [C,B] = true := by decide +kernel
  have skip : A.box.score.overlap C.box.score = false := endpointControls.2.2.2.2
  have pass : A.box.score.overlap B.box.score = true := endpointControls.2.2.2.1
  have hf : [C,B].find? (fun p => A.box.score.overlap p.box.score) = some B := by
    simp only [List.find?_cons, skip, pass]
  simp only [plan, dif_pos h, certifiedPlan, hf]
  rfl

theorem touchingControl : (⟨1/2,2/3⟩ : Interval).overlap ⟨2/3,1⟩ = true := by
  decide +kernel

theorem separatedControl : separated (plan synthetic parent A [C]) = true := by
  decide +kernel

def badDenominator : Proposal Atom := {B with box := ⟨B.box.num,⟨15/2,13/2⟩⟩}

def emptyCandidate : Proposal Atom := ⟨3,fun _ => false,⟨⟨0,0⟩,⟨1,1⟩⟩⟩

theorem invalidControls :
    (plan synthetic parent A [badDenominator]).isNone = true ∧
    (plan synthetic parent C [A,B]).isNone = true ∧
    (plan synthetic parent A [emptyCandidate]).isNone = true ∧
    reserve synthetic parent emptyCandidate.pick = masses synthetic parent := by
  decide +kernel

/-- A valid corner of the numerator/denominator rectangle refutes the
incorrect lower formula that divides by the *lower* denominator. -/
theorem wrongDenominatorCountercontrol :
    let corner : Mass := ⟨15/4,21/4⟩
    A.box.Valid corner ∧ corner.num/corner.den < A.box.num.lo/A.box.den.lo := by
  decide +kernel

def splitB (a : Atom) : Bool := a.id == 0
def exactB : Box := ⟨⟨5,5⟩,⟨7,7⟩⟩

theorem nestedMassControl :
    masses synthetic (restrict (restrict parent Atom.b) splitB) = ⟨3,3⟩ ∧
    reserve synthetic (restrict parent Atom.b) splitB = ⟨2,4⟩ ∧
    ((⟨3,3⟩ : Mass).plus ⟨2,4⟩).plus (reserve synthetic parent Atom.b) = masses synthetic parent := by
  have h := nestedPreservesIneligible synthetic parent Atom.b splitB
  have hyes : masses synthetic (restrict (restrict parent Atom.b) splitB) = ⟨3,3⟩ := by decide +kernel
  have hno : reserve synthetic (restrict parent Atom.b) splitB = ⟨2,4⟩ := by decide +kernel
  rw [hyes, hno] at h
  exact ⟨hyes,hno,h⟩

theorem refinedWholeControl :
    let whole := (B.box.meet exactB).withReserve (reserve synthetic parent Atom.b)
    whole.num = ⟨7,7⟩ ∧ whole.den = ⟨15,15⟩ ∧
      whole.score = ⟨7/15,7/15⟩ ∧ whole.score.Contains (conditional synthetic parent) := by
  have hn := (Model.checkNonnegative_iff synthetic).mp (by decide +kernel)
  have h := refineKeepingIneligible synthetic parent Atom.b hn B.box exactB
    (by decide +kernel) (by decide +kernel)
  exact ⟨by decide +kernel,by decide +kernel,by decide +kernel,Box.score_sound h.2⟩

end SelectorControls

#print axioms ConditioningSelection.preserveIneligible
#print axioms ConditioningSelection.nestedPreservesIneligible
#print axioms ConditioningSelection.Box.ordered
#print axioms ConditioningSelection.Box.score_sound
#print axioms ConditioningSelection.Box.meet_valid
#print axioms ConditioningSelection.refineKeepingIneligible
#print axioms ConditioningSelection.ready_iff
#print axioms ConditioningSelection.plan_eq_certified
#print axioms ConditioningSelection.plan_refine_sound
#print axioms ConditioningSelection.plan_separated_sound
#print axioms SelectorControls.fixtureBinding
#print axioms SelectorControls.massControls
#print axioms SelectorControls.endpointControls
#print axioms SelectorControls.chooseControl
#print axioms SelectorControls.selectionWitness
#print axioms SelectorControls.touchingControl
#print axioms SelectorControls.separatedControl
#print axioms SelectorControls.invalidControls
#print axioms SelectorControls.wrongDenominatorCountercontrol
#print axioms SelectorControls.nestedMassControl
#print axioms SelectorControls.refinedWholeControl
