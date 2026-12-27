module

public import A303656lean.Limit

/-! The finite zero cylinders are open and nonempty whenever a finite zero exists. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

theorem limit_nonneg (x : Zhat) : 0 ≤ limit x := le_max_left _ _

theorem limit_agrees {x : Zhat} {l : ℝ}
    (h : Tendsto (fun j => along j x) atTop (𝓝 l)) : limit x = l := by
  have hl : 0 ≤ l := ge_of_tendsto h (Eventually.of_forall fun _ => Local.f_nonneg ..)
  rw [limit,h.limUnder_eq,max_eq_right hl]

theorem POS_iff : POS ↔ H zeroSet = 0 := by
  have he : {x | ¬0 < limit x} = zeroSet := by
    ext x
    exact ⟨fun h => le_antisymm (not_lt.mp h) (limit_nonneg x),
      fun h => not_lt.mpr (le_of_eq h)⟩
  rw [POS,ae_iff,he]

theorem cylinder_zero {q : ℕ+} {a : ZMod q.val} (hz : Local.f q.val a.val = 0) :
    cylinder q a ⊆ finiteZeros := by
  intro x hx
  refine Set.mem_iUnion.mpr ⟨q,?_⟩
  change proj q x = a at hx
  change Local.f q.val (proj q x).val = 0
  rw [hx,hz]

theorem LP_iff_empty : Local.LP ↔ finiteZeros = ∅ := by
  constructor
  · intro h
    apply Set.eq_empty_iff_forall_notMem.mpr
    intro x hx
    obtain ⟨q,hq⟩ := Set.mem_iUnion.mp hx
    exact (h q.val q.property (proj q x)).ne' hq
  intro h n hn a
  apply lt_of_le_of_ne (Local.f_nonneg ..)
  intro he
  let q : ℕ+ := ⟨n,hn⟩
  obtain ⟨x,hx⟩ := proj_surjective q a
  have hu := cylinder_zero (q := q) (a := a) he.symm hx
  rw [h] at hu
  exact hu

theorem LP_iff_null : Local.LP ↔ H finiteZeros = 0 := by
  refine ⟨fun h => by rw [LP_iff_empty.mp h,measure_empty],?_⟩
  intro h n hn a
  apply lt_of_le_of_ne (Local.f_nonneg ..)
  intro he
  let q : ℕ+ := ⟨n,hn⟩
  exact ((cylinder_pos q a).trans_le (measure_mono
    (cylinder_zero (q := q) (a := a) he.symm))).ne' h

theorem POS_iff_LP (h : ZeroLaw) : POS ↔ Local.LP := by
  rw [POS_iff,LP_iff_null,measure_congr h]

end AC.Limit
