module

public import A303656lean.Detection
public import A303656lean.PrecisionExample

/-! A nonconstant actual finite profile testing every level of the
relative-moment and detection lemmas. -/

@[expose] public noncomputable section

namespace AC.Small

open Precision Limit Local Finset MeasureTheory
open scoped MeasureTheory

theorem sees5 (n : ℕ) : classes 5 ≤ Precision.past n := by
  apply classes_sub (P := primes n)
  change Nat.primeFactors 5 ⊆ _
  rw [Nat.Prime.primeFactors (by decide)]
  exact singleton_subset_iff.mpr (primes_iff.mpr ⟨by decide,by omega⟩)

theorem relative5 :
    RelativeBound (finite 5) (fun _ => finite 5) 1 ∧
    Inheritance (finite 5) (fun _ => finite 5) 1 ∧
    finite 5 (embed 0) ≠ finite 5 (embed 1) ∧
    (∃ x, 0 < finite 5 x ∧ H[mark (finite 5) | Precision.past 0] x ≥ 1) := by
  have hm (n : ℕ) : StronglyMeasurable[Precision.past n] (finite 5) :=
    (class_measurable 5).mono (sees5 n)
  have hw (n : ℕ) : H[finite 5 | Precision.past n] =ᵐ[H] finite 5 :=
    Filter.EventuallyEq.of_eq (condExp_of_stronglyMeasurable (Precision.past.le n)
      (hm n) (continuous_int (finite_continuous 5)))
  have hr : RelativeBound (finite 5) (fun _ => finite 5) 1 := by
    intro n
    have he : H[Precision.sq (finite 5) | Precision.past n] = Precision.sq (finite 5) :=
      condExp_of_stronglyMeasurable (Precision.past.le n) ((hm n).pow 2) (finite_L2 5).integrable_sq
    rw [he]
    exact Filter.Eventually.of_forall fun x _ => (one_mul _).symm.le
  have hi := inherit_bound (finite_L2 5) (fun _ => f_nonneg ..) (w := fun _ => finite 5)
    hw (fun _ => ⟨5,residue 5,fun _ => rfl⟩) one_pos hr
  have h₀ : finite 5 (embed 0) = Real.pi * (4/5) := by
    have h : finite 5 (embed 0) = f 5 0 := f_congr (by decide)
    rw [h,← stable5.1,stable5.2.1]
  have h₁ : finite 5 (embed 1) = Real.pi * (21/20) := by
    have h : finite 5 (embed 1) = f 5 1 := f_congr (by decide)
    rw [h,← stable5.1,stable5.2.2.1]
  refine ⟨hr,hi,?_,?_⟩
  · rw [h₀,h₁]
    exact fun h => (by norm_num : (4:ℝ)/5 ≠ 21/20) (mul_left_cancel₀ Real.pi_ne_zero h)
  by_contra! h
  refine (cylinder_pos 5 (proj 5 (embed 0))).ne' (measure_mono_null ?_ (ae_iff.mp (hi 0)))
  intro y hy he'
  have hu : finite 5 y = finite 5 (embed 0) := congrArg (residue 5) hy
  have hp : 0 < finite 5 y := by rw [hu,h₀]; positivity
  have hh : 1 ≤ H[mark (finite 5) | Precision.past 0] y := by simpa using he' hp
  exact (h _ hp).not_ge hh

end AC.Small
