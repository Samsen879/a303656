import ReceiptContract

namespace ReceiptFold.Controls

open ClipLedger ReceiptFold

def firstClip : Clip := ⟨10, 7, 0, 1⟩
def middleClip : Clip := ⟨10, 8, 1, 2⟩
def lastClip : Clip := ⟨20, 0, 2, 4⟩

def first : Receipt := ⟨firstClip, 37⟩
def middle : Receipt := ⟨middleClip, 71⟩
def last : Receipt := ⟨lastClip, 38⟩

def original : List Clip := [firstClip, middleClip, lastClip]
def leftBlock : List Receipt := [first, middle]
def rightBlock : List Receipt := [last]
def merged : List Receipt := leftBlock ++ rightBlock
def omitted : List Receipt := [first, last]
def nonunitReceipts : List Receipt := [first, ⟨middleClip, 14⟩, last]

theorem split_merge :
    checkChain 0 4 (clips merged) = true ∧
      modProduct 35 (factors merged) = (2 * 3) % 35 :=
  adjacent_compose (mid := 2) (left := leftBlock) (right := rightBlock)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem original_coverage : wholeCertificate 4 original original = true := by
  have hOrder : ordered original = original := by
    simp [ordered, original, byStart, firstClip, middleClip, lastClip, List.mergeSort]
  apply (whole_check_iff _ _ _).mpr
  rw [hOrder]
  exact ⟨by decide +kernel, rfl, (check_chain_iff _ _ _).mp split_merge.1⟩

theorem merged_report : reportUnit 35 4 6 original merged = some 6 := by
  have hChecked : checkWholeProduct 35 4 6 original merged = true :=
    (checkWholeProduct_iff _ _ _ _ _).mpr ⟨original_coverage, by decide, by decide +kernel⟩
  exact (reportUnit_iff _ _ _ _ _ _).mpr ⟨⟨hChecked, by decide +kernel⟩, rfl⟩

/-- Omitting 71 preserves residue 6 and gcd 1, while removing its original clip. -/
theorem omission_arithmetic_equal :
    modProduct 35 (factors omitted) = modProduct 35 (factors merged) ∧
      Nat.gcd (modProduct 35 (factors omitted)) 35 = 1 := by
  decide +kernel

theorem omission_rejected (claim : Nat) : reportUnit 35 4 claim original omitted = none :=
  reportUnit_none_of_missing_clip (c := middleClip) (by decide +kernel) (by decide +kernel)

theorem nonunit_exact : checkWholeProduct 35 4 14 original nonunitReceipts = true :=
  (checkWholeProduct_iff _ _ _ _ _).mpr ⟨original_coverage, by decide, by decide +kernel⟩

theorem nonunit_gcd : Nat.gcd (modProduct 35 (factors nonunitReceipts)) 35 = 7 := by
  decide +kernel

theorem nonunit_rejected (claim : Nat) : reportUnit 35 4 claim original nonunitReceipts = none :=
  reportUnit_none_of_shared_divisor (d := 7) (x := 14)
    (by decide) (by decide) (by decide) (by decide +kernel)

theorem nonunit_survives_extension :
    Nat.gcd (modProduct 35 [38, 9, 14, 37]) 35 ≠ 1 ∧
      ¬ ∃ inv : Nat, (modProduct 35 [38, 9, 14, 37] * inv) % 35 = 1 % 35 := by
  have hSub : [14] ⊆ [38, 9, 14, 37] := by
    intro x hx
    simp at hx
    simp [hx]
  have hMem : 14 ∈ [14] := by decide
  exact ⟨nonunit_of_superset hSub hMem (d := 7) (by decide) (by decide) (by decide),
    no_inverse_of_superset hSub hMem (d := 7) (by decide) (by decide) (by decide)⟩

theorem forged_coprime_claim : Nat.gcd 11 35 = 1 ∧ reportUnit 35 4 11 original merged = none := by
  refine ⟨by decide +kernel, ?_⟩
  have hBad : checkWholeProduct 35 4 11 original merged ≠ true := by
    intro h
    have hExact := ((checkWholeProduct_iff _ _ _ _ _).mp h).2.2
    exact (by decide +kernel : 11 ≠ exactProduct (factors merged) % 35) hExact
  simp [reportUnit, hBad]

theorem zero_modulus_rejected (n claim : Nat) (manifest : List Clip) (rs : List Receipt) :
    reportUnit 0 n claim manifest rs = none := by
  simp [reportUnit, checkWholeProduct]

end ReceiptFold.Controls
