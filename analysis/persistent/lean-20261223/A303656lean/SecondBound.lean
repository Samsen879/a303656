module

public import A303656lean.QuadKernel
public import A303656lean.L2Limit

/-! Uniform bound on all finite second moments. Fix one shift and the first exponent of the other, and count the full base-5 congruence at once. -/

@[expose] public noncomputable section

namespace AC.Quad

open Function
open scoped Classical

open Finset Local Grid Limit

open Romanoff

variable {d q : ℕ+}

theorem power_atom (hd : d.val ∣ q.val) (b : ℕ) (t : ZMod d.val) :
    avg (fun j : ZMod (axis q.val b) => bit (red hd (powerAt q b j.val) = t)) ≤
      1 / (axis d.val b:ℝ) := by
  by_cases h : ∃ i : ZMod (axis q.val b), red hd (powerAt q b i.val) = t
  · obtain ⟨i,rfl⟩ := h
    let e := axis_dvd_axis hd b
    have he (j : ZMod (axis q.val b)) :
        red hd (powerAt q b j.val) = red hd (powerAt q b i.val) ↔ red e j = red e i := by
      rw [powerAt_project hd,powerAt_project hd,period_iff,red_val e,red_val e,
        ZMod.natCast_eq_natCast_iff]
    simp_rw [he]
    have ha := quotient_atom (red e) (red_surj e) (red e i)
    rw [ZMod.card] at ha
    exact le_of_eq ((eq_div_iff (Nat.cast_ne_zero.mpr (NeZero.ne _))).mpr
      ((mul_comm ..).trans ha))
  push Not at h
  simp only [bit,ite_eq_right (h _),avg_zero]
  positivity

theorem collision (hd : d.val ∣ q.val) (s : ZMod q.val) :
    avg (fun y : ExpPair q => bit (d.val ∣ (shiftAt q y - s).val)) ≤
      1 / (axis d.val 5:ℝ) := by
  rw [avg_prod]
  refine (avg_mono (g := fun _ => 1 / (axis d.val 5:ℝ)) ?_).trans_eq (avg_const _)
  intro i
  have he (j : ZMod (axis q.val 5)) : d.val ∣ (shiftAt q (i,j) - s).val ↔
      red hd (powerAt q 5 j.val) = red hd s - red hd (powerAt q 3 i.val) := by
    rw [div_iff_zero (q := q) hd,map_sub,sub_eq_zero,shiftAt,map_add,eq_sub_iff_add_eq']
  simp_rw [he]
  exact power_atom hd 5 _

theorem mean_divSum (q : ℕ+) (s : ZMod q.val) :
    avg (fun y : ExpPair q => divSum q (shiftAt q y - s)) ≤
      ∑ d ∈ q.val.divisors, term5 d := by
  unfold divSum
  rw [avg_sum q.val.divisors (fun d y => bit (d ∣ (shiftAt q y - s).val) / d)]
  apply sum_le_sum
  intro d hd
  let D : ℕ+ := ⟨d,Nat.pos_of_mem_divisors hd⟩
  rw [avg_div]
  refine (div_le_div_of_nonneg_right
    (collision (d := D) (q := q) (Nat.dvd_of_mem_divisors hd) s) (Nat.cast_nonneg d)).trans_eq ?_
  change 1 / (axis d 5:ℝ) / (d:ℝ) = term5 d
  rw [div_div,term5,mul_comm]

theorem kernel_avg (q : ℕ+) (s : ZMod q.val) :
    avg (fun y : ExpPair q => kernel q s (shiftAt q y)) ≤ 2 * ∑' d, term5 d := by
  refine (avg_mono (fun y : ExpPair q => kernel_le q s (shiftAt q y))).trans ?_
  rw [avg_mul]
  exact mul_le_mul_of_nonneg_left ((mean_divSum q s).trans (finite_le _)) (by norm_num)

theorem second_upper (q : ℕ+) : second q ≤ Real.pi^2 * (2 * ∑' d, term5 d) := by
  rw [V16]
  apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
  exact (avg_mono (fun x : ExpPair q => kernel_avg q (shiftAt q x))).trans_eq (avg_const _)

theorem bounded : SecondBound := by
  refine ⟨Real.pi^2 * (2 * ∑' d, term5 d),?_⟩
  rintro _ ⟨q,rfl⟩
  exact second_upper q

end AC.Quad
