import NativeFloor
import NativeOrders

namespace D13PrimeFloor

open D13FactorRoute PrimewiseOrder ReceiptFold RouteKernel

set_option maxRecDepth 6000
set_option maxHeartbeats 3000000

/-- The five residual local obligations. The lower baseline is kept explicit. -/
def OtherBlocksHaveRevisedFloor : Prop :=
  ∀ b ∈ NativeD13.stock, b.id ≠ 35 →
    ∀ p, IsPrime p → p ∣ b.modulus → inheritedFloor ≤ p → revisedFloor ≤ p

theorem revised_large_from_other_blocks {u : Nat}
    (stock : u ∣ D13Gaussian.Native.stockR1)
    (old : LargePrimeFactors u inheritedFloor)
    (others : OtherBlocksHaveRevisedFloor) : LargePrimeFactors u revisedFloor := by
  intro p hp hpu
  have hProd : p ∣ exactProduct (NativeD13.stock.map StockCover.Block.modulus) := by
    rw [native_stock_identity.1]
    exact Nat.dvd_trans hpu stock
  obtain ⟨y,hy,hyDvd⟩ := prime_divides_list_factor hp hProd
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hy
  by_cases hid : b.id=35
  · have hb35 : b=block35 := mem_eq_of_label_eq StockCover.Block.id
      native_stock_identity.2.2.1 hb block35_progression_identity.2.1
      (hid.trans block35_progression_identity.1.symm)
    exact block35_revised_bound hp (hb35 ▸ hyDvd) (old p hp hpu)
  · exact others b hb hid p hp hyDvd (old p hp hpu)

theorem original_row_floors_below_physical_cut :
    (routes NativeD13.primeFloor NativeD13.orders).all
      (fun r => decide (scale*r.floor ≤ lower)) = true := by
  decide +kernel

/-- The original rows and their original floor data remain usable with the
revised cube floor. The physical lower cut already enforces every row floor. -/
theorem original_route_with_partial_floor {x : Nat}
    (hLo : lower ≤ physical x) (hHi : physical x ≤ upper)
    (stock : nativeU x ∣ D13Gaussian.Native.stockR1)
    (baseline : LargePrimeFactors (nativeU x) inheritedFloor)
    (others : OtherBlocksHaveRevisedFloor) :
    ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders,
      RoutedQuotient (nativeU x) r ∧
        routeAt r NativeD13.firstU NativeD13.stepU x = true := by
  have floorMet (r : Route) (hr : r ∈ routes NativeD13.primeFloor NativeD13.orders) :
      r.floor ≤ nativeU x := by
    have h := of_decide_eq_true (List.all_eq_true.mp original_row_floors_below_physical_cut r hr)
    exact Nat.le_of_mul_le_mul_left (Nat.le_trans h hLo) (by decide +kernel)
  have checked := D13NativeBlockOrders.native_residues
  have hSplit := original_two_factors_with_revised_floor hLo hHi
    (revised_large_from_other_blocks stock baseline others)
  have data : ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders,
      (nativeU x)%r.modulus=1%r.modulus ∧
      (∀ b ∈ NativeD13.stock, b.id∈r.edge →
        ∃ p, IsPrime p ∧ p∣b.modulus ∧ p∣nativeU x) := by
    rcases hSplit with hPrime | ⟨p,q,hp,hq,hVal⟩
    · obtain ⟨i,hi,hiP⟩ := original_prime_has_entry checked hPrime (Nat.dvd_refl _) stock
      refine ⟨⟨[i.1],i.2,orderFloor NativeD13.primeFloor i.2⟩, ?_, hiP.residue,?_⟩
      · exact List.mem_append.mpr (Or.inl (List.mem_map_of_mem hi))
      · intro b hb hOn
        exact ⟨_,hPrime,hiP.support b hb (List.mem_singleton.mp hOn),Nat.dvd_refl _⟩
    · have hPu : p∣nativeU x := ⟨q,hVal⟩
      have hQu : q∣nativeU x := ⟨p,hVal.trans (Nat.mul_comm _ _)⟩
      obtain ⟨i,hi,hiP⟩ := original_prime_has_entry checked hp hPu stock
      obtain ⟨j,hj,hjQ⟩ := original_prime_has_entry checked hq hQu stock
      have pair {p q : Nat} {i j : Nat × Nat} (hp : IsPrime p) (hq : IsPrime q)
          (hPu : p ∣ nativeU x) (hQu : q ∣ nativeU x) (hVal : nativeU x=p*q)
          (hiP : PrimeRouteEntry p i) (hjQ : PrimeRouteEntry q j)
          (hr : pairEntry NativeD13.primeFloor i j ∈
            pairRoutes NativeD13.primeFloor NativeD13.orders) :
          ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders,
            (nativeU x)%r.modulus=1%r.modulus ∧
            (∀ b ∈ NativeD13.stock, b.id∈r.edge →
              ∃ p, IsPrime p ∧ p∣b.modulus ∧ p∣nativeU x) := by
        refine ⟨_,List.mem_append.mpr (Or.inr hr),?_,?_⟩
        · rw [hVal]
          exact product_residue_at_gcd hiP.residue hjQ.residue
        · intro b hb hOn
          have hId : b.id=i.1 ∨ b.id=j.1 := by simpa [pairEntry] using hOn
          rcases hId with hId | hId
          · exact ⟨p,hp,hiP.support b hb hId,hPu⟩
          · exact ⟨q,hq,hjQ.support b hb hId,hQu⟩
      rcases pair_entry_mem_either (bound := NativeD13.primeFloor) hi hj with hr | hr
      · exact pair hp hq hPu hQu hVal hiP hjQ hr
      · exact pair hq hp hQu hPu (hVal.trans (Nat.mul_comm _ _)) hjQ hiP hr
  obtain ⟨r,hr,hRes,hEdge⟩ := data
  exact ⟨r,hr,⟨floorMet _ hr,hRes,hEdge⟩,beq_iff_eq.mpr hRes⟩

end D13PrimeFloor
