module

public import A303656lean.Tiles

/-! Explicit progression estimate for the signed ordered number of
representations. The discrepancy is uniform in the residue and in every
endpoint Y ≤ 2X. -/

@[expose] public noncomputable section

namespace AC.Disk

open MeasureTheory Real Finset Limit Local Filter Topology
open scoped Classical ENNReal

variable {q : ℕ+} {X Y : ℕ}

def err (q : ℕ+) (X : ℕ) := π * (4*q.val*√(2*(X:ℝ)) + 4*(q.val:ℝ)^2)

theorem err_nn (q : ℕ+) (X : ℕ) : 0 ≤ err q X := by unfold err; positivity

theorem area_bounds (q : ℕ+) (a : Residues q) (Y : ℕ) :
    (max 0 (√(Y:ℝ)-2*q.val))^2 * π ≤ ((coset q a Y).card:ℝ)*q.val^2 ∧
    ((coset q a Y).card:ℝ)*q.val^2 ≤ (√(Y:ℝ)+2*q.val)^2 * π := by
  have hl := measure_mono (μ := volume) (inner q a Y)
  have hu := measure_mono (μ := volume) (outer q a Y)
  rw [tiles_volume,Complex.volume_ball] at hl
  rw [tiles_volume,Complex.volume_closedBall] at hu
  have h₁ := ENNReal.toReal_mono (by finiteness) hl
  have h₂ := ENNReal.toReal_mono (by finiteness) hu
  simp only [ENNReal.toReal_mul,ENNReal.toReal_pow,ENNReal.toReal_natCast,
    ENNReal.toReal_ofReal (le_max_left 0 _),ENNReal.toReal_ofReal (show
      0 ≤ √(Y:ℝ)+2*q.val by positivity),ENNReal.coe_toReal,NNReal.coe_real_pi] at h₁ h₂
  exact ⟨h₁,h₂⟩

theorem coset_error (a : Residues q) (hy : Y ≤ 2*X) :
    |((coset q a Y).card:ℝ)*q.val^2 - π*Y| ≤ err q X := by
  obtain ⟨hl,hu⟩ := area_bounds q a Y
  have hs : √(Y:ℝ) ≤ √(2*(X:ℝ)) := sqrt_le_sqrt (by exact_mod_cast hy)
  have hsq := sq_sqrt (Nat.cast_nonneg Y : 0 ≤ (Y:ℝ))
  have hm : (Y:ℝ) - 4*q.val*√(2*(X:ℝ)) - 4*(q.val:ℝ)^2 ≤
      (max 0 (√(Y:ℝ)-2*q.val))^2 := by
    have hc := mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg q.val : (0:ℝ) ≤ _)
    rcases le_total 0 (√(Y:ℝ)-2*q.val) with h|h
    · rw [max_eq_right h]
      nlinarith
    rw [max_eq_left h]
    nlinarith [mul_nonneg (Real.sqrt_nonneg (Y:ℝ)) (neg_nonneg.mpr h)]
  have hp : (√(Y:ℝ)+2*q.val)^2 ≤ (Y:ℝ)+4*q.val*√(2*(X:ℝ))+4*(q.val:ℝ)^2 := by
    linarith [mul_le_mul_of_nonneg_left hs (Nat.cast_nonneg q.val : (0:ℝ) ≤ _)]
  unfold err
  exact abs_le.mpr ⟨by linarith [mul_le_mul_of_nonneg_right hm pi_pos.le],
    by linarith [mul_le_mul_of_nonneg_right hp pi_pos.le]⟩

def sol (q : ℕ+) (b : ZMod q.val) :=
  univ.filter (fun u : Residues q => u.1^2+u.2^2=b)

def countTo (q : ℕ+) (b : ZMod q.val) (Y : ℕ) :=
  ∑ m ∈ range (Y+1), (r2 m:ℝ)*bit ((m:ZMod q.val)=b)

theorem disjoint_pairs (Y : ℕ) : Set.PairwiseDisjoint (↑(range (Y+1))) pairs := by
  intro m _ n _ hne
  exact Finset.disjoint_left.mpr fun u hu hv =>
    hne (Int.ofNat_injective ((mem_pairs.mp hu).symm.trans (mem_pairs.mp hv)))

theorem prefix_cosets (q : ℕ+) (b : ZMod q.val) (Y : ℕ) :
    countTo q b Y = ∑ a ∈ sol q b, ((coset q a Y).card:ℝ) := by
  let f := fun a : Residues q => bit (a.1^2+a.2^2=b)
  have he (m : ℕ) (_ : m ∈ range (Y+1)) :
      (r2 m:ℝ)*bit ((m:ZMod q.val)=b) = ∑ u ∈ pairs m, f (reduce q u) := by
    rw [r2,← nsmul_eq_mul,← sum_const]
    apply sum_congr rfl
    intro u hu
    have hm := congrArg (fun z : ℤ => (z : ZMod q.val)) (mem_pairs.mp hu)
    simp only [Int.cast_add,Int.cast_pow,Int.cast_natCast] at hm
    simp only [f,reduce,hm]
  rw [countTo,sum_congr rfl he,← sum_biUnion (disjoint_pairs Y)]
  change (∑ u ∈ points Y, f (reduce q u)) = _
  rw [← sum_fiberwise_of_maps_to (fun u (_ : u ∈ points Y) => mem_univ (reduce q u))]
  rw [sol,sum_filter]
  apply sum_congr rfl
  intro a _
  rw [sum_congr rfl (g := fun _ => f a) (fun u hu =>
    congrArg f (mem_filter.mp hu).2),sum_const,nsmul_eq_mul]
  simp [coset,f,bit]

theorem sol_bound (q : ℕ+) (b : ZMod q.val) : ((sol q b).card:ℝ) ≤ (q.val:ℝ)^2 := by
  have h := card_le_univ (sol q b)
  rw [Fintype.card_prod,ZMod.card,← sq] at h
  exact_mod_cast h

theorem coeff_bound (q : ℕ+) (b : ZMod q.val) :
    0 ≤ π * beta b / q.val ∧ π * beta b / q.val ≤ π := by
  have hq : 0 < (q.val:ℝ) := Nat.cast_pos.mpr q.property
  refine ⟨div_nonneg (mul_nonneg pi_pos.le (beta_nonneg b)) hq.le,?_⟩
  rw [beta_count,← mul_div_assoc,div_div,← sq,div_le_iff₀ (by positivity)]
  exact mul_le_mul_of_nonneg_left (sol_bound q b) pi_pos.le

theorem prefix_bound (q : ℕ+) (b : ZMod q.val) (hy : Y ≤ 2*X) :
    |countTo q b Y - Y * (π * beta b / q.val)| ≤ err q X := by
  have hq : 0 < (q.val:ℝ) := Nat.cast_pos.mpr q.property
  apply le_of_mul_le_mul_right _ (pow_pos hq 2)
  have he : (countTo q b Y - Y * (π * beta b / q.val)) * q.val^2 =
      ∑ a ∈ sol q b, (((coset q a Y).card:ℝ)*q.val^2 - π*Y) := by
    rw [prefix_cosets,beta_count,sum_sub_distrib,← sum_mul,sum_const,nsmul_eq_mul]
    unfold sol
    field_simp
  rw [← abs_of_pos (pow_pos hq 2),← abs_mul,he,abs_of_pos (pow_pos hq 2)]
  refine (abs_sum_le_sum_abs ..).trans ?_
  calc
    _ ≤ ∑ _a ∈ sol q b, err q X := sum_le_sum fun a _ => coset_error a hy
    _ = err q X * (sol q b).card := by rw [sum_const,nsmul_eq_mul,mul_comm]
    _ ≤ _ := mul_le_mul_of_nonneg_left (sol_bound q b) (err_nn q X)

theorem err_ratio (q : ℕ+) :
    Tendsto (fun X : ℕ => err q X / X) atTop (𝓝 0) := by
  have ht : Tendsto (fun X : ℕ => √(X:ℝ)) atTop atTop :=
    Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop
  have h₁ : Tendsto (fun X : ℕ => (4*q.val*√2:ℝ) / √(X:ℝ)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop ht
  have h₂ : Tendsto (fun X : ℕ => (4*(q.val:ℝ)^2) / X) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have h := (h₁.add h₂).const_mul π
  rw [add_zero,mul_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with X hx
  have hp : 0 < (X:ℝ) := Nat.cast_pos.mpr hx
  have hs := Real.sqrt_pos.mpr hp
  rw [err,Real.sqrt_mul (by norm_num)]
  field_simp
  linear_combination -(√2)*sq_sqrt hp.le

end AC.Disk
