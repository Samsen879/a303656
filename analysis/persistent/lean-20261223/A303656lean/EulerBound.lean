module

public import A303656lean.Drop

/-! A2 (12) with a polynomial-in-log bound for the small primes. This
weaker bound suffices in dyadic summation. The input at primes is Lemma 8. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Grid Finset

open Limit Precision Quad Romanoff
open scoped Classical

open Real

variable {N k n : ℕ}

theorem weight_small (h : ∀ p ∈ N.primeFactors, p ≤ 2^(k+1)) :
    weight N ≤ 150 * (1 + (k:ℝ)^2) := by
  let T := 2^(k+1)
  have hT : 0 < T := by unfold T; positivity
  have hL : log T ≤ (k:ℝ)+1 := by
    unfold T
    rw [Nat.cast_pow,log_pow,Nat.cast_add,Nat.cast_one,Nat.cast_ofNat]
    exact mul_le_of_le_one_right (by positivity)
      (by linarith [log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2)])
  have hp := harmonic_upper (s := N.primeFactors) (y := T)
    (by exact_mod_cast hT) (fun p hp => ⟨(Nat.prime_of_mem_primeFactors hp).pos,
      Nat.cast_le.mpr (h p hp)⟩)
  have hu : primeWeight N ≤ log T * (1 + log T) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hp (log_natCast_nonneg _))
    rw [mul_sum,primeWeight]
    apply sum_le_sum
    intro p hp
    have h' := (Nat.prime_of_mem_primeFactors hp).pos
    rw [mul_one_div]
    exact div_le_div_of_nonneg_right
      (log_le_log (by positivity) (Nat.cast_le.mpr (h p hp))) (Nat.cast_nonneg _)
  have hv := pow_le_pow_left₀ (log_natCast_nonneg T) hL 2
  nlinarith [weight_bound N,sq_nonneg ((k:ℝ)-1)]

theorem weight_large (s : Finset ℕ) (hp : ∀ p ∈ s, Nat.Prime p)
    (hn : N ≠ 0) (h : ∀ p ∈ N.primeFactors, 2^(k+1) < p → p ∈ s) :
    weight N ≤ exp (2 * ∑ p ∈ s, 1/(p:ℝ)) * (150 * (1 + (k:ℝ)^2)) := by
  induction s using Finset.induction_on generalizing N with
  | empty =>
    rw [sum_empty,mul_zero,exp_zero,one_mul]
    exact weight_small fun p he => le_of_not_gt (fun ht => notMem_empty _ (h p he ht))
  | @insert p s hps ih =>
    have hr := hp p (mem_insert_self ..)
    have hm := (Nat.ordCompl_pos p hn).ne'
    have hu : ∀ r ∈ (ordCompl[p] N).primeFactors, 2^(k+1) < r → r ∈ s := by
      intro r he hl
      have he' := Nat.primeFactors_mono (Nat.ordCompl_dvd N p) hn he
      rcases mem_insert.mp (h r he' hl) with rfl|hs
      · exact (Nat.not_dvd_ordCompl hr hn (Nat.dvd_of_mem_primeFactors he)).elim
      exact hs
    have hw := ih (fun r he => hp r (mem_insert_of_mem he)) hm hu
    rw [sum_insert hps,mul_add,mul_one_div,exp_add,mul_assoc]
    exact (weight_drop hn hr).trans (mul_le_mul_of_nonneg_left hw (exp_pos _).le)

/-- A2 Lemma 8 at base 5, on integer thresholds ≥ 5. The order is
tested for smoothness only for primes strictly above the threshold. -/
def PrimeTail (B : ℝ) : Prop :=
  ∀ n (s : Finset ℕ), (∀ p ∈ s, Nat.Prime p ∧ n+5 < p ∧ Smooth n (axis p 5)) →
    ∑ p ∈ s, 1/(p:ℝ) ≤ B

theorem smooth_order {d : ℕ} {T : ℕ} (h : orderTail n d ≤ T) :
    Smooth (max n (T-5)) (axis d 5) := by
  intro p hp
  have hh := Nat.dvd_of_mem_primeFactors hp
  have hr := Nat.prime_of_mem_primeFactors hp
  apply primes_iff.mpr
  refine ⟨hr,?_⟩
  have hu : p ∣ smallPart n (axis d 5) * orderTail n d := by
    rw [orderTail,split n (NeZero.ne _)]
    exact hh
  rcases hr.dvd_mul.mp hu with he|he
  · have hs := (primes_iff.mp (smooth_part n (axis d 5)
      (Nat.mem_primeFactors.mpr ⟨hr,he,(small_pos ..).ne'⟩))).2
    omega
  have hs := Nat.le_of_dvd (NeZero.pos (orderTail n d)) he
  omega

theorem smooth_prime_order {d p T : ℕ} (hd : d ≠ 0) (hp : p ∈ d.primeFactors)
    (h : orderTail n d ≤ T) : Smooth (max n (T-5)) (axis p 5) := by
  let P : ℕ+ := ⟨p,(Nat.prime_of_mem_primeFactors hp).pos⟩
  let D : ℕ+ := ⟨d,Nat.pos_of_ne_zero hd⟩
  have hu := axis_dvd_axis (d := P) (q := D) (Nat.dvd_of_mem_primeFactors hp) 5
  exact (Nat.primeFactors_mono hu (NeZero.ne _)).trans (smooth_order h)

end AC.Tail
