module

public import A303656lean.ShiftWindow

/-! Lane V first moment for the original full weight W. The two pointwise
comparisons use the exact denominator (domain n).card and keep both ends
of the summation interval. -/

@[expose] public noncomputable section

namespace AC.Window

open Finset Local Real Limit Disk Filter Topology
open scoped Classical

def num (s : Finset (ℕ × ℕ)) (n : ℕ) := ∑ t ∈ s, move (shift t) n

def block (s : Finset (ℕ × ℕ)) (X n : ℕ) := num s n / (box X).card

theorem num_nn (s : Finset (ℕ × ℕ)) (n : ℕ) : 0 ≤ num s n :=
  sum_nonneg fun _ _ => move_nn ..

theorem block_nn (s : Finset (ℕ × ℕ)) (X n : ℕ) : 0 ≤ block s X n :=
  div_nonneg (num_nn ..) (Nat.cast_nonneg _)

theorem num_mono {s t : Finset (ℕ × ℕ)} (h : s ⊆ t) (n : ℕ) : num s n ≤ num t n :=
  sum_le_sum_of_subset_of_nonneg h (fun _ _ _ => move_nn ..)

theorem W_eq (n : ℕ) : W n = num (domain n) n / (domain n).card := by
  rw [W,totalR,Nat.cast_sum,num]
  congr 1
  exact sum_congr rfl fun t ht => by rw [move,ite_eq_left (mem_domain.mp ht)]

theorem block_bounds {n X : ℕ} (hx : 0 < width 5 X) (hn : n ∈ Icc X (2*X)) :
    ((box X).card:ℝ) / (frame X).card * block (box X) X n ≤ W n ∧
    W n ≤ block (box X) X n + block (strip X) X n := by
  obtain ⟨h₁,h₂⟩ := domain_bounds hn
  have hp : 0 < ((box X).card:ℝ) := Nat.cast_pos.mpr (box_pos hx)
  have hd : 0 < ((domain n).card:ℝ) := hp.trans_le (Nat.cast_le.mpr (card_le_card h₁))
  have he : num (box X) n + num (strip X) n = num (frame X) n := by
    rw [add_comm,num,num,num,strip,sum_sdiff (box_frame _)]
  rw [W_eq,block,block,← add_div,he]
  constructor
  · rw [div_mul_div_comm,mul_comm ((box X).card:ℝ),mul_div_mul_right _ _ hp.ne']
    exact div_le_div₀ (num_nn ..) (num_mono h₁ n) hd (Nat.cast_le.mpr (card_le_card h₂))
  exact div_le_div₀ (num_nn ..) (num_mono h₂ n) hp (Nat.cast_le.mpr (card_le_card h₁))

theorem block_empirical (q : ℕ+) (a : ZMod q.val) (X : ℕ) (s : Finset (ℕ × ℕ)) :
    empirical (progression (block s X) q a) X = (∑ t ∈ s, row q a X t)/(box X).card := by
  simp only [empirical,progression,block,num,row,progSum,div_mul_eq_mul_div,
    sum_mul,← sum_div_by]
  rw [sum_comm,div_right_comm]

theorem strip_upper (q : ℕ+) (a : ZMod q.val) {X : ℕ} (hx : 0 < X) :
    empirical (progression (block (strip X) X) q a) X ≤
      (strip X).card / ((box X).card:ℝ) * (2*π + err q X / X) := by
  rw [block_empirical,div_mul_eq_mul_div]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  rw [← nsmul_eq_mul,← sum_const]
  apply sum_le_sum
  intro t _
  have hp : 0 < (X:ℝ) := Nat.cast_pos.mpr hx
  refine (div_le_div_of_nonneg_right (prog_upper q a X (shift t)) hp.le).trans_eq ?_
  rw [add_div]
  field_simp

theorem first_sandwich (q : ℕ+) (a : ZMod q.val) {X : ℕ}
    (hp : 0 < X) (hx : 0 < width 5 X) :
    ((box X).card:ℝ)/(frame X).card * boxFirst q a X ≤ empirical (progression W q a) X ∧
    empirical (progression W q a) X ≤ boxFirst q a X +
      (strip X).card / ((box X).card:ℝ) * (2*π + err q X / X) := by
  rw [boxFirst,mean,← block_empirical]
  constructor
  · rw [empirical,empirical,← mul_div_assoc,mul_sum]
    apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
    apply sum_le_sum
    intro n hn
    rw [progression,progression,← mul_assoc]
    exact mul_le_mul_of_nonneg_right (block_bounds hx hn).1 (by unfold bit; split <;> norm_num)
  refine le_trans ?_ (add_le_add le_rfl (strip_upper q a hp))
  rw [empirical,empirical,empirical,← add_div,← sum_add_distrib]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  apply sum_le_sum
  intro n hn
  rw [progression,progression,progression,← add_mul]
  exact mul_le_mul_of_nonneg_right (block_bounds hx hn).2 (by unfold bit; split <;> norm_num)

theorem first (q : ℕ+) : FirstAt W q := by
  intro a
  have hl := box_ratio.mul (boxFirst_limit q a)
  have hu := (boxFirst_limit q a).add (strip_ratio.mul
    ((err_ratio q).const_add (2*π)))
  rw [one_mul] at hl
  rw [zero_mul,add_zero] at hu
  have hh := ((eventually_ge_atTop (1:ℕ)).and
    ((width_top (by decide : 1 < 5)).eventually (eventually_ge_atTop 1))).mono
    (fun X h => first_sandwich q a h.1 h.2)
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hl hu
    (hh.mono fun _ h => h.1) (hh.mono fun _ h => h.2)

end AC.Window

namespace AC.Limit

theorem first_W : First := by
  exact Window.first

end AC.Limit
