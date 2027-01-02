module

public import A303656lean.UnconditionalA2
public import A303656lean.DensityZero

/-! Final versions after discharging the smooth-order input.
The variants in the DensityZero module using the full (PS) estimate
are retained separately. -/

@[expose] public noncomputable section

namespace AC

theorem density_zero_of_uniform {A : ℝ} (ha : 0 < A) (hu : Corr.uniform A)
    (hl : Local.LP) : Limit.DensityZero := by
  exact Limit.V_density
    (Limit.V_by_moments Limit.first_W (Limit.second_of_uniform ha hu))
    (Tail.POS_iff_LP_unconditional.mpr hl)

theorem density_zero_of_LP (hc : Corr.Chamizo2022) (hl : Local.LP) :
    Limit.DensityZero := by
  obtain ⟨A,ha,hu⟩ := Corr.specialize hc
  exact density_zero_of_uniform ha hu hl

theorem density_zero_of_NoCover (hc : Corr.Chamizo2022) (hn : NoCover) :
    Limit.DensityZero := by
  exact density_zero_of_LP hc (Local.N_implies_LP hn)

theorem density_zero (hc : Corr.Chamizo2022) (old : OldCertificate)
    (tail : TailCondition) : Limit.DensityZero := by
  exact density_zero_of_NoCover hc (tail_implies_N old tail)

end AC
