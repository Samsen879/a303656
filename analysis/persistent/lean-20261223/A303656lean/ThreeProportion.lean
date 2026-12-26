module

public import A303656lean.ThreePoint

/-! Count the disjoint shells using the actual uniform law on the
half-exponent. No limiting distribution is used. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset Grid

theorem cylinder_avg {t m : ℕ} (ht : t ≤ m) (b₀ : ℕ) :
    avg (fun b : ZMod (3^m) => bit (b.val ≡ b₀ [MOD 3^t])) = 1/3^t := by
  have h := Nat.pow_dvd_pow 3 ht
  have he := quotient_atom (red h) (red_surj h) b₀
  simp only [red_val,ZMod.natCast_eq_natCast_iff,ZMod.card,Nat.cast_pow,Nat.cast_ofNat] at he
  exact (eq_div_iff (by positivity : (3:ℝ)^t ≠ 0)).mpr ((mul_comm _ _).trans he)

theorem shell_bit (t b b₀ : ℕ) :
    bit (shell t b b₀) =
      bit (b ≡ b₀ [MOD 3^t]) - bit (b ≡ b₀ [MOD 3^(t+1)]) := by
  by_cases h : b ≡ b₀ [MOD 3^(t+1)]
  · have he := h.of_dvd (Nat.pow_dvd_pow 3 (Nat.le_succ t))
    rw [bit_not_of (fun e : shell t b b₀ => e.2 h),bit_of he,bit_of h,sub_self]
  by_cases g : b ≡ b₀ [MOD 3^t]
  · rw [bit_of (show shell t b b₀ from ⟨g,h⟩),bit_of g,bit_not_of h,sub_zero]
  rw [bit_not_of (fun e : shell t b b₀ => g e.1),bit_not_of g,bit_not_of h,sub_zero]

theorem shell_avg {t m : ℕ} (ht : t+1 ≤ m) (b₀ : ℕ) :
    avg (fun b : ZMod (3^m) => bit (shell t b.val b₀)) = 1/3^t - 1/3^(t+1) := by
  simp_rw [shell_bit]
  rw [avg_sub,cylinder_avg (by omega : t ≤ m),cylinder_avg ht]

theorem shells_sum (k b b₀ : ℕ) :
    bit (∃ i : ℕ, i < k/2 ∧ shell (2*i) b b₀) =
      ∑ i ∈ range (k/2), bit (shell (2*i) b b₀) := by
  by_cases h : ∃ i : ℕ, i < k/2 ∧ shell (2*i) b b₀
  · rw [bit_of h]
    obtain ⟨i,hi,he⟩ := h
    rw [sum_eq_single_of_mem i (mem_range.mpr hi), bit_of he]
    intro u _ hu
    refine bit_not_of (fun g => ?_)
    have e := ((diff5_exact 0 b b₀ (2*u)).mpr g).unique ((diff5_exact 0 b b₀ (2*i)).mpr he)
    omega
  rw [bit_not_of h,sum_eq_zero (fun i hi => bit_not_of (fun he => h ⟨i,mem_range.mp hi,he⟩))]

theorem shell_geometric (n : ℕ) :
    ∑ i ∈ range n, ((1:ℝ)/3^(2*i) - 1/3^(2*i+1)) = 3/4 * (1 - (1/9)^n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ,ih,pow_succ,pow_mul,show (3:ℝ)^2 = 9 by norm_num,pow_succ]
    rw [div_pow,one_pow]
    ring

def badFraction3 (k : ℕ) (A : ℤ) (j : Fin 2) :=
  avg (fun b : ZMod (3^(k-1)) => bit (threeBeta k A j b.val = 0))

theorem three_proportion {k : ℕ} {A : ℤ} {j : Fin 2} {b₀ : ℕ}
    (he : (power5 j b₀ : ZMod (3^k)) = A) :
    badFraction3 k A j = 3/4 * (1 - (1/9)^(k/2)) := by
  unfold badFraction3
  simp_rw [three_shells he,shells_sum]
  rw [avg_sum,← shell_geometric]
  exact sum_congr rfl (fun i hi => shell_avg (by have := mem_range.mp hi; omega) b₀)

theorem L2_three {k : ℕ} (hk : 1 ≤ k) {A : ℤ} {j : Fin 2} (h : Matches A j) :
    (∃ b₀ : ℕ, (power5 j b₀ : ZMod (3^k)) = A ∧ ∀ b : ℕ, threeBeta k A j b = 0 ↔
      ∃ t : ℕ, t+2 ≤ k ∧ Even t ∧ Exact 3 t (diff5 j b b₀)) ∧
    badFraction3 k A j = 3/4 * (1 - (1/9)^(k/2)) ∧
    badFraction3 k A j < 3/4 ∧ mass3 k A j = 1/3 := by
  obtain ⟨b₀,he⟩ := three_center hk h
  have hf := three_proportion he
  refine ⟨⟨b₀.val,he,three_point he⟩,hf,?_,by rw [mass3_eq hk,ite_eq_left h]⟩
  rw [hf]
  exact mul_lt_of_lt_one_right (by norm_num) (sub_lt_self _ (by positivity))

end AC.Local
