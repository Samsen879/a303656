module

public import A303656lean.DivisorHorizon

/-! Uniform integrability of the odd-divisor factor on the empirical
rectangles. Keep Y fixed first, then let the window grow. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Real Window Romanoff Filter Topology

def tailDiv (Y m : ℕ) := (oddDiv m).filter fun d => Y < d

def tailMass (Y m : ℕ) := ∑ d ∈ tailDiv Y m, 1/(d:ℝ)

def middle (Y k : ℕ) := Icc (Y+1) ⌊exp (√k)⌋₊

def leftover (Y : ℕ) := (∑' d, term5 d) - ∑ d ∈ range (Y+1), term5 d

theorem tailMass_nn (Y m : ℕ) : 0 ≤ tailMass Y m :=
  sum_nonneg fun _ _ => by positivity

theorem split_tail {X m : ℕ} (hw : 0 < width 5 X) (hm : m ≤ 2*X) (Y : ℕ) :
    tailMass Y m ≤ (∑ d ∈ middle Y (width 5 X), 1/(d:ℝ) * bit (d ∣ m)) +
      largeErr (width 5 X) := by
  let k := width 5 X
  have hs : tailDiv Y m ⊆ m.divisors := (filter_subset ..).trans (filter_subset ..)
  rw [tailMass,← sum_filter_add_sum_filter_not _ (fun d : ℕ => (d:ℝ) ≤ exp (√k))]
  apply add_le_add
  · let s := (tailDiv Y m).filter fun d : ℕ => (d:ℝ) ≤ exp (√k)
    refine le_trans (b := ∑ d ∈ s, 1/(d:ℝ) * bit (d ∣ m)) ?_ ?_
    · refine le_of_eq (sum_congr rfl fun d hd => ?_)
      rw [bit_of (Nat.dvd_of_mem_divisors (hs (mem_filter.mp hd).1)),mul_one]
    refine sum_le_sum_of_subset_of_nonneg ?_ (fun d _ _ =>
      mul_nonneg (by positivity) (bit_nonneg _))
    intro d hd
    obtain ⟨ht,hl⟩ := mem_filter.mp hd
    exact mem_Icc.mpr ⟨(mem_filter.mp ht).2,Nat.le_floor hl⟩
  exact large_divisors hw hm _ ((filter_subset ..).trans hs) fun d hd =>
    lt_of_not_ge (mem_filter.mp hd).2

theorem leftover_limit : Tendsto leftover atTop (𝓝 0) := by
  have h := summable5.hasSum.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1)
  have ht := (tendsto_const_nhds (x := ∑' d, term5 d)).sub h
  rw [sub_self] at ht
  exact ht

theorem middle_term (Y k : ℕ) : ∑ d ∈ middle Y k, term5 d ≤ leftover Y := by
  have hs : Disjoint (middle Y k) (range (Y+1)) := disjoint_left.mpr
    fun _ h₁ h₂ => (mem_range.mp h₂).not_ge (mem_Icc.mp h₁).1
  rw [leftover,le_sub_iff_add_le,← sum_union hs]
  exact summable5.sum_le_tsum _ (fun _ _ => by unfold term5; positivity)

theorem middle_bound {X : ℕ} (hw : 0 < width 5 X) (Y : ℕ) :
    mean (pairBox X) (fun z => ∑ d ∈ middle Y (width 5 X), 1/(d:ℝ) * bit (d ∣ gap z)) ≤
    leftover Y + (1 + √(width 5 X)) / width 5 X := by
  let k := width 5 X
  have hd (d : ℕ) (h : d ∈ middle Y k) : 0 < d :=
    lt_of_lt_of_le (Nat.succ_pos Y) (mem_Icc.mp h).1
  have hh : (∑ d ∈ middle Y k, 1/(d:ℝ)) ≤ 1 + √k := by
    have h := harmonic_upper (s := middle Y k) (one_le_exp_iff.mpr (sqrt_nonneg k))
      (fun d h => ⟨hd d h,(Nat.le_floor_iff (exp_pos _).le).mp (mem_Icc.mp h).2⟩)
    rwa [log_exp] at h
  refine le_trans ?_ (add_le_add (middle_term Y k)
    (div_le_div_of_nonneg_right hh (Nat.cast_nonneg k)))
  rw [mean_sum,sum_div_by,← sum_add_distrib]
  apply sum_le_sum
  intro d h
  rw [mean_mul]
  refine (mul_le_mul_of_nonneg_left (congruence_mean hw (hd d h))
    (by positivity : 0 ≤ 1/(d:ℝ))).trans_eq ?_
  rw [mul_add,one_div_mul_one_div,term5,mul_one_div]

theorem pairBox_pos {X : ℕ} (hw : 0 < width 5 X) : 0 < (pairBox X).card := by
  rw [pairBox,card_product]
  exact Nat.mul_pos (box_pos hw) (box_pos hw)

theorem tail_bound {X : ℕ} (hw : 0 < width 5 X) (Y : ℕ) :
    mean (pairBox X) (fun z => tailMass Y (gap z)) ≤
      leftover Y + (1 + √(width 5 X)) / width 5 X + largeErr (width 5 X) := by
  refine (mean_mono (fun _ hz => split_tail hw (gap_le hz) Y)).trans ?_
  rw [mean_add,mean_const (pairBox_pos hw)]
  exact add_le_add_left (middle_bound hw Y) _

theorem tail_small {ε : ℝ} (he : 0 < ε) :
    ∃ Y : ℕ, 0 < Y ∧ ∀ᶠ X in atTop,
      mean (pairBox X) (fun z => tailMass Y (gap z)) ≤ ε := by
  obtain ⟨Y,hy,ht⟩ := ((eventually_ge_atTop 1).and (leftover_limit.eventually
    (gt_mem_nhds he))).exists
  have h := ((tendsto_const_nhds (x := leftover Y)).add shortErr_limit).add largeErr_limit
  rw [add_zero,add_zero] at h
  have hw := width_top (by decide : 1 < 5)
  refine ⟨Y,hy,?_⟩
  filter_upwards [hw.eventually (eventually_ge_atTop 1),
    (h.comp hw).eventually (gt_mem_nhds ht)] with X hx hX
  exact (tail_bound hx Y).trans hX.le

end AC.Corr
