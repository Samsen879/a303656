import LiteralU
import NativePrime

namespace SevenRows.Native

set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

theorem literal_residues : ∀ i : Fin 7, LiteralU.U % (primeMark i)^2 = uResidue i := by
  decide +kernel

theorem literal_positivity : ∀ j : Fin 7, 3^(exponent j) < LiteralU.U^2 := by
  intro j
  have e := (by decide : ∀ j : Fin 7, exponent j ≤ 92378*2) j
  calc
    3^(exponent j) ≤ 3^(92378*2) := Nat.pow_le_pow_right (by decide) e
    _ = LiteralU.B^2 := Nat.pow_mul 3 92378 2
    _ < LiteralU.U^2 := Nat.pow_lt_pow_left LiteralU.positive (by decide)

def literalTarget : Nat := 25 + LiteralU.U^2
def literalRemainder : Fin 7 → PosNat := remainder LiteralU.U literal_positivity

theorem literal_remainder_at_target (j : Fin 7) :
    (literalRemainder j).val = literalTarget - (3^(exponent j) + 5^2) := by
  change LiteralU.U^2 - 3^(exponent j) = 25 + LiteralU.U^2 - (3^(exponent j) + 25)
  omega

/-- Multiplicative independence for the actual constructed integer. -/
theorem literal_independent (z : Fin 7 → Int)
    (relation : finiteProduct literalRemainder (fun j => (z j).toNat) =
      finiteProduct literalRemainder (fun j => (-z j).toNat)) :
    ∀ j, z j = 0 :=
  native_independent LiteralU.U literal_residues literal_positivity z relation

end SevenRows.Native

#print axioms SevenRows.Native.literal_residues
#print axioms SevenRows.Native.literal_positivity
#print axioms SevenRows.Native.literal_remainder_at_target
#print axioms SevenRows.Native.literal_independent
