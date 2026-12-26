module

public import A303656lean.OneRound

/-! The §10 interfaces applied to nonempty old and new subpanels. -/

@[expose] public noncomputable section

namespace AC.Small

open Grid Finset

theorem demo12 :
    secondBill (demo both) δ3 (alpha (demo both)) ≤ (√(4/27) + √(4/243))^2 := by
  have hf : (ambient (old ∪ fresh)).Fits (ambient both) := by rw [panel_union]; exact fits_self _
  have h := extension12_period (0,0) targets hf (valid_on validC _)
  have ho : bill old schedC periodWeight = 4 / 27 := bill7
  have hv : bill fresh schedC periodWeight = 4 / 243 := bill19
  rw [panel_union,ho,hv] at h
  exact h

theorem seven_charge (c : Parity) (z : Targets) (V : Panel) :
    oldCharge (ambient (old ∪ V)) c z old V schedC (78/100) ≤ 798137/1000000 := by
  refine (oldCharge_bound c z (fits_self _) (valid_on validC _)
    (by norm_num : (0 : ℝ) < 78/100)).trans ?_
  have h : bill old schedC periodWeight = 4 / 27 := bill7
  rw [h]
  norm_num

theorem demo14 :
    (∑ k, mass (demo both) δ3 (through k) (demo both k)) ≤
      798137/1000000 + (4/243)/(1-78/100) ∧
    (798137/1000000 : ℝ) + (4/243)/(1-78/100) < 1 ∧
    Avoids (0,0) (old ∪ fresh) targets := by
  have ho := seven_charge (0,0) targets fresh
  have hf := fits_self (ambient (old ∪ fresh))
  have hd := valid_on validC (ambient (old ∪ fresh))
  have hn := subpanel_period (rounds_adapted hf (0,0) targets) hd
    (ambient_mono (subset_union_right (s₁ := old) (s₂ := fresh))) (0,0) targets
  have hv : bill fresh schedC periodWeight = 4 / 243 := bill19
  have h := extension14 (0,0) targets hf hd (by norm_num) ho (hn.trans_eq hv)
  rw [panel_union] at h
  refine ⟨h,by norm_num,extension44 _ _ _ _ ho ?_⟩
  rw [fresh,bill19]
  norm_num

theorem demo_cut : afterCut 7 both = fresh := by
  decide

theorem restricted_tail :
    (∀ c z, oldCharge (ambient (initial 7 ∪ afterCut 7 both)) c z
      (initial 7) (afterCut 7 both) schedC (78/100) ≤ 798137/1000000) ∧
    tailBill (afterCut 7 both) < 44/1000 ∧
    ∀ c U z, U = both → Avoids c U z := by
  have ho : ∀ c z, oldCharge (ambient (initial 7 ∪ afterCut 7 both)) c z
      (initial 7) (afterCut 7 both) schedC (78/100) ≤ 798137/1000000 := by
    rw [initial7]
    exact fun c z => seven_charge c z _
  have hn : tailBill (afterCut 7 both) < 44/1000 := by
    rw [demo_cut,fresh,bill19]
    norm_num
  refine ⟨ho,hn,from_tail 7 (fun U => U = both) ?_ ?_⟩
  · rintro _ rfl
    exact ho
  · rintro _ rfl
    exact hn

end AC.Small
