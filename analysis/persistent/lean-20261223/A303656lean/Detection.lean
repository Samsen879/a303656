module

public import A303656lean.Relative

/-! A2 Theorems 11 and 12 after the relative second-moment input.
The constant is independent of the prime cutoff. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Finset

open Limit MeasureTheory Filter Topology
open scoped MeasureTheory

variable {g : Zhat → ℝ} {w : ℕ → Zhat → ℝ} {c : ℝ}

/-- A2 (16) in conditional expectation form, restricted to positive means. -/
def RelativeBound (g : Zhat → ℝ) (w : ℕ → Zhat → ℝ) (c : ℝ) : Prop :=
  ∀ n, ∀ᵐ x ∂H, 0 < w n x → H[sq g | past n] x ≤ c * (w n x)^2

/-- A2 (17) with the same normalization of the positive set. -/
def Inheritance (g : Zhat → ℝ) (w : ℕ → Zhat → ℝ) (c : ℝ) : Prop :=
  ∀ n, ∀ᵐ x ∂H, 0 < w n x → c⁻¹ ≤ H[mark g | past n] x

theorem inherit_bound (hg : MemLp g 2 H) (hn : ∀ x, 0 ≤ g x)
    (hw : ∀ n, H[g | past n] =ᵐ[H] w n)
    (hv : ∀ n, ∃ q : ℕ+, ∃ a : ZMod q.val → ℝ, ∀ x, w n x = a (proj q x))
    (hc : 0 < c) (h : RelativeBound g w c) : Inheritance g w c := by
  intro n
  obtain ⟨q,a,ha⟩ := hv n
  have he : ∀ᵐ x ∂H, ∀ i : ZMod q.val, 2*(c*a i) * H[g | past n] x ≤
      H[sq g | past n] x + (c*a i)^2 * H[mark g | past n] x :=
    ae_all_iff.mpr fun i => tangent hg hn _ n
  filter_upwards [he,hw n,h n] with x hx hx' ht
  intro hp
  have hu := hx (proj q x)
  rw [← ha,hx'] at hu
  exact relative_algebra hc hp (ht hp) hu

theorem detect (hg : MemLp g 2 H) (hc : 0 < c) (h : Inheritance g w c) :
    ∀ᵐ x ∂H, (∀ n, 0 < w n x) → 0 < g x := by
  filter_upwards [mark_limit hg,ae_all_iff.mpr h] with x hx hu
  intro hp
  have ha : c⁻¹ ≤ mark g x :=
    ge_of_tendsto hx (Eventually.of_forall fun n => hu n (hp n))
  by_contra he
  rw [mark_eq,ite_eq_right he] at ha
  exact (inv_pos.mpr hc).not_ge ha

theorem A2_17 (hc : 0 < c) (h : RelativeBound limit low c) :
    Inheritance limit low c := by
  exact inherit_bound convergence.1 limit_nonneg low_cond
    (fun n => ⟨modulus n,residue (modulus n),fun _ => rfl⟩) hc h

theorem A2_19 (hc : 0 < c) (h : Inheritance limit low c) :
    zeroSet =ᵐ[H] ⋃ n, {x | low n x = 0} := by
  rw [low_zeros,support_finite]
  filter_upwards [detect convergence.1 hc h] with x hx
  refine ⟨?_,fun h => off_support_zero h⟩
  intro hz hk
  exact (hx (low_positive hk)).ne' hz

theorem A2_from_relative (h : ∃ c, 0 < c ∧ RelativeBound limit low c) : A2 := by
  obtain ⟨c,hc,he⟩ := h
  have hz := A2_19 hc (A2_17 hc he)
  rw [low_zeros] at hz
  exact ⟨convergence,hz⟩

theorem positive_iff (h : ∃ c, 0 < c ∧ RelativeBound limit low c) :
    (POS ↔ LP) ∧ (LP ↔ K = Set.univ) := by
  exact ⟨POS_iff_LP (A2_from_relative h).2,LP_iff_full⟩

theorem density_from_relative (h : ∃ c, 0 < c ∧ RelativeBound limit low c)
    (a : I3) (n : NoCover) : DensityZero := by
  exact chain_I3 (A2_from_relative h) a n

end AC.Precision
