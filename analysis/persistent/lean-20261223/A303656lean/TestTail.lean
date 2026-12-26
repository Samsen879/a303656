module

public import A303656lean.Blend

/-! Test the finite relative estimate on any cylinder event supported
on the small primes. Pass to f∞ in L² on its restriction. -/

@[expose] public noncomputable section

namespace AC.Tail

open Local Finset
open Grid (red)

open Limit Precision Quad Romanoff
open scoped Classical

open MeasureTheory Filter Topology
open scoped MeasureTheory

variable {c : ℝ} {n : ℕ} {q m r d : ℕ+}

theorem test_relative (hu : Uniform c) (hs : Smooth n m.val) (ht : Rough n r.val)
    (he : q.val = m.val*r.val) (g : ZMod m.val → ℝ) (hg : ∀ a, 0 ≤ g a) :
    (∫ x, g (proj m x) * (finite q x)^2 ∂H) ≤
      2*c * ∫ x, g (proj m x) * (finite m x)^2 ∂H := by
  have hm : m.val ∣ q.val := he.symm ▸ dvd_mul_right ..
  have hr : r.val ∣ q.val := he.symm ▸ dvd_mul_left ..
  have hc := smooth_coprime m.property.ne' r.property.ne' hs ht
  have hx (x : Zhat) : red hm (proj q x) = proj m x := x.property m q hm
  have h₁ := proj_integral q (fun a => g (red hm a) * (f q.val a.val)^2)
  simp_rw [hx] at h₁
  refine h₁.trans_le ?_
  unfold finite
  rw [proj_integral m (fun a => g a * (f m.val a.val)^2)]
  simp_rw [mix_eq hm hr he hc]
  rw [crt_avg hm hr hc (fun a b => g a * (blend q m r a b)^2),← avg_mul (2*c)]
  apply avg_mono
  intro a
  rw [avg_mul,mul_left_comm (2*c)]
  exact mul_le_mul_of_nonneg_left (finite_relative hu hs ht hm hr a) (hg a)

theorem set_relative (hu : Uniform c) (hs : Smooth n m.val) (ht : Rough n r.val)
    (he : q.val = m.val*r.val) {t : Set Zhat} (hm : MeasurableSet[classes m] t) :
    (∫ x in t, (finite q x)^2 ∂H) ≤ 2*c * ∫ x in t, (finite m x)^2 ∂H := by
  have hm' : MeasurableSet t := classes_le _ _ hm
  obtain ⟨s,rfl⟩ := (classes_iff m t).mp hm
  let g := s.indicator (1 : ZMod m.val → ℝ)
  have hh (a : ZMod m.val) : 0 ≤ g a := by by_cases ha : a ∈ s <;> simp [g,ha]
  have hv (l : ℕ+) (x : Zhat) : g (proj m x) * (finite l x)^2 =
      (proj m ⁻¹' s).indicator (fun u => (finite l u)^2) x := by
    by_cases hx : proj m x ∈ s <;> simp [g,hx]
  have h := test_relative hu hs ht he g hh
  simp_rw [hv,integral_indicator hm'] at h
  exact h

theorem sq_restrict {t : Set Zhat} {f : Zhat → ℝ} (h : MemLp f 2 (H.restrict t)) :
    (∫ x in t, (f x)^2 ∂H) = (eLpNorm f 2 (H.restrict t)).toReal^2 := by
  rw [h.eLpNorm_eq_integral_rpow_norm (by norm_num) (by simp)]
  have hn : 0 ≤ ∫ x in t, (f x)^2 ∂H := integral_nonneg fun _ => sq_nonneg _
  simp only [ENNReal.toReal_ofNat,Real.rpow_two,Real.norm_eq_abs,sq_abs,← one_div,
    ← Real.sqrt_eq_rpow]
  rw [ENNReal.toReal_ofReal (Real.sqrt_nonneg _),Real.sq_sqrt hn]

theorem set_limit (t : Set Zhat) :
    Tendsto (fun j => ∫ x in t, (along j x)^2 ∂H) atTop (𝓝 (∫ x in t, (limit x)^2 ∂H)) := by
  have he : Tendsto (fun j => eLpNorm (along j - limit) 2 (H.restrict t)) atTop (𝓝 0) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds convergence.2.2.2
      (fun _ => bot_le) (fun _ => eLpNorm_mono_measure _ Measure.restrict_le_self)
  have hm (j : ℕ) : MemLp (along j) 2 (H.restrict t) := (finite_L2 (fac j)).restrict t
  have hl := convergence.1.restrict t
  have hu := (Lp.tendsto_Lp_iff_tendsto_eLpNorm'' along hm limit hl).mpr he
  have hw := hu.norm.pow 2
  simp only [Lp.norm_toLp] at hw
  rw [sq_restrict hl]
  exact hw.congr fun j => (sq_restrict (hm j)).symm

def core (n j : ℕ) : ℕ+ := ⟨smallPart n (fac j).val,small_pos ..⟩
def rest (n j : ℕ) : ℕ+ := ⟨largePart n (fac j).val,large_pos ..⟩

theorem core_rest (n j : ℕ) : (fac j).val = (core n j).val * (rest n j).val :=
  (split n (fac j).property.ne').symm

theorem core_supported (n j : ℕ) : Smooth n (core n j).val :=
  smooth_part _ _

theorem core_dvd (n j : ℕ) : (core n j).val ∣ (fac j).val :=
  (dvd_mul_right _ _).trans (dvd_of_eq (core_rest n j).symm)

theorem core_cofinal (hs : Smooth n d.val) {j : ℕ} (hj : d.val ≤ j) :
    d.val ∣ (core n j).val :=
  smooth_dvd_small d.property.ne' (fac j).property.ne' hs (Nat.dvd_factorial d.property hj)

theorem on_event (hu : Uniform c) {t : Set Zhat} (ht : t ∈ events (primes n)) :
    (∫ x in t, (limit x)^2 ∂H) ≤ 2*c * ∫ x in t, (Precision.low n x)^2 ∂H := by
  obtain ⟨d,hd,ht⟩ := ht
  refine le_of_tendsto (set_limit t) ?_
  filter_upwards [eventually_ge_atTop d.val,eventually_ge_atTop (modulus n).val] with j hj hk
  have h₁ := core_cofinal (n := n) hd hj
  have h₂ := core_cofinal (n := n) (panel_support (primes_prime n)) hk
  have h₃ : finite (core n j) = Precision.low n :=
    finite_stable (primes_prime n) (core_supported n j) h₂
  rw [← h₃]
  exact set_relative (m := core n j) (r := rest n j) hu (core_supported n j)
    (rough_part n (fac j).val) (core_rest n j) (classes_mono h₁ t ht)

end AC.Tail
