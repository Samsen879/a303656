import StockCover

namespace StockCover.Controls

open ClipLedger ReceiptFold

/-- These labels and edges match the archived D13 rank row. The moduli are synthetic. -/
def b30 : Block := ⟨30, 2⟩
def b31 : Block := ⟨31, 3⟩
def b33 : Block := ⟨33, 5⟩
def table : List Block := [b30, b31, b33]
def leftEdge : List Nat := [30, 31]
def rightEdge : List Nat := [31, 33]
def edges : List (List Nat) := [leftEdge, rightEdge]

def clip : Clip := ⟨0, 0, 0, 1⟩
def candidateReceipt (selected : List Nat) : Receipt :=
  ⟨clip, 15 % combinedModulus table selected⟩
def clearReceipt : Receipt := ⟨clip, 7⟩

theorem prime3 : IsPrime 3 := by
  refine ⟨by decide, ?_⟩
  intro d hLo hHi
  have h : d = 2 := by omega
  subst d
  decide +kernel

theorem prime5 : IsPrime 5 := by
  refine ⟨by decide, ?_⟩
  intro d hLo hHi
  have h : d = 2 ∨ d = 3 ∨ d = 4 := by omega
  rcases h with rfl | rfl | rfl <;> decide +kernel

def rightCandidate (selected : List Nat) :
    CandidateWitness table edges selected [candidateReceipt selected] where
  edge := rightEdge
  edge_mem := by decide +kernel
  receipt := candidateReceipt selected
  receipt_mem := List.mem_cons_self
  localProduct := 15
  recorded := Nat.mod_mod _ _
  primeAt := by
    intro block ht he
    simp only [table, List.mem_cons, List.not_mem_nil, or_false] at ht
    rcases ht with rfl | rfl | rfl
    · exact False.elim ((by decide +kernel : b30.id ∉ rightEdge) he)
    · exact ⟨3, prime3, by decide +kernel, by decide +kernel⟩
    · exact ⟨5, prime5, by decide +kernel, by decide +kernel⟩

theorem good_cover : checkCover table edges [31] = true := by
  decide +kernel

theorem alternate_cover : checkCover table edges [30, 33] = true := by
  decide +kernel

theorem missed_cover : checkCover table edges [30] = false := by
  decide +kernel

theorem missing_stock_id : checkCover [b30] [rightEdge] [31] = false := by
  decide +kernel

theorem right_witness_blocks31 :
    reportUnit (combinedModulus table [31]) 1 0 [clip] [candidateReceipt [31]] = none :=
  witness_rejects_unit good_cover (rightCandidate [31])

theorem right_witness_blocks30_33 :
    reportUnit (combinedModulus table [30, 33]) 1 5 [clip] [candidateReceipt [30, 33]] = none :=
  witness_rejects_unit alternate_cover (rightCandidate [30, 33])

private theorem clip_covered (r : Receipt) (h : r.clip = clip) :
    wholeCertificate 1 [clip] (clips [r]) = true := by
  have hClips : clips [r] = [clip] := by simp [clips, h]
  have hOrder : ordered [clip] = [clip] := by simp [ordered]
  apply (whole_check_iff _ _ _).mpr
  rw [hClips, hOrder]
  exact ⟨by decide +kernel, rfl, by simp [Chain, clip]⟩

/-- The same candidate and complete window give a unit when the right edge is missed. -/
theorem missed_edge_unit :
    reportUnit (combinedModulus table [30]) 1 1 [clip] [candidateReceipt [30]] = some 1 := by
  apply (reportUnit_iff _ _ _ _ _ _).mpr
  refine ⟨⟨(checkWholeProduct_iff _ _ _ _ _).mpr
    ⟨clip_covered (candidateReceipt [30]) rfl, by decide +kernel, by decide +kernel⟩, ?_⟩, rfl⟩
  decide +kernel

theorem missed_edge_countermodel :
    checkCover table edges [30] = false ∧
      Nonempty (CandidateWitness table edges [30] [candidateReceipt [30]]) ∧
      reportUnit (combinedModulus table [30]) 1 1 [clip] [candidateReceipt [30]] = some 1 :=
  ⟨missed_cover, ⟨rightCandidate [30]⟩, missed_edge_unit⟩

theorem covered_unit :
    reportUnit (combinedModulus table [31]) 1 1 [clip] [clearReceipt] = some 1 := by
  apply (reportUnit_iff _ _ _ _ _ _).mpr
  refine ⟨⟨(checkWholeProduct_iff _ _ _ _ _).mpr
    ⟨clip_covered clearReceipt rfl, by decide +kernel, by decide +kernel⟩, ?_⟩, rfl⟩
  decide +kernel

end StockCover.Controls
