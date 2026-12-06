import NativeOrders

namespace D13NativeBlockOrders

open PrimewiseOrder

set_option maxRecDepth 6000

private def firstBlock : StockCover.Block := NativeD13.stock[0]'(by decide +kernel)

private def firstReduction : InverseReduction := row29.reductions[0]'(by decide +kernel)

private def alteredReduction : InverseReduction :=
  { firstReduction with inverse := (firstReduction.inverse+1)%firstBlock.modulus }

/-- The archived power still passes, while a changed in-range inverse fails. -/
theorem changed_inverse_control :
    firstBlock.id=29 ∧
    checkInverseReduction firstBlock.modulus row29.order firstReduction = true ∧
    checkPower 3 firstBlock.modulus (row29.order/firstReduction.prime)
      alteredReduction.power = true ∧
    alteredReduction.inverse < firstBlock.modulus ∧
    checkInverseReduction firstBlock.modulus row29.order alteredReduction = false := by
  decide +kernel

private def block30 : StockCover.Block := NativeD13.stock[1]'(by decide +kernel)
private def omitted19 : BlockOrderRow :=
  { row30 with reductions := row30.reductions.filter (fun r => r.prime != 19) }

theorem omitted_order_prime_control :
    block30.id=30 ∧ checkInverseOrder block30.modulus row30=true ∧
    checkPower 3 block30.modulus row30.order omitted19.full=true ∧
    checkInverseOrder block30.modulus omitted19=false := by
  decide +kernel

theorem fermat_control :
    3^(11-1)%11=1 ∧ 3^(3-1)%3≠1 := by
  exact ⟨fermat_from_prime (checkPrime_iff _ |>.mp (by decide +kernel))
    (by decide +kernel), by decide +kernel⟩

end D13NativeBlockOrders
