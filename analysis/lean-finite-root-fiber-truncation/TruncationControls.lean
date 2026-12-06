import RootFiberTruncation

open MovingOffset.ClockLift MovingOffset.ValuationShells MovingOffset.PeriodicTruncation

namespace TruncationControls

def active (a : Nat) : Bool := a == 1 || a == 3

def offset (a : Nat) : Nat := if a = 1 then 2 else 8

def value (n : Nat) : Int :=
  if active (n%4) then 3 * ((n/4 : Nat) - (offset (n%4) : Int)) else 1

def digit (a i : Nat) : Nat := offset a % 3^i

private theorem certifiedRow (a : Nat) (ha : a < 4) (onRow : active a) (i : Nat) :
    RootClass (fun k => value (a+4*k)) 3 1 i (digit a i) := by
  refine ⟨Nat.mod_lt _ (Nat.pow_pos (by decide)), ?_⟩
  intro k
  have hmod : (a+4*k)%4 = a := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha]
  have hq : (a+4*k)/4 = k := by
    rw [Nat.add_mul_div_left _ _ (by decide), Nat.div_eq_of_lt ha, Nat.zero_add]
  have hv : value (a+4*k) = 3 * ((k : Int) - (offset a : Int)) := by
    simp only [value, hmod, hq, if_pos onRow]
  rw [hv, Nat.add_comm 1 i, Int.pow_succ']
  change ((3 : Nat) : Int) * (((3 : Nat) : Int)^i) ∣
    ((3 : Nat) : Int) * ((k : Int) - (offset a : Int)) ↔ _
  rw [Int.mul_dvd_mul_iff_left (by decide : ((3 : Nat) : Int) ≠ 0)]
  change Congruent (((3 : Nat) : Int)^i) (k : Int) (offset a : Int) ↔ k%3^i=offset a%3^i
  rw [congruent_iff_remainder, ← Int.natCast_pow, ← Int.natCast_emod, ← Int.natCast_emod,
    Int.natCast_inj]

def fixture : RootFiberUnion where
  p := 3
  width := 4
  depth := 2
  hp := by decide
  hw := by decide
  value := value
  active := active
  base := fun _ => 1
  digit := digit
  certified := fun a ha onRow i _ => certifiedRow a ha onRow i

def select (_ i : Nat) : Bool := i == 1

def observed (n : Nat) : Bool :=
  fixture.lower select n || (active (n%4) && (value n == 0))

theorem observedPolicy (n : Nat) : observed n = true ↔ fixture.policy select (fun _ => true) n := by
  simp only [observed, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq]
  constructor
  · rintro (h | ⟨ha, hz⟩)
    · exact (fixture.policySandwich select (fun _ => true) n).1 h
    · exact ⟨ha, Or.inl ⟨rfl, hz⟩⟩
  · rintro ⟨ha, (⟨_, hz⟩ | ⟨i, hs, hr⟩)⟩
    · exact Or.inr ⟨ha, hz⟩
    · have hi : i = 1 := by simpa [select] using hs
      subst i
      exact Or.inl ((fixture.lower_iff select n).mpr ⟨1, by decide, hs, ha, hr⟩)

theorem sound (n : Nat) (h : fixture.lower select n) : observed n := by
  exact (observedPolicy n).mpr ((fixture.policySandwich select (fun _ => true) n).1 h)

theorem covered (n : Nat) (h : observed n) : fixture.lower select n ∨ fixture.cap n := by
  exact (fixture.policySandwich select (fun _ => true) n).2 ((observedPolicy n).mp h)

theorem twoGenuineRows :
    fixture.period = 36 ∧
    (List.range 4).filter fixture.active = [1,3] ∧
    fixture.capAddress 1 = 9 ∧ fixture.capAddress 3 = 35 ∧
    countPrefix 36 (fixture.lower select) = 4 ∧ countPrefix 36 fixture.cap = 2 := by
  decide +kernel

theorem explicitEndpointControl :
    crossings fixture.period 12 33 = 1 ∧
    remainder fixture.period (fixture.lower select) 12 = 1 ∧
    remainder fixture.period (fixture.lower select) 45 = 0 ∧
    fixture.capPrefix (12%fixture.period) = 1 ∧
    fixture.capPrefix (45%fixture.period) = 0 ∧
    countWindow 12 33 fixture.cap = 1 ∧
    countWindow 12 34 fixture.cap = 2 := by
  decide +kernel

theorem boundIsTight :
    ∃ extra : Nat, extra = 1 ∧ extra ≤ countWindow 12 33 fixture.cap ∧
      extra + fixture.capPrefix (12%fixture.period) =
        crossings fixture.period 12 33 * countPrefix fixture.width fixture.active +
          fixture.capPrefix (45%fixture.period) := by
  obtain ⟨extra, balance, bound, _⟩ :=
    fixture.truncationBound select observed 12 33 (fun n _ _ => sound n) (fun n _ _ => covered n)
  change 5 = 4+extra at balance
  have hextra : extra = 1 := by omega
  exact ⟨extra, hextra, bound, by rw [hextra]; decide +kernel⟩

theorem scaledControl :
    ∃ extra : Nat, extra = 1 ∧ (12 : Int) = (-36 : Int) - (-12 : Int) + 36*(extra : Int) := by
  obtain ⟨extra, balance, _, _⟩ :=
    fixture.scaledTruncationBound select observed 12 33 (fun n _ _ => sound n) (fun n _ _ => covered n)
  change (12 : Int) = (-36 : Int) - (-12 : Int) + 36*(extra : Int) at balance
  exact ⟨extra, by omega, balance⟩

/-- The admitted zero at 35 saturates the cap error on [12,45).
A window ending at 35 excludes the zero; increasing the end to 36 includes it. -/
theorem zeroCounterexample :
    value 35 = 0 ∧ fixture.cap 35 = true ∧
    fixture.lower select 35 = false ∧ observed 35 = true ∧
    countWindow 12 33 (fixture.lower select) = 3 ∧ countWindow 12 33 observed = 4 ∧
    countWindow 12 23 observed = 3 ∧ countWindow 12 24 observed = 4 := by
  decide +kernel

end TruncationControls

#print axioms MovingOffset.PeriodicTruncation.periodicPrefix
#print axioms MovingOffset.PeriodicTruncation.periodicWindow
#print axioms MovingOffset.PeriodicTruncation.periodicTruncationBound
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.shell_iff
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.policySandwich
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.shellCount
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.zeroInCap
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.lowerPeriodic
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.capPrefix_exact
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.capMass
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.capWindow
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.truncationBound
#print axioms MovingOffset.PeriodicTruncation.RootFiberUnion.scaledTruncationBound
#print axioms TruncationControls.observedPolicy
#print axioms TruncationControls.twoGenuineRows
#print axioms TruncationControls.explicitEndpointControl
#print axioms TruncationControls.boundIsTight
#print axioms TruncationControls.scaledControl
#print axioms TruncationControls.zeroCounterexample
