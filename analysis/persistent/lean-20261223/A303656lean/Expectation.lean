module

public import A303656lean.QuotientSets
public import Mathlib.Probability.Process.Adapted

/-! The finite and limiting conditional expectations relative to the actual residue-class σ-algebras. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open scoped MeasureTheory

theorem cond_finite {d q : ℕ+} (hd : d.val ∣ q.val) :
    H[finite q | classes d] =ᵐ[H] finite d := by
  symm
  apply ae_eq_condExp_of_forall_setIntegral_eq (classes_le d) (continuous_int (finite_continuous q))
  · exact fun _ _ _ => (continuous_int (finite_continuous d)).integrableOn
  · intro s hs _
    rw [finite_setIntegral (d := d) (dvd_refl d.val) hs,finite_setIntegral hd hs]
  exact (class_measurable d).aestronglyMeasurable

theorem cond_limit (h : Convergence) (q : ℕ+) :
    H[limit | classes q] =ᵐ[H] finite q := by
  symm
  apply ae_eq_condExp_of_forall_setIntegral_eq (classes_le q) (h.1.integrable (by norm_num))
  · exact fun _ _ _ => (continuous_int (finite_continuous q)).integrableOn
  · intro s hs _
    rw [finite_setIntegral (d := q) (dvd_refl q.val) hs,limit_setIntegral h hs]
  exact (class_measurable q).aestronglyMeasurable

def levels : Filtration ℕ (inferInstance : MeasurableSpace Zhat) where
  seq j := classes (fac j)
  mono' := fun _ _ h => classes_mono (Nat.factorial_dvd_factorial h)
  le' := fun _ => classes_le _

theorem along_adapted : StronglyAdapted levels along := fun i => class_measurable (fac i)

theorem along_cond {i j : ℕ} (h : i ≤ j) : H[along j | levels i] =ᵐ[H] along i :=
  cond_finite (d := fac i) (q := fac j) (Nat.factorial_dvd_factorial h)

def residueEvents : Set (Set Zhat) := {s | ∃ q, MeasurableSet[classes q] s}

theorem all_event : Set.univ ∈ residueEvents :=
  ⟨1,MeasurableSet.univ⟩

theorem residue_pi : IsPiSystem residueEvents := by
  rintro s ⟨d,hs⟩ t ⟨q,ht⟩ _
  have hd : d.val ∣ (d*q).val := dvd_mul_right _ _
  have hq : q.val ∣ (d*q).val := dvd_mul_left _ _
  exact ⟨d*q,(classes_mono hd s hs).inter (classes_mono hq t ht)⟩

theorem residue_Borel :
    (inferInstance : MeasurableSpace Zhat) = MeasurableSpace.generateFrom residueEvents := by
  apply le_antisymm
  · refine (BorelSpace.measurable_eq (X := Zhat)).le.trans ?_
    apply MeasurableSpace.generateFrom_le
    intro U hU
    let B (n : ℕ) := {x | cylinder (fac n) (proj (fac n) x) ⊆ U}
    have hB (n : ℕ) : B n ∈ residueEvents :=
      ⟨fac n,(classes_iff _ _).mpr ⟨{a | cylinder (fac n) a ⊆ U},rfl⟩⟩
    have he : U = ⋃ n, B n := by
      ext x
      rw [Set.mem_iUnion]
      exact ⟨fun hx => cylinder_nhds ((show IsOpen U from hU).mem_nhds hx),
        fun ⟨_,h⟩ => h rfl⟩
    rw [he]
    exact MeasurableSet.iUnion (fun n => MeasurableSpace.measurableSet_generateFrom (hB n))
  exact MeasurableSpace.generateFrom_le (by rintro s ⟨q,hs⟩; exact classes_le q _ hs)

end AC.Limit
