module

public import A303656lean.DiskCount
public import A303656lean.WindowLaw

/-! Endpoints for the shifted representation function. At n = s the
value r₂(0) is retained. At n < s the summand is exactly zero. -/

@[expose] public noncomputable section

namespace AC.Window

open Finset Local Real Limit Disk Filter Topology
open scoped Classical

def move (s n : ℕ) : ℝ := if s ≤ n then (r2 (n-s):ℝ) else 0

theorem move_nn (s n : ℕ) : 0 ≤ move s n := by unfold move; split <;> positivity

def progSum (q : ℕ+) (a : ZMod q.val) (X s : ℕ) :=
  ∑ n ∈ Icc X (2*X), progression (move s) q a n

theorem prog_nn (q : ℕ+) (a : ZMod q.val) (s n : ℕ) :
    0 ≤ progression (move s) q a n :=
  mul_nonneg (move_nn ..) (by unfold bit; split <;> norm_num)

theorem shifted_eq (q : ℕ+) (a : ZMod q.val) (s n : ℕ) (hs : s ≤ n) :
    progression (move s) q a n =
      (r2 (n-s):ℝ) * bit (((n-s:ℕ):ZMod q.val) = a-(s:ZMod q.val)) := by
  simp only [progression,move,ite_eq_left hs,Nat.cast_sub hs,sub_left_inj]

theorem prog_prefix (q : ℕ+) (a : ZMod q.val) (X s : ℕ) (hs : s < X) :
    progSum q a X s = countTo q (a-(s:ZMod q.val)) (2*X-s) - countTo q (a-(s:ZMod q.val)) (X-s-1) := by
  let f := fun m : ℕ => (r2 m:ℝ) * bit ((m:ZMod q.val) = a-(s:ZMod q.val))
  have h := sum_range_add_sum_Ico f (by omega : X-s-1+1 ≤ 2*X-s+1)
  rw [progSum,countTo,countTo,← h,add_sub_cancel_left]
  apply sum_bij (fun n _ => n-s)
  · intro n hn
    rw [mem_Icc] at hn
    rw [mem_Ico]
    omega
  · intro n hn m hm he
    rw [mem_Icc] at hn hm
    omega
  · intro m hm
    rw [mem_Ico] at hm
    exact ⟨m+s,mem_Icc.mpr (by omega),by omega⟩
  intro n hn
  exact shifted_eq q a _ _ (hs.le.trans (mem_Icc.mp hn).1)

theorem prog_error (q : ℕ+) (a : ZMod q.val) {X s : ℕ} (hs : s < X) :
    |progSum q a X s - X * (π * beta (a-(s:ZMod q.val)) / q.val)| ≤ 2 * err q X + π := by
  let c := π * beta (a-(s:ZMod q.val)) / q.val
  have hu := prefix_bound q (a-(s:ZMod q.val)) (by omega : 2*X-s ≤ 2*X)
  have hl := prefix_bound q (a-(s:ZMod q.val)) (by omega : X-s-1 ≤ 2*X)
  have he : (↑(2*X-s:ℕ):ℝ) - (↑(X-s-1:ℕ):ℝ) = (X:ℝ)+1 := by
    rw [Nat.cast_sub (by omega : s ≤ 2*X),Nat.cast_sub (by omega : 1 ≤ X-s),Nat.cast_sub hs.le]
    push_cast
    ring
  have hd := congrArg (fun u : ℝ => u*c) he
  change |progSum q a X s - X*c| ≤ _
  rw [prog_prefix _ _ _ _ hs]
  have h₁ : 0 ≤ c := (coeff_bound q (a-(s:ZMod q.val))).1
  have h₂ : c ≤ π := (coeff_bound q (a-(s:ZMod q.val))).2
  change |countTo q (a-(s:ZMod q.val)) (2*X-s) - ↑(2*X-s:ℕ)*c| ≤ _ at hu
  change |countTo q (a-(s:ZMod q.val)) (X-s-1) - ↑(X-s-1:ℕ)*c| ≤ _ at hl
  rw [abs_le] at hu hl ⊢
  constructor <;> linarith

theorem prog_upper (q : ℕ+) (a : ZMod q.val) (X s : ℕ) :
    progSum q a X s ≤ 2*(X:ℝ)*π + err q X := by
  let t := (Icc X (2*X)).filter fun n => s ≤ n
  let f := fun m : ℕ => (r2 m:ℝ)*bit ((m:ZMod q.val)=a-(s:ZMod q.val))
  have he : progSum q a X s = ∑ n ∈ t, f (n-s) := by
    rw [progSum]
    symm
    refine (sum_congr rfl (g := progression (move s) q a) ?_).trans
      (sum_subset (filter_subset ..) ?_)
    · exact fun n hn => (shifted_eq q a s n (mem_filter.mp hn).2).symm
    intro n hn ht
    have hs : ¬ s ≤ n := fun h => ht (mem_filter.mpr ⟨hn,h⟩)
    simp [progression,move,hs]
  have hi : Set.InjOn (fun n : ℕ => n-s) (↑t) := by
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
  rw [he,← sum_image hi]
  refine (show (∑ i ∈ t.image (· - s), f i) ≤ countTo q (a-(s:ZMod q.val)) (2*X) from
    sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => by
      unfold f bit; split <;> simp)).trans ?_
  have h := (abs_le.mp (prefix_bound q (a-(s:ZMod q.val)) (le_refl (2*X)))).2
  rw [Nat.cast_mul,Nat.cast_ofNat] at h
  linarith [mul_le_mul_of_nonneg_left (coeff_bound q (a-(s:ZMod q.val))).2
    (show (0:ℝ) ≤ 2*X by positivity)]

def row (q : ℕ+) (a : ZMod q.val) (X : ℕ) (t : ℕ × ℕ) :=
  progSum q a X (shift t) / X
def boxFirst (q : ℕ+) (a : ZMod q.val) (X : ℕ) := mean (box X) (row q a X)

theorem boxFirst_error (q : ℕ+) (a : ZMod q.val) {X : ℕ} (hx : 0 < X) :
    |boxFirst q a X - mean (box X) (fun t => π*beta (a-(shift t:ZMod q.val))/q.val)| ≤
      (2*err q X + π) / X := by
  have hp : 0 < (X:ℝ) := Nat.cast_pos.mpr hx
  let K := (2*err q X+π)/X
  rw [boxFirst,mean,mean,← sub_div,← sum_sub_distrib,abs_div,abs_of_nonneg (Nat.cast_nonneg (box X).card : 0 ≤ ((box X).card:ℝ))]
  have h (t : ℕ × ℕ) (ht : t ∈ box X) : |row q a X t - π*beta (a-(shift t:ZMod q.val))/q.val| ≤ K := by
    rw [row,div_sub' hp.ne',abs_div,abs_of_pos hp]
    exact div_le_div_of_nonneg_right (prog_error q a (by have := short_shift ht; omega)) hp.le
  by_cases h₀ : (box X).card = 0
  · rw [h₀,Nat.cast_zero,div_zero]
    exact div_nonneg (by linarith [err_nn q X,pi_pos]) hp.le
  rw [div_le_iff₀ (Nat.cast_pos.mpr (Nat.pos_of_ne_zero h₀))]
  exact (abs_sum_le_sum_abs ..).trans ((sum_le_sum h).trans_eq (by rw [sum_const,nsmul_eq_mul,mul_comm]))

theorem boxFirst_limit (q : ℕ+) (a : ZMod q.val) :
    Tendsto (boxFirst q a) atTop (𝓝 (residue q a/q.val)) := by
  have hπ : Tendsto (fun X : ℕ => π/X) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have hu := ((err_ratio q).const_mul 2).add hπ
  rw [mul_zero,add_zero] at hu
  have ht : Tendsto (fun X => boxFirst q a X -
      mean (box X) (fun t => π*beta (a-(shift t:ZMod q.val))/q.val)) atTop (𝓝 0) := by
    apply squeeze_zero_norm' _ hu
    filter_upwards [eventually_ge_atTop 1] with X hx
    rw [Real.norm_eq_abs,← mul_div_assoc,← add_div]
    exact boxFirst_error q a hx
  simpa only [sub_add_cancel,zero_add] using ht.add (first_box q a)

end AC.Window
