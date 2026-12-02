import OrderBridge

namespace PrimewiseOrder

open ReceiptFold

/-- Reuse the verified modular fold with a repeated base. -/
def powMod (a n m : Nat) : Nat :=
  modProduct m (List.replicate n a)

private theorem product_replicate (a n : Nat) : exactProduct (List.replicate n a) = a^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, exactProduct, ih, Nat.pow_add_one']

theorem powMod_exact (a n m : Nat) : powMod a n m = a^n % m := by
  rw [powMod, modProduct_exact, product_replicate]

/-- Add one modulus before subtracting one, even when the canonical power residue is zero. -/
def normalizedMinusOne (a n m : Nat) : Nat :=
  (powMod a n m + (m-1)) % m

theorem normalized_minus_one_exact {a n m : Nat} (hm : 0 < m) (hx : 0 < a^n) :
    normalizedMinusOne a n m = (a^n-1) % m := by
  have hShift : a^n + (m-1) = (a^n-1) + m := by omega
  rw [normalizedMinusOne, powMod_exact, Nat.mod_add_mod, hShift]
  simp

theorem gcd_normalized_minus_one {a n m : Nat} (hm : 0 < m) (hx : 0 < a^n) :
    Nat.gcd (normalizedMinusOne a n m) m = Nat.gcd (a^n-1) m := by
  rw [normalized_minus_one_exact hm hx, ← Nat.gcd_rec, Nat.gcd_comm]

def passPrimeReduction (a m k q : Nat) : Bool :=
  Nat.gcd (normalizedMinusOne a (k/q) m) m == 1

def checkStockCertificate (a m k : Nat) (primeFactors : List Nat) : Bool :=
  decide (1 < m ∧ 0 < k) && checkFactorization k primeFactors &&
    (powMod a k m == 1) && primeFactors.all (passPrimeReduction a m k)

theorem checkStockCertificate_sound {a m k p : Nat} {primeFactors : List Nat}
    (h : checkStockCertificate a m k primeFactors = true)
    (hp : IsPrime p) (hpDvd : p ∣ m) : ExactOrder a p k := by
  simp only [checkStockCertificate, Bool.and_eq_true_iff, decide_eq_true_eq, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨hm, hk⟩, hFactor⟩, hResidue⟩, hTests⟩ := h
  have hPow : a^k % m = 1 := (powMod_exact a k m).symm.trans hResidue
  have ha : 0 < a := by
    cases a with
    | zero => simp [Nat.zero_pow hk] at hPow
    | succ a => exact Nat.succ_pos a
  refine exact_order_of_stock hk hPow ?_ hp hpDvd
  intro q hq hqDvd
  have hMem := checked_factorization_support hFactor hq hqDvd
  have hTest := List.all_eq_true.mp hTests q hMem
  have hGcd := gcd_normalized_minus_one (Nat.lt_trans (by decide : 0 < 1) hm)
    (Nat.pow_pos ha : 0 < a^(k/q))
  simpa only [passPrimeReduction, beq_iff_eq, hGcd] using hTest

end PrimewiseOrder
