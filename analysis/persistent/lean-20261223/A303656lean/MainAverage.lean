module

public import A303656lean.KernelComparison

/-! A one-sided comparison of the averaged singular coefficient with C.
Keep the two truncations and the associated modulus fixed before using
convergence of the finite joint shift law. -/

@[expose] public noncomputable section

namespace AC.Corr

open Finset Limit Window Real Filter Topology

def mainAvg (X : ℕ) := mean (pairBox X) (fun z => coeff (gap z))

theorem coeff_nn (m : ℕ) : 0 ≤ coeff m := by
  unfold coeff sigma
  positivity

theorem loss_nn (Y a : ℕ) : 0 ≤ loss Y a :=
  mul_nonneg (by positivity) (add_nonneg zero_le_one (log_natCast_nonneg _))

theorem compare_main {Y a : ℕ} (hy : 0 < Y) (ha : 0 < a) (z : Index × Index) :
    coeff (gap z) ≤ finiteMain (modulus Y a) z + 16 * tailMass Y (gap z) + loss Y a := by
  by_cases he : shift z.1 = shift z.2
  · have hg : gap z = 0 := Nat.dist_eq_zero he
    have hz : coeff (gap z) = 0 := by simp [hg,coeff]
    rw [hz]
    exact add_nonneg (add_nonneg (finiteMain_nn ..)
      (mul_nonneg (by norm_num) (tailMass_nn ..))) (loss_nn ..)
  exact compare_gap hy ha z he

theorem main_bound {Y a X : ℕ} (hy : 0 < Y) (ha : 0 < a) (hw : 0 < width 5 X) :
    mainAvg X ≤ mean (pairBox X) (finiteMain (modulus Y a)) +
      16 * mean (pairBox X) (fun z => tailMass Y (gap z)) + loss Y a := by
  refine (mean_mono (s := pairBox X) (fun z _ => compare_main hy ha z)).trans_eq ?_
  rw [mean_add,mean_add,mean_mul,mean_const (pairBox_pos hw)]

theorem second_le_C (q : ℕ+) : second q ≤ C := by
  have h : second q ≤ Limit.moment q.val :=
    second_mono (d := q) (q := fac q.val) (Nat.dvd_factorial q.property le_rfl)
  exact h.trans (moment_mono.ge_of_tendsto C_eq.1 _)

theorem main_upper {b : ℝ} (hb : C < b) : ∀ᶠ X in atTop, mainAvg X < b := by
  let ε := (b-C)/20
  have he : 0 < ε := by unfold ε; linarith
  obtain ⟨Y,hy,ht⟩ := tail_small he
  obtain ⟨a,ha,hl⟩ := ((eventually_ge_atTop 1).and
    ((loss_limit Y).eventually_lt_const he)).exists
  let q := modulus Y a
  have hk := (finiteMain_limit q).eventually_lt_const
    (show second q < C + ε by linarith [second_le_C q])
  filter_upwards [ht,hk,(width_top (by decide : 1 < 5)).eventually (eventually_ge_atTop 1)]
    with X hx hv hw
  refine lt_of_le_of_lt (main_bound hy ha hw) ?_
  change mean (pairBox X) (finiteMain q) + 16 * _ + loss Y a < b
  linarith [show ε = (b-C)/20 from rfl]

end AC.Corr
