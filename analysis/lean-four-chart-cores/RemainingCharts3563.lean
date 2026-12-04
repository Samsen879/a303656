import EvenChart3563

namespace RemainingCharts3563

open SyncResidues ChartAdapter
open Chart3563 (Pair Spec Checked trace shift red shiftStep)

namespace Chart34

def seed : Pair := (34,754)
def mask : Mask := EvenChart3563.mask
def specs : List Spec := EvenChart3563.specs

def expected : List State :=
  [⟨⟨4,60,3⟩,[⟨2,59,0⟩,⟨2,59,1⟩]⟩,
   ⟨⟨12,60,3⟩,[⟨6,59,0⟩,⟨10,59,1⟩]⟩,
   ⟨⟨12,180,3⟩,[⟨6,119,0⟩,⟨10,179,1⟩]⟩,
   ⟨⟨60,180,6⟩,[⟨54,119,0⟩,⟨58,179,1⟩]⟩,
   ⟨⟨60,180,12⟩,[⟨54,119,0⟩,⟨58,179,1⟩]⟩,
   ⟨⟨60,180,60⟩,[⟨54,119,0⟩,⟨58,179,1⟩]⟩,
   ⟨⟨180,180,60⟩,[⟨54,119,0⟩,⟨178,179,1⟩]⟩,
   ⟨⟨540,2160,420⟩,[⟨538,2159,1⟩]⟩,
   ⟨⟨1080,2160,420⟩,[⟨1078,2159,1⟩]⟩,
   ⟨⟨1080,2160,1260⟩,[⟨1078,2159,1⟩]⟩,
   ⟨⟨2160,2160,2520⟩,[⟨2158,2159,1⟩]⟩,
   ⟨⟨15120,15120,2520⟩,[⟨15118,15119,1⟩]⟩,
   ⟨⟨166320,166320,27720⟩,[⟨166318,166319,1⟩]⟩,
   ⟨⟨166320,166320,526680⟩,[⟨166318,166319,1⟩,⟨166318,166319,360361⟩]⟩,
   ⟨⟨831600,831600,526680⟩,[⟨831598,831599,1⟩]⟩,
   ⟨⟨831600,831600,2633400⟩,[]⟩]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem returns : specs.all (fun d => decide (Checked seed d)) = true := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 16000000 in
theorem trace_checked : trace seed specs mask.initial = expected := by decide

theorem counts :
    (trace seed specs mask.initial).map (fun s => s.rows.length) =
    [2,2,2,2,2,2,2,1,1,1,1,1,1,2,1,0] := by
  rw [trace_checked] <;> decide

theorem penultimate :
    run mask seed (specs.take 15) = ⟨⟨831600,831600,526680⟩,[⟨831598,831599,1⟩]⟩ := by
  rw [run_take, trace_checked] <;> decide

theorem penultimate_absolute :
    canon ⟨831600,831600,526680⟩ ⟨831598+8,831599+3,1⟩ =
    ⟨6,2,1⟩ := by decide

theorem final_state :
    run mask seed specs = ⟨⟨831600,831600,2633400⟩,[]⟩ := by
  unfold run
  rw [← trace_last, trace_checked] <;> decide

theorem chart_excludes (a b j : Nat) (ha : 8 ≤ a) (hb : 3 ≤ b)
    (h4 : a % 4 = 2) (h60 : b % 60 = 2)
    (h : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) : False := by
  apply excludes (mask := mask) (seed := seed) (specs := specs) (by decide) (by decide)
    returns (by rw [final_state]) ha hb _ h
  simp [Mask.Matches, mask, EvenChart3563.mask, h4, h60]

set_option maxRecDepth 8192 in
/-- The first coordinate agrees at the wrong period, but the second differs. -/
theorem bad_period :
    red 9 seed = (7,7) ∧
    walk (shiftStep 9) 1 (red 9 seed) = (7,4) ∧
    Checked seed ⟨9,⟨1,6,3⟩⟩ ∧ ¬ Checked seed ⟨9,⟨1,6,1⟩⟩ := by decide

theorem omitted_terminal_125 : (run mask seed (specs.take 15)).rows ≠ [] := by
  rw [penultimate]
  decide

end Chart34

namespace Chart52

def seed : Pair := (52,2032)
def mask : Mask := ⟨4,60,[(3,2),(3,22)]⟩
def specs : List Spec := Chart3563.specs

def expected : List State :=
  [⟨⟨4,60,2⟩,[⟨3,59,0⟩,⟨3,19,0⟩]⟩,
   ⟨⟨20,60,6⟩,[⟨15,59,0⟩]⟩,
   ⟨⟨60,60,6⟩,[⟨55,59,0⟩]⟩,
   ⟨⟨60,60,12⟩,[⟨55,59,0⟩]⟩,
   ⟨⟨60,180,12⟩,[⟨55,179,0⟩]⟩,
   ⟨⟨60,180,60⟩,[⟨55,179,0⟩]⟩,
   ⟨⟨180,180,60⟩,[⟨175,179,0⟩]⟩,
   ⟨⟨360,180,420⟩,[⟨355,179,0⟩]⟩,
   ⟨⟨1080,2160,420⟩,[⟨1075,2159,0⟩]⟩,
   ⟨⟨1080,2160,1260⟩,[⟨1075,2159,840⟩]⟩,
   ⟨⟨7560,15120,1260⟩,[]⟩]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem returns : specs.all (fun d => decide (Checked seed d)) = true := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 16000000 in
theorem trace_checked : trace seed specs mask.initial = expected := by decide

theorem counts :
    (trace seed specs mask.initial).map (fun s => s.rows.length) =
    [2,1,1,1,1,1,1,1,1,1,0] := by
  rw [trace_checked] <;> decide

theorem penultimate :
    run mask seed (specs.take 10) = ⟨⟨1080,2160,1260⟩,[⟨1075,2159,840⟩]⟩ := by
  rw [run_take, trace_checked] <;> decide

theorem penultimate_absolute :
    canon ⟨1080,2160,1260⟩ ⟨1075+8,2159+3,840⟩ =
    ⟨3,2,840⟩ := by decide

theorem final_state :
    run mask seed specs = ⟨⟨7560,15120,1260⟩,[]⟩ := by
  unfold run
  rw [← trace_last, trace_checked] <;> decide

theorem chart_excludes (a b j : Nat) (ha : 8 ≤ a) (hb : 3 ≤ b)
    (h4 : a % 4 = 3) (h60 : b % 60 = 2 ∨ b % 60 = 22)
    (h : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) : False := by
  apply excludes (mask := mask) (seed := seed) (specs := specs) (by decide) (by decide)
    returns (by rw [final_state]) ha hb _ h
  rcases h60 with hb2 | hb22
  · simp [Mask.Matches, mask, h4, hb2]
  · simp [Mask.Matches, mask, h4, hb22]

set_option maxRecDepth 8192 in
/-- The first coordinate agrees at the wrong period, but the second differs. -/
theorem bad_period :
    red 19 seed = (14,18) ∧
    walk (shiftStep 19) 7 (red 19 seed) = (14,17) ∧
    Checked seed ⟨19,⟨18,9,10⟩⟩ ∧ ¬ Checked seed ⟨19,⟨18,9,7⟩⟩ := by decide

theorem omitted_terminal_1009 : (run mask seed (specs.take 10)).rows ≠ [] := by
  rw [penultimate]
  decide

end Chart52

/-- The exact equation for each of the four ordered seeds, with the masks
    it receives from the original chart reduction. -/
def NativeHighChart (a b j : Nat) : Prop :=
  let total := (3 : Int)^a + (5 : Int)^b
  (a % 4 = 2 ∧ b % 60 = 2 ∧
    (total = (walk shift j Chart34.seed).1 ∨ total = (walk shift j EvenChart3563.seed).1)) ∨
  (a % 4 = 3 ∧ (b % 60 = 2 ∨ b % 60 = 22) ∧
    (total = (walk shift j Chart3563.seed).1 ∨ total = (walk shift j Chart52.seed).1))

/-- An original high-exponent solution is excluded once it has been
    reduced to one of the four chart equations with its given masks. -/
theorem all_four_chart_cores (a b j : Nat) (ha : 8 ≤ a) (hb : 3 ≤ b) :
    ¬ NativeHighChart a b j := by
  intro h
  rcases h with ⟨h4,h60,h34|h274⟩ | ⟨h4,h60,h112|h52⟩
  · exact Chart34.chart_excludes a b j ha hb h4 h60 h34
  · exact EvenChart3563.chart_excludes a b j ha hb h4 h60 h274
  · exact Chart3563.pinned_chart_excludes a b j ha hb h4 h60 h112
  · exact Chart52.chart_excludes a b j ha hb h4 h60 h52

#print axioms Chart34.returns
#print axioms Chart34.trace_checked
#print axioms Chart34.counts
#print axioms Chart34.penultimate
#print axioms Chart34.penultimate_absolute
#print axioms Chart34.final_state
#print axioms Chart34.chart_excludes
#print axioms Chart34.bad_period
#print axioms Chart34.omitted_terminal_125
#print axioms Chart52.returns
#print axioms Chart52.trace_checked
#print axioms Chart52.counts
#print axioms Chart52.penultimate
#print axioms Chart52.penultimate_absolute
#print axioms Chart52.final_state
#print axioms Chart52.chart_excludes
#print axioms Chart52.bad_period
#print axioms Chart52.omitted_terminal_1009
#print axioms all_four_chart_cores

end RemainingCharts3563
