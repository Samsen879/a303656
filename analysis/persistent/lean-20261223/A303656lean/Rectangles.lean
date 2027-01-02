module

public import A303656lean.VMoments

/-! Lane V, replacing the varying exponent domains on [X,2X] by boxes.
The fixed loss of three exponents on each axis also puts every inner shift
below X/2, which will make both shifted prefix endpoints positive. -/

@[expose] public noncomputable section

namespace AC.Window

open Filter Topology Finset Limit Real

def width (b X : ℕ) := Nat.log b (2*X) - 2
def box (X : ℕ) := range (width 3 X) ×ˢ range (width 5 X)
def frame (X : ℕ) := range (width 3 X + 3) ×ˢ range (width 5 X + 3)
def strip (X : ℕ) := frame X \ box X

theorem width_top {b : ℕ} (hb : 1 < b) : Tendsto (width b) atTop atTop := by
  apply tendsto_atTop.2
  intro m
  filter_upwards [eventually_ge_atTop (b^(m+2))] with X hX
  unfold width
  have h : m+2 ≤ Nat.log b (2*X) := Nat.le_log_of_pow_le hb (by omega)
  omega

theorem width_lower (X : ℕ) : width 5 X ≤ width 3 X :=
  Nat.sub_le_sub_right (Nat.log_mono (by decide) (by decide) le_rfl) _

theorem height (X : ℕ) : 2*X < 5^(width 5 X + 3) :=
  (Nat.lt_pow_succ_log_self (by decide : 1 < 5) _).trans_le
    (Nat.pow_le_pow_right (by decide) (by unfold width; omega))

theorem width_upper (X : ℕ) : width 3 X ≤ 2*(width 5 X + 3) := by
  have h : 2*X < 3^(2*(width 5 X + 3)) := by
    rw [pow_mul]
    exact (height X).trans_le (Nat.pow_le_pow_left (by decide) _)
  by_cases hx : 2*X = 0
  · simp [width,hx]
  have := Nat.log_lt_of_lt_pow hx h
  unfold width at *
  omega

theorem log_upper {X : ℕ} (hx : 0 < X) :
    log (↑(2*X:ℕ)) ≤ ((width 5 X:ℝ)+3) * log 5 := by
  have h := log_le_log (Nat.cast_pos.mpr (show 0 < 2*X by omega))
    (Nat.cast_le.mpr (height X).le : (↑(2*X:ℕ):ℝ) ≤ _)
  rw [Nat.cast_pow,Nat.cast_ofNat,log_pow,Nat.cast_add,Nat.cast_ofNat] at h
  exact h

theorem box_card (X : ℕ) : (box X).card = width 3 X * width 5 X := by
  simp [box]

theorem box_frame (X : ℕ) : box X ⊆ frame X := by
  intro t ht
  simp only [frame,box,mem_product,mem_range] at ht ⊢
  omega

theorem frame_card (X : ℕ) : (frame X).card = (box X).card + (strip X).card := by
  rw [strip,card_sdiff_of_subset (box_frame _)]
  have := card_le_card (box_frame X)
  omega

theorem strip_bound (X : ℕ) : (strip X).card ≤ 9 * (width 5 X + 3) := by
  have h := frame_card X
  rw [box_card,frame,card_product,card_range,card_range] at h
  have := width_upper X
  nlinarith

theorem box_bound (X : ℕ) : (width 5 X)^2 ≤ (box X).card := by
  rw [box_card,sq]
  exact Nat.mul_le_mul_right _ (width_lower _)

theorem box_pos {X : ℕ} (hx : 0 < width 5 X) : 0 < (box X).card :=
  (pow_pos hx _).trans_le (box_bound X)

theorem short_power {b X i : ℕ} (hb : 3 ≤ b) (hi : i < width b X) : 4*b^i ≤ X := by
  have hx : 2*X ≠ 0 := by
    intro h
    simp [width,h] at hi
  have h₁ : i+3 ≤ Nat.log b (2*X) := by unfold width at hi; omega
  have h₂ := Nat.pow_le_of_le_log hx h₁
  rw [pow_add] at h₂
  have h₃ : 27 ≤ b^3 := Nat.pow_le_pow_left hb 3
  have h₄ := Nat.mul_le_mul_left (b^i) h₃
  omega

theorem short_shift {t : ℕ × ℕ} {X : ℕ} (ht : t ∈ box X) : 2*shift t ≤ X := by
  simp only [box,mem_product,mem_range] at ht
  have h₁ := short_power (by decide) ht.1
  have h₂ := short_power (by decide) ht.2
  unfold shift
  omega

theorem domain_bounds {n X : ℕ} (hn : n ∈ Icc X (2*X)) :
    box X ⊆ domain n ∧ domain n ⊆ frame X := by
  rw [mem_Icc] at hn
  constructor
  · exact fun t ht => mem_domain.mpr (by have := short_shift ht; omega)
  intro t ht
  rw [mem_domain,shift] at ht
  have h₁ := Nat.le_log_of_pow_le (by decide : 1 < 3) ((Nat.le_add_right (3^t.1) _).trans (ht.trans hn.2))
  have h₂ := Nat.le_log_of_pow_le (by decide : 1 < 5) ((Nat.le_add_left (5^t.2) _).trans (ht.trans hn.2))
  simp only [frame,mem_product,mem_range,width]
  omega

theorem strip_ratio_le {X : ℕ} (hx : 0 < width 5 X) :
    ((strip X).card:ℝ) / (box X).card ≤ 36 / width 5 X := by
  have ha : ((strip X).card:ℝ) ≤ 36 * width 5 X := by
    exact_mod_cast (show (strip X).card ≤ 36 * width 5 X by have := strip_bound X; omega)
  have hb : (width 5 X:ℝ)^2 ≤ (box X).card := by exact_mod_cast box_bound X
  rw [div_le_div_iff₀ (Nat.cast_pos.mpr (box_pos hx)) (Nat.cast_pos.mpr hx)]
  linarith [mul_le_mul_of_nonneg_right ha (Nat.cast_nonneg (width 5 X) : (0:ℝ) ≤ _)]

theorem strip_ratio :
    Tendsto (fun X => ((strip X).card:ℝ)/(box X).card) atTop (𝓝 0) := by
  have hu : Tendsto (fun X => (36:ℝ)/width 5 X) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp (width_top (by decide : 1 < 5)))
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hu
    (Eventually.of_forall fun X => by positivity)
    ((width_top (by decide : 1 < 5)).eventually (eventually_ge_atTop 1) |>.mono
      fun _ hx => strip_ratio_le hx)

theorem box_ratio :
    Tendsto (fun X => ((box X).card:ℝ)/(frame X).card) atTop (𝓝 1) := by
  have h := (tendsto_const_nhds (x := (1:ℝ)) |>.add strip_ratio).inv₀ (by norm_num)
  rw [add_zero,inv_one] at h
  apply h.congr'
  filter_upwards [(width_top (by decide : 1 < 5)).eventually
    (eventually_ge_atTop 1)] with X hx
  have hp : ((box X).card:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (box_pos hx).ne'
  rw [frame_card,Nat.cast_add,← div_self hp,← add_div,inv_div]

end AC.Window
