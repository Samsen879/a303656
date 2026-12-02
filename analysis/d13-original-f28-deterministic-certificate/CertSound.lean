import CertChecks
import StockSplit

namespace D13TopCert

open D13StockSplit

private theorem prime_factor (n : Nat) (hn : 1 < n) :
    ∃ p, PrimeBlock p ∧ p ∣ n := by
  classical
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ d, 1 < d ∧ d < n ∧ d ∣ n
    · obtain ⟨d, hGt, hLt, hd⟩ := h
      obtain ⟨p, hp, hdv⟩ := ih d hLt hGt
      exact ⟨p, hp, Nat.dvd_trans hdv hd⟩
    · refine ⟨n, ⟨hn, ?_⟩, Nat.dvd_refl _⟩
      intro d hd
      by_cases hOne : d = 1
      · exact Or.inl hOne
      · refine Or.inr (Nat.le_antisymm (Nat.le_of_dvd (by omega) hd) ?_)
        have hPos : d ≠ 0 := by
          intro h0
          rw [h0, Nat.zero_dvd] at hd
          omega
        exact Nat.le_of_not_gt (fun hLt => h ⟨d, by omega, hLt, hd⟩)

/-- A composite n below B² has a prime factor strictly below B. -/
theorem prime_of_no_small_prime {n B : Nat} (hn : 1 < n) (hBound : n < B*B)
    (hExclude : ∀ p, PrimeBlock p → p < B → ¬ p ∣ n) : PrimeBlock n := by
  refine ⟨hn, ?_⟩
  intro d hd
  by_cases hOne : d = 1
  · exact Or.inl hOne
  by_cases hEq : d = n
  · exact Or.inr hEq
  exfalso
  have hDPos : d ≠ 0 := by
    intro h0
    rw [h0, Nat.zero_dvd] at hd
    omega
  obtain ⟨k, hk⟩ := hd
  have hK : 1 < k := by
    by_cases h0 : k = 0
    · rw [h0, Nat.mul_zero] at hk
      omega
    by_cases h1 : k = 1
    · rw [h1, Nat.mul_one] at hk
      omega
    omega
  have small : d < B ∨ k < B := by
    by_cases hD : d < B
    · exact Or.inl hD
    · by_cases hK' : k < B
      · exact Or.inr hK'
      · have hMul := Nat.mul_le_mul (Nat.le_of_not_gt hD) (Nat.le_of_not_gt hK')
        omega
  rcases small with hSmall | hSmall
  · obtain ⟨p,hp,hpD⟩ := prime_factor d (by omega)
    exact hExclude p hp (Nat.lt_of_le_of_lt (Nat.le_of_dvd (by omega) hpD) hSmall)
      (Nat.dvd_trans hpD ⟨k, hk⟩)
  · obtain ⟨p,hp,hpD⟩ := prime_factor k hK
    exact hExclude p hp (Nat.lt_of_le_of_lt (Nat.le_of_dvd (by omega) hpD) hSmall)
      (Nat.dvd_trans hpD ⟨d, by rw [hk, Nat.mul_comm]⟩)

theorem leaf_prime : PrimeBlock leaf := by
  apply prime_of_no_small_prime (B := 449) (by decide +kernel) (by decide +kernel)
  intro p hp hlt
  exact leaf_trial_division ⟨p,hlt⟩ hp.1

/-- Explicit external elliptic implication. A checked affine trace reduces to
a nonidentity point of exact prime order q over each prime divisor p.
Hasse bounds the size for p ≤ rootBound². -/
def AffineHasseTransfer : Prop :=
  ∀ (r : Row) (inverses : List Nat) (p : Nat),
    checkRow r inverses = true → PrimeBlock r.q → PrimeBlock p →
    p ∣ r.n → p < r.rootBound^2+1 → r.q ≤ (r.rootBound+1)^2

theorem checked_row_prime (transfer : AffineHasseTransfer) {r : Row} {inv : List Nat}
    (hc : checkRow r inv = true) (hq : PrimeBlock r.q) : PrimeBlock r.n := by
  have hb := hc
  simp only [checkRow, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at hb
  have hn : r.n ≤ r.rootBound^4 := by grind only
  have hsize : (r.rootBound+1)^2 < r.q := by grind only
  have hnPos : 1 < r.n := by grind only
  let B := r.rootBound^2+1
  have hnB : r.n < B*B := by
    rw [show (4 : Nat) = 2+2 by decide, Nat.pow_add] at hn
    change r.n < (r.rootBound^2+1)*(r.rootBound^2+1)
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  apply prime_of_no_small_prime hnPos hnB
  intro p hp hSmall hDiv
  have h := transfer r inv p hc hq hp hDiv hSmall
  omega

theorem checked_chain_prime (transfer : AffineHasseTransfer)
    {expected endLeaf : Nat} {chain : List Row} {inverses : List (List Nat)}
    (h : checkChain expected chain inverses endLeaf = true)
    (hLeaf : PrimeBlock endLeaf) : PrimeBlock expected := by
  induction chain generalizing expected inverses with
  | nil =>
    cases inverses with
    | nil =>
      have hEq : expected = endLeaf := beq_iff_eq.mp h
      rwa [hEq]
    | cons _ _ => cases h
  | cons row tail ih =>
    cases inverses with
    | nil => cases h
    | cons i more =>
      change ((row.n == expected) && checkRow row i &&
        checkChain row.q tail more endLeaf) = true at h
      obtain ⟨hHead, hTail⟩ := Bool.and_eq_true_iff.mp h
      obtain ⟨hIdentity, hRow⟩ := Bool.and_eq_true_iff.mp hHead
      rw [← beq_iff_eq.mp hIdentity]
      exact checked_row_prime transfer hRow (ih hTail)

theorem certified_top_prime (transfer : AffineHasseTransfer) : PrimeBlock top :=
  checked_chain_prime transfer checked_archived_chain leaf_prime

end D13TopCert
