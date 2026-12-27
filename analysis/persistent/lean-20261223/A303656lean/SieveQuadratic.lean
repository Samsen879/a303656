module

public import A303656lean.SieveProgression

/-! A finite Selberg upper bound on the progression h*j+1, with all
rounding errors counted before selecting the level. -/

@[expose] public noncomputable section

namespace AC.Tail.Sieve

open Finset ArithmeticFunction
open scoped ArithmeticFunction.Moebius

def row (r n : ℕ) := ∑ d ∈ r.divisors, weight r d * bit (d ∣ n)

theorem row_prime {r p : ℕ} (hr : Squarefree r) (hp : p.Prime) (h : r < p) :
    row r p = 1 / (r:ℝ) := by
  rw [row,sum_eq_single_of_mem 1 (Nat.one_mem_divisors.mpr hr.ne_zero)]
  · have he : (μ r:ℝ)^2 = 1 := by exact_mod_cast moebius_sq_eq_one_of_squarefree hr
    rw [weight,bit_of (one_dvd _),Nat.div_one,Nat.cast_one,mul_one,mul_one,
      div_mul_eq_mul_div,← sq,he]
  intro d hd h₁
  have hn : ¬d ∣ p := fun he => (lt_of_le_of_lt (Nat.divisor_le hd) h).ne
    ((Nat.dvd_prime hp).mp he |>.resolve_left h₁)
  rw [bit_not_of hn,mul_zero]

theorem entry_bound {r s d e h : ℕ} (hd : d ∈ r.divisors) (he : e ∈ s.divisors)
    (hr : h.Coprime r) (hs : h.Coprime s) (N : ℕ) :
    (∑ j ∈ range N, (weight r d * bit (d ∣ progression h j)) *
      (weight s e * bit (e ∣ progression h j))) ≤
    (N:ℝ) * (weight r d * weight s e / (d.lcm e:ℝ)) + 1 := by
  have hc : h.Coprime (d.lcm e) :=
    ((hr.of_dvd_right (Nat.dvd_of_mem_divisors hd)).mul_right
      (hs.of_dvd_right (Nat.dvd_of_mem_divisors he))).of_dvd_right (Nat.lcm_dvd_mul d e)
  have h₀ := discrepancy (Nat.lcm_pos (Nat.pos_of_mem_divisors hd)
    (Nat.pos_of_mem_divisors he)) hc N
  have hh := mul_le_mul (mul_le_mul (weight_le hd) (weight_le he)
    (abs_nonneg _) zero_le_one) h₀ (abs_nonneg _) (by norm_num)
  rw [one_mul,one_mul,← abs_mul,← abs_mul] at hh
  have hx (j : ℕ) :
      (weight r d * bit (d ∣ progression h j)) * (weight s e * bit (e ∣ progression h j)) =
      weight r d * weight s e * bit (d.lcm e ∣ progression h j) := by
    rw [mul_mul_mul_comm,Nat.lcm_dvd_iff]
    by_cases h₁ : d ∣ progression h j <;> simp [h₁]
  simp_rw [hx]
  rw [← mul_sum]
  have h₁ := (abs_le.mp hh).2
  rw [mul_sub,mul_div_assoc',mul_comm _ (N:ℝ),mul_div_assoc] at h₁
  linarith

theorem row_inner {r s h : ℕ} (hr : Squarefree r) (hs : Squarefree s)
    (h₁ : h.Coprime r) (h₂ : h.Coprime s) (N : ℕ) :
    (∑ j ∈ range N, row r (progression h j) * row s (progression h j)) ≤
      (N:ℝ) * (bit (r=s) / r) + (r:ℝ)*s := by
  simp only [row,sum_mul_sum]
  rw [sum_comm]
  simp_rw [sum_comm (s := range N) (t := s.divisors)]
  refine (sum_le_sum (fun _ hd => sum_le_sum (fun _ he => entry_bound hd he h₁ h₂ N))).trans ?_
  simp only [sum_add_distrib,← mul_sum,sum_const,nsmul_eq_mul,mul_one]
  exact add_le_add (mul_le_mul_of_nonneg_left (weight_main hr hs) (Nat.cast_nonneg N))
    (by exact_mod_cast Nat.mul_le_mul (Nat.card_divisors_le_self r) (Nat.card_divisors_le_self s))

def normalizer (s : Finset ℕ) := ∑ r ∈ s, 1/(r:ℝ)

theorem square_sum {h z : ℕ} (s : Finset ℕ)
    (hs : ∀ r ∈ s, Squarefree r ∧ h.Coprime r ∧ r ≤ z) (N : ℕ) :
    (∑ j ∈ range N, (∑ r ∈ s, row r (progression h j))^2) ≤
      (N:ℝ)*normalizer s + (z:ℝ)^4 := by
  have hc : s.card ≤ z := by
    have he : s ⊆ Icc 1 z := fun r hr =>
      mem_Icc.mpr ⟨Nat.pos_of_ne_zero (hs r hr).1.ne_zero,(hs r hr).2.2⟩
    simpa using card_le_card he
  have h₀ (r : ℕ) (hr : r ∈ s) :
      (∑ t ∈ s, bit (r=t) / (r:ℝ)) = 1/(r:ℝ) := by
    rw [sum_eq_single_of_mem r hr,bit_of rfl]
    exact fun t _ ht => by rw [bit_not_of (Ne.symm ht),zero_div]
  simp only [sq,sum_mul_sum]
  rw [sum_comm]
  simp_rw [sum_comm (s := range N) (t := s)]
  have hu (r : ℕ) (hr : r ∈ s) (t : ℕ) (ht : t ∈ s) :
      (∑ j ∈ range N, row r (progression h j)*row t (progression h j)) ≤
        (N:ℝ) * (bit (r=t) / r) + (z:ℝ)*z := by
    refine (row_inner (hs r hr).1 (hs t ht).1 (hs r hr).2.1 (hs t ht).2.1 N).trans ?_
    exact add_le_add_right (by exact_mod_cast Nat.mul_le_mul (hs r hr).2.2 (hs t ht).2.2) _
  refine (sum_le_sum fun r hr => sum_le_sum (hu r hr)).trans ?_
  simp only [sum_add_distrib,← mul_sum,sum_const,nsmul_eq_mul]
  refine add_le_add (le_of_eq (congrArg ((N:ℝ)*·) (sum_congr rfl h₀))) ?_
  have hh := Nat.cast_le (α := ℝ) |>.mpr hc
  have hu : (s.card:ℝ)*(s.card*(z*z:ℝ)) ≤ (z:ℝ)*(z*(z*z:ℝ)) :=
    mul_le_mul hh (mul_le_mul_of_nonneg_right hh (by positivity)) (by positivity) (by positivity)
  linarith

theorem sift_bound {h z N : ℕ} (s : Finset ℕ)
    (hs : ∀ r ∈ s, Squarefree r ∧ h.Coprime r ∧ r ≤ z)
    (t : Finset ℕ) (ht : ∀ j ∈ t,
      j < N ∧ z < progression h j ∧ (progression h j).Prime) :
    (t.card:ℝ)*normalizer s^2 ≤ (N:ℝ)*normalizer s + (z:ℝ)^4 := by
  have he (j : ℕ) (hj : j ∈ t) :
      normalizer s = ∑ r ∈ s, row r (progression h j) := by
    refine sum_congr rfl fun r hr => ?_
    exact (row_prime (hs r hr).1 (ht j hj).2.2
      ((hs r hr).2.2.trans_lt (ht j hj).2.1)).symm
  refine le_trans ?_ (square_sum s hs N)
  rw [← nsmul_eq_mul,← sum_const]
  refine le_trans (sum_le_sum (s := t) (fun j hj => (congrArg (· ^ 2) (he j hj)).le)) ?_
  exact sum_le_sum_of_subset_of_nonneg (fun j hj => mem_range.mpr (ht j hj).1)
    (fun _ _ _ => sq_nonneg _)

end AC.Tail.Sieve
