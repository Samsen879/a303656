import CurveContract

namespace D13TopCert

open D13StockSplit

private def cycleCode : Nat → Point
  | 0 => none
  | 1 => some (1,1)
  | 2 => some (2,1)
  | 3 => some (2,4)
  | _ => some (1,4)

private def cycle (k : Nat) : Point := cycleCode (k%5)

private theorem cycle_cancel (i j : Nat) : cycle (i+j) = cycle i ↔ cycle j = none := by
  have table : ∀ x y : Fin 5,
      cycleCode ((x.val+y.val)%5) = cycleCode x.val ↔ cycleCode y.val = none := by
    decide +kernel
  unfold cycle
  rw [Nat.add_mod]
  exact table ⟨i%5,Nat.mod_lt _ (by decide)⟩ ⟨j%5,Nat.mod_lt _ (by decide)⟩

private theorem five_prime : PrimeBlock 5 := by
  refine ⟨by decide, ?_⟩
  have table : ∀ d : Fin 6, d.val∣(5 : Nat) → d.val=1 ∨ d.val=5 := by decide +kernel
  intro d hd
  have h := Nat.le_of_dvd (by decide : 0 < (5 : Nat)) hd
  exact table ⟨d, by omega⟩ hd

private def exampleRow : Row := ⟨5,3,2,1,1,5,2⟩

theorem five_point_curve_enumeration :
    curvePoints 5 3 2 = [none,some (1,1),some (1,4),some (2,1),some (2,4)] := by
  decide +kernel

theorem five_point_scalar_control :
    affineMul 4 5 3 5 (some (1,1)) [3,3] = some (none,[]) := by
  decide +kernel

def fivePointRealization : CurveRealization exampleRow [3,3] 5 where
  multiples := cycle
  zero := rfl
  one := rfl
  cancelShift := cycle_cancel
  onCurve := by
    intro k
    have h : ∀ i : Fin 5, cycleCode i.val ∈ curvePoints 5 3 2 := by decide +kernel
    exact (mem_curvePoints_iff (p := 5) (a := 3) (b := 2) (by decide) _).mp
      (h ⟨k%5,Nat.mod_lt _ (by decide)⟩)
  agreesAtInfinity := fun _ => rfl

theorem five_point_order_fills_curve : exampleRow.q = (curvePoints 5 3 2).length := by
  have reduced : ReducedRow exampleRow [3,3] 5 := by
    refine ⟨by decide +kernel,by decide +kernel,?_,by decide +kernel,by decide +kernel⟩
    unfold AffineOnCurve
    decide +kernel
  have h := realized_order_le_count (by decide) five_prime reduced fivePointRealization
  exact Nat.le_antisymm h (by decide +kernel)

/-- A length-four list cannot cover the same prime orbit. -/
theorem omitted_point_mutation :
    ¬ ∀ k, k < 5 →
      cycle k ∈ ([none,some (1,1),some (2,1),some (1,4)] : List Point) := by
  intro h
  have hCard := order_le_of_cover cycle none
    ([none,some (1,1),some (2,1),some (1,4)] : List Point)
    rfl cycle_cancel (by decide +kernel) five_prime.2 (by decide +kernel) h
  have hLen : ([none,some (1,1),some (2,1),some (1,4)] : List Point).length = 4 := rfl
  omega

theorem squared_excess_endpoint :
    9 ≤ (2+1)^2 ∧ ¬ (10-(4+1))*(10-(4+1)) ≤ 4*4 := by
  exact ⟨count_le_from_squared_excess (p := 4) (by decide) (by decide), by decide +kernel⟩

end D13TopCert
