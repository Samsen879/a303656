module

public import A303656lean.OutputSupport
public import A303656lean.Transfer

/-! Finite conditional expectations tested against every function on a coarser quotient. The norm here is for f, of mass π. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Local Grid Finset

theorem integral_projection (μ : Measure Zhat) [IsFiniteMeasure μ]
    (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, g (proj q x) ∂μ) = ∑ a, μ.real (cylinder q a) * g a := by
  let b (a : ZMod q.val) := (cylinder q a).indicator (fun _ => g a)
  have he (x : Zhat) : g (proj q x) = ∑ a, b a x := by
    rw [sum_eq_single (proj q x)]
    · exact (Set.indicator_of_mem (show x ∈ cylinder q (proj q x) from rfl)
        (fun _ => g (proj q x))).symm
    · exact fun a _ ha => Set.indicator_of_notMem
        (show x ∉ cylinder q a from Ne.symm ha) (fun _ => g a)
    exact fun h => (h (mem_univ _)).elim
  have hi (a : ZMod q.val) : Integrable (b a) μ :=
    (integrable_const _).indicator (cylinder_open q a).measurableSet
  simp_rw [he]
  rw [integral_finsetSum univ (fun a _ => hi a)]
  exact sum_congr rfl fun a _ => integral_indicator_const _ (cylinder_open q a).measurableSet

theorem test_eq (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, finite q x * g (proj q x) ∂H) =
      Real.pi * ∫ x, g (proj q x) ∂rho := by
  have hp : (q.val:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr q.property.ne'
  refine (integral_projection H q (fun a => f q.val a.val * g a)).trans ?_
  rw [integral_projection rho q g,mul_sum]
  apply sum_congr rfl
  intro i _
  rw [f,rho_cylinder,cylinder_mass]
  field_simp

theorem test_dvd {d q : ℕ+} (hd : d.val ∣ q.val) (g : ZMod d.val → ℝ) :
    (∫ x, finite q x * g (proj d x) ∂H) = Real.pi * ∫ x, g (proj d x) ∂rho := by
  have he (x : Zhat) : red hd (proj q x) = proj d x := x.property d q hd
  have h := test_eq q (fun a => g (red hd a))
  simp only [he] at h
  exact h

theorem finite_mean (q : ℕ+) : (∫ x, finite q x ∂H) = Real.pi := by
  simpa using test_eq q (fun _ => 1)

def second (q : ℕ+) := ∫ x, (finite q x)^2 ∂H

theorem mixed {d q : ℕ+} (hd : d.val ∣ q.val) :
    (∫ x, finite q x * finite d x ∂H) = second d := by
  have he := (test_dvd hd (residue d)).trans (test_eq d (residue d)).symm
  unfold second
  simp_rw [sq]
  exact he

theorem continuous_int {g : Zhat → ℝ} (hg : Continuous g) : Integrable g H :=
  hg.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem difference {d q : ℕ+} (hd : d.val ∣ q.val) :
    (∫ x, (finite q x - finite d x)^2 ∂H) = second q - second d := by
  have hc := finite_continuous q
  have hd' := finite_continuous d
  have hu : Integrable (fun x => (finite q x)^2) H := continuous_int (hc.pow 2)
  have hv : Integrable (fun x => (finite d x)^2) H := continuous_int (hd'.pow 2)
  have hw : Integrable (fun x => 2 * (finite q x * finite d x)) H :=
    continuous_int (continuous_const.mul (hc.mul hd'))
  simp_rw [sub_sq,mul_assoc]
  have hu' : Integrable (fun x => (finite q x)^2 - 2 * (finite q x * finite d x)) H := hu.sub hw
  rw [integral_add hu' hv,integral_sub hu hw,integral_const_mul,mixed hd]
  unfold second
  ring

theorem second_mono {d q : ℕ+} (hd : d.val ∣ q.val) : second d ≤ second q := by
  rw [← sub_nonneg,← difference hd]
  exact integral_nonneg fun _ => sq_nonneg _

end AC.Limit
