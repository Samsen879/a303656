import Ledger

namespace ClipLedger

/-- Materialize an owner run as the exact list of (clip ID, owner) pairs. -/
def expandRun (c : Clip) : List (Nat × Nat) :=
  (List.range' c.lo (c.hi - c.lo)).map fun i => (i, c.plan)

def expand (runs : List Clip) : List (Nat × Nat) :=
  runs.flatMap expandRun

theorem mem_expandRun (c : Clip) (i p : Nat) :
    (i, p) ∈ expandRun c ↔ c.Covers i ∧ c.plan = p := by
  have hRange : i ∈ List.range' c.lo (c.hi - c.lo) ↔ c.Covers i := by
    simp only [List.mem_range', Nat.one_mul, Clip.Covers]
    constructor
    · rintro ⟨off, hOff, hEq⟩
      omega
    · rintro ⟨hLo, hHi⟩
      exact ⟨i - c.lo, by omega, by omega⟩
  simp only [expandRun, List.mem_map, Prod.mk.injEq]
  constructor
  · rintro ⟨j, hj, rfl, hp⟩
    exact ⟨hRange.mp hj, hp⟩
  · rintro ⟨hi, hp⟩
    exact ⟨i, hRange.mpr hi, rfl, hp⟩

@[simp] theorem mem_expand_cons (c : Clip) (cs : List Clip) (i p : Nat) :
    (i, p) ∈ expand (c :: cs) ↔ (c.Covers i ∧ c.plan = p) ∨ (i, p) ∈ expand cs := by
  simp [expand, List.flatMap_cons, mem_expandRun]

@[simp] theorem expand_nil : expand [] = [] := rfl

/-- Expanding the run chain gives every ID in the half-open range in order, exactly once. -/
theorem chain_expanded_ids {lo hi : Nat} {runs : List Clip} (h : Chain lo hi runs) :
    (expand runs).map Prod.fst = List.range' lo (hi - lo) := by
  induction runs generalizing lo with
  | nil =>
    change lo = hi at h
    subst hi
    simp
  | cons c cs ih =>
    obtain ⟨rfl, hLen, hTail⟩ := h
    have hEnd : c.hi ≤ hi := chain_start_le_stop hTail
    have hFirst : c.lo + (c.hi - c.lo) = c.hi := by omega
    have hTotal : (c.hi - c.lo) + (hi - c.hi) = hi - c.lo := by omega
    have hIds : (expandRun c).map Prod.fst = List.range' c.lo (c.hi - c.lo) := by
      simp [expandRun, List.map_map, Function.comp_def]
    change (expandRun c ++ expand cs).map Prod.fst = _
    rw [List.map_append, hIds, ih hTail]
    simpa only [hFirst, hTotal] using
      (List.range'_append_1 (s := c.lo) (m := c.hi - c.lo) (n := hi - c.hi))

/-- The expanded sorted report agrees with the expanded original list, including owners. -/
theorem whole_expanded {n : Nat} {original reported : List Clip}
    (h : wholeCertificate n original reported = true) :
    expand (ordered reported) = expand (ordered original) ∧
      (expand (ordered reported)).map Prod.fst = List.range n := by
  obtain ⟨_, hMatch, hChain⟩ := (whole_check_iff n original reported).mp h
  exact ⟨congrArg expand hMatch.symm,
    by simpa only [Nat.sub_zero, ← List.range_eq_range'] using chain_expanded_ids hChain⟩

end ClipLedger
