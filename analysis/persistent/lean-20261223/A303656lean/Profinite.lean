module

public import A303656lean.SecondBound
public import A303656lean.Martingale
public import A303656lean.OutputDensity

/-! Unconditional profinite L² theorem. A2's remaining assertion is equivalence on the support. Lane V still requires the arithmetic approximation for the full integer weight. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open scoped MeasureTheory

theorem convergence : Convergence := by
  exact convergence_of_bound Quad.bounded

theorem A2_density :
    rho = H.withDensity (fun x => ENNReal.ofReal (density x)) ∧
    MemLp density 2 H ∧ (∀ x, 0 ≤ density x) ∧ (∫ x, density x ∂H) = 1 := by
  exact ⟨rho_withDensity convergence,density_L2 convergence,density_nonneg,density_mean convergence⟩

theorem A2_projection (q : ℕ+) :
    H[density | classes q] =ᵐ[H] (fun x => finite q x / Real.pi) := by
  symm
  apply ae_eq_condExp_of_forall_setIntegral_eq (classes_le q)
    ((density_L2 convergence).integrable (by norm_num))
  · exact fun _ _ _ => ((continuous_int (finite_continuous q)).div_const Real.pi).integrableOn
  · intro s hs _
    unfold density
    rw [integral_div,integral_div,finite_setIntegral (d := q) (dvd_refl q.val) hs,
      limit_setIntegral convergence hs]
  exact ((class_measurable q).measurable.div_const Real.pi).stronglyMeasurable.aestronglyMeasurable

theorem A2_iff_support : A2 ↔ H.restrict K ≪ rho := by
  rw [A2,and_iff_right convergence,support_ac_iff convergence]

theorem A2_iff_zero_on_support : A2 ↔ H (zeroSet ∩ K) = 0 := by
  rw [A2,and_iff_right convergence,zeroLaw_on_K]

theorem Aloc : rho ≪ H ∧ (POS ↔ H ≪ rho) := by
  constructor
  · rw [A2_density.1]
    exact withDensity_absolutelyContinuous _ _
  rw [POS_iff]
  constructor
  · intro hz s hs
    have ht := (rho_zero convergence s).mp hs
    refine measure_mono_null ?_ (measure_union_null ht hz)
    exact fun x hx => or_iff_not_imp_right.mpr fun h => ⟨h,hx⟩
  intro h
  exact h ((rho_zero convergence zeroSet).mpr (by simp))

theorem C_eq : Tendsto moment atTop (𝓝 C) ∧
    ∀ q, energy q = C - second q := by
  exact ⟨second_limit convergence,energy_eq convergence⟩

theorem I3_iff : I3 ↔ ∀ q : ℕ+,
    Tendsto (empirical (squareErr q)) atTop (𝓝 (C - second q)) := by
  unfold I3
  simp_rw [C_eq.2]

theorem V_from_I3 (h : I3) : V := by
  exact V_of_bound Quad.bounded h

theorem checked_chain (hz : H (zeroSet ∩ K) = 0) (h : I3) (n : NoCover) : DensityZero := by
  exact chain_I3 (A2_iff_zero_on_support.mpr hz) h n

theorem tail_density (hz : H (zeroSet ∩ K) = 0) (h : I3)
    (old : OldCertificate) (tail : TailCondition) : DensityZero := by
  exact checked_chain hz h (tail_implies_N old tail)

end AC.Limit
