import Certificate

namespace PrimewiseOrder.Controls

theorem composite_block : 91 = 7*13 ∧ IsPrime 7 ∧ IsPrime 13 :=
  ⟨rfl, (checkPrime_iff 7).mp (by decide +kernel), (checkPrime_iff 13).mp (by decide +kernel)⟩

theorem accepted_six : checkStockCertificate 17 91 6 [2,3] = true := by
  decide +kernel

theorem orders_at_both_primes : ExactOrder 17 7 6 ∧ ExactOrder 17 13 6 :=
  ⟨checkStockCertificate_sound accepted_six composite_block.2.1 (by decide),
    checkStockCertificate_sound accepted_six composite_block.2.2 (by decide)⟩

/-- Testing only 3 would accept the wrong period 12 if the checker trusted the list. -/
theorem omitted_prime_false_acceptance :
    powMod 17 12 91 = 1 ∧ [3].all (passPrimeReduction 17 91 12) = true ∧
      Nat.gcd (normalizedMinusOne 17 (12/2) 91) 91 = 91 := by
  decide +kernel

theorem omitted_prime_rejected :
    checkFactorization 12 [3] = false ∧ checkStockCertificate 17 91 12 [3] = false := by
  decide +kernel

theorem complete_wrong_order_rejected :
    checkFactorization 12 [2,2,3] = true ∧
      checkStockCertificate 17 91 12 [2,2,3] = false ∧ ¬ ExactOrder 17 7 12 := by
  refine ⟨by decide +kernel, by decide +kernel, ?_⟩
  intro h
  have hAtSix := orders_at_both_primes.1.least_positive.1
  exact (by decide : ¬ 12 ∣ 6) ((h.2 6).mp hAtSix)

/-- At residue zero, reducing x-1 wraps to m-1. Truncated subtraction would give zero. -/
theorem zero_residue_wrap :
    powMod 91 1 91 = 0 ∧ normalizedMinusOne 91 1 91 = 90 ∧
      Nat.gcd (normalizedMinusOne 91 1 91) 91 = 1 ∧
      Nat.gcd (powMod 91 1 91 - 1) 91 = 91 := by
  decide +kernel

theorem trivial_period_controls :
    checkStockCertificate 1 91 1 [] = true ∧ checkStockCertificate 1 91 0 [] = false ∧
      checkStockCertificate 1 1 1 [] = false := by
  decide +kernel

end PrimewiseOrder.Controls
