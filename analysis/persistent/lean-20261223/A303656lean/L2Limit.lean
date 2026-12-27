module

public import A303656lean.FiniteProjection

/-! The exact second-moment identities for finite approximants and their L² limit, together with the boundedness criterion. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open scoped ENNReal

def moment (j : ℕ) := second (fac j)

def SecondBound := BddAbove (Set.range second)

def ceiling := ⨆ j, moment j

def C := ∫ x, (limit x)^2 ∂H

theorem moment_mono : Monotone moment := by
  intro i j hij
  exact second_mono (d := fac i) (q := fac j) (Nat.factorial_dvd_factorial hij)

theorem bound_iff : SecondBound ↔ BddAbove (Set.range moment) := by
  constructor
  · rintro ⟨b,hb⟩
    exact ⟨b,by rintro _ ⟨n,rfl⟩; exact hb ⟨fac n,rfl⟩⟩
  rintro ⟨b,hb⟩
  refine ⟨b,?_⟩
  rintro _ ⟨q,rfl⟩
  exact (second_mono (d := q) (q := fac q.val) (Nat.dvd_factorial q.property le_rfl)).trans
    (hb ⟨q.val,rfl⟩)

theorem norm_two {f : Zhat → ℝ} (h : MemLp f 2 H) :
    eLpNorm f 2 H = ENNReal.ofReal (Real.sqrt (∫ x, (f x)^2 ∂H)) := by
  rw [integral_sq h,Real.sqrt_sq ENNReal.toReal_nonneg,ENNReal.ofReal_toReal h.eLpNorm_ne_top]

theorem second_limit (h : Convergence) : Tendsto moment atTop (𝓝 C) := by
  have hp := (Lp.tendsto_Lp_iff_tendsto_eLpNorm'' along
    (fun j => finite_L2 (fac j)) limit h.1).mpr h.2.2.2
  have he := hp.norm.pow 2
  simp only [along,Lp.norm_toLp] at he
  rw [C,integral_sq h.1]
  exact he.congr fun j => (integral_sq (finite_L2 (fac j))).symm

theorem bounded_of_convergence (h : Convergence) : SecondBound :=
  bound_iff.mpr (second_limit h).bddAbove_range

theorem energy_eq (h : Convergence) (q : ℕ+) : energy q = C - second q := by
  have hp := (Lp.tendsto_Lp_iff_tendsto_eLpNorm'' along
    (fun j => finite_L2 (fac j)) limit h.1).mpr h.2.2.2
  have hw := (hp.sub_const ((finite_L2 q).toLp (finite q))).norm.pow 2
  simp only [along,← MemLp.toLp_sub,Lp.norm_toLp] at hw
  have he : energy q = (eLpNorm (limit - finite q) 2 H).toReal^2 :=
    integral_sq (h.1.sub (finite_L2 q))
  rw [he]
  refine tendsto_nhds_unique hw (((second_limit h).sub_const (second q)).congr' ?_)
  filter_upwards [eventually_ge_atTop q.val] with j hj
  exact (difference (d := q) (q := fac j) (Nat.dvd_factorial q.property hj)).symm.trans
    (integral_sq ((finite_L2 (fac j)).sub (finite_L2 q)))

theorem lp_bound (b : SecondBound) :
    (⨆ j, eLpNorm (along j) 2 H) < ∞ := by
  have hb := bound_iff.mp b
  refine lt_of_le_of_lt (b := ENNReal.ofReal (Real.sqrt ceiling)) (iSup_le fun j => ?_)
    ENNReal.ofReal_lt_top
  change eLpNorm (finite (fac j)) 2 H ≤ _
  rw [norm_two (finite_L2 (fac j))]
  exact ENNReal.ofReal_le_ofReal (Real.sqrt_le_sqrt (le_ciSup hb j))

theorem dist_bound (b : SecondBound) (hl : MemLp limit 2 H)
    (ha : ∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x))) (i : ℕ) :
    eLpNorm (along i - limit) 2 H ≤ ENNReal.ofReal (Real.sqrt (ceiling - moment i)) := by
  let u := fun j => along j - along i
  have hm (j : ℕ) : MemLp (u j) 2 H := (finite_L2 (fac j)).sub (finite_L2 (fac i))
  rw [eLpNorm_sub_comm]
  apply Lp.eLpNorm_le_of_ae_tendsto (f := u) (u := atTop) _
    (fun j => (hm j).aestronglyMeasurable) (hl.sub (finite_L2 (fac i))).aestronglyMeasurable
  · filter_upwards [ha] with x hx
    exact hx.sub_const _
  filter_upwards [eventually_ge_atTop i] with j hj
  rw [norm_two (hm j)]
  apply ENNReal.ofReal_le_ofReal
  apply Real.sqrt_le_sqrt
  exact (difference (d := fac i) (q := fac j) (Nat.factorial_dvd_factorial hj)).trans_le
    (sub_le_sub (le_ciSup (bound_iff.mp b) j) le_rfl)

theorem convergence_from_ae (b : SecondBound) (hl : MemLp limit 2 H)
    (ha : ∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x))) : Convergence := by
  have ht : Tendsto moment atTop (𝓝 ceiling) := tendsto_atTop_ciSup moment_mono (bound_iff.mp b)
  have hp := ENNReal.tendsto_ofReal (ht.const_sub ceiling).sqrt
  rw [sub_self,Real.sqrt_zero,ENNReal.ofReal_zero] at hp
  have he : Tendsto (fun i => eLpNorm (along i - limit) 2 H) atTop (𝓝 0) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hp (fun _ => bot_le)
      (dist_bound b hl ha)
  refine ⟨hl,?_,ha,he⟩
  have hv : Tendsto (fun i => eLpNorm (along i - limit) 1 H) atTop (𝓝 0) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds he (fun _ => bot_le)
      (fun _ => eLpNorm_le_eLpNorm_of_exponent_le (by norm_num))
  have hi (i : ℕ) : Integrable (along i) H := continuous_int (finite_continuous (fac i))
  refine tendsto_nhds_unique (tendsto_integral_of_L1' limit (Eventually.of_forall hi) hv) ?_
  exact tendsto_const_nhds.congr fun i => (finite_mean (fac i)).symm

end AC.Limit
