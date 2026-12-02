import NativeOrderData
import NativeFactorRoute

namespace D13NativeBlockOrders

open PrimewiseOrder RouteKernel

set_option maxRecDepth 6000
set_option maxHeartbeats 3000000

def checkPair (b : StockCover.Block) (m : Nat) : Bool :=
  allRows.any (fun r => (r.id == b.id) && (r.order == m) && checkInverseOrder b.modulus r)

def checkNative : Bool :=
  NativeD13.stock.all (fun b => NativeD13.orders.all (fun e =>
    if e.1 = b.id then checkPair b e.2 else true))

theorem six_original_orders_checked :
    allRows.map (fun r => (r.id,r.order)) = NativeD13.orders ∧
      allRows.length = 6 ∧ checkNative = true := by
  decide +kernel

theorem native_primewise_order {b : StockCover.Block} {m p : Nat}
    (hb : b∈NativeD13.stock) (hm : (b.id,m)∈NativeD13.orders)
    (hp : IsPrime p) (hd : p∣b.modulus) :
    ExactOrder 3 p m := by
  have hB := List.all_eq_true.mp six_original_orders_checked.2.2 b hb
  have hM := List.all_eq_true.mp hB (b.id,m) hm
  have hPair : checkPair b m = true := by simpa using hM
  obtain ⟨r,_,hR⟩ := List.any_eq_true.mp hPair
  obtain ⟨hh,hCheck⟩ := Bool.and_eq_true_iff.mp hR
  have hOrder : r.order=m := beq_iff_eq.mp (Bool.and_eq_true_iff.mp hh).2
  exact hOrder ▸ inverse_order_sound hCheck hp hd

/-- Discharge the actual blockwise residue premise for all six original blocks. -/
theorem native_residues : D13FactorRoute.NativePrimeResidues := by
  intro b hb m hm p hp hd
  exact prime_residue_of_order hp (native_primewise_order hb hm hp hd)

theorem original_route_with_checked_residues {x : Nat}
    (hLo : D13FactorRoute.lower ≤ D13FactorRoute.physical x)
    (hHi : D13FactorRoute.physical x ≤ D13FactorRoute.upper)
    (hU : D13FactorRoute.nativeU x∣D13Gaussian.Native.stockR1)
    (large : D13FactorRoute.LargePrimeFactors (D13FactorRoute.nativeU x) NativeD13.primeFloor) :
    ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders,
      D13FactorRoute.RoutedQuotient (D13FactorRoute.nativeU x) r ∧
        routeAt r NativeD13.firstU NativeD13.stepU x = true :=
  D13FactorRoute.original_route_from_prime_factors native_residues hLo hHi hU large

end D13NativeBlockOrders
