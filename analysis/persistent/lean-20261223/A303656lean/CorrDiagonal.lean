module

public import A303656lean.NormPairs
public import A303656lean.CorrRange

/-! Estimates uniform in *all* shifts, including shifts outside a window
and the exact point where the shifted argument is zero. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Limit Window Filter Topology
open scoped Classical

def D := 2560 * (1 + log 2 + 4*log 5)

theorem D_pos : 0 < D := by
  unfold D
  linarith [log_pos (by norm_num : (1:ℝ)<2),log_pos (by norm_num : (1:ℝ)<5)]

theorem squares_le (X s : ℕ) :
    ∑ n ∈ Icc X (2*X), (move s n)^2 ≤ ∑ m ∈ range (2*X+1), (r2 m:ℝ)^2 := by
  let t := (Icc X (2*X)).filter fun n => s ≤ n
  have he : (∑ n ∈ Icc X (2*X), (move s n)^2) = ∑ n ∈ t, (r2 (n-s):ℝ)^2 := by
    symm
    refine (sum_congr rfl (g := fun n => (move s n)^2) ?_).trans
      (sum_subset (filter_subset ..) ?_)
    · intro n hn
      rw [move,ite_eq_left (mem_filter.mp hn).2]
    intro n hn ht
    have hs : ¬s ≤ n := fun h => ht (mem_filter.mpr ⟨hn,h⟩)
    simp [move,hs]
  have hi : Set.InjOn (· - s) (t : Set ℕ) := by
    intro i hi j hj he
    change i-s = j-s at he
    have := (mem_filter.mp hi).2
    have := (mem_filter.mp hj).2
    omega
  have hsub : t.image (· - s) ⊆ range (2*X+1) := by
    intro i hi
    obtain ⟨n,hn,rfl⟩ := mem_image.mp hi
    have := (mem_Icc.mp (mem_filter.mp hn).1).2
    exact mem_range.mpr (by omega)
  rw [he,← sum_image (f := fun m => (r2 m:ℝ)^2) hi]
  exact sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => sq_nonneg _

theorem corr_nonneg (X s t : ℕ) : 0 ≤ corr X s t :=
  div_nonneg (sum_nonneg (fun _ _ => mul_nonneg (move_nn ..) (move_nn ..))) (Nat.cast_nonneg _)

theorem corr_square {X : ℕ} (hx : 0 < X) (s t : ℕ) :
    corr X s t ≤ 2560 * (1+log (2*(↑(2*X:ℕ):ℝ))) := by
  have h₁ := (squares_le X s).trans (EqualNorm.diagonal (by omega))
  have h₂ := (squares_le X t).trans (EqualNorm.diagonal (by omega))
  have h₃ : 2 * (∑ n ∈ Icc X (2*X), move s n * move t n) ≤
      (∑ n ∈ Icc X (2*X), (move s n)^2) + ∑ n ∈ Icc X (2*X), (move t n)^2 := by
    rw [mul_sum,← sum_add_distrib]
    exact sum_le_sum fun n _ => by nlinarith [sq_nonneg (move s n - move t n)]
  rw [corr,empirical,div_le_iff₀ (Nat.cast_pos.mpr hx)]
  push_cast at h₁ h₂ ⊢
  linarith

theorem corr_le {X : ℕ} (hx : 0 < X) (hw : 0 < width 5 X) (s t : ℕ) :
    corr X s t ≤ D * width 5 X := by
  refine (corr_square hx s t).trans ?_
  rw [D,log_mul (by norm_num) (by positivity)]
  have h₁ : (1:ℝ) ≤ width 5 X := by exact_mod_cast hw
  nlinarith [log_upper hx,log_pos (by norm_num : (1:ℝ)<2),log_pos (by norm_num : (1:ℝ)<5)]

def value (X : ℕ) (z : (ℕ × ℕ) × (ℕ × ℕ)) := corr X (shift z.1) (shift z.2)

def moment (X : ℕ) (s : Finset (ℕ × ℕ)) := empirical (fun n => (block s X n)^2) X

theorem moment_eq (X : ℕ) (s : Finset (ℕ × ℕ)) :
    moment X s = (∑ z ∈ s ×ˢ s, value X z) / ((box X).card:ℝ)^2 := by
  simp only [moment,empirical,block,num,value,corr,div_pow,← sum_div_by]
  rw [sum_comm (s := s ×ˢ s),div_right_comm]
  congr 2
  apply sum_congr rfl
  intro n _
  rw [sq,sum_mul_sum,sum_product]

theorem moment_nonneg (X : ℕ) (s : Finset (ℕ × ℕ)) : 0 ≤ moment X s :=
  div_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _)

theorem strip_estimate {X : ℕ} (hx : 0 < X) (hw : 0 < width 5 X) :
    moment X (strip X) ≤ 1296*D / width 5 X := by
  rw [moment_eq]
  have h : (∑ z ∈ strip X ×ˢ strip X, value X z) ≤
      ((strip X).card:ℝ)^2 * (D * width 5 X) := by
    refine (sum_le_sum (g := fun _ => D*width 5 X) (fun _ _ => corr_le hx hw _ _)).trans_eq ?_
    rw [sum_const,nsmul_eq_mul,card_product,Nat.cast_mul,sq]
  have hp : 0 < (width 5 X:ℝ) := Nat.cast_pos.mpr hw
  calc
    _ ≤ ((strip X).card:ℝ)^2 * (D * width 5 X) / ((box X).card:ℝ)^2 :=
      div_le_div_of_nonneg_right h (sq_nonneg _)
    _ = (((strip X).card:ℝ)/(box X).card)^2 * (D * width 5 X) := by rw [div_pow,div_mul_eq_mul_div]
    _ ≤ (36/(width 5 X:ℝ))^2 * (D * width 5 X) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) (strip_ratio_le hw) _)
        (mul_nonneg D_pos.le hp.le)
    _ = _ := by field_simp; ring

theorem strip_limit : Tendsto (fun X => moment X (strip X)) atTop (𝓝 0) := by
  have h : Tendsto (fun X => 1296*D / width 5 X) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp (width_top (by decide : 1 < 5)))
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds h
    (Eventually.of_forall fun X => moment_nonneg X _) ?_
  filter_upwards [eventually_ge_atTop 1,(width_top (by decide : 1 < 5)).eventually
    (eventually_ge_atTop 1)] with X hx hw
  exact strip_estimate hx hw

end AC.Corr
