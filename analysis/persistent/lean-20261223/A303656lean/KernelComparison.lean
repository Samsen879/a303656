module

public import A303656lean.PriceSum

/-! Compare the exact Chamizo coefficient with a fixed finite kernel.
Y controls the odd-divisor truncation, and a controls the powers of two. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Limit Window Quad Filter Topology

def modulus (Y a : ℕ) : ℕ+ := ⟨2^a * Y.factorial,by positivity⟩

def loss (Y a : ℕ) := 24/(2:ℝ)^a * (1 + log Y)

def finiteMain (q : ℕ+) (z : Index × Index) :=
  π^2 * kernel q (shift z.1) (shift z.2)

theorem head_split (Y m : ℕ) : oddMass m = headMass Y m + tailMass Y m := by
  simp only [oddMass,headMass,smallDiv,tailMass,tailDiv,← not_le]
  exact (sum_filter_add_sum_filter_not _ _ _).symm

theorem head_le {Y : ℕ} (hy : 0 < Y) (m : ℕ) : headMass Y m ≤ 1 + log Y := by
  apply Romanoff.harmonic_upper (by exact_mod_cast hy)
  intro d hd
  obtain ⟨ht,hl⟩ := mem_filter.mp hd
  exact ⟨Nat.pos_of_mem_divisors (mem_filter.mp ht).1,Nat.cast_le.mpr hl⟩

theorem loss_limit (Y : ℕ) : Tendsto (loss Y) atTop (𝓝 0) := by
  have h : Tendsto (fun a : ℕ => 24 / (2:ℝ)^a) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  have ht := h.mul_const (1 + log Y)
  rw [zero_mul] at ht
  exact ht

theorem finiteMain_nn (q : ℕ+) (z : Index × Index) : 0 ≤ finiteMain q z :=
  mul_nonneg (sq_nonneg _) (kernel_nn ..)

theorem finiteMain_limit (q : ℕ+) :
    Tendsto (fun X => mean (pairBox X) (finiteMain q)) atTop (𝓝 (second q)) :=
  kernel_box q

theorem compare_coeff {Y a m : ℕ} (hy : 0 < Y) (ha : 0 < a) (hm : 0 < m)
    {q : ℕ+} (hq : 2^a * Y.factorial ∣ q.val)
    {x y : ZMod q.val} (he : y - x = (m:ZMod q.val)) :
    coeff m ≤ π^2 * kernel q x y + 16 * tailMass Y m + loss Y a := by
  have hd (d : ℕ) (h : d ∈ smallDiv Y m) : 2^a*d ∣ q.val := by
    obtain ⟨ht,hl⟩ := mem_filter.mp h
    have h₁ := Nat.pos_of_mem_divisors (mem_filter.mp ht).1
    exact (Nat.mul_dvd_mul_left _ (Nat.dvd_factorial h₁ hl)).trans hq
  have hh := kernel_head ha hd he
  have ht := mul_le_mul_of_nonneg_right (kappa_bounds m).2.le (tailMass_nn Y m)
  have hl := mul_le_mul_of_nonneg_left (head_le hy m)
    (show 0 ≤ 24/(2:ℝ)^a by positivity)
  rw [coeff_eq hm,head_split Y,loss]
  linarith

theorem compare_gap {Y a : ℕ} (hy : 0 < Y) (ha : 0 < a)
    (z : Index × Index) (hne : shift z.1 ≠ shift z.2) :
    coeff (gap z) ≤ finiteMain (modulus Y a) z + 16 * tailMass Y (gap z) + loss Y a := by
  have hm : 0 < gap z := Nat.dist_pos_of_ne hne
  unfold finiteMain
  rcases le_total (shift z.1) (shift z.2) with h|h
  · apply compare_coeff hy ha hm (dvd_refl _)
    rw [gap,Nat.dist_eq_sub_of_le h,Nat.cast_sub h]
  rw [kernel_symm]
  apply compare_coeff hy ha hm (dvd_refl _)
  rw [gap,Nat.dist_comm,Nat.dist_eq_sub_of_le h,Nat.cast_sub h]

end AC.Corr
