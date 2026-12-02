import PrimeSupport

namespace PrimewiseOrder

/-- The positive exponent k generates exactly the exponents giving residue 1. -/
def ExactOrder (a m k : Nat) : Prop :=
  0 < k ∧ ∀ n, a^n % m = 1 ↔ k ∣ n

theorem power_multiple {a m d : Nat} (hm : 1 < m) (hd : a^d % m = 1) (t : Nat) :
    a^(d*t) % m = 1 := by
  rw [Nat.pow_mul, Nat.pow_mod (a^d) t m, hd, Nat.one_pow, Nat.mod_eq_of_lt hm]

theorem power_remainder {a m d : Nat} (hm : 1 < m) (hd : a^d % m = 1) (n : Nat) :
    a^n % m = a^(n%d) % m := by
  calc
    a^n % m = (a^(n%d) * a^(d*(n/d))) % m := by
      rw [← Nat.pow_add, Nat.mod_add_div]
    _ = a^(n%d) % m := by
      rw [Nat.mul_mod, power_multiple hm hd, Nat.mul_one, Nat.mod_mod]

private theorem least_positive {P : Nat → Prop} (k : Nat) (hk : 0 < k) (hP : P k) :
    ∃ d, 0 < d ∧ P d ∧ ∀ n, 0 < n → P n → d ≤ n := by
  classical
  induction k using Nat.strongRecOn with
  | ind k ih =>
    by_cases hs : ∃ n, 0 < n ∧ n < k ∧ P n
    · obtain ⟨n, hn, hnk, hPn⟩ := hs
      exact ih n hnk hn hPn
    · exact ⟨k, hk, hP, fun n hn hPn => Nat.le_of_not_gt (fun hnk => hs ⟨n, hn, hnk, hPn⟩)⟩

theorem least_period_dvd {a m d n : Nat}
    (hm : 1 < m) (hdPos : 0 < d) (hd : a^d % m = 1)
    (least : ∀ j, 0 < j → a^j % m = 1 → d ≤ j) (hn : a^n % m = 1) :
    d ∣ n := by
  apply Nat.dvd_iff_mod_eq_zero.mpr
  have hUnit : a^(n%d) % m = 1 := (power_remainder hm hd n).symm.trans hn
  by_cases hZero : n%d = 0
  · exact hZero
  · have hLe := least (n%d) (Nat.pos_of_ne_zero hZero) hUnit
    have hLt := Nat.mod_lt n hdPos
    omega

/-- Prime reductions detect every strict divisor of a positive period. -/
theorem exact_order_of_prime_steps {a m k : Nat}
    (hm : 1 < m) (hk : 0 < k) (hPower : a^k % m = 1)
    (hSteps : ∀ q, IsPrime q → q ∣ k → a^(k/q) % m ≠ 1) :
    ExactOrder a m k := by
  obtain ⟨d, hdPos, hd, hLeast⟩ := least_positive (P := fun n => a^n % m = 1) k hk hPower
  have hDvd := least_period_dvd hm hdPos hd hLeast hPower
  have hEq : d = k := by
    by_cases hNe : d = k
    · exact hNe
    exfalso
    obtain ⟨t, ht⟩ := hDvd
    have htNonzero : t ≠ 0 := by
      intro h
      simp [h] at ht
      omega
    have htNotOne : t ≠ 1 := by
      intro h
      simp [h] at ht
      exact hNe ht.symm
    have htLarge : 1 < t := by omega
    obtain ⟨q, hq, v, hv⟩ := prime_factor_exists t htLarge
    have hK : k = q*(d*v) := by rw [ht, hv]; ac_rfl
    have hDiv : k/q = d*v := by
      rw [hK, Nat.mul_div_cancel_left _ (Nat.lt_trans (by decide : 0 < 1) hq.1)]
    have hUnit : a^(k/q) % m = 1 := by
      rw [hDiv]
      exact power_multiple hm hd v
    exact hSteps q hq ⟨_, hK⟩ hUnit
  refine ⟨hk, fun n => ⟨?_, ?_⟩⟩
  · intro hn
    exact hEq ▸ least_period_dvd hm hdPos hd hLeast hn
  · rintro ⟨t, rfl⟩
    exact power_multiple hm hPower t

theorem one_mod_divisor {x m p : Nat} (hp : 1 < p) (hDvd : p ∣ m) (hx : x % m = 1) :
    x % p = 1 := by
  rw [← Nat.mod_mod_of_dvd x hDvd, hx, Nat.mod_eq_of_lt hp]

/-- The displayed residue 1 witnesses that the natural subtraction does not truncate. -/
theorem divides_sub_one_of_residue_one {x p : Nat} (hx : x % p = 1) : p ∣ x-1 := by
  have h := Nat.mod_add_div x p
  rw [hx] at h
  exact ⟨x/p, by omega⟩

/-- Every prime divisor of the block sees exact order k. The block itself may be composite. -/
theorem exact_order_of_stock {a m k p : Nat}
    (hk : 0 < k) (hPower : a^k % m = 1)
    (hGcd : ∀ q, IsPrime q → q ∣ k → Nat.gcd (a^(k/q)-1) m = 1)
    (hp : IsPrime p) (hpDvd : p ∣ m) : ExactOrder a p k := by
  refine exact_order_of_prime_steps hp.1 hk (one_mod_divisor hp.1 hpDvd hPower) ?_
  intro q hq hqDvd hSmall
  have hCommon := Nat.dvd_gcd (divides_sub_one_of_residue_one hSmall) hpDvd
  rw [hGcd q hq hqDvd, Nat.dvd_one] at hCommon
  have hpGt := hp.1
  omega

theorem ExactOrder.least_positive {a m k : Nat} (h : ExactOrder a m k) :
    a^k % m = 1 ∧ ∀ n, 0 < n → a^n % m = 1 → k ≤ n :=
  ⟨(h.2 k).mpr (Nat.dvd_refl k), fun n hn hOne => Nat.le_of_dvd hn ((h.2 n).mp hOne)⟩

end PrimewiseOrder
