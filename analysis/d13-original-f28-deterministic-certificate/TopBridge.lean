import CertSound
import NativeStock

namespace D13StockSplit

/-- Only divisors up to the possible quotient size are relevant. -/
def NoNontrivialDivisorLE (top bound : Nat) : Prop :=
  ∀ d, d ∣ top → 1 < d → bound < d

theorem no_small_divisor_of_prime {p bound : Nat} (hp : PrimeBlock p) (h : bound < p) :
    NoNontrivialDivisorLE p bound := by
  intro d hd hD
  rcases hp.2 d hd with h1 | hP
  · omega
  · rwa [hP]

theorem bounded_coprime {u top bound : Nat} (hPos : 0 < u) (hSize : u ≤ bound)
    (hNo : NoNontrivialDivisorLE top bound) : u.Coprime top := by
  show u.gcd top = 1
  by_cases hOne : u.gcd top = 1
  · exact hOne
  · have hGPos := Nat.gcd_pos_of_pos_left top hPos
    have hSmall := Nat.le_trans (Nat.gcd_le_left top hPos) hSize
    have hLarge := hNo (u.gcd top) (Nat.gcd_dvd_right u top) (by omega)
    omega

theorem bounded_guard_strict :
    NoNontrivialDivisorLE 25 4 ∧ ¬ PrimeBlock 25 := by
  have certificate : ∀ d : Fin 5, 1 < d.val → ¬ d.val ∣ 25 := by decide +kernel
  constructor
  · intro d hd hGt
    by_cases h : 4 < d
    · exact h
    · exact False.elim (certificate ⟨d, by omega⟩ hGt hd)
  · intro hp
    rcases hp.2 5 (by decide +kernel) with h | h <;> omega

end D13StockSplit

namespace D13Gaussian.Native

open D13StockSplit

def quotientBound : Nat := upper / F

theorem top_certificate_identity : D13TopCert.top = topBlock := by decide +kernel

theorem forced_and_top_coprime : F.Coprime topBlock := by decide +kernel

theorem exact_quotient_bound :
    quotientBound = 139852715053901899673197607380 ∧ quotientBound < topBlock := by
  decide +kernel

/-- Per-index coprimality, which is a decidable gcd test, replaces primality. -/
theorem original_stock_iff_row_coprime {i d t : Nat}
    (hRow : (rowU i).Coprime topBlock)
    (hSplit : d = H*(F*rowU i)) (hProd : d*t = S) :
    (F*rowU i).gcd stockR = F*rowU i ↔ (F*rowU i).gcd knownP = 1 := by
  have hTop : (F*rowU i).Coprime topBlock :=
    Nat.coprime_mul_iff_left.mpr ⟨forced_and_top_coprime, hRow⟩
  have h := stock_support_iff stock_block_identities.1 stock_block_identities.2.1
    (sign1_complement_divisor hSplit hProd (original_row_phase i).2.2)
  exact h.trans ⟨fun hs => hs.2, fun hs => ⟨hTop, hs⟩⟩

/-- Uniform substitute for the top-block premise over the original upper cut. -/
theorem original_stock_iff_bounded_top {i d t : Nat}
    (hNo : NoNontrivialDivisorLE topBlock quotientBound)
    (hSplit : d = H*(F*rowU i)) (hProd : d*t = S)
    (hUpper : F*rowU i ≤ upper) :
    (F*rowU i).gcd stockR = F*rowU i ↔ (F*rowU i).gcd knownP = 1 := by
  have hF : 0 < F := stock_block_identities.2.2.2.2.2.2.2
  have hSize : rowU i ≤ quotientBound :=
    (Nat.le_div_iff_mul_le hF).mpr (by rwa [Nat.mul_comm])
  have hPos : 0 < rowU i :=
    Nat.lt_of_lt_of_le (by decide +kernel : 0 < rowFirst) (Nat.le_add_right _ _)
  exact original_stock_iff_row_coprime (bounded_coprime hPos hSize hNo) hSplit hProd

/-- The existing stock conclusion instantiated by the archived chain and the
explicit elliptic reduction/Hasse implication. -/
theorem original_stock_iff_via_archived_chain {i d t : Nat}
    (transfer : D13TopCert.AffineHasseTransfer)
    (hSplit : d = H*(F*rowU i)) (hProd : d*t = S) (hUpper : F*rowU i ≤ upper) :
    (F*rowU i).gcd stockR = F*rowU i ↔ (F*rowU i).gcd knownP = 1 := by
  have hPrime : PrimeBlock topBlock :=
    top_certificate_identity ▸ D13TopCert.certified_top_prime transfer
  exact original_stock_iff_bounded_top (no_small_divisor_of_prime hPrime exact_quotient_bound.2)
    hSplit hProd hUpper

theorem row_endpoint_gcd_controls :
    (rowU 0).Coprime topBlock ∧ (rowU 8796306673154232).Coprime topBlock ∧
    F*rowU 8796306673154232 ≤ upper := by decide +kernel

end D13Gaussian.Native
