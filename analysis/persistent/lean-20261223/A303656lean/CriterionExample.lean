module

public import A303656lean.Prices
public import A303656lean.Phi

/-! The example of D-CRIT §10 with two nonempty fibres. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset

theorem both_covered :
    value p7.val (0,0) 0 2 = targets p7 ∧ value p19.val (0,0) 1 6 = targets p19 ∧
    ∀ p ∈ both, value p.val (0,0) 0 0 ≠ targets p := by
  refine ⟨by decide,by decide,?_⟩
  intro p hp
  rcases mem_insert.mp hp with h|h
  · subst p
    decide
  · obtain rfl := mem_singleton.mp h
    decide

theorem both_bill :
    (∑ k : (ambient both).Ix, κ (schedC k.val) *
      Psi IP.grid both schedC periodWeight k.val) = 64 / 243 := by
  rw [← bill_eq (fits_self _)]
  exact both_price

theorem both_criterion :
    ambient both = square9 ∧ tailBill both = 64 / 243 ∧
    value p7.val (0,0) 0 2 = targets p7 ∧ value p19.val (0,0) 1 6 = targets p19 ∧
    (∀ p ∈ both, value p.val (0,0) 0 0 ≠ targets p) ∧
    Avoids (0,0) both targets := by
  refine ⟨ambient_both,both_price,both_covered.1,both_covered.2.1,both_covered.2.2,?_⟩
  exact dcrit_period (0,0) both targets schedC (valid_on validC _) (by rw [both_bill]; norm_num)

theorem both_phi :
    (∑ k : (ambient both).Ix, Phi (ambient both) (0,0) both targets schedC k /
      (4 * schedC k.val * (1 - schedC k.val))) ≤ 64 / 243 ∧
    Avoids (0,0) both targets := by
  have hd := valid_on validC (ambient both)
  have hb : (∑ k : (ambient both).Ix, Phi (ambient both) (0,0) both targets schedC k /
      (4 * schedC k.val * (1 - schedC k.val))) ≤ 64 / 243 := by
    rw [← both_bill]
    apply sum_le_sum
    intro k _
    rw [κ, one_div_mul_eq_div]
    exact div_le_div_of_nonneg_right (Phi_le_Psi (fits_self _) (0,0) targets hd
      (fun p _ => p.weight_bound _) k) (cost_pos (hd k).1 (hd k).2).le
  exact ⟨hb,dcrit_phi (0,0) both targets schedC hd (hb.trans_lt (by norm_num))⟩

theorem both_history :
    let B := rounds (ambient both) (0,0) both targets
    let δ := onGrid (ambient both) schedC
    (∀ k, E B δ (past k) (fun x => alpha B k x ^ 2) ≤
      Phi (ambient both) (0,0) both targets schedC k) ∧
    (∑ k, E B δ (past k) (fun x => alpha (rounds (ambient both) (0,0) {p19} targets) k x ^ 2) /
      (4 * δ k * (1 - δ k))) ≤ 4 / 243 := by
  intro B δ
  have hb := rounds_adapted (fits_self (ambient both)) (0,0) targets
  have hd := valid_on validC (ambient both)
  refine ⟨second_le_Phi (fits_self _) (0,0) targets hd hb, ?_⟩
  exact (subpanel_bound (ambient_mono nineteen_sub) (0,0) targets hd (W := periodWeight)
    (fun p _ => p.weight_bound _) hb).trans_eq bill19

end AC.Small
