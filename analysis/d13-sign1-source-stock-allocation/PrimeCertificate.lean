import BinaryCertificate
import Fermat

namespace D13StockSource

open PrimewiseOrder

private theorem period_gcd {a p m n : Nat} (hp : 1 < p)
    (hm : a^m % p = 1) (hn : a^n % p = 1) :
    a^(m.gcd n) % p = 1 := by
  induction m using Nat.strongRecOn generalizing n with
  | ind m ih =>
    by_cases hz : m = 0
    · subst m
      simpa only [Nat.gcd_zero_left] using hn
    · rw [Nat.gcd_rec]
      exact ih _ (Nat.mod_lt _ (Nat.pos_of_ne_zero hz))
        ((power_remainder hp hm n).symm.trans hn) hm

/-- An accepted prime reduction forces that prime into the period of
the base modulo every prime divisor of the tested modulus. -/
theorem forced_prime_step {a n q p : Nat}
    (hn : 1 < n) (hq : IsPrime q) (hqd : q ∣ n-1)
    (hp : IsPrime p) (hpd : p ∣ n)
    (hFull : a^(n-1) % n = 1) (hSmall : Nat.gcd (a^((n-1)/q)-1) n = 1) :
    q ∣ p-1 := by
  have hm : a^(n-1) % p = 1 := one_mod_divisor hp.1 hpd hFull
  have hnpos : 0 < n-1 := by omega
  have haUnit : ¬p ∣ a := by
    intro hpa
    have hPow : p ∣ a^(n-1) := by
      have he : n-1 = (n-2)+1 := by omega
      rw [he, Nat.pow_succ]
      exact Nat.dvd_mul_left_of_dvd hpa _
    have hz := Nat.mod_eq_zero_of_dvd hPow
    omega
  let d := (n-1).gcd (p-1)
  have hd : a^d % p = 1 := period_gcd hp.1 hm (fermat_from_prime hp haUnit)
  obtain ⟨c,hc⟩ := Nat.gcd_dvd_left (n-1) (p-1)
  change n-1 = d*c at hc
  have hqc : q ∣ d*c := hc ▸ hqd
  rcases prime_divides_mul hq hqc with h | h
  · exact Nat.dvd_trans h (Nat.gcd_dvd_right (n-1) (p-1))
  · obtain ⟨t,ht⟩ := h
    have hDiv : (n-1)/q = d*t := by
      have he : n-1 = q*(d*t) := by rw [hc,ht]; ac_rfl
      rw [he,Nat.mul_div_cancel_left _ (Nat.lt_trans (by decide : 0 < 1) hq.1)]
    have hPow : a^((n-1)/q) % p = 1 := hDiv.symm ▸ power_multiple hp.1 hd t
    have hGcd := Nat.dvd_gcd (divides_sub_one_of_residue_one hPow) hpd
    rw [hSmall,Nat.dvd_one] at hGcd
    have hpGt := hp.1
    omega

private theorem small_factor {n d : Nat} (hd : 1 < d) (hLt : d < n) (hDiv : d ∣ n) :
    ∃ c, 1 < c ∧ c ∣ n ∧ c*c ≤ n := by
  obtain ⟨k,hk⟩ := hDiv
  have hkGt : 1 < k := by
    by_cases h : 1 < k
    · exact h
    · have hp : k=0 ∨ k=1 := by omega
      rcases hp with h0 | h1
      · simp [h0] at hk
        omega
      · simp [h1] at hk
        omega
  rcases Nat.le_total d k with hdk | hkd
  · exact ⟨d,hd,⟨k,hk⟩,hk ▸ Nat.mul_le_mul_left d hdk⟩
  · exact ⟨k,hkGt,⟨d,hk.trans (Nat.mul_comm _ _)⟩,hk ▸ Nat.mul_le_mul_right k hkd⟩

private theorem prime_of_forced_divisor {n Q : Nat}
    (hn : 1 < n) (hQ : n < Q*Q)
    (hForces : ∀ p, IsPrime p → p ∣ n → Q ∣ p-1) : IsPrime n := by
  refine ⟨hn,?_⟩
  intro d hd hLt hDiv
  obtain ⟨c,hc,hcd,hSq⟩ := small_factor hd hLt hDiv
  obtain ⟨p,hp,hpc⟩ := prime_factor_exists c hc
  have hpLe := Nat.le_of_dvd (by omega : 0 < c) hpc
  have hpGt := hp.1
  have hQLe := Nat.le_of_dvd (by omega : 0 < p-1) (hForces p hp (Nat.dvd_trans hpc hcd))
  have h := Nat.mul_le_mul (by omega : Q ≤ c) (by omega : Q ≤ c)
  omega

/-- Partial factorization suffices when the certified factor exceeds the square root. -/
theorem prime_of_one_step {a n q : Nat} (ha : 0 < a) (hn : 1 < n)
    (hq : IsPrime q) (hqd : q ∣ n-1) (hSize : n < q*q)
    (full small : PowerRow)
    (hFull : checkPower a n (n-1) full = true) (hOne : full.residue = 1)
    (hSmall : checkReduction a n (n-1) q small = true) : IsPrime n := by
  apply prime_of_forced_divisor hn hSize
  intro p hp hd
  exact forced_prime_step hn hq hqd hp hd ((check_power_sound hFull).trans hOne)
    (check_reduction_sound ha (by omega) hSmall)

/-- Two certified coprime prime factors suffice together when their product
exceeds the square root. -/
theorem prime_of_two_steps {a n q r : Nat} (ha : 0 < a) (hn : 1 < n)
    (hq : IsPrime q) (hr : IsPrime r) (hqr : q.Coprime r)
    (hqd : q ∣ n-1) (hrd : r ∣ n-1) (hSize : n < (q*r)*(q*r))
    (full smallQ smallR : PowerRow)
    (hFull : checkPower a n (n-1) full = true) (hOne : full.residue = 1)
    (hSmallQ : checkReduction a n (n-1) q smallQ = true)
    (hSmallR : checkReduction a n (n-1) r smallR = true) : IsPrime n := by
  apply prime_of_forced_divisor hn hSize
  intro p hp hd
  have hF := (check_power_sound hFull).trans hOne
  exact hqr.mul_dvd_of_dvd_of_dvd
    (forced_prime_step hn hq hqd hp hd hF (check_reduction_sound ha (by omega) hSmallQ))
    (forced_prime_step hn hr hrd hp hd hF (check_reduction_sound ha (by omega) hSmallR))

def trialSegment (n lo count : Nat) : Bool :=
  (List.range' lo count).all (fun d => n % d != 0)

/-- The coverage argument uses the exact first and last trial divisors. -/
inductive TrialCover (n : Nat) : Nat → Nat → Prop
  | done (last : Nat) : TrialCover n last last
  | chunk {lo count last : Nat} (ok : trialSegment n lo count = true)
      (rest : TrialCover n (lo+count) last) : TrialCover n lo last

theorem trial_cover_sound {n lo last d : Nat}
    (cover : TrialCover n lo last) (hLo : lo ≤ d) (hHi : d < last) : ¬d ∣ n := by
  induction cover with
  | done last => omega
  | @chunk lo count last ok rest ih =>
    by_cases h : d < lo+count
    · have hMem : d ∈ List.range' lo count := List.mem_range'_1.mpr ⟨hLo,h⟩
      have nh := List.all_eq_true.mp ok d hMem
      intro hd
      simp [Nat.mod_eq_zero_of_dvd hd] at nh
    · exact ih (by omega) hHi

theorem prime_of_trial_cover {n stop : Nat} (hn : 1 < n) (hSquare : n < stop*stop)
    (cover : TrialCover n 2 stop) : IsPrime n := by
  refine ⟨hn,?_⟩
  intro d hd hLt hDiv
  obtain ⟨c,hc,hcd,hSq⟩ := small_factor hd hLt hDiv
  by_cases h : c < stop
  · exact trial_cover_sound cover (by omega) h hcd
  · have hLe := Nat.mul_le_mul (Nat.le_of_not_gt h) (Nat.le_of_not_gt h)
    omega

end D13StockSource
