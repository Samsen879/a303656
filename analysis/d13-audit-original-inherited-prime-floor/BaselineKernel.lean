import PowerFloor
import FloorInputs
import NativeOrders

namespace D13PrimeFloor

open D13FactorRoute PrimewiseOrder ReceiptFold RouteKernel

def BlockHasInheritedFloor (b : StockCover.Block) : Prop :=
  ∀ p, IsPrime p → p ∣ b.modulus → inheritedFloor ≤ p

def CandidateBlockFloor (u : Nat) (b : StockCover.Block) : Prop :=
  ∀ p, IsPrime p → p ∣ u → p ∣ b.modulus → inheritedFloor ≤ p

structure BaselineWindow where
  block : StockCover.Block
  step : Nat
  first : Nat
  count : Nat

def BaselineWindow.Valid (w : BaselineWindow) : Prop :=
  w.block ∈ NativeD13.stock ∧ (w.block.id,w.step) ∈ NativeD13.orders ∧
  1 < w.step ∧ 0 < w.count ∧ w.first = orderFloor 2 w.step ∧
  w.first+w.step*(w.count-1) < inheritedFloor ∧
  inheritedFloor-1 < w.first+w.step*w.count

instance (w : BaselineWindow) : Decidable w.Valid :=
  inferInstanceAs (Decidable (_ ∧ _ ∧ _ ∧ _ ∧ _ ∧ _ ∧ _))

theorem inherited_source_threshold :
    upper / 2^160 = 4230241392 ∧ upper / 2^160 + 1 = inheritedFloor := by
  decide +kernel

theorem inherited_of_power_cover {w : BaselineWindow} (valid : w.Valid)
    (cover : PowerCover w.block.modulus w.first w.step 0 w.count) :
    BlockHasInheritedFloor w.block := by
  rcases valid with ⟨hBlock,hOrder,hStep,_,hFirst,_,hEnd⟩
  intro p hp hd
  by_cases hFloor : inheritedFloor ≤ p
  · exact hFloor
  · have hResidue := D13NativeBlockOrders.native_residues w.block hBlock w.step hOrder p hp hd
    rw [hFirst] at cover hEnd
    have hOne := exclude_power_cover_residue hStep (by have := hp.1; omega : 2 ≤ p)
      (by omega : p ≤ inheritedFloor-1) hResidue hEnd cover hd
    have hPrime := hp.1
    omega

/-- Only primes dividing both the candidate and a native block are needed
for the inherited-floor premise of the original route theorem. -/
theorem inherited_of_candidate_block_floors {u : Nat}
    (stock : u ∣ D13Gaussian.Native.stockR1)
    (floors : ∀ b ∈ NativeD13.stock, CandidateBlockFloor u b) :
    LargePrimeFactors u inheritedFloor := by
  intro p hp hpu
  have hProd : p ∣ exactProduct (NativeD13.stock.map StockCover.Block.modulus) := by
    rw [native_stock_identity.1]
    exact Nat.dvd_trans hpu stock
  obtain ⟨factor,hf,hpd⟩ := prime_divides_list_factor hp hProd
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hf
  exact floors b hb p hp hpu hpd

theorem block_floor_of_native_label {w : BaselineWindow} {b : StockCover.Block}
    (valid : w.Valid) (hb : b ∈ NativeD13.stock) (id : b.id = w.block.id)
    (h : BlockHasInheritedFloor w.block) : BlockHasInheritedFloor b := by
  rw [mem_eq_of_label_eq StockCover.Block.id native_stock_identity.2.2.1 hb valid.1 id]
  exact h

end D13PrimeFloor
