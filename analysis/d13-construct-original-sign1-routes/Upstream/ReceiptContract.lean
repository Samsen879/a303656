import Ledger
import ModularFold

namespace ReceiptFold

open ClipLedger

/-- A supplied arithmetic factor attached to exactly one identified interval. -/
structure Receipt where
  clip : Clip
  factor : Nat

def clips (rs : List Receipt) : List Clip := rs.map Receipt.clip

def factors (rs : List Receipt) : List Nat := rs.map Receipt.factor

private theorem chain_append {lo mid hi : Nat} {left right : List Clip}
    (hLeft : Chain lo mid left) (hRight : Chain mid hi right) :
    Chain lo hi (left ++ right) := by
  induction left generalizing lo with
  | nil =>
    change lo = mid at hLeft
    subst lo
    exact hRight
  | cons c cs ih =>
    obtain ⟨hLo, hLen, hTail⟩ := hLeft
    exact ⟨hLo, hLen, ih hTail⟩

/-- Adjacent checked blocks join without a gap or overlap, with their exact product reduced once. -/
theorem adjacent_compose {m lo mid hi a b : Nat} {left right : List Receipt}
    (hLeft : checkChain lo mid (clips left) = true)
    (hRight : checkChain mid hi (clips right) = true)
    (hA : a = modProduct m (factors left)) (hB : b = modProduct m (factors right)) :
    checkChain lo hi (clips (left ++ right)) = true ∧
      modProduct m (factors (left ++ right)) = (a * b) % m := by
  constructor
  · rw [clips, List.map_append]
    exact (check_chain_iff _ _ _).mpr
      (chain_append ((check_chain_iff _ _ _).mp hLeft) ((check_chain_iff _ _ _).mp hRight))
  · rw [hA, hB]
    simpa only [factors, List.map_append] using modProduct_append m (factors left) (factors right)

def checkWholeProduct (m n claim : Nat) (original : List Clip) (rs : List Receipt) : Bool :=
  wholeCertificate n original (clips rs) && decide (0 < m) &&
    decide (claim = modProduct m (factors rs))

theorem checkWholeProduct_iff (m n claim : Nat) (original : List Clip) (rs : List Receipt) :
    checkWholeProduct m n claim original rs = true ↔
      wholeCertificate n original (clips rs) = true ∧
        0 < m ∧ claim = exactProduct (factors rs) % m := by
  simp [checkWholeProduct, and_assoc, modProduct_exact]

/-- Coverage and the product are verified on projections of the same receipt list. -/
def reportUnit (m n claim : Nat) (original : List Clip) (rs : List Receipt) : Option Nat :=
  if checkWholeProduct m n claim original rs && decide (Nat.gcd claim m = 1)
  then some claim
  else none

theorem reportUnit_iff (m n claim out : Nat) (original : List Clip) (rs : List Receipt) :
    reportUnit m n claim original rs = some out ↔
      (checkWholeProduct m n claim original rs = true ∧ Nat.gcd claim m = 1) ∧ out = claim := by
  by_cases h : checkWholeProduct m n claim original rs = true ∧ Nat.gcd claim m = 1
  · simp [reportUnit, h, eq_comm]
  · simp [reportUnit, h]

/-- Every emitted value is a unit for a covered window with an exact reported residue. -/
theorem reportUnit_sound {m n claim out : Nat} {original : List Clip} {rs : List Receipt}
    (h : reportUnit m n claim original rs = some out) :
    0 < m ∧ Whole n original (clips rs) ∧
      out = exactProduct (factors rs) % m ∧ Nat.gcd (exactProduct (factors rs)) m = 1 := by
  obtain ⟨⟨hChecked, hUnit⟩, rfl⟩ := (reportUnit_iff _ _ _ _ _ _).mp h
  obtain ⟨hCoverage, hPos, hExact⟩ := (checkWholeProduct_iff _ _ _ _ _).mp hChecked
  refine ⟨hPos, whole_sound _ _ _ hCoverage, hExact, ?_⟩
  rw [← gcd_modProduct, modProduct_exact, ← hExact]
  exact hUnit

theorem reportUnit_none_of_missing_clip {m n claim : Nat}
    {original : List Clip} {rs : List Receipt} {c : Clip}
    (hOriginal : c ∈ original) (hMissing : c ∉ clips rs) :
    reportUnit m n claim original rs = none := by
  cases h : reportUnit m n claim original rs with
  | none => rfl
  | some out =>
    have hMatch := (reportUnit_sound h).2.1.matched
    exact False.elim (hMissing (hMatch.mem_iff.mpr hOriginal))

theorem reportUnit_none_of_shared_divisor {m n claim d x : Nat}
    {original : List Clip} {rs : List Receipt}
    (hD : 1 < d) (hMod : d ∣ m) (hFactor : d ∣ x) (hMem : x ∈ factors rs) :
    reportUnit m n claim original rs = none := by
  cases h : reportUnit m n claim original rs with
  | none => rfl
  | some out =>
    have hUnit := (reportUnit_sound h).2.2.2
    rw [← gcd_modProduct] at hUnit
    exact False.elim (nonunit_of_shared_divisor hD hMod hFactor hMem hUnit)

end ReceiptFold
