module

public import A303656lean.TestTail

/-! A2 from the arithmetic estimate (11) at base 5. Exhaust each
complete prime coordinate by its prime powers in the factorials. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Finset
open Grid (red)

open Limit Precision Quad Romanoff
open scoped Classical

open MeasureTheory Filter Topology
open scoped MeasureTheory

variable {c : ℝ} {n : ℕ}

theorem conditional_upper (q : ℕ+)
    {f g : Zhat → ℝ} (hf : Integrable f H) (hg : Integrable g H)
    (hm : StronglyMeasurable[classes q] g)
    (ht : ∀ t, MeasurableSet[classes q] t → (∫ x in t, f x ∂H) ≤ (∫ x in t, g x ∂H)) :
    H[f | classes q] ≤ᵐ[H] g := by
  have hs := classes_le q
  have hf' : Integrable H[f | classes q] (H.trim hs) :=
    (integrable_condExp (f := f) (μ := H) (m := classes q)).trim hs stronglyMeasurable_condExp
  apply ae_of_ae_trim hs
  refine ae_le_of_forall_setIntegral_le hf' (hg.trim hs hm) ?_
  intro t h _
  rw [← setIntegral_trim hs stronglyMeasurable_condExp h,← setIntegral_trim hs hm h,
    setIntegral_condExp hs hf h]
  exact ht t h

theorem core_mono (n : ℕ) {i j : ℕ} (h : i ≤ j) :
    (core n i).val ∣ (core n j).val :=
  smooth_dvd_small (core n i).property.ne' (fac j).property.ne' (core_supported n i)
    ((core_dvd n i).trans (Nat.factorial_dvd_factorial h))

def stages (n : ℕ) : Filtration ℕ (inferInstance : MeasurableSpace Zhat) where
  seq j := classes (core n j)
  mono' := fun _ _ h => classes_mono (core_mono n h)
  le' := fun _ => classes_le _

theorem stages_sup (n : ℕ) : (⨆ j, stages n j) = Precision.past n := by
  apply le_antisymm
  · exact iSup_le fun j => classes_sub (core_supported n j)
  apply MeasurableSpace.generateFrom_le
  rintro t ⟨d,hd,ht⟩
  have h := core_cofinal (n := n) hd (le_refl d.val)
  exact ((classes_mono h).trans (le_iSup (fun j => stages n j) d.val)) _ ht

theorem stage_bound (hu : Uniform c) {j : ℕ} (hj : (modulus n).val ≤ j) :
    H[Precision.sq limit | stages n j] ≤ᵐ[H]
      (fun x => 2*c * (Precision.low n x)^2) := by
  have hm := classes_mono (core_cofinal (n := n) (panel_support (primes_prime n)) hj)
  have ha : StronglyMeasurable[stages n j] (Precision.low n) :=
    (class_measurable (modulus n)).mono hm
  have hi : Integrable (fun x => 2*c * (Precision.low n x)^2) H :=
    ((finite_L2 (modulus n)).integrable_sq).const_mul _
  refine conditional_upper (core n j) convergence.1.integrable_sq hi
    (stronglyMeasurable_const.mul (ha.pow 2)) ?_
  intro t ht
  rw [integral_const_mul]
  exact on_event (n := n) hu ⟨core n j,core_supported n j,ht⟩

theorem relative_tail (hu : Uniform c) (n : ℕ) :
    H[Precision.sq limit | Precision.past n] ≤ᵐ[H]
      (fun x => 2*c * (Precision.low n x)^2) := by
  have h := tendsto_ae_condExp (μ := H) (ℱ := stages n) (Precision.sq limit)
  rw [stages_sup] at h
  have he : ∀ᵐ x ∂H, ∀ j, (modulus n).val ≤ j →
      H[Precision.sq limit | stages n j] x ≤ 2*c * (Precision.low n x)^2 := by
    apply ae_all_iff.mpr
    intro j
    by_cases hj : (modulus n).val ≤ j
    · filter_upwards [stage_bound hu hj] with x hx _
      exact hx
    exact Eventually.of_forall fun _ ht => (hj ht).elim
  filter_upwards [h,he] with x hx hy
  exact le_of_tendsto hx ((eventually_ge_atTop _).mono fun j hj => hy j hj)

theorem A2_16 (hu : Uniform c) :
    RelativeBound limit Precision.low (2*c) := by
  intro n
  filter_upwards [relative_tail hu n] with x hx _
  exact hx

theorem uniform_one (hu : Uniform c) : 1 ≤ c := by
  have he : Rough 0 1 := by simp [Rough]
  have h := hu 0 {1} (by simpa using And.intro (one_ne_zero : (1:ℕ) ≠ 0) he)
  have ha : axis 1 5 = 1 := by simp [axis]
  simpa [term,orderTail,ha,largePart] using h

theorem A2_of_T9 (hu : Uniform c) : A2 := by
  exact A2_from_relative ⟨2*c,mul_pos (by norm_num) (zero_lt_one.trans_le (uniform_one hu)),A2_16 hu⟩

theorem equivalence_of_T9 (hu : Uniform c) : (POS ↔ LP) ∧ (LP ↔ K = Set.univ) := by
  exact ⟨POS_iff_LP (A2_of_T9 hu).2,LP_iff_full⟩

theorem density_of_T9 (hu : Uniform c) (hv : I3) (hn : NoCover) : DensityZero := by
  exact chain_I3 (A2_of_T9 hu) hv hn

end AC.Tail
