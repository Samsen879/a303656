import LiteralNative
import LiteralGeometry

namespace SevenRows.Native

set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 200000

def inertPrime (i : Fin 6) : Nat := #[7, 11, 19, 23, 31, 101399][i.val]!

private def inertTrial (i : Fin 6) : Nat := #[2, 3, 4, 4, 5, 318][i.val]!

theorem inert_prime (i : Fin 6) :
    PrimeValuation.Prime (inertPrime i) ∧ inertPrime i % 4 = 3 :=
  ⟨PrimeValuation.prime_of_trial (inertPrime i) (inertTrial i)
    ((by decide : ∀ j : Fin 6, 1 < inertPrime j) i)
    ((by decide : ∀ j : Fin 6, inertPrime j < (inertTrial j + 1)^2) i)
    ((by decide : ∀ j : Fin 6, (List.range (inertTrial j - 1)).all
      (fun t => decide (¬ (t+2 ∣ inertPrime j))) = true) i),
   (by decide : ∀ j : Fin 6, inertPrime j % 4 = 3) i⟩

private def squareMod (i : Fin 6) : Nat := #[2, 4, 4, 18, 14, 86151][i.val]!

theorem square_mod : ∀ i : Fin 6, LiteralU.U^2 % inertPrime i = squareMod i := by
  decide +kernel

def inertReceipt (i : Fin 6) (j : Fin 7) : Nat :=
  (#[#[1, 5, 1, 5, 1, 5, 1],
     #[10, 3, 3, 1, 10, 3, 3],
     #[12, 18, 12, 18, 12, 18, 12],
     #[9, 10, 5, 17, 17, 17, 17],
     #[10, 20, 13, 17, 10, 20, 13],
     #[75001, 9973, 55662, 4590, 59915, 44734, 58963]][i.val]!)[j.val]!

private theorem small_table : ∀ (i : Fin 6) (j : Fin 7),
    ((squareMod i : Int) - ((3^(exponent j) % inertPrime i : Nat) : Int)) %
      (inertPrime i : Int) = (inertReceipt i j : Int) ∧ 0 < inertReceipt i j := by
  decide +kernel

private theorem sub_mod (a b m : Nat) (h : b ≤ a) :
    (((a-b)%m : Nat) : Int) = ((a%m : Nat) - (b%m : Nat) : Int) % (m : Int) := by
  rw [Int.natCast_emod, Int.natCast_sub h, Int.sub_emod,
    Int.natCast_emod, Int.natCast_emod]

theorem inert_residues (i : Fin 6) (j : Fin 7) :
    (literalRemainder j).val % inertPrime i = inertReceipt i j ∧
    0 < (literalRemainder j).val % inertPrime i := by
  have h := sub_mod (LiteralU.U^2) (3^(exponent j)) (inertPrime i)
    (Nat.le_of_lt (literal_positivity j))
  rw [square_mod i] at h
  have eq := Int.natCast_inj.mp (h.trans (small_table i j).1)
  change (literalRemainder j).val % inertPrime i = inertReceipt i j at eq
  exact ⟨eq, eq.symm ▸ (small_table i j).2⟩

theorem inert_nondivides (i : Fin 6) (j : Fin 7) :
    ¬ (inertPrime i ∣ (literalRemainder j).val) :=
  fun h => Nat.ne_of_gt (inert_residues i j).2 (Nat.mod_eq_zero_of_dvd h)

theorem marked_valuations (i j : Fin 7) :
    PrimeValuation.vp (primeMark i) (literalRemainder j).val = entry i j := by
  have shape := rows_of_residues LiteralU.U literal_residues i j
  have small : entry i j < 2 := by unfold entry; split <;> decide
  have positive := (literalRemainder j).property
  have v1 := PrimeValuation.dvd_iff_le (k := 1) (marks_prime i).1 positive
  have v2 := PrimeValuation.dvd_iff_le (k := 2) (marks_prime i).1 positive
  rw [Nat.pow_one] at v1
  exact (read_below_two (Nat.le_of_lt (literal_positivity j)) v1 v2
    (shape.symm ▸ small)).trans shape

theorem replacement_fails :
    PrimeValuation.Prime 47 ∧ 47 % 4 = 3 ∧ 47 ∣ (literalRemainder 2).val := by
  refine ⟨PrimeValuation.prime_of_trial 47 6 (by decide) (by decide) (by decide),
    by decide, ?_⟩
  exact Nat.dvd_iff_mod_eq_zero.mpr (by decide +kernel)

open LiteralGeometry (R minusCoord plusCoord)

structure OriginalD1Certificate : Prop where
  representations :
    literalTarget = R.natAbs^2+minusCoord.natAbs^2+3^184756+5^2 ∧
    literalTarget = R.natAbs^2+plusCoord.natAbs^2+3^45220+5^2
  height : 25+LiteralU.B^2 < literalTarget ∧ literalTarget ≤ 2*(25+LiteralU.B^2)
  heads : LiteralU.U % 64 = 27 ∧ LiteralU.U % 3 = 2
  marked : ∀ i, PrimeValuation.Prime (primeMark i) ∧
    ∀ j, PrimeValuation.vp (primeMark i) (literalRemainder j).val = entry i j
  inert : ∀ i, PrimeValuation.Prime (inertPrime i) ∧ inertPrime i % 4 = 3 ∧
    ∀ j, (literalRemainder j).val % inertPrime i = inertReceipt i j ∧
      ¬ (inertPrime i ∣ (literalRemainder j).val)

theorem original_d1_certificate : OriginalD1Certificate where
  representations := LiteralGeometry.both_representations
  height := LiteralU.height
  heads := LiteralU.heads
  marked i := ⟨marks_prime i, marked_valuations i⟩
  inert i := ⟨(inert_prime i).1, (inert_prime i).2,
    fun j => ⟨(inert_residues i j).1, inert_nondivides i j⟩⟩

end SevenRows.Native

#print axioms SevenRows.Native.inert_prime
#print axioms SevenRows.Native.square_mod
#print axioms SevenRows.Native.inert_residues
#print axioms SevenRows.Native.marked_valuations
#print axioms SevenRows.Native.replacement_fails
#print axioms SevenRows.Native.original_d1_certificate
