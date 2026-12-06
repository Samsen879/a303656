import StockSplit
import StockData
import NativeAnchor

namespace D13Gaussian.Native

open D13StockSplit

set_option exponentiation.threshold 25000
set_option maxRecDepth 5000
set_option maxHeartbeats 2500000

theorem stock_block_identities :
    originalN = (topBlock*knownP)*stockR ∧
    (topBlock*knownP).Coprime stockR ∧
    stockR = F*(p2*stockR1) ∧
    reducedBlocks.foldl (fun a b => a*b) 1 = stockR1 ∧
    stockR1.Coprime (knownP*F*p2) ∧
    upper < topBlock ∧ stockR % 17 = 11 ∧ 0 < F := by
  decide +kernel

def rowU (i : Nat) : Nat := rowFirst + rowStep*i

private theorem row_exponent_mod (i m : Nat) (h : m ∣ rowStep) :
    F * rowU i % m = F*rowFirst % m := by
  obtain ⟨k,hk⟩ := h
  have hEq : F*rowU i = F*rowFirst + m*(F*(k*i)) := by
    rw [rowU, Nat.mul_add, hk]
    ac_rfl
  rw [hEq, Nat.add_mul_mod_self_left]

theorem original_row_phase (i : Nat) :
    rowStep = 32*3^21 ∧ F*rowU i % rowStep = signedResidue ∧ F*rowU i % 96 = 1 := by
  refine ⟨by decide +kernel, ?_, ?_⟩
  · rw [row_exponent_mod i rowStep (Nat.dvd_refl _)]
    decide +kernel
  · rw [row_exponent_mod i 96 (by decide +kernel)]
    decide +kernel

/-- Original complementary split, sign and axis product give e | N.
The checked Gaussian quotient lemma is used without rerunning the witness proof. -/
theorem sign1_complement_divisor {d t u : Nat}
    (hSplit : d = H*(F*u)) (hProd : d*t = S) (hSign : (F*u)%96 = 1) :
    F*u ∣ originalN := by
  obtain ⟨hH,hC,hS,_⟩ := original_stock_and_head
  have hCoprime : C.Coprime (F*u) := by
    rw [hC]
    exact signed_phase_coprime _ _ hSign
  obtain ⟨k,_,hk⟩ :=
    quotient_from_products hH (by rw [hC]; exact Nat.pow_pos (by decide))
      hCoprime hSplit hS hProd
  exact ⟨k, by rw [Nat.mul_comm, hk]⟩

/-- For the actual j=10 sign-1 row, exact support is equivalent to s=1
once the original complementary split and the isolated prime premise hold. -/
theorem original_sign1_stock_iff {i d t : Nat}
    (hTopPrime : PrimeBlock topBlock)
    (hSplit : d = H*(F*rowU i)) (hProd : d*t = S)
    (hUpper : F*rowU i ≤ upper) :
    (F*rowU i).gcd stockR = F*rowU i ↔ (F*rowU i).gcd knownP = 1 := by
  have hSign := (original_row_phase i).2.2
  have he : 0 < F*rowU i := by omega
  have hTop : (F*rowU i).Coprime topBlock :=
    coprime_of_below_prime_block hTopPrime he
      (Nat.lt_of_le_of_lt hUpper stock_block_identities.2.2.2.2.2.1)
  have h :=
    stock_support_iff stock_block_identities.1 stock_block_identities.2.1
      (sign1_complement_divisor hSplit hProd hSign)
  exact h.trans ⟨fun hs => hs.2, fun hs => ⟨hTop, hs⟩⟩

theorem original_sign1_stock {i d t : Nat}
    (hTopPrime : PrimeBlock topBlock)
    (hSplit : d = H*(F*rowU i)) (hProd : d*t = S)
    (hUpper : F*rowU i ≤ upper) (hKnown : (F*rowU i).gcd knownP = 1) :
    (F*rowU i).gcd stockR = F*rowU i :=
  (original_sign1_stock_iff hTopPrime hSplit hProd hUpper).mpr hKnown

theorem original_reduced_stock_iff {u : Nat} (hP2 : u.Coprime p2) :
    (F*u).gcd stockR = F*u ↔ u ∣ stockR1 :=
  reduced_support_iff stock_block_identities.2.2.2.2.2.2.2
    stock_block_identities.2.2.1 hP2

/-- The exact reduced-stock version for the same sign-1 row. -/
theorem original_sign1_reduced_stock_iff {i d t : Nat}
    (hTopPrime : PrimeBlock topBlock)
    (hSplit : d = H*(F*rowU i)) (hProd : d*t = S)
    (hUpper : F*rowU i ≤ upper) (hP2 : (rowU i).Coprime p2) :
    rowU i ∣ stockR1 ↔ (F*rowU i).gcd knownP = 1 :=
  (original_reduced_stock_iff hP2).symm.trans
    (original_sign1_stock_iff hTopPrime hSplit hProd hUpper)

end D13Gaussian.Native
