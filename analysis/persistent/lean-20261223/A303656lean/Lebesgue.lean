module

public import A303656lean.Energy
public import Mathlib.MeasureTheory.Integral.Bochner.Set
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

/-! ENERGY (E2). Identify each finite step sum with the Lebesgue integral
on [0,∞). Integrability is verified before integrating the finite expansion. -/

@[expose] public noncomputable section

namespace AC

open Finset MeasureTheory
open scoped Classical

theorem interval_price (t w : ℝ) (ht : 0 ≤ t) :
    IntegrableOn (fun z => w * bit (z ≤ t)) (Set.Ici (0 : ℝ)) ∧
    (∫ z in Set.Ici (0 : ℝ), w * bit (z ≤ t)) = w * t := by
  have he : (fun z : ℝ => w * bit (z ≤ t)) = (Set.Iic t).indicator (fun _ => w) := by
    ext z
    by_cases h : z ≤ t <;> simp [Set.indicator,bit,h]
  rw [he]
  constructor
  · rw [IntegrableOn,integrable_indicator_iff measurableSet_Iic]
    refine integrableOn_const ?_
    rw [Measure.restrict_apply measurableSet_Iic,Set.Iic_inter_Ici]
    finiteness
  rw [setIntegral_indicator measurableSet_Iic,Set.Ici_inter_Iic,setIntegral_const,
    Real.volume_real_Icc_of_le ht,sub_zero,smul_eq_mul,mul_comm]

theorem stair_lebesgue {ι : Type*} (S : Finset ι) (a w : ι → ℝ)
    (ha : ∀ i ∈ S, 0 ≤ a i) :
    let g := fun z => (∑ i ∈ S, w i * bit (z ≤ a i))^2
    IntegrableOn g (Set.Ici 0) ∧
    (∫ z in Set.Ici (0 : ℝ), g z) = stepIntegral (S.image a) g := by
  dsimp only
  let t (i j : ι) := min (a i) (a j)
  let f (i j : ι) (z : ℝ) := (w i * w j) * bit (z ≤ t i j)
  have he (z : ℝ) : (∑ i ∈ S, w i * bit (z ≤ a i))^2 =
      ∑ i ∈ S, ∑ j ∈ S, f i j z := by
    simp only [sq,sum_mul,mul_sum]
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by
      dsimp only [f,t]
      rw [le_min_iff,bit_and]
      ring
  have hp (i) (hi : i ∈ S) (j) (hj : j ∈ S) : 0 ≤ t i j := le_min (ha i hi) (ha j hj)
  have hi (i) (hi : i ∈ S) (j) (hj : j ∈ S) :
      Integrable (f i j) (volume.restrict (Set.Ici 0)) :=
    (interval_price _ _ (hp i hi j hj)).1
  have hs (i) (h : i ∈ S) := integrable_finsetSum S (hi i h)
  rw [stair_square S a w ha]
  simp_rw [he]
  refine ⟨integrable_finsetSum S hs,?_⟩
  rw [integral_finsetSum S hs]
  apply sum_congr rfl
  intro i h
  rw [integral_finsetSum S (hi i h)]
  exact sum_congr rfl fun j hj => (interval_price _ _ (hp i h j hj)).2

namespace Energy

theorem U_integral (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :
    IntegrableOn (fun z => (U S c k d e a b f z)^2) (Set.Ici 0) ∧
    (∫ z in Set.Ici (0 : ℝ), (U S c k d e a b f z)^2) = integral S c k d e a b f := by
  simp only [U_eq,integral]
  exact stair_lebesgue S (fun A => height A d e) (fun A => cost A c k d e a b f)
    (fun A _ => height_nonneg A d e)

def Jreal (M : ℕ) (c : Grid → ℝ) :=
  ∑ k ∈ heads M, κ (schedC k) * sum5 M (fun d e a b f => coeff d e a b f *
    ∫ z in Set.Ici (0 : ℝ), (U (row (cells M) k) c k d e a b f z)^2)

theorem Jreal_eq (M : ℕ) (c : Grid → ℝ) : Jreal M c = J M c := by
  simp only [Jreal,J,energyRow,(U_integral _ _ _ _ _ _ _ _).2]

theorem E2_lebesgue {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    Jreal M (multiplicity V) = tailBill V := by
  rw [Jreal_eq,E2_finite hv]

theorem T_iff_integral : TailCondition ↔
    ∀ M : ℕ, 1 ≤ M → Jreal M (E1 (10^7)) ≤ 11/250 := by
  simp only [T_iff_equal,EqualCondition,Jreal_eq]

end Energy

end AC
