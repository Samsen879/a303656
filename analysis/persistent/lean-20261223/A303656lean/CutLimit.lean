module

public import A303656lean.Lebesgue
public import A303656lean.Ratio
public import A303656lean.Remainder

/-! ENERGY and SHAPES. Every limiting upper bound is non-strict. An
unbounded increasing sequence cannot satisfy the real-limit formulation. -/

@[expose] public noncomputable section

namespace AC

open Finset Filter Topology

theorem cutoff_iff_limit {t : ℕ → ℝ} (ht : Monotone t) (b : ℝ) :
    (∀ M, 1 ≤ M → t M ≤ b) ↔ ∃ l ≤ b, Tendsto t atTop (𝓝 l) := by
  constructor
  · intro h
    have he (M) : t M ≤ b := (ht (le_max_left M 1)).trans (h _ (le_max_right ..))
    have hb : BddAbove (Set.range t) := ⟨b,by rintro _ ⟨i,rfl⟩; exact he i⟩
    exact ⟨_,ciSup_le he,tendsto_atTop_ciSup ht hb⟩
  rintro ⟨l,hl,he⟩ M _
  exact (ht.ge_of_tendsto he M).trans hl

namespace Positive

theorem E3_limit (L : ℕ) (b : ℝ) :
    PlusCondition L b ↔ ∃ l ≤ b, Tendsto (fun M => Tplus M (E1 L)) atTop (𝓝 l) :=
  cutoff_iff_limit (E3_mono (E1_nonneg L)) b

theorem E3_limit_panel (V : Panel) :
    Tendsto (fun M => Tplus M (multiplicity V)) atTop
      (𝓝 (∑ p ∈ V, ∑ q ∈ V, price p.grid q.grid)) := by
  apply EventuallyEq.tendsto
  filter_upwards [eventually_ge_atTop (V.sup fun p => p.grid.D)] with M hM
  exact Tplus_panel (fun p hp => (le_sup (f := fun p : IP => p.grid.D) hp).trans hM)

end Positive

theorem E2_Y3 (L M : ℕ) :
    Energy.Jreal M (E1 L) = Ratio.Y3 M (Ratio.native L) := by
  rw [Energy.Jreal_eq,Energy.J_eq,Ratio.Y3_native,jointCut_bill,E1_eq]

theorem E2_Y3_panel (V : Panel) :
    Tendsto (fun M => Energy.Jreal M (multiplicity V)) atTop (𝓝 (tailBill V)) ∧
    Tendsto (fun M => Ratio.Y3 M (Ratio.count (multiplicity V))) atTop (𝓝 (tailBill V)) := by
  constructor <;> apply EventuallyEq.tendsto <;>
    filter_upwards [eventually_ge_atTop (V.sup fun p => p.grid.D)] with M hM
  · exact Energy.E2_lebesgue (fun _ hp => (le_sup (f := fun p : IP => p.grid.D) hp).trans hM)
  exact Ratio.Y3_finite (fun _ hp => (le_sup (f := fun p : IP => p.grid.D) hp).trans hM)

theorem T_iff_limits : TailCondition ↔
    ∃ l ≤ (11:ℝ)/250,
      Tendsto (fun M => Energy.Jreal M (E1 (10^7))) atTop (𝓝 l) ∧
      Tendsto (fun M => Ratio.Y3 M (Ratio.native (10^7))) atTop (𝓝 l) := by
  rw [Ratio.T_iff_ratio,Ratio.RatioCondition,cutoff_iff_limit (Ratio.Y3_mono _)]
  simp only [E2_Y3,and_self]

end AC
