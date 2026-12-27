module

public import A303656lean.PosLP

/-! Lane V, the closed dyadic window and the natural-density consequence. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Finset

theorem window_bounded (S : ℕ → Prop) :
    IsBoundedUnder (· ≤ ·) atTop (windowOn S) := by
  apply isBoundedUnder_of_eventually_le (a := 2)
  filter_upwards [eventually_ge_atTop 1] with X hX
  have h : countOn S (Icc X (2*X)) ≤ 2*X := by
    refine le_trans (card_filter_le _ _) ?_
    rw [Nat.card_Icc]
    omega
  rw [windowOn,div_le_iff₀ (by positivity : 0 < (X:ℝ))]
  exact_mod_cast h

theorem window_step (S : ℕ → Prop) (N : ℕ) :
    countOn S (Icc 1 N) ≤ countOn S (Icc 1 (N/2)) +
      countOn S (Icc ((N+1)/2) (2*((N+1)/2))) := by
  refine le_trans (card_le_card ?_) (card_union_le _ _)
  intro x hx
  simp only [mem_filter,mem_Icc,mem_union] at hx ⊢
  rcases hx with ⟨⟨h₁,h₂⟩,h₃⟩
  by_cases h : x ≤ N/2
  · exact Or.inl ⟨⟨h₁,h⟩,h₃⟩
  exact Or.inr ⟨⟨by omega,by omega⟩,h₃⟩

theorem prefix_bound (S : ℕ → Prop) {ε : ℝ} (hε : 0 < ε) {M : ℕ}
    (h : ∀ X ≥ M, windowOn S X < ε) (N : ℕ) :
    (countOn S (Icc 1 N) : ℝ) ≤ 2*M + ε*N := by
  induction N using Nat.strong_induction_on with
  | ind N ih =>
    by_cases hn : N ≤ 2*M
    · have hb : countOn S (Icc 1 N) ≤ 2*M := by
        refine le_trans (card_filter_le _ _) ?_
        rw [Nat.card_Icc]
        omega
      exact le_trans (by exact_mod_cast hb : (countOn S (Icc 1 N):ℝ) ≤ 2*M)
        (le_add_of_nonneg_right (by positivity))
    let X := (N+1)/2
    have hx : M ≤ X := by dsimp only [X]; omega
    have hp : 0 < X := by dsimp only [X]; omega
    have hw := (div_lt_iff₀ (Nat.cast_pos (α := ℝ) |>.mpr hp)).mp (h X hx)
    have ha := ih (N/2) (by omega)
    have he : N = N/2+X := by dsimp only [X]; omega
    have he' : (N:ℝ) = ((N/2:ℕ):ℝ)+X := by exact_mod_cast he
    have hc : (countOn S (Icc 1 N):ℝ) ≤ (countOn S (Icc 1 (N/2)):ℝ) +
        (countOn S (Icc X (2*X)):ℝ) := by exact_mod_cast window_step S N
    exact (hc.trans (add_le_add ha hw.le)).trans_eq (by rw [he']; ring)

theorem density_of_windows (S : ℕ → Prop) (h : limsup (windowOn S) atTop ≤ 0) :
    Tendsto (rateOn S) atTop (𝓝 0) := by
  rw [Metric.tendsto_atTop]
  intro ε hε
  have hp := half_pos hε
  obtain ⟨M,hm⟩ := eventually_atTop.mp
    (eventually_lt_of_limsup_lt (h.trans_lt hp) (window_bounded S))
  obtain ⟨B,hB⟩ := exists_nat_gt (2*(M:ℝ)/(ε/2))
  refine ⟨B+1,fun N hN => ?_⟩
  have hn : 0 < N := by omega
  have hu := (div_lt_iff₀ hp).mp
    (hB.trans_le (Nat.cast_le.mpr (by omega : B ≤ N)))
  rw [Real.dist_eq,sub_zero,rateOn,abs_of_nonneg (by positivity),
    div_lt_iff₀ (Nat.cast_pos.mpr hn)]
  exact (prefix_bound S hp hm N).trans_lt (by linarith)

theorem V_density (v : V) (h : POS) : DensityZero := by
  unfold V at v
  rw [measureReal_def,POS_iff.mp h,ENNReal.toReal_zero] at v
  exact density_of_windows IntCRT.exceptional v

theorem chain (a : ZeroLaw) (v : V) (n : NoCover) : DensityZero := by
  exact V_density v ((POS_iff_LP a).mpr (Local.N_implies_LP n))

end AC.Limit
