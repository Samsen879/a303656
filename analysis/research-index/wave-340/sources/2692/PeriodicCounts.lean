import ValuationShells

open MovingOffset.ValuationShells

namespace MovingOffset.PeriodicTruncation

/-- A table is periodic when every entry equals the entry at its canonical residue. -/
def Periodic (period : Nat) (test : Nat → Bool) : Prop :=
  ∀ n, test (n % period) = test n

/-- The number of complete period boundaries between the two endpoints. -/
def crossings (period start len : Nat) : Nat :=
  (start+len)/period - start/period

/-- The prefix of the canonical period before an endpoint's residue. -/
def remainder (period : Nat) (test : Nat → Bool) (endpoint : Nat) : Nat :=
  countPrefix (endpoint % period) test

private theorem prefixSplit (test : Nat → Bool) (start len : Nat) :
    countPrefix (start+len) test = countPrefix start test + countWindow start len test := by
  unfold countPrefix countWindow
  rw [List.range_add, List.countP_append, ← List.range'_eq_map_range]

private theorem shiftWindow (period : Nat) (test : Nat → Bool) (h : Periodic period test)
    (blocks len : Nat) :
    countWindow (period*blocks) len test = countPrefix len test := by
  unfold countWindow countPrefix
  rw [List.range'_eq_map_range, List.countP_map]
  apply List.countP_congr
  intro n _
  simp only [Function.comp_apply]
  have equal : test (period*blocks+n) = test n := by
    rw [← h (period*blocks+n), Nat.mul_add_mod_self_left, h n]
  rw [equal]

private theorem alignedBlocks (period : Nat) (test : Nat → Bool) (h : Periodic period test)
    (blocks : Nat) :
    countPrefix (period*blocks) test = blocks * countPrefix period test := by
  induction blocks with
  | zero => simp [countPrefix]
  | succ b ih =>
    rw [Nat.mul_succ, prefixSplit, shiftWindow period test h, ih, Nat.succ_mul]

theorem periodicPrefix (period : Nat) (test : Nat → Bool) (h : Periodic period test)
    (n : Nat) :
    countPrefix n test = n/period * countPrefix period test + remainder period test n := by
  calc
    _ = countPrefix (period*(n/period) + n%period) test :=
      congrArg (fun bound => countPrefix bound test) (Nat.div_add_mod n period).symm
    _ = _ := by
      rw [prefixSplit, alignedBlocks period test h, shiftWindow period test h]
      rfl

/-- Exact endpoint reconciliation for any periodic Boolean test. -/
theorem periodicWindow (period : Nat) (test : Nat → Bool) (h : Periodic period test)
    (start len : Nat) :
    countWindow start len test + remainder period test start =
      crossings period start len * countPrefix period test + remainder period test (start+len) := by
  have hs : start/period ≤ (start+len)/period :=
    Nat.div_le_div_right (Nat.le_add_right start len)
  have hspan : (start+len)/period = start/period + crossings period start len := by
    unfold crossings
    omega
  have split := prefixSplit test start len
  rw [periodicPrefix period test h (start+len), periodicPrefix period test h start,
    hspan, Nat.add_mul] at split
  omega

def extraGate (actual lower : Nat → Bool) (n : Nat) : Bool :=
  actual n && !(lower n)

private theorem countPartition (actual lower : Nat → Bool) (l : List Nat)
    (sound : ∀ n ∈ l, lower n → actual n) :
    l.countP actual = l.countP lower + l.countP (extraGate actual lower) := by
  have he : l.countP (fun n => lower n && actual n) = l.countP lower := by
    apply List.countP_congr
    intro n hn
    simp only [Bool.and_eq_true]
    exact ⟨And.left, fun hlo => ⟨hlo, sound n hn hlo⟩⟩
  have h := List.length_eq_countP_add_countP lower (l := l.filter actual)
  rw [← List.countP_eq_length_filter, List.countP_filter, List.countP_filter, he] at h
  have hm : l.countP (fun n => decide (¬lower n) && actual n) = l.countP (extraGate actual lower) := by
    apply List.countP_congr
    intro n _
    unfold extraGate
    cases lower n <;> cases actual n <;> decide
  rw [hm] at h
  exact h

/-- The endpoint correction and cap error are separate finite terms.
The actual test is allowed to vary arbitrarily within the cap. -/
theorem periodicTruncationBound (period : Nat) (actual lower cap : Nat → Bool)
    (hl : Periodic period lower) (hc : Periodic period cap)
    (start len : Nat)
    (sound : ∀ n, start ≤ n → n < start+len → lower n → actual n)
    (covered : ∀ n, start ≤ n → n < start+len → actual n → lower n ∨ cap n) :
    ∃ extra : Nat,
      countWindow start len actual + remainder period lower start =
        crossings period start len * countPrefix period lower + remainder period lower (start+len) + extra ∧
      extra ≤ countWindow start len cap ∧
      extra + remainder period cap start ≤
        crossings period start len * countPrefix period cap + remainder period cap (start+len) := by
  let extra := countWindow start len (extraGate actual lower)
  have split : countWindow start len actual = countWindow start len lower + extra :=
    countPartition actual lower _ (fun n hn => by
      obtain ⟨left, right⟩ := List.mem_range'_1.mp hn
      exact sound n left right)
  have bound : extra ≤ countWindow start len cap := by
    apply List.countP_mono_left
    intro n hmem hn
    obtain ⟨left, right⟩ := List.mem_range'_1.mp hmem
    simp only [extraGate, Bool.and_eq_true] at hn
    obtain ⟨ha, hn⟩ := hn
    rcases covered n left right ha with hp | hp
    · simp [hp] at hn
    · exact hp
  have lowerEq := periodicWindow period lower hl start len
  have capEq := periodicWindow period cap hc start len
  exact ⟨extra, by omega, bound, by omega⟩


/-- Signed finite endpoint correction after clearing the period denominator. -/
def endpointDeviation (period : Nat) (test : Nat → Bool) (endpoint : Nat) : Int :=
  (period : Int) * (remainder period test endpoint : Int) -
    ((endpoint % period : Nat) : Int) * (countPrefix period test : Int)

theorem scaledWindowBalance (period start len actualCount mass left right extra : Nat)
    (balance : actualCount + left = crossings period start len * mass + right + extra) :
    (period : Int) * (actualCount : Int) - (len : Int) * (mass : Int) =
      ((period : Int) * (right : Int) - (((start+len)%period : Nat) : Int) * (mass : Int)) -
      ((period : Int) * (left : Int) - ((start%period : Nat) : Int) * (mass : Int)) +
      (period : Int) * (extra : Int) := by
  have hs : start/period ≤ (start+len)/period :=
    Nat.div_le_div_right (Nat.le_add_right start len)
  have hspan : (start+len)/period = start/period + crossings period start len := by
    unfold crossings
    omega
  have hl := Nat.div_add_mod start period
  have hr := Nat.div_add_mod (start+len) period
  rw [hspan, Nat.mul_add] at hr
  have hlength : period * crossings period start len + (start+len)%period = len + start%period := by
    omega
  have hb := congrArg (fun n : Nat => (period : Int) * (n : Int)) balance
  have hh := congrArg (fun n : Nat => (n : Int) * (mass : Int)) hlength
  simp only [Int.natCast_add, Int.natCast_mul, Int.mul_add, Int.add_mul, Int.mul_assoc] at hb hh
  omega

end MovingOffset.PeriodicTruncation
