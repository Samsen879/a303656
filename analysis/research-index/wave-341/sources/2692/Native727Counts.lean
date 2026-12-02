import Native727
import RootFiberTruncation

open MovingOffset MovingOffset.ClockLift MovingOffset.ValuationShells MovingOffset.PeriodicTruncation

namespace A303656.Native727

def digit (i : Nat) : Nat :=
  match i with
  | 0 => 0
  | 1 => first
  | _ => capIndex

/-- The single genuine fixed native row, in its stride-L coordinate. -/
def row : RootFiberUnion where
  p := p
  width := 1
  depth := 2
  hp := by decide
  hw := by decide
  value := V
  active := fun _ => true
  base := fun _ => 1
  digit := fun _ i => digit i
  certified := by
    intro a ha _ i hi
    have he : a = 0 := by omega
    subst a
    have ht : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases ht with rfl | rfl | rfl
    · simpa only [digit, Nat.one_mul, Nat.zero_add] using root0
    · simpa only [digit, Nat.one_mul, Nat.zero_add] using root1
    · simpa only [digit, Nat.one_mul, Nat.zero_add] using root2

def select (_ i : Nat) : Bool := i % 2 == 0

/-- The actual parity test on native V, stated without computationally
constructing the enormous full Pell integers. -/
noncomputable def actualOdd (t : Nat) : Bool := by
  classical
  exact decide (∃ e : Nat, e % 2 = 1 ∧ ExactPower p e (V t))

theorem actualPolicy (t : Nat) :
    actualOdd t = true ↔ row.policy select (fun _ => false) t := by
  have hpolicy : row.policy select (fun _ => false) t ↔
      ∃ i, i % 2 = 0 ∧ ExactPower p (1+i) (V t) := by
    unfold RootFiberUnion.policy
    change (true = true ∧ ((false = true ∧ V t = 0) ∨
      ∃ i, (i % 2 == 0) = true ∧ exactPower V p (1+i) t = true)) ↔ _
    simp only [Bool.false_eq_true, false_and, false_or, true_and, beq_iff_eq,
      exactPower_iff, ExactPower]
  rw [hpolicy]
  unfold actualOdd
  simp only [decide_eq_true_eq]
  constructor
  · rintro ⟨e, he, hex⟩
    refine ⟨e-1, by omega, ?_⟩
    rwa [show 1+(e-1)=e by omega]
  · rintro ⟨i, hi, hex⟩
    exact ⟨1+i, by omega, hex⟩

theorem sound (t : Nat) (h : row.lower select t) : actualOdd t :=
  (actualPolicy t).mpr ((row.policySandwich select (fun _ => false) t).1 h)

theorem covered (t : Nat) (h : actualOdd t) : row.lower select t ∨ row.cap t :=
  (row.policySandwich select (fun _ => false) t).2 ((actualPolicy t).mp h)

theorem lowerCertified (t : Nat) :
    row.lower select t = true ↔ exactPower V p 1 t = true := by
  have h := row.lower_iff select t
  change (row.lower select t = true ↔ ∃ i < 2,
    (i % 2 == 0) = true ∧ true = true ∧ exactPower V p (1+i) t = true) at h
  rw [h]
  simp only [beq_iff_eq, true_and]
  constructor
  · rintro ⟨i, hi, hmod, hex⟩
    have he : i = 0 := by omega
    subst i
    exact hex
  · intro hex
    exact ⟨0, by decide, by decide, hex⟩

theorem capCertified (t : Nat) : row.cap t = true ↔ t % period = capIndex := by
  simp [RootFiberUnion.cap, RootFiberUnion.level, row, digit]

/-- Uniform finite shell and cap counts on every complete stride-index window. -/
theorem completeWindow (start : Nat) :
    countWindow start period (exactPower V p 1) = 527802 ∧
    countWindow start period (exactPower V p 2) = 726 ∧
    countWindow start period (atLeast V p 3) = 1 := by
  exact ⟨shellWindow root0 root1 (by decide) start, shellWindow root1 root2 (by decide) start,
    rootWindow root2 (by decide) start⟩

theorem lowerPrefix (n : Nat) :
    countPrefix n (row.lower select) = n - residueMass p first n := by
  have h : countPrefix n (row.lower select) = countPrefix n (exactPower V p 1) := by
    apply List.countP_congr
    intro t _
    exact lowerCertified t
  rw [h]
  have hs := shellPrefix root0 root1 n
  simpa [residueMass, Nat.mod_one] using hs

theorem capPrefix (n : Nat) : row.capPrefix n = if capIndex < n then 1 else 0 := by
  unfold RootFiberUnion.capPrefix countPrefix RootFiberUnion.capAddress
  change (List.range 1).countP (fun a => true && decide (a + 1*digit 2 < n)) = _
  simp [show List.range 1 = [0] by decide, digit]

def leftRightLower (n : Nat) : Nat :=
  n%period - residueMass p first (n%period)

def leftRightCap (n : Nat) : Nat :=
  if capIndex < n%period then 1 else 0

theorem lowerPeriodMass : countPrefix period (row.lower select) = 527802 := by
  rw [lowerPrefix]
  decide +kernel

/-- Exact endpoint-corrected tolerance for the true native odd-valuation count. -/
theorem nativeTolerance (start len : Nat) :
    ∃ extra : Nat,
      countWindow start len actualOdd + leftRightLower start =
        crossings period start len*527802 + leftRightLower (start+len) + extra ∧
      extra ≤ countWindow start len row.cap ∧
      extra + leftRightCap start ≤ crossings period start len + leftRightCap (start+len) := by
  have h := row.truncationBound select actualOdd start len (fun t _ _ => sound t)
    (fun t _ _ => covered t)
  have hp : row.period = period := rfl
  have ha : countPrefix row.width row.active = 1 := by decide
  unfold remainder at h
  rw [hp, lowerPeriodMass, lowerPrefix, lowerPrefix, ha, Nat.mul_one, capPrefix, capPrefix] at h
  exact h

theorem exactCapWindow (start len : Nat) :
    countWindow start len row.cap + leftRightCap start =
      crossings period start len + leftRightCap (start+len) := by
  have h := row.capWindow start len
  have hp : row.period = period := rfl
  have ha : countPrefix row.width row.active = 1 := by decide
  rw [hp, ha, Nat.mul_one, capPrefix, capPrefix] at h
  exact h

theorem actualAtCap : actualOdd capIndex = true := by
  classical
  unfold actualOdd
  exact decide_eq_true ⟨3, by decide, capExactThree⟩

theorem rejectedByLowerAtCap : row.lower select capIndex = false := by
  apply Bool.eq_false_iff.mpr
  intro h
  have hex := (exactPower_iff V p 1 capIndex).mp ((lowerCertified capIndex).mp h)
  exact (by decide : (1 : Nat) ≠ 3) (exactPower_unique p 1 3 hex capExactThree)

/-- Executable replay of the actual odd gate on the canonical bounded block. -/
def firstPeriodMask (t : Nat) : Bool := row.lower select t || row.cap t

theorem firstPeriodMaskCertified (t : Nat) (ht : t < period) :
    firstPeriodMask t = actualOdd t := by
  apply Bool.eq_iff_iff.mpr
  change (row.lower select t || row.cap t) = true ↔ actualOdd t = true
  rw [Bool.or_eq_true_iff]
  constructor
  · rintro (hl | hc)
    · exact sound t hl
    · have he := (capCertified t).mp hc
      rw [Nat.mod_eq_of_lt ht] at he
      subst t
      exact actualAtCap
  · exact covered t

private theorem extraInFirstPeriod (t : Nat) (ht : t < period) :
    (decide (¬ row.lower select t) && actualOdd t) = (t == capIndex) := by
  by_cases he : t = capIndex
  · subst t
    simp only [rejectedByLowerAtCap, actualAtCap, Bool.false_eq_true, not_false_eq_true,
      decide_true, Bool.and_self, beq_self_eq_true]
  · by_cases hl : row.lower select t = true
    · simp [hl, he]
    · have hn : actualOdd t = false := Bool.eq_false_iff.mpr (fun h => by
        rcases covered t h with h' | h'
        · exact hl h'
        · exact he (by simpa only [Nat.mod_eq_of_lt ht] using (capCertified t).mp h'))
      simp [hn, he]

/-- For finite prefixes ending within the first period, the sole cap
is known to be truly odd and contributes exactly at its inclusion. -/
theorem exactCanonicalPrefix (n : Nat) (hn : n ≤ period) :
    countPrefix n actualOdd = n - residueMass p first n + (if capIndex < n then 1 else 0) := by
  let grid := List.range n
  let lo := row.lower select
  have h := List.length_eq_countP_add_countP lo (l := grid.filter actualOdd)
  have low : grid.countP (fun t => lo t && actualOdd t) = grid.countP lo := by
    apply List.countP_congr
    intro t _
    simp only [Bool.and_eq_true]
    exact ⟨And.left, fun ht => ⟨ht, sound t ht⟩⟩
  have high : grid.countP (fun t => decide (¬ lo t) && actualOdd t) = grid.count capIndex := by
    rw [List.count_eq_countP]
    apply List.countP_congr
    intro t ht
    exact Iff.of_eq (congrArg (· = true)
      (extraInFirstPeriod t (Nat.lt_of_lt_of_le (List.mem_range.mp ht) hn)))
  rw [← List.countP_eq_length_filter, List.countP_filter, List.countP_filter, low, high,
    List.nodup_range.count] at h
  simp only [List.mem_range] at h
  change countPrefix n actualOdd = countPrefix n (row.lower select) +
    (if capIndex < n then 1 else 0) at h
  rw [lowerPrefix] at h
  exact h

theorem exactCanonicalCount : countPrefix period actualOdd = 527803 := by
  rw [exactCanonicalPrefix _ (Nat.le_refl _)]
  decide +kernel

theorem endpointCounts :
    countPrefix capIndex actualOdd = 122715 ∧
    countPrefix (capIndex+1) actualOdd = 122716 ∧
    countPrefix (capIndex+1) (row.lower select) = 122715 := by
  rw [exactCanonicalPrefix capIndex (by decide), exactCanonicalPrefix (capIndex+1) (by decide),
    lowerPrefix]
  decide +kernel

theorem exactFirstTwoSamples : ExactPower p 1 (V 0) ∧ ExactPower p 2 (V first) :=
  ⟨root0.exactAtWrongDigit root1 0 (by decide) (by decide),
    root1.exactAtWrongDigit root2 first (by decide) (by decide)⟩

end A303656.Native727
