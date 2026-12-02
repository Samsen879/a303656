import Old32Part0
import Old33Part0
import Old35Part0

namespace D13PrimeFloor

open PrimewiseOrder D13FactorRoute

set_option maxRecDepth 6500
set_option maxHeartbeats 6500000

theorem inherited_for_original_candidate {u : Nat}
    (stock : u ∣ D13Gaussian.Native.stockR1)
    (remaining : ∀ b ∈ NativeD13.stock, (b.id=29 ∨ b.id=30 ∨ b.id=31) →
      CandidateBlockFloor u b) :
    LargePrimeFactors u inheritedFloor := by
  apply inherited_of_candidate_block_floors stock
  intro b hb
  have labels : NativeD13.stock.map StockCover.Block.id = [29,30,31,32,33,35] := by
    decide +kernel
  have h := List.mem_map_of_mem (f := StockCover.Block.id) hb
  rw [labels] at h
  simp only [List.mem_cons,List.not_mem_nil,or_false] at h
  rcases h with h29 | h30 | h31 | h32 | h33 | h35
  · exact remaining b hb (Or.inl h29)
  · exact remaining b hb (Or.inr (Or.inl h30))
  · exact remaining b hb (Or.inr (Or.inr h31))
  · intro p hp _ hd
    exact block_floor_of_native_label baseline32_valid hb (h32.trans baseline32_label.symm)
      inherited32_kernel p hp hd
  · intro p hp _ hd
    exact block_floor_of_native_label baseline33_valid hb (h33.trans baseline33_label.symm)
      inherited33_kernel p hp hd
  · intro p hp _ hd
    exact block_floor_of_native_label baseline35_valid hb (h35.trans baseline35_label.symm)
      inherited35_kernel p hp hd

theorem inherited_omission_control :
    ¬ ({baseline33 with count := baseline33.count-1} : BaselineWindow).Valid := by
  decide +kernel

theorem inherited_raw35_control :
    removed35 = 3650447809 ∧ removed35 < inheritedFloor ∧ removed35 % 46512 = 1 ∧
    unreduced35 = removed35*baseline35.block.modulus ∧
    checkPowerChunk baseline35.block.modulus removed35 46512 0 0 removedInverse35 = true ∧
    checkPowerChunk unreduced35 removed35 46512 0 0 removedInverse35 = false := by
  decide +kernel

end D13PrimeFloor
