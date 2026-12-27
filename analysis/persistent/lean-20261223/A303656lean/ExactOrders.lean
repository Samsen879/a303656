module

public import A303656lean.PSRange

/-! A2 Lemma 8, exact orders and the low-order part beyond X₀.
An elementary cardinality cutoff avoids choosing a sorting of the primes. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Real Romanoff Local
open scoped Classical

theorem prime_count_product {N u : ℕ} (hn : 0 < N) (hu : N ≤ 5^u)
    (s : Finset ℕ) (hs : ∀ p ∈ s, Nat.Prime p ∧ p ∣ N) :
    (s.card:ℝ) ≤ 3*u := by
  have hsub : s ⊆ N.primeFactors := fun p hp =>
    Nat.mem_primeFactors.mpr ⟨(hs p hp).1,(hs p hp).2,hn.ne'⟩
  have h₁ : (s.card:ℝ) * log 2 ≤ log N := by
    rw [← nsmul_eq_mul,← sum_const]
    refine (sum_le_sum (g := fun p : ℕ => log p) ?_).trans ?_
    · intro p hp
      exact log_le_log (by norm_num) (by exact_mod_cast (hs p hp).1.two_le)
    exact (sum_le_sum_of_subset_of_nonneg hsub (fun p _ _ => log_natCast_nonneg p)).trans
      (sum_prime_log hn.ne')
  have h₂ := log_le_log (Nat.cast_pos.mpr hn) (Nat.cast_le.mpr hu : (N:ℝ) ≤ _)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow] at h₂
  have h₃ : log 5 ≤ 3*log 2 := by
    have h := log_le_log (by norm_num : (0:ℝ) < 5) (by norm_num : (5:ℝ) ≤ 2^3)
    rw [log_pow] at h
    norm_num at h
    exact h
  apply le_of_mul_le_mul_right _ (log_pos (by norm_num : (1:ℝ) < 2))
  linarith [mul_le_mul_of_nonneg_left h₃ (Nat.cast_nonneg u : 0 ≤ (u:ℝ))]

theorem prime_divisor {p n : ℕ} (hp : goodPrime n p) : p ∣ 5^(axis p 5)-1 :=
  (hp.1.coprime_iff_not_dvd.mpr (good_not_dvd hp)).pow_right p
    |>.dvd_of_dvd_mul_left (axis_dvd hp.1.ne_zero)

theorem order_step {p n : ℕ} (hp : goodPrime n p) : axis p 5 ∣ p-1 := by
  have : Fact p.Prime := ⟨hp.1⟩
  rw [axis_prime hp.1 (good_not_dvd hp)]
  apply ZMod.orderOf_dvd_card_sub_one
  rw [← Nat.cast_ofNat (n := 5)]
  exact fun he => good_not_dvd hp ((ZMod.natCast_eq_zero_iff ..).mp he)

theorem exact_card {n t : ℕ} (ht : 0 < t) (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧ axis p 5 = t) : (s.card:ℝ) ≤ 3*t := by
  refine prime_count_product (N := 5^t-1)
    (Nat.sub_pos_of_lt (one_lt_pow₀ (by decide) ht.ne')) (Nat.sub_le ..) s ?_
  intro p hp
  rw [← (hs p hp).2]
  exact ⟨(hs p hp).1.1,prime_divisor (hs p hp).1⟩

theorem step_reciprocals {t : ℕ} (ht : 0 < t) (s : Finset ℕ)
    (hs : ∀ p ∈ s, 1 < p ∧ t ∣ p-1 ∧ p ≤ t^2) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ (1 + log t) / t := by
  let j := fun p : ℕ => (p-1)/t
  have he (p : ℕ) (hp : p ∈ s) : t * j p + 1 = p := by
    rw [show t * j p = p-1 from Nat.mul_div_cancel' (hs p hp).2.1]
    have := (hs p hp).1
    omega
  have hj (p : ℕ) (hp : p ∈ s) : 0 < j p ∧ j p ≤ t := by
    have h := hs p hp
    constructor
    · by_contra! hle
      have hz : j p = 0 := Nat.eq_zero_of_le_zero hle
      have hu := he p hp
      rw [hz,mul_zero,zero_add] at hu
      exact h.1.ne hu
    apply le_of_mul_le_mul_left _ ht
    rw [← sq]
    have := he p hp
    have := h.2.2
    omega
  have hi : Set.InjOn j (s : Set ℕ) := by
    intro p hp q hq heq
    rw [← he p hp,← he q hq,heq]
  have h := harmonic_upper (s := s.image j) (y := t) (by exact_mod_cast ht)
    (by
      intro i hi
      obtain ⟨p,hp,rfl⟩ := mem_image.mp hi
      exact ⟨(hj p hp).1,Nat.cast_le.mpr (hj p hp).2⟩)
  rw [sum_image hi] at h
  refine le_trans ?_ (div_le_div_of_nonneg_right h (Nat.cast_nonneg _))
  rw [AC.sum_div_by]
  apply sum_le_sum
  intro p hp
  have h₀ := (hj p hp).1
  rw [div_div]
  have h₁ : j p * t ≤ p := by rw [Nat.mul_comm]; have := he p hp; omega
  exact one_div_le_one_div_of_le (by positivity) (by exact_mod_cast h₁)

theorem exact_reciprocals {n t : ℕ} (ht : 0 < t) (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧ axis p 5 = t) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ (4 + log t) / t := by
  rw [← sum_filter_add_sum_filter_not _ (· ≤ t^2)]
  have h₁ := step_reciprocals ht (s.filter (· ≤ t^2)) (by
    intro p hp
    obtain ⟨he,hl⟩ := mem_filter.mp hp
    obtain ⟨hg,ha⟩ := hs p he
    exact ⟨hg.1.one_lt,ha ▸ order_step hg,hl⟩)
  let r := s.filter fun p => ¬p ≤ t^2
  have h₂ : (∑ p ∈ r, 1/(p:ℝ)) ≤ 3 / (t:ℝ) := by
    calc
      _ ≤ ∑ _p ∈ r, 1/(t:ℝ)^2 := sum_le_sum fun p hp =>
        one_div_le_one_div_of_le (by positivity)
          (by exact_mod_cast (le_of_not_ge (mem_filter.mp hp).2))
      _ = (r.card:ℝ) / (t:ℝ)^2 := by rw [sum_const,nsmul_eq_mul,mul_one_div]
      _ ≤ 3*(t:ℝ) / (t:ℝ)^2 :=
        div_le_div_of_nonneg_right (exact_card ht r fun p hp => hs p (mem_filter.mp hp).1)
          (sq_nonneg _)
      _ = 3/(t:ℝ) := by field_simp
  exact (add_le_add h₁ h₂).trans_eq (by ring)

theorem far_low {n : ℕ} {z : ℝ} (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧ exp (2*z) < p ∧ (axis p 5:ℝ) ≤ exp z) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 3 := by
  let T := ⌊exp z⌋₊
  have hc := prime_count_product (aux_pos T) (aux_upper T) s (by
    intro p hp
    have h := hs p hp
    have he : axis p 5 ∈ Icc 1 T := mem_Icc.mpr ⟨NeZero.pos (axis p 5),Nat.le_floor h.2.2⟩
    exact ⟨h.1.1,(prime_divisor h.1).trans (dvd_prod_of_mem (fun i => 5^i-1 : ℕ → ℕ) he)⟩)
  have ht : (T:ℝ)^2 ≤ exp (2*z) := by
    rw [two_mul,exp_add,← sq]
    exact pow_le_pow_left₀ (Nat.cast_nonneg _) (Nat.floor_le (exp_pos _).le) 2
  calc
    _ ≤ ∑ _p ∈ s, 1/exp (2*z) := sum_le_sum fun p hp =>
      one_div_le_one_div_of_le (exp_pos _) (hs p hp).2.1.le
    _ = (s.card:ℝ) / exp (2*z) := by rw [sum_const,nsmul_eq_mul,mul_one_div]
    _ ≤ 3 := by
      rw [div_le_iff₀ (exp_pos _)]
      push_cast at hc
      linarith

end AC.Tail
