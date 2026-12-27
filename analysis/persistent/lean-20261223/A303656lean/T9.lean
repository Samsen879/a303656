module

public import A303656lean.EulerBound
public import A303656lean.PassTail

/-! A2 Theorem 9 for base 5 assuming just the prime harmonic bound.
The finite dyadic argument does not use the sharp logarithmic ratio in (13). -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Finset
open Grid (red)

open Limit Precision Quad Romanoff
open scoped Classical

open MeasureTheory Filter Topology
open scoped MeasureTheory

open Real

variable {B : ℝ} {n : ℕ}

theorem tail_horizon (hB : PrimeTail B) (s : Finset ℕ) (k : ℕ)
    (hs : ∀ d ∈ s, d ≠ 0 ∧ Rough n d ∧ orderTail n d ≤ 2^(k+1)) :
    ∑ d ∈ s, 1/(d:ℝ) ≤ exp (2*B) * (150 * (1+(k:ℝ)^2)) := by
  let N := ∏ d ∈ s, d
  let T := 2^(k+1)
  let t := N.primeFactors.filter (T < ·)
  have hn : N ≠ 0 := prod_ne_zero_iff.mpr (fun d hd => (hs d hd).1)
  have ht : ∀ p ∈ t, p.Prime ∧ max n (T-5)+5 < p ∧ Smooth (max n (T-5)) (axis p 5) := by
    intro p hp
    obtain ⟨hr,hu⟩ := mem_filter.mp hp
    obtain ⟨h,hd,_⟩ := Nat.mem_primeFactors.mp hr
    rw [show N = ∏ d ∈ s, d by rfl,h.prime.dvd_finsetProd_iff] at hd
    obtain ⟨d,hd,he⟩ := hd
    obtain ⟨h₁,h₂,h₃⟩ := hs d hd
    have hh := Nat.mem_primeFactors.mpr ⟨h,he,h₁⟩
    have hv := h₂ p hh
    exact ⟨h,by omega,smooth_prime_order h₁ hh h₃⟩
  have hm := hB _ _ ht
  have hv : s ⊆ N.divisors := by
    exact fun d hd => Nat.mem_divisors.mpr ⟨dvd_prod_of_mem (fun i => i) hd,hn⟩
  have h₀ : (∑ d ∈ s, 1/(d:ℝ)) ≤ weight N :=
    sum_le_sum_of_subset_of_nonneg hv (fun _ _ _ => by positivity)
  refine h₀.trans ((weight_large (k := k) t (fun p hp => (ht p hp).1) hn
    (fun _ hp he => mem_filter.mpr ⟨hp,he⟩)).trans ?_)
  exact mul_le_mul_of_nonneg_right
    (exp_le_exp.mpr (mul_le_mul_of_nonneg_left hm (by norm_num))) (by positivity)

def band (n d : ℕ) := Nat.log 2 (orderTail n d)

theorem tail_band (hB : PrimeTail B) (s : Finset ℕ) (k : ℕ)
    (hs : ∀ d ∈ s, d ≠ 0 ∧ Rough n d ∧ band n d = k) :
    ∑ d ∈ s, term n d ≤ exp (2*B) * cost k := by
  have hi (d : ℕ) (hd : d ∈ s) : 2^k ≤ orderTail n d := by
    rw [← (hs d hd).2.2]
    exact Nat.pow_log_le_self 2 (NeZero.ne _)
  have he (d : ℕ) (hd : d ∈ s) : d ≠ 0 ∧ Rough n d ∧ orderTail n d ≤ 2^(k+1) := by
    refine ⟨(hs d hd).1,(hs d hd).2.1,?_⟩
    rw [← (hs d hd).2.2]
    exact (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _).le
  rw [cost,← mul_assoc]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (tail_horizon hB s k he)
    (by positivity : 0 ≤ ((1:ℝ)/2)^k))
  rw [sum_mul]
  apply sum_le_sum
  intro d hd
  have hp : 0 < d := Nat.pos_of_ne_zero (hs d hd).1
  rw [term,div_pow,one_pow,one_div_mul_one_div]
  exact one_div_le_one_div_of_le (by positivity)
    (mul_le_mul_of_nonneg_left (by exact_mod_cast hi d hd) (by positivity))

theorem T9 (hB : PrimeTail B) : Uniform (exp (2*B) * ∑' k, cost k) := by
  intro n s hs
  rw [← sum_fiberwise_of_maps_to (fun d hd => mem_image_of_mem (band n) hd)]
  have h := cost_sum.sum_le_tsum (s.image (band n)) (fun k _ => by unfold cost; positivity)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left h (exp_pos _).le)
  rw [mul_sum]
  apply sum_le_sum
  intro k _
  exact tail_band hB _ k fun d hd => ⟨(hs d (mem_filter.mp hd).1).1,
    (hs d (mem_filter.mp hd).1).2,(mem_filter.mp hd).2⟩

theorem A2_of_L8 (hB : PrimeTail B) : A2 := by
  exact A2_of_T9 (T9 hB)

theorem POS_iff_LP_of_L8 (hB : PrimeTail B) : (POS ↔ LP) ∧ (LP ↔ K = Set.univ) := by
  exact equivalence_of_T9 (T9 hB)

theorem density_of_L8 (hB : PrimeTail B) (hv : I3) (hn : NoCover) : DensityZero := by
  exact density_of_T9 (T9 hB) hv hn

theorem from_tail (hB : PrimeTail B) (hv : I3) (old : OldCertificate)
    (tail : TailCondition) : DensityZero := by
  exact density_of_L8 hB hv (tail_implies_N old tail)

end AC.Tail
