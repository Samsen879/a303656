module

public import A303656lean.Marginal
public import Mathlib.MeasureTheory.Measure.Support

/-! The pointwise support statement in A2. The identification of the limiting zero set on the support is separate. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

def K : Set Zhat := rho.support

theorem K_eq_range : K = Set.range output := by
  have hc := (isCompact_range continuous_output).isClosed
  apply Set.Subset.antisymm
  · apply Measure.support_subset_of_isClosed hc
    change rho (Set.range output)ᶜ = 0
    rw [rho,Measure.map_apply continuous_output.measurable hc.isOpen_compl.measurableSet]
    simp
  rintro x ⟨z,rfl⟩
  rw [K,Measure.support_eq_forall_isOpen]
  intro U hx ho
  rw [rho,Measure.map_apply continuous_output.measurable ho.measurableSet]
  exact (ho.preimage continuous_output).measure_pos inputs ⟨z,hx⟩

theorem proj_eq_of_dvd {x y : Zhat} {d q : ℕ+} (h : d.val ∣ q.val)
    (he : proj q x = proj q y) : proj d x = proj d y := by
  exact (x.property d q h).symm.trans ((congrArg (Grid.red h) he).trans (y.property d q h))

theorem tendsto_of_fac {x : Zhat} {u : ℕ → Zhat} (h : ∀ j, proj (fac j) (u j) = proj (fac j) x) :
    Tendsto u atTop (𝓝 x) := by
  apply tendsto_subtype_rng.mpr
  refine tendsto_pi_nhds.mpr fun q => ?_
  apply tendsto_const_nhds.congr'
  filter_upwards [eventually_ge_atTop q.val] with j hj
  exact (proj_eq_of_dvd (d := q) (q := fac j) (Nat.dvd_factorial q.property hj) (h j)).symm

theorem cylinder_nhds {x : Zhat} {U : Set Zhat} (h : U ∈ 𝓝 x) :
    ∃ j, cylinder (fac j) (proj (fac j) x) ⊆ U := by
  by_contra! hn
  have hx (j : ℕ) : ∃ y : Zhat, proj (fac j) y = proj (fac j) x ∧ y ∉ U := by
    obtain ⟨y,hy,hu⟩ := Set.not_subset.mp (hn j)
    exact ⟨y,hy,hu⟩
  choose u hu hv using hx
  obtain ⟨j,hj⟩ := (tendsto_of_fac hu).eventually h |>.exists
  exact hv j hj

theorem support_finite : finiteZeros = Kᶜ := by
  ext x
  constructor
  · intro hx hk
    obtain ⟨q,hq⟩ := Set.mem_iUnion.mp hx
    have hm := (Measure.mem_support_iff_forall (μ := rho) x).mp hk
      (cylinder q (proj q x)) ((cylinder_open q _).mem_nhds rfl)
    exact hm.ne' ((finite_zero_iff q x).mp hq)
  intro hx
  obtain ⟨U,hU,hz⟩ := Measure.notMem_support_iff_exists.mp hx
  obtain ⟨j,hj⟩ := cylinder_nhds hU
  exact Set.mem_iUnion.mpr ⟨fac j,(finite_zero_iff _ _).mpr (measure_mono_null hj hz)⟩

theorem LP_iff_full : Local.LP ↔ K = Set.univ := by
  rw [LP_iff_empty,support_finite]
  simp

theorem LP_iff_surjective : Local.LP ↔ Function.Surjective output := by
  rw [LP_iff_full,K_eq_range,Set.range_eq_univ]

theorem off_support_zero : Kᶜ ⊆ zeroSet := by
  rw [← support_finite]
  exact finite_zero_limit

theorem zeroLaw_on_K : ZeroLaw ↔ H (zeroSet ∩ K) = 0 := by
  rw [zeroLaw_iff,support_finite,Set.sdiff_eq,compl_compl]

end AC.Limit
