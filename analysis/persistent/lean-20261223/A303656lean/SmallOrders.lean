module

public import A303656lean.SigmaDiv

/-! Order cutoffs for the base 5, including arbitrary powers of 5. The auxiliary product P_T is the one in A2 Lemma 6 and Lane V Lemma T1. -/

@[expose] public noncomputable section

namespace AC.Romanoff

open Filter Topology
open scoped Classical

open Finset Real

open Local Limit

def aux (T : ℕ) := ∏ j ∈ Icc 1 T, (5^j - 1 : ℕ)

theorem aux_pos (T : ℕ) : 0 < aux T := by
  apply prod_pos
  intro j hj
  exact Nat.sub_pos_of_lt (one_lt_pow₀ (by decide) (by have := (mem_Icc.mp hj).1; omega))

theorem aux_upper (T : ℕ) : aux T ≤ 5^(T^2) := by
  calc
    _ ≤ ∏ _j ∈ Icc 1 T, (5^T : ℕ) := prod_le_prod fun j hj =>
      (Nat.sub_le ..).trans (Nat.pow_le_pow_right (by decide) (mem_Icc.mp hj).2)
    _ = _ := by rw [prod_const,Nat.card_Icc,Nat.add_sub_cancel,← pow_mul,sq]

theorem aux_prime_bound {T : ℕ} (h : 0 < T) :
    primeWeight (aux T) ≤ (2 * log T) * (1 + 2 * log T) + log 5 := by
  refine (prime_weight_bound (aux_pos T).ne' (pow_pos h 2)).trans ?_
  have hp := log_le_log (Nat.cast_pos.mpr (aux_pos T))
    (Nat.cast_le.mpr (aux_upper T) : (aux T:ℝ) ≤ _)
  rw [Nat.cast_pow,log_pow,Nat.cast_ofNat] at hp
  rw [Nat.cast_pow,log_pow,Nat.cast_ofNat]
  apply add_le_add le_rfl
  rw [div_le_iff₀ (by positivity)]
  rw [mul_comm (log 5)]
  simpa only [Nat.cast_pow] using hp

theorem add_fives (R N : ℕ) (hn : 0 < N) : primeWeight (5^R*N) ≤ 1 + primeWeight N := by
  by_cases hR : R = 0
  · rw [hR,pow_zero,one_mul]
    linarith
  unfold primeWeight
  rw [Nat.primeFactors_mul (by positivity) hn.ne',
    Nat.primeFactors_prime_pow hR (by decide),singleton_union]
  by_cases hp : 5 ∈ N.primeFactors
  · rw [insert_eq_of_mem hp]
    linarith
  rw [sum_insert hp,Nat.cast_ofNat]
  exact add_le_add (by linarith [log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 5)]) le_rfl

theorem axis_dvd {d : ℕ} (hd : d ≠ 0) :
    d ∣ 5^d * (5^(axis d 5) - 1) := by
  let q : ℕ+ := ⟨d,Nat.pos_of_ne_zero hd⟩
  have hh : d + axis d 5 ≡ d [MOD axis d 5] := by
    simp
  have h : (5:ZMod d)^(d+axis d 5) = 5^d := by
    have hp := powerAt_congr q 5 hh
    rw [powerAt_eventual _ _ _ (Nat.le_add_right d _),powerAt_eventual q 5 d (show q.val ≤ d from le_rfl)] at hp
    exact hp
  apply (ZMod.natCast_eq_zero_iff _ _).mp
  rw [Nat.cast_mul,Nat.cast_sub (Nat.one_le_pow _ _ (by decide)),Nat.cast_one,Nat.cast_pow,
    Nat.cast_pow,Nat.cast_ofNat,mul_sub,← pow_add,h,mul_one,sub_self]

theorem covers {d T R : ℕ} (hd : d ≠ 0) (hr : d ≤ R) (ht : axis d 5 ≤ T) :
    d ∣ 5^R * aux T := by
  have hp : axis d 5 ∈ Icc 1 T := mem_Icc.mpr ⟨NeZero.pos (axis d 5),ht⟩
  exact (axis_dvd hd).trans (mul_dvd_mul (Nat.pow_dvd_pow _ hr)
    (dvd_prod_of_mem (fun j => 5^j - 1 : ℕ → ℕ) hp))

theorem horizon (s : Finset ℕ) (k : ℕ) (hs : ∀ d ∈ s, d ≠ 0 ∧ axis d 5 ≤ 2^(k+1)) :
    ∑ d ∈ s, 1/(d:ℝ) ≤ 150 * (1 + (k:ℝ)^2) := by
  let R := s.sup id
  let T := 2^(k+1)
  have hu : s ⊆ (5^R * aux T).divisors := by
    intro d hd
    have hn := aux_pos T
    exact Nat.mem_divisors.mpr ⟨covers (hs d hd).1 (le_sup (f := id) hd) (hs d hd).2,by positivity⟩
  have hT : 0 < T := by unfold T; positivity
  refine (sum_le_sum_of_subset_of_nonneg hu (fun _ _ _ => by positivity)).trans
    ((weight_bound _).trans ?_)
  have hp := (add_fives R _ (aux_pos T)).trans (add_le_add le_rfl (aux_prime_bound hT))
  have hL : log T ≤ (k:ℝ)+1 := by
    unfold T
    rw [Nat.cast_pow,log_pow,Nat.cast_add,Nat.cast_one,Nat.cast_ofNat]
    exact mul_le_of_le_one_right (by positivity)
      (by linarith [log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)])
  have hL' := log_natCast_nonneg T
  have hh : log 5 ≤ 4 := by linarith [log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 5)]
  have ht := pow_le_pow_left₀ hL' hL 2
  nlinarith [sq_nonneg ((k:ℝ)-1)]

end AC.Romanoff
