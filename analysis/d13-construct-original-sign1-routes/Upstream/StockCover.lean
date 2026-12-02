import ReceiptContract

namespace StockCover

open ClipLedger ReceiptFold

structure Block where
  id : Nat
  modulus : Nat
  deriving DecidableEq

def selectedBlocks (table : List Block) (selected : List Nat) : List Block :=
  table.filter fun block => selected.contains block.id

/-- An edge is hit only by a selected ID that has a supplied stock block. -/
def checkCover (table : List Block) (edges : List (List Nat)) (selected : List Nat) : Bool :=
  edges.all fun edge => (selectedBlocks table selected).any fun block => edge.contains block.id

theorem checkCover_iff (table : List Block) (edges : List (List Nat)) (selected : List Nat) :
    checkCover table edges selected = true ↔
      ∀ edge ∈ edges, ∃ block ∈ table, block.id ∈ selected ∧ block.id ∈ edge := by
  simp only [checkCover, List.all_eq_true, List.any_eq_true, selectedBlocks,
    List.mem_filter, List.contains_iff_mem, and_assoc]

/-- The reporter must use this same modulus assembled from the selected stock blocks. -/
def combinedModulus (table : List Block) (selected : List Nat) : Nat :=
  exactProduct ((selectedBlocks table selected).map Block.modulus)

def IsPrime (p : Nat) : Prop :=
  1 < p ∧ ∀ d, 1 < d → d < p → ¬ d ∣ p

/-- Domain input for one candidate. The obstructing prime can depend on the block hit. -/
structure CandidateWitness (table : List Block) (edges : List (List Nat))
    (selected : List Nat) (rs : List Receipt) where
  edge : List Nat
  edge_mem : edge ∈ edges
  receipt : Receipt
  receipt_mem : receipt ∈ rs
  localProduct : Nat
  recorded : receipt.factor % combinedModulus table selected =
    localProduct % combinedModulus table selected
  primeAt : ∀ block ∈ table, block.id ∈ edge →
    ∃ p, IsPrime p ∧ p ∣ localProduct ∧ p ∣ block.modulus

/-- A checked intersection turns the domain witness into a common prime for the fixed fold. -/
theorem shared_prime {table : List Block} {edges : List (List Nat)}
    {selected : List Nat} {rs : List Receipt}
    (hCover : checkCover table edges selected = true) (w : CandidateWitness table edges selected rs) :
    ∃ block ∈ selectedBlocks table selected, block.id ∈ w.edge ∧
      ∃ p, IsPrime p ∧ p ∣ w.receipt.factor ∧ p ∣ block.modulus ∧
        p ∣ combinedModulus table selected := by
  obtain ⟨block, hTable, hSelected, hEdge⟩ :=
    (checkCover_iff _ _ _).mp hCover w.edge w.edge_mem
  obtain ⟨p, hPrime, hFactor, hStock⟩ := w.primeAt block hTable hEdge
  have hBlock : block ∈ selectedBlocks table selected :=
    List.mem_filter.mpr ⟨hTable, List.contains_iff_mem.mpr hSelected⟩
  have hMod : p ∣ combinedModulus table selected :=
    dvd_exactProduct_of_mem (List.mem_map_of_mem hBlock) hStock
  have hRecorded : p ∣ w.receipt.factor % combinedModulus table selected := by
    rw [w.recorded]
    exact (Nat.dvd_mod_iff hMod).mpr hFactor
  exact ⟨block, hBlock, hEdge, p, hPrime, (Nat.dvd_mod_iff hMod).mp hRecorded, hStock, hMod⟩

theorem witness_rejects_unit {table : List Block} {edges : List (List Nat)} {selected : List Nat}
    {n claim : Nat} {original : List Clip} {rs : List Receipt}
    (hCover : checkCover table edges selected = true) (w : CandidateWitness table edges selected rs) :
    reportUnit (combinedModulus table selected) n claim original rs = none := by
  obtain ⟨_, _, _, p, hPrime, hFactor, _, hModulus⟩ := shared_prime hCover w
  exact reportUnit_none_of_shared_divisor hPrime.1 hModulus hFactor
    (List.mem_map_of_mem w.receipt_mem)

/-- Candidate classification is supplied separately from the verified cover and reporter. -/
theorem wholeUnit_excludes {α : Type u} {table : List Block} {edges : List (List Nat)}
    {selected : List Nat} {n claim out : Nat} {original : List Clip} {rs : List Receipt}
    (eligible : α → Prop)
    (classify : ∀ candidate, eligible candidate → Nonempty (CandidateWitness table edges selected rs))
    (hCover : checkCover table edges selected = true)
    (hUnit : reportUnit (combinedModulus table selected) n claim original rs = some out) :
    ∀ candidate, ¬ eligible candidate := by
  intro candidate hCandidate
  obtain ⟨w⟩ := classify candidate hCandidate
  have hReject : reportUnit (combinedModulus table selected) n claim original rs = none :=
    witness_rejects_unit hCover w
  rw [hReject] at hUnit
  cases hUnit

end StockCover
