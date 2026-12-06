import ChartAdapter

namespace EvenChart3563

open SyncResidues ChartAdapter
open Chart3563 (Pair Spec Checked trace shift red shiftStep)

def mask : Mask := ⟨4,60,[(2,2)]⟩
def seed : Pair := (274, 15874)

def specs : List Spec :=
  [⟨9,⟨1,6,3⟩⟩, ⟨7,⟨6,6,3⟩⟩, ⟨27,⟨1,18,3⟩⟩, ⟨61,⟨10,30,6⟩⟩,
   ⟨31,⟨30,3,4⟩⟩, ⟨275,⟨20,5,5⟩⟩, ⟨19,⟨18,9,10⟩⟩, ⟨433,⟨27,432,7⟩⟩,
   ⟨41,⟨8,20,21⟩⟩, ⟨81,⟨1,54,9⟩⟩, ⟨17,⟨16,16,8⟩⟩, ⟨43,⟨42,42,7⟩⟩,
   ⟨1321,⟨55,660,33⟩⟩, ⟨37,⟨18,36,19⟩⟩, ⟨151,⟨50,75,19⟩⟩, ⟨125,⟨100,1,25⟩⟩]

theorem initial_row : mask.initial = ⟨⟨4,60,1⟩,[⟨2,59,0⟩]⟩ := by decide

theorem initial_exact (r : Row) :
    canon mask.initial.moduli r ∈ mask.initial.rows ↔
      (r.a+8)%4 = 2 ∧ (r.b+3)%60 = 2 := by
  have hc : mask.Canonical := by
    intro s hs
    have h : s = (2,2) := by simpa [mask] using hs
    subst s
    decide
  rw [ChartAdapter.initial_exact (by decide) (by decide) hc]
  simp [Mask.Matches, mask]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem returns : specs.all (fun d => decide (Checked seed d)) = true := by decide

def expectedTrace : List State :=
[⟨⟨4,60,3⟩,[⟨2,59,1⟩,⟨2,59,2⟩]⟩,
   ⟨⟨12,60,3⟩,[⟨10,59,1⟩,⟨6,59,2⟩]⟩,
   ⟨⟨12,180,3⟩,[⟨10,179,1⟩,⟨6,119,2⟩]⟩,
   ⟨⟨60,180,6⟩,[⟨58,179,4⟩,⟨54,119,5⟩]⟩,
   ⟨⟨60,180,12⟩,[⟨58,179,10⟩,⟨54,119,11⟩]⟩,
   ⟨⟨60,180,60⟩,[⟨58,179,58⟩,⟨54,119,59⟩]⟩,
   ⟨⟨180,180,60⟩,[⟨178,179,58⟩,⟨54,119,59⟩]⟩,
   ⟨⟨540,2160,420⟩,[⟨538,2159,418⟩]⟩,
   ⟨⟨1080,2160,420⟩,[⟨1078,2159,418⟩]⟩,
   ⟨⟨1080,2160,1260⟩,[⟨1078,2159,1258⟩]⟩,
   ⟨⟨2160,2160,2520⟩,[⟨2158,2159,2518⟩]⟩,
   ⟨⟨15120,15120,2520⟩,[⟨15118,15119,2518⟩]⟩,
   ⟨⟨166320,166320,27720⟩,[⟨166318,166319,27718⟩]⟩,
   ⟨⟨166320,166320,526680⟩,[⟨166318,166319,166318⟩,⟨166318,166319,526678⟩]⟩,
   ⟨⟨831600,831600,526680⟩,[⟨831598,831599,526678⟩]⟩,
   ⟨⟨831600,831600,2633400⟩,[]⟩]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 16000000 in
theorem trace_checked : trace seed specs mask.initial = expectedTrace := by decide

theorem counts :
    (trace seed specs mask.initial).map (fun s => s.rows.length) =
      [2,2,2,2,2,2,2,1,1,1,1,1,1,2,1,0] := by
  rw [trace_checked] <;> decide

theorem split37 :
    run mask seed (specs.take 14) =
      ⟨⟨166320,166320,526680⟩,[⟨166318,166319,166318⟩,⟨166318,166319,526678⟩]⟩ := by
  rw [run_take, trace_checked] <;> decide

theorem penultimate :
    run mask seed (specs.take 15) = ⟨⟨831600,831600,526680⟩,[⟨831598,831599,526678⟩]⟩ := by
  rw [run_take, trace_checked] <;> decide

theorem penultimate_absolute :
    canon ⟨831600,831600,526680⟩ ⟨831598+8,831599+3,526678⟩ = ⟨6,2,526678⟩ := by decide

theorem final_state :
    run mask seed specs = ⟨⟨831600,831600,2633400⟩,[]⟩ := by
  unfold run
  rw [← trace_last, trace_checked] <;> decide

theorem chart_excludes (a b j : Nat) (ha : 8 ≤ a) (hb : 3 ≤ b)
    (h4 : a%4 = 2) (h60 : b%60 = 2)
    (h : (3:Int)^a + (5:Int)^b = (walk shift j seed).1) : False := by
  apply excludes (mask := mask) (seed := seed) (specs := specs) (by decide) (by decide)
    returns (by rw [final_state]) ha hb _ h
  simp [Mask.Matches, mask, h4, h60]

set_option maxRecDepth 8192 in
/-- The first coordinate returns at 9 steps modulo 37, but
    the pair returns at 19 steps. The forged witness is rejected. -/
theorem bad_period37 :
    red 37 seed = (15,1) ∧ walk (shiftStep 37) 9 (red 37 seed) = (15,34) ∧
    Checked seed ⟨37,⟨18,36,19⟩⟩ ∧ ¬ Checked seed ⟨37,⟨18,36,9⟩⟩ := by decide

/-- An omitted terminal layer cannot certify the branch as empty. -/
theorem omitted125 : (run mask seed (specs.take 15)).rows ≠ [] := by
  rw [penultimate]
  decide

#print axioms initial_exact
#print axioms initial_row
#print axioms returns
#print axioms trace_checked
#print axioms counts
#print axioms split37
#print axioms penultimate
#print axioms penultimate_absolute
#print axioms final_state
#print axioms chart_excludes
#print axioms bad_period37
#print axioms omitted125

end EvenChart3563
