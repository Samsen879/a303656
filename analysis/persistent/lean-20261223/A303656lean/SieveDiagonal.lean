module

public import A303656lean.PrimeLog
public import Mathlib.NumberTheory.ArithmeticFunction.Moebius

/-! The elementary diagonalization in the Selberg upper-bound sieve,
specialized to divisor densities 1/d. This is the totient form of the
quadratic identity in Mathlib.NumberTheory.SelbergSieve. We use the
Ramanujan coefficients directly and do not need optimal weights. -/

@[expose] public noncomputable section

namespace AC.Tail.Sieve

open Finset ArithmeticFunction
open scoped ArithmeticFunction.Moebius

theorem invert_dvd {r : ℕ} (hr : 0 < r) (l : ℕ) :
    ∑ d ∈ r.divisors, (μ (r/d):ℝ) * bit (l ∣ d) = bit (r = l) := by
  let f (n : ℕ) := bit (n = l)
  let g (n : ℕ) := bit (l ∣ n)
  have h : ∀ n > 0, ∑ i ∈ n.divisors, f i = g n := by
    intro n hn
    by_cases hl : l ∣ n
    · rw [sum_eq_single_of_mem l (Nat.mem_divisors.mpr ⟨hl,hn.ne'⟩)]
      · simp [f,g,hl]
      exact fun _ _ h => bit_not_of h
    have h₁ (i : ℕ) (hi : i ∈ n.divisors) : f i = 0 :=
      bit_not_of (show i ≠ l by rintro rfl; exact hl (Nat.dvd_of_mem_divisors hi))
    rw [sum_eq_zero h₁]
    exact (bit_not_of hl).symm
  have ht := sum_eq_iff_sum_mul_moebius_eq.mp h r hr
  rw [Nat.sum_divisorsAntidiagonal' (fun x y => (μ x:ℝ)*g y)] at ht
  exact ht

theorem gcd_sum {z d e : ℕ} (hd : 0 < d) (hz : d ≤ z) :
    ((d.gcd e:ℕ):ℝ) = ∑ l ∈ range (z+1),
      (l.totient:ℝ) * bit (l ∣ d) * bit (l ∣ e) := by
  have hn := (Nat.gcd_pos_of_pos_left e hd).ne'
  have he : (d.gcd e).divisors = (range (z+1)).filter fun l => l ∣ d ∧ l ∣ e := by
    ext l
    rw [mem_filter,mem_range,Nat.mem_divisors,Nat.dvd_gcd_iff,and_iff_left hn]
    exact ⟨fun h => ⟨Nat.lt_succ_of_le ((Nat.le_of_dvd hd h.1).trans hz),h⟩,And.right⟩
  have h := congrArg (fun n : ℕ => (n:ℝ)) (Nat.sum_totient (d.gcd e))
  rw [he,Nat.cast_sum,sum_filter] at h
  refine h.symm.trans (sum_congr rfl fun l _ => ?_)
  by_cases h₁ : l ∣ d <;> by_cases h₂ : l ∣ e <;> simp [h₁,h₂]

theorem ramanujan_inner {r s : ℕ} (hr : 0 < r) (hs : 0 < s) :
    (∑ d ∈ r.divisors, ∑ e ∈ s.divisors,
      (μ (r/d):ℝ) * (μ (s/e):ℝ) * d.gcd e) =
    (r.totient:ℝ) * bit (r=s) := by
  have he (d e : ℕ) (hd : d ∈ r.divisors) :
      (μ (r/d):ℝ) * (μ (s/e):ℝ) * d.gcd e =
      ∑ l ∈ range (r+1), (l.totient:ℝ) * ((μ (r/d):ℝ)*bit (l ∣ d)) *
        ((μ (s/e):ℝ)*bit (l ∣ e)) := by
    rw [gcd_sum (Nat.pos_of_mem_divisors hd) (Nat.divisor_le hd),mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  rw [sum_congr rfl (fun d hd => sum_congr rfl (fun e _ => he d e hd))]
  simp_rw [sum_comm (s := s.divisors) (t := range (r+1))]
  rw [sum_comm]
  simp only [← mul_sum,← sum_mul,invert_dvd hr,invert_dvd hs]
  rw [sum_eq_single_of_mem r (mem_range.mpr (Nat.lt_succ_self _))]
  · rw [bit_of rfl,mul_one,eq_comm (a := s) (b := r)]
  intro l _ h
  rw [bit_not_of (Ne.symm h),mul_zero,zero_mul]

def weight (r d : ℕ) : ℝ := (μ r:ℝ) / r * (μ (r/d):ℝ) * d

theorem mu_abs (n : ℕ) : |(μ n:ℝ)| ≤ 1 := by
  exact_mod_cast (abs_moebius_le_one (n := n))

theorem weight_le {r d : ℕ} (hd : d ∈ r.divisors) : |weight r d| ≤ 1 := by
  have hr := (Nat.mem_divisors.mp hd).2
  have hp : 0 < (r:ℝ) := Nat.cast_pos.mpr (Nat.pos_of_ne_zero hr)
  rw [weight,abs_mul,abs_mul,abs_div,Nat.abs_cast,Nat.abs_cast]
  refine (mul_le_mul_of_nonneg_right (mul_le_mul
    (div_le_div_of_nonneg_right (mu_abs r) hp.le) (mu_abs (r/d))
      (abs_nonneg _) (by positivity)) (Nat.cast_nonneg d)).trans ?_
  rw [mul_one,div_mul_eq_mul_div,one_mul,div_le_iff₀ hp,one_mul]
  exact Nat.cast_le.mpr (Nat.divisor_le hd)

theorem weight_main {r s : ℕ} (hr : Squarefree r) (hs : Squarefree s) :
    (∑ d ∈ r.divisors, ∑ e ∈ s.divisors,
      weight r d * weight s e / (d.lcm e:ℝ)) ≤ bit (r=s) / r := by
  have h₁ := Nat.pos_of_ne_zero hr.ne_zero
  have h₂ := Nat.pos_of_ne_zero hs.ne_zero
  have he (d e : ℕ) (hd : d ∈ r.divisors) (he : e ∈ s.divisors) :
      weight r d * weight s e / (d.lcm e:ℝ) =
      ((μ r:ℝ)/r * ((μ s:ℝ)/s)) * ((μ (r/d):ℝ) * (μ (s/e):ℝ) * d.gcd e) := by
    have hn : 0 < (d.lcm e:ℝ) := Nat.cast_pos.mpr (Nat.lcm_pos
      (Nat.pos_of_mem_divisors hd) (Nat.pos_of_mem_divisors he))
    have ha : (d.gcd e:ℝ) * d.lcm e = (d:ℝ) * e := by
      exact_mod_cast Nat.gcd_mul_lcm d e
    rw [div_eq_iff hn.ne',mul_assoc,mul_assoc _ (d.gcd e:ℝ),ha]
    unfold weight
    ring
  rw [sum_congr rfl (fun d hd => sum_congr rfl (fun e h => he d e hd h))]
  simp only [← mul_sum,ramanujan_inner h₁ h₂]
  by_cases h : r = s
  · subst s
    have hsq : (μ r:ℝ)^2 = 1 := by exact_mod_cast moebius_sq_eq_one_of_squarefree hr
    rw [bit_of rfl,mul_one,← sq,div_pow,hsq]
    have hp : 0 < (r:ℝ) := Nat.cast_pos.mpr h₁
    field_simp
    exact_mod_cast Nat.totient_le r
  simp [h]

end AC.Tail.Sieve
