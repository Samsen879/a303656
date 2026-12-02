import ModularFold

namespace PrimewiseOrder

open ReceiptFold

/-- Trial-divisor formulation of natural primality. -/
def IsPrime (n : Nat) : Prop :=
  1 < n ∧ ∀ d, 1 < d → d < n → ¬ d ∣ n

theorem prime_factor_exists (n : Nat) (hn : 1 < n) :
    ∃ q, IsPrime q ∧ q ∣ n := by
  classical
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ d, 1 < d ∧ d < n ∧ d ∣ n
    · obtain ⟨d, hd, hdn, hdvd⟩ := h
      obtain ⟨q, hq, hqd⟩ := ih d hdn hd
      exact ⟨q, hq, Nat.dvd_trans hqd hdvd⟩
    · exact ⟨n, ⟨hn, fun d hd hdn hdvd => h ⟨d, hd, hdn, hdvd⟩⟩, Nat.dvd_refl n⟩

theorem prime_divisor_eq {p d : Nat} (hp : IsPrime p)
    (hd : 1 < d) (hDiv : d ∣ p) : d = p := by
  have hLe := Nat.le_of_dvd (Nat.lt_trans (by decide : 0 < 1) hp.1) hDiv
  exact Nat.le_antisymm hLe (Nat.le_of_not_gt fun h => hp.2 d hd h hDiv)

theorem prime_divides_mul {q a b : Nat} (hq : IsPrime q) (h : q ∣ a*b) :
    q ∣ a ∨ q ∣ b := by
  by_cases hd : q ∣ a
  · exact Or.inl hd
  · have hCoprime : Nat.Coprime q a := by
      change Nat.gcd q a = 1
      by_cases hOne : Nat.gcd q a = 1
      · exact hOne
      · have hPos : 0 < Nat.gcd q a :=
          Nat.gcd_pos_of_pos_left a (Nat.lt_trans (by decide : 0 < 1) hq.1)
        have hGt : 1 < Nat.gcd q a := by omega
        have he := prime_divisor_eq hq hGt (Nat.gcd_dvd_left q a)
        have hDiv := Nat.gcd_dvd_right q a
        rw [he] at hDiv
        exact False.elim (hd hDiv)
    exact Or.inr (hCoprime.dvd_of_dvd_mul_left h)

def checkPrime (n : Nat) : Bool :=
  decide (1 < n) && (List.range n).all (fun d => decide (1 < d → ¬ d ∣ n))

theorem checkPrime_iff (n : Nat) : checkPrime n = true ↔ IsPrime n := by
  simp only [checkPrime, IsPrime, Bool.and_eq_true_iff, decide_eq_true_eq, List.all_eq_true,
    List.mem_range]
  exact ⟨fun ⟨h, hs⟩ => ⟨h, fun d hd hn => hs d hn hd⟩,
    fun ⟨h, hs⟩ => ⟨h, fun d hn hd => hs d hd hn⟩⟩

/-- The product pins multiplicities, so testing only a proper subset cannot pass this guard. -/
def checkFactorization (k : Nat) (qs : List Nat) : Bool :=
  decide (exactProduct qs = k) && qs.all checkPrime

theorem prime_divisor_mem_product {q : Nat} {qs : List Nat}
    (hq : IsPrime q) (hQs : ∀ p ∈ qs, IsPrime p) (h : q ∣ exactProduct qs) :
    q ∈ qs := by
  induction qs with
  | nil =>
    have hOne := Nat.dvd_one.mp h
    have hGt := hq.1
    omega
  | cons p ps ih =>
    rcases prime_divides_mul hq h with hHead | hTail
    · exact List.mem_cons.mpr (Or.inl (prime_divisor_eq (hQs p List.mem_cons_self) hq.1 hHead))
    · exact List.mem_cons.mpr (Or.inr
        (ih (fun d hd => hQs d (List.mem_cons_of_mem p hd)) hTail))

theorem checked_factorization_support {k q : Nat} {qs : List Nat}
    (h : checkFactorization k qs = true) (hq : IsPrime q) (hqk : q ∣ k) : q ∈ qs := by
  have ⟨hProd, hPrimes⟩ := Bool.and_eq_true_iff.mp h
  apply prime_divisor_mem_product hq
  · intro p hp
    exact (checkPrime_iff p).mp (List.all_eq_true.mp hPrimes p hp)
  · exact (of_decide_eq_true hProd).symm ▸ hqk

end PrimewiseOrder
