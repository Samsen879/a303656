module

public import A303656lean.WindowSecond

/-! The separate rectangle equalities (14) and (15) of the V audit.
The lower bound again uses only mixed moments. The full sequence and
the inner block agree in mean square in the limit. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Window Limit Real Filter Topology

def inner (X : ℕ) := block (box X) X

theorem inner_mixed (q : ℕ+) :
    Tendsto (fun X => empirical (fun n => inner X n * profile q n) X) atTop (𝓝 (second q)) := by
  have h := tendsto_finsetSum (univ : Finset (ZMod q.val))
    fun a _ => (boxFirst_limit q a).mul_const (residue q a)
  have he : second q = ∑ a, residue q a / q.val * residue q a := by
    refine (proj_integral q (fun a => (residue q a)^2)).trans ?_
    rw [avg,ZMod.card,sum_div_by]
    exact sum_congr rfl fun _ _ => by ring
  rw [he]
  refine h.congr fun X => ?_
  simp only [empirical_mixed,inner,block_empirical,boxFirst,mean]

theorem inner_lower {b : ℝ} (hb : b < C) : ∀ᶠ X in atTop, b < moment X (box X) := by
  obtain ⟨j,hj⟩ := (C_eq.1.eventually_const_lt hb).exists
  let q := fac j
  have ht := ((inner_mixed q).const_mul 2).sub (second_periodic q)
  rw [show 2 * second q - second q = second q by ring] at ht
  filter_upwards [ht.eventually_const_lt hj] with X hx
  have h : 0 ≤ empirical (errorAt (inner X) q) X :=
    div_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _)
  rw [expand_error] at h
  change b < empirical (fun n => (inner X n)^2) X
  linarith

theorem V15 {A : ℝ} (ha : 0 < A) (hu : uniform A) :
    Tendsto (fun X => moment X (box X)) atTop (𝓝 C) := by
  exact tendsto_order.mpr ⟨fun _ => inner_lower,fun _ => box_upper ha hu⟩

theorem V14 {A : ℝ} (ha : 0 < A) (hu : uniform A) :
    Tendsto mainAvg atTop (𝓝 C) := by
  have he : Tendsto (fun X => moment X (box X) - scale X * mainAvg X) atTop (𝓝 0) := by
    have h := tieMass_limit.add (rem_limit A)
    rw [add_zero] at h
    have hh := ((width_top (by decide : 1 < 5)).eventually (eventually_ge_atTop 1)).mono
      (fun _ hw => abs_le.mp (moment_error ha hu hw))
    have hl := h.neg
    rw [neg_zero] at hl
    exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hl h
      (hh.mono fun _ h' => h'.1) (hh.mono fun _ h' => h'.2)
  have ht := ((V15 ha hu).sub he).div scale_limit one_ne_zero
  rw [sub_zero,div_one] at ht
  refine ht.congr' ?_
  filter_upwards [scale_limit.eventually_const_lt zero_lt_one] with X hx
  rw [Pi.div_apply,sub_sub_cancel,mul_div_cancel_left₀ _ hx.ne']

theorem V21 {A : ℝ} (ha : 0 < A) (hu : uniform A) :
    Tendsto (fun X => empirical (fun n => (W n-inner X n)^2) X) atTop (𝓝 0) := by
  have hs : Tendsto (empirical (fun n => (W n)^2)) atTop (𝓝 C) := second_of_uniform ha hu
  have h := hs.add ((tendsto_const_nhds (x := (1:ℝ)) |>.sub
    (box_ratio.const_mul 2)).mul (V15 ha hu))
  rw [show C + (1-2*1)*C = 0 by ring] at h
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds h
    (Eventually.of_forall fun _ => div_nonneg (sum_nonneg fun _ _ => sq_nonneg _)
      (Nat.cast_nonneg _)) ?_
  filter_upwards [(width_top (by decide : 1 < 5)).eventually (eventually_ge_atTop 1)] with X hx
  simp only [moment,empirical,← mul_div_assoc,← add_div,mul_sum,← sum_add_distrib]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  apply sum_le_sum
  intro n hn
  unfold inner
  rw [mul_div_assoc (2:ℝ)]
  nlinarith [mul_le_mul_of_nonneg_right (block_bounds hx hn).1 (block_nn (box X) X n)]

end AC.Corr
