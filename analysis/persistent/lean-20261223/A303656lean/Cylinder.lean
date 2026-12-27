module

public import A303656lean.Limit
public import Mathlib.MeasureTheory.Integral.Bochner.Set

/-! The profinite Haar average of a finite profile is its actual uniform finite mean. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Function Finset

theorem cylinder_eq (q : ℕ+) (a b : ZMod q.val) : H (cylinder q a) = H (cylinder q b) := by
  obtain ⟨g,hg⟩ := proj_surjective q (b - a)
  have h : (fun x => g+x) ⁻¹' cylinder q b = cylinder q a := by
    ext x
    change proj q (g+x) = b ↔ proj q x = a
    rw [map_add,hg,← eq_sub_iff_add_eq',sub_sub_cancel]
  exact h ▸ measure_preimage_add H g (cylinder q b)

theorem cylinder_mass (q : ℕ+) (a : ZMod q.val) : H.real (cylinder q a) = 1/q.val := by
  have hd : Pairwise (Disjoint on cylinder q) := by
    intro x y hn
    exact Set.disjoint_left.mpr fun _ hx hy => hn (Eq.trans (Eq.symm hx) hy)
  have hu : (⋃ b, cylinder q b) = Set.univ :=
    Set.eq_univ_of_forall fun x => Set.mem_iUnion.mpr ⟨proj q x,rfl⟩
  have e := measureReal_iUnion_fintype (μ := H) hd (fun i => (cylinder_open q i).measurableSet)
  have hc (b : ZMod q.val) : H.real (cylinder q b) = H.real (cylinder q a) := by
    rw [measureReal_def,cylinder_eq q b a,measureReal_def]
  rw [hu,probReal_univ,sum_congr rfl (fun i _ => hc i),sum_const,card_univ,ZMod.card,
    nsmul_eq_mul] at e
  exact (eq_div_iff (Nat.cast_ne_zero.mpr q.property.ne')).mpr ((mul_comm ..).trans e.symm)

theorem proj_integral (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, g (proj q x) ∂H) = avg g := by
  let t (a : ZMod q.val) := (cylinder q a).indicator (fun _ => g a)
  have h (x : Zhat) : g (proj q x) = ∑ a, t a x := by
    rw [sum_eq_single (proj q x)]
    · exact (Set.indicator_of_mem (show x ∈ cylinder q (proj q x) from rfl)
        (fun _ => g (proj q x))).symm
    · exact fun a _ hn => Set.indicator_of_notMem (show x ∉ cylinder q a from Ne.symm hn) (fun _ => g a)
    exact fun hn => (hn (mem_univ _)).elim
  have ht (a : ZMod q.val) : Integrable (t a) H :=
    (integrable_const _).indicator (cylinder_open q a).measurableSet
  have hi (a : ZMod q.val) : (∫ x, t a x ∂H) = g a / q.val := by
    dsimp only [t]
    rw [integral_indicator_const _ (cylinder_open q a).measurableSet,
      cylinder_mass,smul_eq_mul]
    ring
  simp_rw [h]
  rw [integral_finsetSum univ (fun a _ => ht a)]
  simp_rw [hi]
  rw [← sum_div_by,avg,ZMod.card]

end AC.Limit
