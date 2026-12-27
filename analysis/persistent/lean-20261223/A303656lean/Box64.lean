module

public import A303656lean.WindowSecond

/-! Count the correlation on the full 65-point closed interval at X = 64. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Limit Window Corr Filter Topology Real

def count11 (m : ℕ) : ℕ :=
  (((Icc (-11:ℤ) 11) ×ˢ Icc (-11:ℤ) 11).filter fun p =>
    p.1^2 + p.2^2 = (m:ℤ)).card

theorem r2_small {m : ℕ} (hm : m ≤ 128) : r2 m = count11 m := by
  apply congrArg Finset.card
  ext p
  rw [mem_pairs,mem_filter,and_iff_right_of_imp]
  intro h
  have hl : (m:ℤ) ≤ 128 := by exact_mod_cast hm
  have hh (x : ℤ) (hx : x^2 ≤ m) : x ∈ Icc (-11:ℤ) 11 := by
    rw [mem_Icc]
    constructor
    · by_contra! h₁
      have h₂ : x ≤ -12 := by omega
      nlinarith
    by_contra! h₁
    have h₂ : 12 ≤ x := by omega
    nlinarith
  exact mem_product.mpr ⟨hh _ (by linarith [sq_nonneg p.2]),hh _ (by linarith [sq_nonneg p.1])⟩

theorem corr64_sum {s t : ℕ} (hs : s ≤ 64) (ht : t ≤ 64) :
    corr 64 s t = (↑(∑ n ∈ Icc 64 128, count11 (n-s)*count11 (n-t) : ℕ):ℝ)/64 := by
  rw [corr,empirical,Nat.cast_sum,Nat.cast_ofNat]
  congr 1
  refine sum_congr (by decide) ?_
  intro n hn
  obtain ⟨hn₁,hn₂⟩ := mem_Icc.mp hn
  rw [move,move,ite_eq_left (hs.trans hn₁),ite_eq_left (ht.trans hn₁),
    r2_small (by omega : n-s ≤ 128),r2_small (by omega : n-t ≤ 128),Nat.cast_mul]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem corr64_off : corr 64 4 2 = 13/4 := by
  have he : (∑ n ∈ Icc 64 128, count11 (n-4)*count11 (n-2) : ℕ) = 208 := by decide +kernel
  rw [corr64_sum (by decide) (by decide),he]
  norm_num

set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem corr64_ties : corr 64 2 2 + corr 64 4 4 = 60 := by
  have he : (∑ n ∈ Icc 64 128, count11 (n-2)*count11 (n-2) : ℕ) +
      (∑ n ∈ Icc 64 128, count11 (n-4)*count11 (n-4) : ℕ) = 3840 := by decide +kernel
  rw [corr64_sum (by decide) (by decide),corr64_sum (by decide) (by decide),
    ← add_div,← Nat.cast_add,he]
  norm_num

end AC.Small
