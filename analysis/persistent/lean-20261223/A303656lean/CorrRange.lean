module

public import A303656lean.Chamizo
public import Mathlib.Data.Nat.Dist

/-! Lane V §2.1 (E3) and §2.2 (E4). In a window with X+1 terms
we retain the factor (X+1)/X on the main term. -/

@[expose] public noncomputable section

namespace AC.Corr

open Real Finset Filter Topology Limit Window

theorem branches_le {x m : ℝ} (hm : 1 ≤ m) (h : m ≤ x) :
    branches x m ≤ x^(71/96:ℝ) := by
  have hx := hm.trans h
  have hx' := zero_lt_one.trans_le hx
  have hm' := zero_lt_one.trans_le hm
  rw [branches]
  split
  · exact rpow_le_rpow_of_exponent_le hx (by norm_num)
  split
  next hl =>
    have he : m^(39/128:ℝ) ≤ x^(39/178:ℝ) := by
      rw [show (39/128:ℝ) = 89/64*(39/178) by norm_num,rpow_mul hm'.le]
      exact rpow_le_rpow (by positivity) hl (by norm_num)
    refine (mul_le_mul_of_nonneg_right he (by positivity : 0 ≤ x^(1/2:ℝ))).trans ?_
    rw [← rpow_add hx']
    exact rpow_le_rpow_of_exponent_le hx (by norm_num)
  refine (mul_le_mul_of_nonneg_right (rpow_le_rpow hm'.le h (by norm_num : (0:ℝ) ≤ 7/96))
    (by positivity : 0 ≤ x^(2/3:ℝ))).trans_eq ?_
  rw [← rpow_add hx',show (7/96:ℝ)+2/3=71/96 by norm_num]

theorem E3 (hc : Chamizo2022) {ε : ℝ} (hε : 0 < ε) :
    ∃ A : ℝ, 0 < A ∧ ∀ x m : ℕ, 1 ≤ m → m ≤ x →
      |E x m| ≤ A * (x:ℝ)^(71/96+ε:ℝ) := by
  obtain ⟨A,ha,hu⟩ := hc ε hε
  refine ⟨A,ha,fun x m hm h => ?_⟩
  have h₁ : (1:ℝ) ≤ m := by exact_mod_cast hm
  have h₂ : (m:ℝ) ≤ x := Nat.cast_le.mpr h
  have hp := zero_lt_one.trans_le h₁
  have hh := hu x m (hm.trans h) hm
  rw [rpow_neg hp.le,inv_mul_le_iff₀ (rpow_pos_of_pos hp _)] at hh
  rw [rpow_add (hp.trans_le h₂)]
  refine hh.trans ?_
  rw [← mul_assoc,mul_comm ((m:ℝ)^ε),mul_assoc,mul_comm ((m:ℝ)^ε)]
  exact mul_le_mul_of_nonneg_left (mul_le_mul (branches_le h₁ h₂)
    (rpow_le_rpow hp.le h₂ hε.le) (by positivity) (by positivity)) ha.le

/-- Specialization with ε=1/96. No extra external hypothesis. -/
def uniform (A : ℝ) : Prop :=
  ∀ x m : ℕ, 1 ≤ m → m ≤ x → |E x m| ≤ A * (x:ℝ)^(3/4:ℝ)

theorem specialize (hc : Chamizo2022) : ∃ A : ℝ, 0 < A ∧ uniform A := by
  obtain ⟨A,ha,hu⟩ := E3 hc (by norm_num : (0:ℝ) < 1/96)
  rw [show (71/96:ℝ)+1/96=3/4 by norm_num] at hu
  exact ⟨A,ha,hu⟩

def corr (X s t : ℕ) := empirical (fun n => move s n * move t n) X

def scale (X : ℕ) : ℝ := ((X:ℝ)+1)/X

def rem (A : ℝ) (X : ℕ) := 2*A*(2*(X:ℝ))^(3/4:ℝ) / X

theorem scale_nn (X : ℕ) : 0 ≤ scale X := by unfold scale; positivity

theorem rem_nn {A : ℝ} (ha : 0 < A) (X : ℕ) : 0 ≤ rem A X := by unfold rem; positivity

theorem scale_limit : Tendsto scale atTop (𝓝 1) := by
  have h : Tendsto (fun X : ℕ => (1:ℝ)/X) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have ht := h.const_add 1
  rw [add_zero] at ht
  refine ht.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with X hx
  rw [scale,add_div,div_self (Nat.cast_ne_zero.mpr (Nat.ne_of_gt hx))]

theorem rem_limit (A : ℝ) : Tendsto (rem A) atTop (𝓝 0) := by
  have h := ((tendsto_rpow_neg_atTop (by norm_num : (0:ℝ) < 1/4)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))).const_mul (2*A * 2^(3/4:ℝ))
  rw [mul_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop 1] with X hx
  change 2*A*2^(3/4:ℝ) * (X:ℝ)^(-(1/4:ℝ)) = _
  have hp : 0 < (X:ℝ) := Nat.cast_pos.mpr hx
  rw [show -(1/4:ℝ) = 3/4-1 by norm_num,rpow_sub_one hp.ne',rem,
    Real.mul_rpow (by norm_num) hp.le]
  ring

theorem corr_comm (X s t : ℕ) : corr X s t = corr X t s := by
  unfold corr
  congr 1
  exact funext fun n => mul_comm ..

theorem corr_prefix {X s t : ℕ} (hst : t ≤ s) (hs : s < X) :
    corr X s t = (S (2*X-s) (s-t) - S (X-s-1) (s-t)) / X := by
  let f (i : ℕ) := (r2 i:ℝ)*r2 (i+(s-t))
  have he := sum_range_add_sum_Ico f (by omega : X-s-1+1 ≤ 2*X-s+1)
  rw [corr,empirical,S,S,← he,add_sub_cancel_left]
  congr 1
  apply sum_bij (fun n _ => n-s)
  · intro n hn
    rw [mem_Icc] at hn
    rw [mem_Ico]
    omega
  · intro n hn m hm heq
    rw [mem_Icc] at hn hm
    omega
  · intro m hm
    rw [mem_Ico] at hm
    exact ⟨m+s,mem_Icc.mpr (by omega),by omega⟩
  intro n hn
  have hsn := hs.le.trans (mem_Icc.mp hn).1
  rw [move,move,ite_eq_left hsn,ite_eq_left (hst.trans hsn)]
  unfold f
  rw [show n-s+(s-t)=n-t by omega]

theorem corr_identity {X s t : ℕ} (hst : t ≤ s) (hs : s < X) :
    corr X s t - scale X * coeff (s-t) =
      (E (2*X-s) (s-t) - E (X-s-1) (s-t)) / X := by
  have he : (↑(2*X-s:ℕ):ℝ) - (↑(X-s-1:ℕ):ℝ) = (X:ℝ)+1 := by
    rw [Nat.cast_sub (by omega : s ≤ 2*X),Nat.cast_sub (by omega : 1 ≤ X-s),Nat.cast_sub hs.le]
    push_cast
    ring
  rw [corr_prefix hst hs,scale,E,E,← he]
  ring

theorem corr_error {A : ℝ} (ha : 0 < A) (hu : uniform A)
    {X s t : ℕ} (ht : 0 < t) (hst : t < s) (hs : 2*s ≤ X) :
    |corr X s t - scale X * coeff (s-t)| ≤ rem A X := by
  have h (x : ℕ) (hx : s-t ≤ x) (hx' : x ≤ 2*X) :
      |E x (s-t)| ≤ A * (2*(X:ℝ))^(3/4:ℝ) := by
    refine (hu x (s-t) (by omega) hx).trans (mul_le_mul_of_nonneg_left
      (rpow_le_rpow (Nat.cast_nonneg _) ?_ (by norm_num)) ha.le)
    exact_mod_cast hx'
  rw [corr_identity hst.le (by omega),abs_div,abs_of_nonneg (Nat.cast_nonneg X : 0 ≤ (X:ℝ)),rem]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  refine (abs_sub ..).trans ?_
  linarith [h (2*X-s) (by omega) (by omega),h (X-s-1) (by omega) (by omega)]

theorem corr_error_dist {A : ℝ} (ha : 0 < A) (hu : uniform A)
    {X s t : ℕ} (hs : 0 < s) (ht : 0 < t) (hsx : 2*s ≤ X) (htx : 2*t ≤ X) (hne : s ≠ t) :
    |corr X s t - scale X * coeff (Nat.dist s t)| ≤ rem A X := by
  rcases lt_or_gt_of_ne hne with h|h
  · rw [corr_comm,show Nat.dist s t = t-s by unfold Nat.dist; omega]
    exact corr_error ha hu hs h htx
  rw [show Nat.dist s t = s-t by unfold Nat.dist; omega]
  exact corr_error ha hu ht h hsx

end AC.Corr
