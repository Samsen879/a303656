import Composition

namespace D13Conditional.Synthetic

open ClipLedger ReceiptFold

def terms (clipId : Nat) : List Nat := if clipId = 2 then [3,5] else [1]

def group : Clip := ⟨9, 0, 0, 4⟩

def reported : List Receipt := [⟨group, 1⟩]

theorem complete_group_products : AuthenticReceiptProducts 7 terms reported := by
  intro receipt hReceipt
  have hEq : receipt = ⟨group, 1⟩ := by simpa [reported] using hReceipt
  subst receipt
  decide +kernel

theorem complete_unit : reportUnit 7 4 1 [group] reported = some 1 := by
  have hLedger : wholeCertificate 4 [group] (clips reported) = true := by
    apply (whole_check_iff _ _ _).mpr
    simp [clips, reported, ordered, group, Clip.key, Chain]
  have hCheck : checkWholeProduct 7 4 1 [group] reported = true :=
    (checkWholeProduct_iff _ _ _ _ _).mpr ⟨hLedger, by decide, by decide +kernel⟩
  exact (reportUnit_iff _ _ _ _ _ _).mpr ⟨⟨hCheck, by decide⟩, rfl⟩

theorem complete_excludes_multiple {u : Nat} (hTerm : u ∈ terms 2) (hDiv : 7 ∣ u) : False :=
  whole_unit_excludes_term complete_group_products complete_unit
    (by decide) (by decide) (by decide) hTerm hDiv

end D13Conditional.Synthetic
