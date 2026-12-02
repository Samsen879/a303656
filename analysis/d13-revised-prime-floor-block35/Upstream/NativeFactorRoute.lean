import FactorRoute
import RouteData
import StockData

namespace D13FactorRoute

open PrimewiseOrder RouteKernel ReceiptFold

set_option maxRecDepth 6000
set_option maxHeartbeats 2500000

def scale : Nat := 44207255603145529268429377537
def lower : Nat := 6052340913597920775225260228174851431103096879347420921089
def upper : Nat := 6182504721181719864649965336131991909024182184542026695705
def nativeU (x : Nat) : Nat := NativeD13.firstU+NativeD13.stepU*x
def physical (x : Nat) : Nat := scale*nativeU x

private theorem physical_residue (x m : Nat) (hm : m∣NativeD13.stepU) :
    physical x%m = (scale*NativeD13.firstU)%m := by
  have hd : m∣(scale*NativeD13.stepU)*1 := by
    simpa only [Nat.mul_one] using Nat.dvd_mul_left_of_dvd hm scale
  calc
    physical x%m = (scale*NativeD13.firstU+(scale*NativeD13.stepU)*x)%m := by
      rw [physical,nativeU,Nat.mul_add,←Nat.mul_assoc]
    _ = (scale*NativeD13.firstU+(scale*NativeD13.stepU)*(x%1))%m :=
      affine_mod_period _ _ 1 x m hd
    _ = (scale*NativeD13.firstU)%m := by rw [Nat.mod_one,Nat.mul_zero,Nat.add_zero]

theorem original_signed_progression (x : Nat) :
    NativeD13.stepU = 32*3^21 ∧
    physical x%NativeD13.stepU = 290568067681 ∧ physical x%96 = 1 := by
  refine ⟨by decide +kernel,?_,?_⟩
  · rw [physical_residue x _ (Nat.dvd_refl _)]
    decide +kernel
  · rw [physical_residue x 96 (by decide +kernel)]
    decide +kernel

theorem original_cube_cut :
    scale < lower ∧ upper < scale*(NativeD13.primeFloor*NativeD13.primeFloor*NativeD13.primeFloor) := by
  decide +kernel

theorem native_factor_bounds {x : Nat} (hLo : lower ≤ physical x) (hHi : physical x ≤ upper) :
    1 < nativeU x ∧ nativeU x < NativeD13.primeFloor*NativeD13.primeFloor*NativeD13.primeFloor := by
  refine ⟨?_, Nat.lt_of_mul_lt_mul_left (Nat.lt_of_le_of_lt hHi original_cube_cut.2)⟩
  by_cases h : 1 < nativeU x
  · exact h
  · have hLe := Nat.mul_le_mul_left scale (Nat.le_of_not_gt h)
    rw [Nat.mul_one] at hLe
    change physical x ≤ scale at hLe
    exact False.elim ((Nat.not_le_of_gt original_cube_cut.1) (Nat.le_trans hLo hLe))

theorem native_stock_identity :
    exactProduct (NativeD13.stock.map StockCover.Block.modulus) = D13Gaussian.Native.stockR1 ∧
    NativeD13.stock.map StockCover.Block.id = NativeD13.orders.map Prod.fst ∧
    (NativeD13.stock.map StockCover.Block.id).Nodup ∧
    NativeD13.orders.all (fun e => decide (1 < e.2)) = true := by
  decide +kernel

/-- Source arithmetic for individual prime divisors of a reduced stock block.
The input has no candidate-level route or edge-allocation hypothesis. -/
def NativePrimeResidues : Prop :=
  ∀ b ∈ NativeD13.stock, ∀ m, (b.id,m) ∈ NativeD13.orders →
    ∀ p, IsPrime p → p∣b.modulus → p%m = 1%m

structure PrimeRouteEntry (p : Nat) (e : Nat × Nat) : Prop where
  periodNontrivial : 1 < e.2
  residue : p%e.2 = 1%e.2
  support : ∀ b ∈ NativeD13.stock, b.id=e.1 → p∣b.modulus

theorem original_prime_has_entry (residues : NativePrimeResidues) {p u : Nat}
    (hp : IsPrime p) (hpu : p∣u) (hU : u∣D13Gaussian.Native.stockR1) :
    ∃ e ∈ NativeD13.orders, PrimeRouteEntry p e := by
  have hProd : p∣exactProduct (NativeD13.stock.map StockCover.Block.modulus) := by
    rw [native_stock_identity.1]
    exact Nat.dvd_trans hpu hU
  obtain ⟨y,hy,hyDvd⟩ := prime_divides_list_factor hp hProd
  obtain ⟨b,hb,rfl⟩ := List.mem_map.mp hy
  have hId : b.id ∈ NativeD13.orders.map Prod.fst := by
    rw [←native_stock_identity.2.1]
    exact List.mem_map_of_mem hb
  obtain ⟨⟨id,m⟩,hm,he⟩ := List.mem_map.mp hId
  change id=b.id at he
  subst id
  refine ⟨(b.id,m),hm,⟨?_,residues b hb m hm p hp hyDvd,?_⟩⟩
  · exact of_decide_eq_true (List.all_eq_true.mp native_stock_identity.2.2.2 _ hm)
  · intro c hc hId
    have hc' : c=b := mem_eq_of_label_eq StockCover.Block.id native_stock_identity.2.2.1 hc hb hId
    simpa only [hc'] using hyDvd

structure RoutedQuotient (u : Nat) (r : Route) : Prop where
  floor : r.floor ≤ u
  residue : u%r.modulus = 1%r.modulus
  edgeWitness : ∀ b ∈ NativeD13.stock, b.id∈r.edge →
    ∃ p, IsPrime p ∧ p∣b.modulus ∧ p∣u

private theorem pair_witness {u p q : Nat} {i j : Nat × Nat}
    (hu : u=p*q) (hp : IsPrime p) (hq : IsPrime q)
    (hi : PrimeRouteEntry p i) (hj : PrimeRouteEntry q j)
    (hP : NativeD13.primeFloor ≤ p) (hQ : NativeD13.primeFloor ≤ q) :
    RoutedQuotient u (pairEntry NativeD13.primeFloor i j) := by
  refine ⟨?_,?_,?_⟩
  · rw [hu]
    exact Nat.mul_le_mul
      (orderFloor_le_of_residue hi.periodNontrivial hP hi.residue)
      (orderFloor_le_of_residue hj.periodNontrivial hQ hj.residue)
  · rw [hu]
    exact product_residue_at_gcd hi.residue hj.residue
  · intro b hb hE
    have h : b.id=i.1 ∨ b.id=j.1 := by simpa [pairEntry] using hE
    rcases h with h | h
    · exact ⟨p,hp,hi.support b hb h,⟨q,hu⟩⟩
    · exact ⟨q,hq,hj.support b hb h,⟨p,hu.trans (Nat.mul_comm _ _)⟩⟩

/-- Construct one of the original singleton/pair rows, with its physical
floor, native congruence, and every prime witness required on its edge. -/
theorem original_route_from_prime_factors
    (residues : NativePrimeResidues) {x : Nat}
    (hLo : lower ≤ physical x) (hHi : physical x ≤ upper)
    (hU : nativeU x∣D13Gaussian.Native.stockR1)
    (large : LargePrimeFactors (nativeU x) NativeD13.primeFloor) :
    ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders,
      RoutedQuotient (nativeU x) r ∧ routeAt r NativeD13.firstU NativeD13.stepU x = true := by
  obtain ⟨hPos,hBound⟩ := native_factor_bounds hLo hHi
  have hSome : ∃ r ∈ routes NativeD13.primeFloor NativeD13.orders, RoutedQuotient (nativeU x) r := by
    rcases at_most_two_primes hPos hBound large with hp | ⟨p,q,hp,hq,he⟩
    · obtain ⟨i,hi,hiP⟩ := original_prime_has_entry residues hp (Nat.dvd_refl _) hU
      refine ⟨⟨[i.1],i.2,orderFloor NativeD13.primeFloor i.2⟩, ?_, ⟨?_,hiP.residue,?_⟩⟩
      · exact List.mem_append.mpr (Or.inl (List.mem_map_of_mem hi))
      · exact orderFloor_le_of_residue hiP.periodNontrivial (large _ hp (Nat.dvd_refl _)) hiP.residue
      · intro b hb hOn
        exact ⟨nativeU x,hp,hiP.support b hb (List.mem_singleton.mp hOn),Nat.dvd_refl _⟩
    · have hPd : p∣nativeU x := ⟨q,he⟩
      have hQd : q∣nativeU x := ⟨p,he.trans (Nat.mul_comm _ _)⟩
      obtain ⟨i,hi,hiP⟩ := original_prime_has_entry residues hp hPd hU
      obtain ⟨j,hj,hjQ⟩ := original_prime_has_entry residues hq hQd hU
      have hP := large p hp hPd
      have hQ := large q hq hQd
      rcases pair_entry_mem_either (bound := NativeD13.primeFloor) hi hj with hr | hr
      · exact ⟨_,List.mem_append.mpr (Or.inr hr),pair_witness he hp hq hiP hjQ hP hQ⟩
      · exact ⟨_,List.mem_append.mpr (Or.inr hr),
          pair_witness (he.trans (Nat.mul_comm _ _)) hq hp hjQ hiP hQ hP⟩
  obtain ⟨r,hr,cert⟩ := hSome
  exact ⟨r,hr,cert,beq_iff_eq.mpr cert.residue⟩

end D13FactorRoute
