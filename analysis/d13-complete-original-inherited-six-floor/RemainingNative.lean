import Block31Scope
import Old29Part0
import Old30Part0

namespace D13PrimeFloor

theorem inherited_formerly_open_blocks {b : StockCover.Block}
    (hb : b ∈ NativeD13.stock) (id : b.id=29 ∨ b.id=30 ∨ b.id=31) :
    BlockHasInheritedFloor b := by
  rcases id with h29 | h30 | h31
  · exact block_floor_of_native_label baseline29_valid hb
      (h29.trans baseline29_label.symm) inherited29_kernel
  · exact block_floor_of_native_label baseline30_valid hb
      (h30.trans baseline30_label.symm) inherited30_kernel
  · exact inherited31_native hb h31

/-- This is the precise input still required by the previous
`inherited_for_original_candidate` theorem. -/
theorem inherited_formerly_open_candidate_blocks (u : Nat) :
    ∀ b ∈ NativeD13.stock, (b.id=29 ∨ b.id=30 ∨ b.id=31) →
      CandidateBlockFloor u b := by
  intro b hb hid p hp _ hd
  exact inherited_formerly_open_blocks hb hid p hp hd

theorem inherited29_omitted_tail_rejected :
    ¬ ({baseline29 with count := baseline29.count-1} : BaselineWindow).Valid := by
  decide +kernel

theorem inherited30_omitted_tail_rejected :
    ¬ ({baseline30 with count := baseline30.count-1} : BaselineWindow).Valid := by
  decide +kernel

end D13PrimeFloor
