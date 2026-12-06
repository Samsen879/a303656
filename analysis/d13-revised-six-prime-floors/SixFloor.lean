import FloorRoute
import FloorControls
import Block29Part0
import Block30Part0
import Block31Part0
import Block32Part0
import Block33Part0

namespace D13PrimeFloor

open D13FactorRoute PrimewiseOrder RouteKernel

set_option maxRecDepth 6500
set_option maxHeartbeats 6500000

private theorem transfer_floor {b : StockCover.Block} {w : FloorWindow}
    (hb : b ∈ NativeD13.stock) (hw : w.Valid) (same : b.id = w.block.id)
    (floor : ∀ p, IsPrime p → p ∣ w.block.modulus → inheritedFloor ≤ p → revisedFloor ≤ p) :
    ∀ p, IsPrime p → p ∣ b.modulus → inheritedFloor ≤ p → revisedFloor ≤ p := by
  rw [mem_eq_of_label_eq StockCover.Block.id native_stock_identity.2.2.1 hb hw.1 same]
  exact floor

theorem five_remaining_block_floors : OtherBlocksHaveRevisedFloor := by
  intro b hb not35
  have labels : NativeD13.stock.map StockCover.Block.id = [29,30,31,32,33,35] := by
    decide +kernel
  have idMem := List.mem_map_of_mem (f := StockCover.Block.id) hb
  rw [labels] at idMem
  simp only [List.mem_cons, List.not_mem_nil, or_false] at idMem
  rcases idMem with h29 | h30 | h31 | h32 | h33 | h35
  · exact transfer_floor hb window29_valid (h29.trans window29_label.symm) floor29_checked
  · exact transfer_floor hb window30_valid (h30.trans window30_label.symm) floor30_checked
  · exact transfer_floor hb window31_valid (h31.trans window31_label.symm) floor31_checked
  · exact transfer_floor hb window32_valid (h32.trans window32_label.symm) floor32_checked
  · exact transfer_floor hb window33_valid (h33.trans window33_label.symm) floor33_checked
  · exact False.elim (not35 h35)

theorem six_revised_prime_floor {u : Nat} (stock : u ∣ D13Gaussian.Native.stockR1)
    (baseline : LargePrimeFactors u inheritedFloor) : LargePrimeFactors u revisedFloor :=
  revised_large_from_other_blocks stock baseline five_remaining_block_floors

theorem original_route_with_inherited_floor {x : Nat}
    (hLo : lower ≤ physical x) (hHi : physical x ≤ upper)
    (stock : nativeU x ∣ D13Gaussian.Native.stockR1)
    (baseline : LargePrimeFactors (nativeU x) inheritedFloor) :
    ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders,
      RoutedQuotient (nativeU x) r ∧
        routeAt r NativeD13.firstU NativeD13.stepU x = true :=
  original_route_with_partial_floor hLo hHi stock baseline five_remaining_block_floors

theorem original_sign1_geometry :
    scale=44207255603145529268429377537 ∧
    lower=6052340913597920775225260228174851431103096879347420921089 ∧
    upper=6182504721181719864649965336131991909024182184542026695705 ∧
    NativeD13.primeFloor=296728550909 ∧
    routes NativeD13.primeFloor NativeD13.orders = NativeD13.expectedRoutes ∧
    NativeD13.expectedRoutes.length=27 ∧
    NativeD13.expectedRoutes.all (fun r => decide (scale*r.floor ≤ lower)) = true ∧
    upper < scale*revisedFloor^3 := by
  decide +kernel

theorem window29_omitted_tail_rejected :
    ¬ ({window29 with count := window29.count-1} : FloorWindow).Valid := by
  decide +kernel

end D13PrimeFloor
