module

public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
public import Mathlib.Analysis.Calculus.Deriv.Mul
public import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.FieldSimp

/-! The Dickman function on [0,∞) by the method of steps. The extension
to negative arguments is 1 for convenience. Only positive arguments
occur in PS02 (A2 §4.1, corrected range). -/

@[expose] public noncomputable section

namespace AC.Dickman

open Filter Topology
open intervalIntegral

def slope (f : ℝ → ℝ) (t : ℝ) := f (t-1) / max 1 t

def step (f : ℝ → ℝ) (x : ℝ) := 1 - ∫ t in (1:ℝ)..max 1 x, slope f t

def approx : ℕ → ℝ → ℝ
  | 0 => fun _ => 1
  | n+1 => step (approx n)

theorem slope_cont {f : ℝ → ℝ} (h : Continuous f) : Continuous (slope f) :=
  (h.comp (continuous_id.sub continuous_const)).div (continuous_const.max continuous_id)
    (fun t => (zero_lt_one.trans_le (le_max_left (1:ℝ) t)).ne')

theorem approx_cont (n : ℕ) : Continuous (approx n) := by
  induction n with
  | zero => exact continuous_const
  | succ n ih =>
    exact continuous_const.sub
      ((differentiable_integral_of_continuous (a := 1) (slope_cont ih)).continuous.comp
        (continuous_const.max continuous_id))

theorem step_eq {f g : ℝ → ℝ} {x : ℝ} (h : ∀ t ≤ x-1, f t = g t) : step f x = step g x := by
  by_cases hx : x ≤ 1
  · simp [step,max_eq_left hx]
  simp only [step,max_eq_right (le_of_not_ge hx)]
  congr 1
  apply integral_congr
  rw [Set.uIcc_of_le (le_of_not_ge hx)]
  exact fun t ht => congrArg (· / max 1 t) (h (t-1) (sub_le_sub ht.2 le_rfl))

theorem stable (n : ℕ) (x : ℝ) (h : x ≤ n+1) : approx (n+1) x = approx n x := by
  induction n generalizing x with
  | zero =>
    simp only [Nat.cast_zero,zero_add] at h
    simp [approx,step,max_eq_left h]
  | succ n ih =>
    change step (approx (n+1)) x = step (approx n) x
    apply step_eq
    intro t ht
    exact ih _ (by push_cast at h; linarith)

def rho (x : ℝ) := approx ⌈x⌉₊ x

theorem rho_eq (n : ℕ) {x : ℝ} (hx : x ≤ n) : rho x = approx n x := by
  induction n, Nat.ceil_le.mpr hx using Nat.le_induction with
  | base => rfl
  | succ n hn ih =>
    have he := Nat.ceil_le.mp hn
    rw [stable n _ (by linarith),ih he]

theorem continuous_rho : Continuous rho := by
  apply continuous_iff_continuousAt.mpr
  intro x
  obtain ⟨n,hn⟩ := exists_nat_gt x
  apply (approx_cont n).continuousAt.congr_of_eventuallyEq
  filter_upwards [gt_mem_nhds hn] with t ht
  exact rho_eq n ht.le

theorem rho_step (x : ℝ) : rho x = step rho x := by
  obtain ⟨n,hn⟩ := exists_nat_gt x
  rw [rho_eq (n+1) (by push_cast; linarith),approx]
  exact step_eq fun t ht => (rho_eq n (by linarith : t ≤ n)).symm

theorem rho_initial {x : ℝ} (h : x ≤ 1) : rho x = 1 := by
  simp [rho_step x,step,max_eq_left h]

theorem rho_deriv {x : ℝ} (h : 1 < x) :
    HasDerivAt rho (-(rho (x-1) / x)) x := by
  have hc := ((slope_cont continuous_rho).integral_hasStrictDerivAt 1 x).hasDerivAt
  rw [show slope rho x = rho (x-1) / x from by rw [slope,max_eq_right h.le]] at hc
  apply (hc.const_sub 1).congr_of_eventuallyEq
  filter_upwards [lt_mem_nhds h] with y hy
  rw [rho_step y,step,max_eq_right hy.le]

/-- Lane A2, PDF p. 9, the integral identity used in Lemma 8. -/
theorem renewal {x : ℝ} (hx : 1 ≤ x) :
    x * rho x = ∫ t in x-1..x, rho t := by
  have hc := continuous_rho
  have hc' : Continuous (fun t => rho (t-1)) := hc.comp (continuous_id.sub continuous_const)
  have hd (t : ℝ) (ht : t ∈ Set.Ioo 1 x) :
      HasDerivAt (fun u => u * rho u) (rho t - rho (t-1)) t := by
    convert (hasDerivAt_id' t).mul (rho_deriv ht.1) using 1
    have ht' : 0 < t := zero_lt_one.trans ht.1
    field_simp
    ring
  have hu := integral_eq_sub_of_hasDerivAt_of_le
    (f := fun t => t * rho t) (f' := fun t => rho t - rho (t-1)) hx
    (continuous_id.mul hc).continuousOn hd ((hc.sub hc').intervalIntegrable 1 x)
  rw [intervalIntegral.integral_sub (hc.intervalIntegrable ..) (hc'.intervalIntegrable ..),
    integral_comp_sub_right,sub_self,rho_initial le_rfl,one_mul] at hu
  have h₀ : (∫ t in (0:ℝ)..1, rho t) = 1 := by
    have hr : Set.EqOn rho (fun _ => (1:ℝ)) (Set.uIcc 0 1) := by
      rw [Set.uIcc_of_le zero_le_one]
      exact fun _ ht => rho_initial ht.2
    rw [integral_congr hr,integral_const]
    simp
  have h₁ := integral_add_adjacent_intervals (μ := MeasureTheory.volume) (hc.intervalIntegrable 0 1)
    (hc.intervalIntegrable 1 x)
  have h₂ := integral_add_adjacent_intervals (μ := MeasureTheory.volume) (hc.intervalIntegrable 0 (x-1))
    (hc.intervalIntegrable (x-1) x)
  linarith

theorem nonneg (x : ℝ) : 0 ≤ rho x := by
  by_cases hx : x ≤ 1
  · rw [rho_initial hx]
    exact zero_le_one
  have hx' : 0 ≤ x := by linarith
  obtain ⟨y,hy,hmin⟩ := isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.mpr hx')
    continuous_rho.continuousOn
  apply le_trans _ (hmin (Set.right_mem_Icc.mpr hx'))
  by_cases hy' : y ≤ 1
  · rw [rho_initial hy']
    exact zero_le_one
  have he : (∫ _t in y-1..y, rho y) ≤ ∫ t in y-1..y, rho t :=
    intervalIntegral.integral_mono_on (by linarith) (intervalIntegrable_const)
      (continuous_rho.intervalIntegrable ..)
      (fun _ ht => hmin ⟨by linarith [ht.1],ht.2.trans hy.2⟩)
  rw [← renewal (le_of_not_ge hy'),integral_const,smul_eq_mul] at he
  by_contra! hn
  nlinarith

theorem pos (x : ℝ) : 0 < rho x := by
  suffices ∀ n : ℕ, ∀ y : ℝ, y ≤ n → 0 < rho y from this _ _ (Nat.le_ceil x)
  intro n
  induction n with
  | zero =>
    intro y hy
    rw [rho_initial (by simpa using hy.trans (by norm_num : ((0:ℕ):ℝ) ≤ 1))]
    exact one_pos
  | succ n ih =>
    intro y hy
    by_cases hy' : y ≤ 1
    · rw [rho_initial hy']
      exact one_pos
    have hi : y-1 < y := by linarith
    have h := integral_pos hi continuous_rho.continuousOn (fun t _ => nonneg t)
      ⟨y-1,Set.left_mem_Icc.mpr hi.le,ih _ (by push_cast at hy; linarith)⟩
    rw [← renewal (le_of_not_ge hy')] at h
    exact pos_of_mul_pos_right h (by linarith)

theorem decreasing : Antitone rho := by
  intro x y h
  rw [rho_step x,rho_step y]
  unfold step
  apply sub_le_sub_left
  have hc := slope_cont continuous_rho
  rw [← integral_add_adjacent_intervals (hc.intervalIntegrable 1 (max 1 x))
    (hc.intervalIntegrable (max 1 x) (max 1 y))]
  exact le_add_of_nonneg_right (intervalIntegral.integral_nonneg (max_le_max le_rfl h)
    fun t _ => div_nonneg (nonneg _) (zero_le_one.trans (le_max_left _ _)))

theorem rho_le (x : ℝ) : rho x ≤ 1 := by
  rcases le_total x 1 with h|h
  · exact (rho_initial h).le
  exact (decreasing h).trans_eq (rho_initial le_rfl)

theorem one_step {x : ℝ} (h : 1 ≤ x) : x * rho x ≤ rho (x-1) := by
  rw [renewal h]
  refine (intervalIntegral.integral_mono_on (by linarith) (continuous_rho.intervalIntegrable ..)
    (intervalIntegrable_const (c := rho (x-1))) (fun _ ht => decreasing ht.1)).trans_eq ?_
  rw [integral_const,smul_eq_mul]
  ring

/-- A quadratic bound suffices for summation. No asymptotic used. -/
theorem decay {u : ℝ} (h : 1 ≤ u) : u^2 * rho (u/2) ≤ 16 := by
  by_cases hu : u ≤ 4
  · exact (mul_le_of_le_one_right (sq_nonneg _) (rho_le _)).trans (by nlinarith)
  have h₁ := one_step (show 1 ≤ u/2 by linarith)
  have h₂ := (one_step (show 1 ≤ u/2-1 by linarith)).trans (rho_le _)
  have h₃ : u/4 * (u/2 * rho (u/2)) ≤ 1 :=
    (mul_le_mul (by linarith : u/4 ≤ u/2-1) h₁
      (mul_nonneg (by linarith) (nonneg _)) (by linarith)).trans h₂
  linarith

/-- The initial condition and delay equation characterize this function
on the domain used in the literature, independently of its extension. -/
theorem unique {f : ℝ → ℝ} (hc : ContinuousOn f (Set.Ici 0))
    (h₀ : ∀ x ∈ Set.Icc (0:ℝ) 1, f x = 1)
    (hd : ∀ x > 1, HasDerivAt f (-(f (x-1) / x)) x) :
    Set.EqOn f rho (Set.Ici 0) := by
  suffices ∀ n : ℕ, ∀ y : ℝ, 0 ≤ y → y ≤ n → f y = rho y from
    fun y hy => this _ y hy (Nat.le_ceil y)
  intro n
  induction n with
  | zero =>
    intro y hy h
    have h' : y ≤ 1 := h.trans (by norm_num)
    rw [rho_initial h',h₀ y ⟨hy,h'⟩]
  | succ n ih =>
    intro y hy h
    by_cases h' : y ≤ 1
    · rw [rho_initial h',h₀ y ⟨hy,h'⟩]
    have h₁ : 1 < y := lt_of_not_ge h'
    have hz (x : ℝ) (hx : x ∈ Set.Ioo 1 y) :
        HasDerivAt (fun t => f t - rho t) 0 x := by
      have he := (hd _ hx.1).sub (rho_deriv hx.1)
      rw [ih _ (sub_nonneg.mpr hx.1.le) (by push_cast at h; linarith [hx.2]),sub_self] at he
      exact he
    have he := integral_eq_sub_of_hasDerivAt_of_le
      (f := fun t => f t - rho t) (f' := fun _ => 0) h₁.le
      ((hc.mono (show Set.Icc 1 y ⊆ Set.Ici (0:ℝ) from fun _ ht => zero_le_one.trans ht.1)).sub continuous_rho.continuousOn)
      hz intervalIntegrable_const
    rw [integral_const,smul_zero,h₀ 1 ⟨zero_le_one,le_rfl⟩,rho_initial le_rfl] at he
    linarith

theorem rho_two : rho 2 = 1 - Real.log 2 := by
  have h : Set.EqOn (slope rho) (fun t => 1/t) (Set.uIcc (1:ℝ) 2) := by
    rw [Set.uIcc_of_le (by norm_num : (1:ℝ) ≤ 2)]
    intro t ht
    rw [slope,rho_initial (by linarith [ht.2] : t - 1 ≤ 1),max_eq_right ht.1]
  rw [rho_step 2,step,max_eq_right (by norm_num : (1:ℝ) ≤ 2),integral_congr h,
    integral_one_div (by norm_num [Set.uIcc_of_le]),div_one]

end AC.Dickman
