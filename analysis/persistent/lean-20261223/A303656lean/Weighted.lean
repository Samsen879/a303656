module

public import A303656lean.Frozen

/-! The small-prime factor is a nonnegative weight. Its dependence
on the second exponent is through its small-prime period. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Grid Finset

open Limit Precision Quad Romanoff
open scoped Classical

variable {m d r q : ℕ+} {n : ℕ}

def prior (q m : ℕ+) (a : ZMod m.val) (i : ExpPair q) :=
  beta (a - powerAt m 3 i.1.val - powerAt m 5 i.2.val)

def offset (q r : ℕ+) (i : ExpPair q) := powerAt r 3 i.1.val + powerAt r 5 i.2.val

theorem prior_nn (q m : ℕ+) (a : ZMod m.val) (i : ExpPair q) : 0 ≤ prior q m a i :=
  beta_nonneg _

theorem prior_mean (hm : m.val ∣ q.val) (a : ZMod m.val) :
    avg (prior q m a) = Local.F m.val a.val := by
  rw [avg_prod,F_over (axis_dvd_axis hm 3) (axis_dvd_axis hm 5)]
  exact avg_congr fun _ => avg_congr fun _ => (summand_beta m a _ _).symm

theorem weighted_collision (hs : Smooth n m.val) (hm : m.val ∣ q.val)
    (hr : r.val ∣ q.val) (hd : d.val ∣ r.val) (a : ZMod m.val) (s : ZMod r.val) :
    avg (fun y : ExpPair q => prior q m a y * bit (d.val ∣ (offset q r y - s).val)) ≤
      avg (prior q m a) / orderTail n d.val := by
  rw [avg_prod,avg_prod,← avg_div]
  apply avg_mono
  intro i
  let h := axis_dvd_axis hm 5
  let w := fun j : ZMod (axis m.val 5) => beta (a - powerAt m 3 i.val - powerAt m 5 j.val)
  let b := red hd s - red hd (powerAt r 3 i.val)
  have he (j : ZMod (axis q.val 5)) : d.val ∣ (offset q r (i,j) - s).val ↔
      powerAt d 5 j.val = b := by
    rw [div_iff_zero (q := r) hd,map_sub,sub_eq_zero,offset,map_add,
      powerAt_project hd 5,eq_sub_iff_add_eq']
  have hw (j : ZMod (axis q.val 5)) : prior q m a (i,j) = w (red h j) := by
    unfold prior w
    dsimp only
    rw [red_val,ZMod.val_natCast,powerAt_congr m 5 (Nat.mod_modEq ..)]
  simp_rw [hw,he]
  exact frozen_atom hs hm (hd.trans hr) w (fun _ => beta_nonneg _) b

theorem weighted_divSum (hs : Smooth n m.val) (hm : m.val ∣ q.val)
    (hr : r.val ∣ q.val) (a : ZMod m.val) (s : ZMod r.val) :
    avg (fun y : ExpPair q => prior q m a y * divSum r (offset q r y - s)) ≤
      avg (prior q m a) * ∑ d ∈ r.val.divisors, term n d := by
  simp only [divSum,mul_sum,← mul_div_assoc]
  rw [avg_sum r.val.divisors (fun d y =>
    prior q m a y * bit (d ∣ (offset q r y - s).val) / d)]
  apply sum_le_sum
  intro d hd
  let D : ℕ+ := ⟨d,Nat.pos_of_mem_divisors hd⟩
  rw [avg_div]
  refine (div_le_div_of_nonneg_right
    (weighted_collision (d := D) hs hm hr (Nat.dvd_of_mem_divisors hd) a s)
    (Nat.cast_nonneg d)).trans_eq ?_
  change avg (prior q m a) / (orderTail n d:ℝ) / (d:ℝ) = _
  rw [div_div,term,mul_one_div,mul_comm (d:ℝ)]

theorem uniform_divisors {c : ℝ} (hu : Uniform c) (ht : Rough n r.val) :
    ∑ d ∈ r.val.divisors, term n d ≤ c := by
  refine hu n _ (fun d hd => ⟨(Nat.pos_of_mem_divisors hd).ne',?_⟩)
  exact fun p hp => ht p (Nat.primeFactors_mono (Nat.dvd_of_mem_divisors hd) r.property.ne' hp)

theorem weighted_kernel {c : ℝ} (hc : ∑ d ∈ r.val.divisors, term n d ≤ c)
    (hs : Smooth n m.val) (hm : m.val ∣ q.val)
    (hr : r.val ∣ q.val) (a : ZMod m.val) (s : ZMod r.val) :
    avg (fun y : ExpPair q => prior q m a y * kernel r s (offset q r y)) ≤
      2 * (avg (prior q m a) * c) := by
  have hh (i : ExpPair q) : prior q m a i * kernel r s (offset q r i) ≤
      2 * (prior q m a i * divSum r (offset q r i - s)) := by
    rw [mul_left_comm 2]
    exact mul_le_mul_of_nonneg_left (kernel_le ..) (prior_nn ..)
  refine (avg_mono hh).trans ?_
  rw [avg_mul]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  refine (weighted_divSum hs hm hr a s).trans ?_
  exact mul_le_mul_of_nonneg_left hc (avg_nonneg (prior_nn q m a))

end AC.Tail
