module

public import A303656lean.PrimeLog

/-! Rankin estimate for A2 Lemma 8. Everything is a finite divisor
sum. Use exponent 1/(2 log y) so one uniform bound covers even p=2. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Real Romanoff
open scoped Classical

def tilt (L : ℝ) (d : ℕ) : ℝ := exp (log d / (2*L)) / d

def mass (L : ℝ) (N : ℕ) := ∑ d ∈ N.divisors, tilt L d

def tiltVal (L : ℝ) (N p : ℕ) :=
  ∑ d ∈ N.divisors, (d.factorization p:ℝ) * tilt L d

def tiltLog (L : ℝ) (N : ℕ) := ∑ d ∈ N.divisors, log d * tilt L d

theorem tilt_nn (L : ℝ) (d : ℕ) : 0 ≤ tilt L d := by unfold tilt; positivity

theorem mass_nn (L : ℝ) (N : ℕ) : 0 ≤ mass L N :=
  sum_nonneg fun d _ => tilt_nn L d

theorem tiltVal_nn (L : ℝ) (N p : ℕ) : 0 ≤ tiltVal L N p :=
  sum_nonneg fun d _ => mul_nonneg (Nat.cast_nonneg _) (tilt_nn L d)

theorem tilt_strip (L : ℝ) (N : ℕ) {p : ℕ} (hp : p.Prime) :
    (p:ℝ) * tiltVal L N p ≤ exp (log p / (2*L)) * (mass L N + tiltVal L N p) := by
  let s := N.divisors.filter (fun d => p ∣ d)
  let g (x : ℕ) := tilt L x + (x.factorization p:ℝ) * tilt L x
  have hs : s.image (· / p) ⊆ N.divisors := by
    intro x hx
    obtain ⟨d,hd,rfl⟩ := mem_image.mp hx
    obtain ⟨hd,he⟩ := mem_filter.mp hd
    exact Nat.mem_divisors.mpr ⟨(Nat.div_dvd_of_dvd he).trans (Nat.dvd_of_mem_divisors hd),
      (Nat.mem_divisors.mp hd).2⟩
  have hi : Set.InjOn (· / p) (s : Set ℕ) := by
    intro a ha b hb he
    exact (Nat.mul_div_cancel' (mem_filter.mp ha).2).symm.trans
      ((congrArg (p * ·) he).trans (Nat.mul_div_cancel' (mem_filter.mp hb).2))
  have he : tiltVal L N p = ∑ d ∈ s, (d.factorization p:ℝ) * tilt L d := by
    symm
    apply sum_subset (filter_subset ..)
    intro d hd hn
    rw [Nat.factorization_eq_zero_of_not_dvd (fun h => hn (mem_filter.mpr ⟨hd,h⟩)),
      Nat.cast_zero,zero_mul]
  have hu : (∑ x ∈ s.image (· / p), g x) ≤ ∑ d ∈ N.divisors, g d :=
    sum_le_sum_of_subset_of_nonneg hs (fun x _ _ =>
      add_nonneg (tilt_nn L x) (mul_nonneg (Nat.cast_nonneg _) (tilt_nn L x)))
  rw [sum_image hi] at hu
  change (∑ d ∈ s, g (d/p)) ≤ ∑ x ∈ N.divisors, (tilt L x +
    (x.factorization p:ℝ) * tilt L x) at hu
  rw [sum_add_distrib (s := N.divisors)] at hu
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hu (exp_pos _).le)
  rw [he,mul_sum,mul_sum]
  apply le_of_eq
  apply sum_congr rfl
  intro d hd
  obtain ⟨hd,he⟩ := mem_filter.mp hd
  obtain ⟨x,rfl⟩ := he
  have hx : x ≠ 0 := right_ne_zero_of_mul (Nat.pos_of_mem_divisors hd).ne'
  have hp' : (p:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hp.ne_zero
  have hx' : (x:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hx
  unfold g tilt
  rw [Nat.mul_div_cancel_left _ hp.pos,Nat.factorization_mul hp.ne_zero hx,add_apply,
    hp.factorization_self,Nat.cast_add,Nat.cast_one,Nat.cast_mul,log_mul hp' hx',
    add_div,exp_add]
  field_simp

theorem tiltVal_le {L : ℝ} (hL : 0 < L) (N : ℕ) {p : ℕ}
    (hp : p.Prime) (hl : log p ≤ L) :
    tiltVal L N p ≤ 14 * mass L N / p := by
  have he : exp (log p / (2*L)) ≤ 7/4 := by
    refine (exp_le_exp.mpr ((div_le_iff₀ (by positivity : 0 < 2*L)).mpr
      (by linarith : log p ≤ (1/2)*(2*L)))).trans ?_
    have hs : exp (1/2) * exp (1/2) < 3 := by
      rw [← exp_add,show (1:ℝ)/2+1/2=1 by norm_num]
      exact exp_one_lt_three
    nlinarith
  have h := (tilt_strip L N hp).trans (mul_le_mul_of_nonneg_right he
    (add_nonneg (mass_nn _ _) (tiltVal_nn ..)))
  have h₁ : 2 ≤ (p:ℝ) := by exact_mod_cast hp.two_le
  rw [le_div_iff₀ (by linarith : 0 < (p:ℝ))]
  nlinarith [tiltVal_nn L N p]

theorem tilt_log_le {N y : ℕ} (hy : 1 < y)
    (hs : ∀ p ∈ N.primeFactors, p ≤ y) :
    tiltLog (log y) N ≤ 28 * log y * mass (log y) N := by
  let L := log y
  have hL : 0 < L := log_pos (by exact_mod_cast hy)
  have he (d : ℕ) (hd : d ∈ N.divisors) :
      log d * tilt L d = ∑ p ∈ N.primeFactors, (d.factorization p:ℝ) * tilt L d * log p := by
    rw [log_split hd,sum_mul]
    exact sum_congr rfl fun p _ => by ring
  have hh := prime_log (by omega : 0 < y) N.primeFactors
    (fun p hp => ⟨Nat.prime_of_mem_primeFactors hp,hs p hp⟩)
  change (∑ d ∈ N.divisors, log d * tilt L d) ≤ 28 * L * mass L N
  rw [sum_congr rfl he,sum_comm]
  refine le_trans ?_ ((mul_le_mul_of_nonneg_left hh
    (mul_nonneg (by norm_num : (0:ℝ) ≤ 14) (mass_nn L N))).trans_eq (by dsimp [L]; ring))
  rw [mul_sum]
  apply sum_le_sum
  intro p hp
  have pr := Nat.prime_of_mem_primeFactors hp
  have ht := tiltVal_le hL N pr
    (log_le_log (Nat.cast_pos.mpr pr.pos) (Nat.cast_le.mpr (hs p hp)))
  rw [← sum_mul]
  exact (mul_le_mul_of_nonneg_right ht (log_natCast_nonneg p)).trans_eq (by ring)

end AC.Tail
