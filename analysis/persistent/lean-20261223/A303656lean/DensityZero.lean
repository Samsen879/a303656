module

public import A303656lean.LemmaEight
public import A303656lean.WindowSecond

/-! Assembly for A303656. The statements use the original full sequence,
the original positivity and finite-panel conditions, and integer prefix
density. The two analytic references are explicit Prop arguments. -/

@[expose] public noncomputable section

namespace AC.Limit

open Filter MeasureTheory

theorem I4a_of_Chamizo (hc : Corr.Chamizo2022) (q : ℕ+) {τ : ℝ} (ht : 0 < τ) :
    limsup window atTop ≤ H.real (small q τ) + (C - second q) / τ^2 := by
  exact I4a_difference Quad.bounded (I3_of_Chamizo hc) q ht

theorem density_zero_of_LP (hp : Tail.PS02) (hc : Corr.Chamizo2022)
    (hl : Local.LP) : DensityZero := by
  exact V_density (V_of_Chamizo hc) ((Tail.POS_iff_LP_of_PS02 hp).mpr hl)

theorem density_zero_of_NoCover (hp : Tail.PS02) (hc : Corr.Chamizo2022)
    (hn : NoCover) : DensityZero := by
  exact density_zero_of_LP hp hc (Local.N_implies_LP hn)

theorem density_zero (hp : Tail.PS02) (hc : Corr.Chamizo2022)
    (old : OldCertificate) (tail : TailCondition) : DensityZero := by
  exact density_zero_of_NoCover hp hc (tail_implies_N old tail)

end AC.Limit
