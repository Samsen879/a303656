import SelectorControls

open ConditionalBounds ConditioningSelection SelectorControls

def main (args : List String) : IO UInt32 := do
  match args with
  | [path] =>
    let input ← IO.FS.readFile path
    if input.toList != pinnedCSV.toList then
      IO.println "REJECT fixture"
      return 1
    match plan synthetic parent A [C,B] with
    | some (.refine next outside) =>
      let first := masses synthetic (restrict (restrict parent next.pick) splitB)
      let second := reserve synthetic (restrict parent next.pick) splitB
      let whole := (first.plus second).plus outside
      if next.key != 1 || outside != ⟨2,8⟩ || first != ⟨3,3⟩ ||
          second != ⟨2,4⟩ || whole != ⟨7,15⟩ then
        throw (IO.userError "Unexpected choice or mass accounting")
      if !(separated (plan synthetic parent A [C])) ||
          !(plan synthetic parent A [badDenominator]).isNone ||
          !(plan synthetic parent A [emptyCandidate]).isNone then
        throw (IO.userError "Unexpected separated or invalid result")
      IO.println s!"REFINE B at shared score {A.box.score.lo}"
      IO.println s!"Ineligible numerator / denominator = {outside.num} / {outside.den}"
      IO.println s!"Nested child masses = ({first.num},{first.den}) and ({second.num},{second.den})"
      IO.println s!"Restored parent = ({whole.num},{whole.den})"
      return 0
    | _ => throw (IO.userError "Expected an overlapping branch")
  | _ =>
    IO.eprintln "usage: lean --run SelectorReplay.lean FIXTURE"
    return 2
