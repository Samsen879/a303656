import PowerFloor
import FloorInputs
import NativeOrders

namespace D13PrimeFloor

open RouteKernel PrimewiseOrder

structure FloorWindow where
  block : StockCover.Block
  step : Nat
  first : Nat
  count : Nat

def FloorWindow.Valid (w : FloorWindow) : Prop :=
  w.block ∈ NativeD13.stock ∧ (w.block.id,w.step) ∈ NativeD13.orders ∧
  1 < w.step ∧ 0 < w.count ∧ w.first = orderFloor inheritedFloor w.step ∧
  w.first+w.step*(w.count-1) < revisedFloor ∧
  revisedFloor-1 < w.first+w.step*w.count

instance (w : FloorWindow) : Decidable w.Valid := inferInstanceAs (Decidable
  (_ ∧ _ ∧ _ ∧ _ ∧ _ ∧ _ ∧ _))

theorem floor_of_power_cover {w : FloorWindow} (valid : w.Valid)
    (cover : PowerCover w.block.modulus w.first w.step 0 w.count) :
    ∀ p, IsPrime p → p ∣ w.block.modulus → inheritedFloor ≤ p → revisedFloor ≤ p := by
  rcases valid with ⟨hBlock,hOrder,hStep,_,hFirst,_,hEnd⟩
  intro p hp hd hBaseline
  by_cases hFloor : revisedFloor ≤ p
  · exact hFloor
  · have hResidue := D13NativeBlockOrders.native_residues w.block hBlock w.step hOrder p hp hd
    rw [hFirst] at cover hEnd
    have hOne := exclude_power_cover_residue hStep hBaseline
      (by omega : p ≤ revisedFloor-1) hResidue hEnd cover hd
    have hPrime := hp.1
    omega

end D13PrimeFloor
