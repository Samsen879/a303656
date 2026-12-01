import Native
import PrimeValuation

namespace SevenRows.Native

def trialBound (i : Fin 7) : Nat :=
  #[8, 34, 5, 74, 7, 977, 2302][i.val]!

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2000000 in
theorem marks_prime (i : Fin 7) : PrimeValuation.Prime (primeMark i) :=
  PrimeValuation.prime_of_trial (primeMark i) (trialBound i)
    ((by decide : ∀ j : Fin 7, 1 < primeMark j) i)
    ((by decide : ∀ j : Fin 7, primeMark j < (trialBound j + 1)^2) i)
    ((by decide : ∀ j : Fin 7, (List.range (trialBound j - 1)).all
      (fun t => decide (¬ (t+2 ∣ primeMark j))) = true) i)

/-- The native relation needs only the positivity and residue data for U. -/
theorem native_independent (U : Nat)
    (residues : ∀ i, U % (primeMark i)^2 = uResidue i)
    (positive : ∀ j, 3^(exponent j) < U^2)
    (z : Fin 7 → Int)
    (relation : finiteProduct (remainder U positive) (fun j => (z j).toNat) =
      finiteProduct (remainder U positive) (fun j => (-z j).toNat)) :
    ∀ j, z j = 0 :=
  native_exponents U residues positive
    (fun i a => PrimeValuation.vp (primeMark i) a.val)
    (fun i => PrimeValuation.one (marks_prime i).1)
    (fun i a b => PrimeValuation.mul (marks_prime i) a.property b.property)
    (fun i a => by
      simpa only [Nat.pow_one] using
        (PrimeValuation.dvd_iff_le (k := 1) (marks_prime i).1 a.property))
    (fun i a => PrimeValuation.dvd_iff_le (k := 2) (marks_prime i).1 a.property)
    z relation

end SevenRows.Native

namespace PrimeValuation

theorem composite_failure : vp 9 (3*3) ≠ vp 9 3 + vp 9 3 := by
  have three : vp 9 3 = 0 := by
    rw [vp, dif_neg (by decide)]
  have nine : vp 9 (3*3) = 1 := by
    rw [vp, dif_pos (by decide), show 3*3/9 = 1 by decide, one (by decide)]
  rw [three, nine]
  decide

end PrimeValuation

#print axioms SevenRows.Native.marks_prime
#print axioms SevenRows.Native.native_independent
#print axioms PrimeValuation.composite_failure
