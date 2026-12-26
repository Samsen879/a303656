module

public import A303656lean.Transfer
public import A303656lean.LimitExample

/-! Exercise the entire fixed-q transfer with a periodic weight which
vanishes exactly on the four minimizers of the true 120-profile. -/

@[expose] public noncomputable section

namespace AC.Small

open Limit MeasureTheory Filter Topology Finset
open scoped Classical

def low : ℝ := Real.pi * (7/15)

theorem low_pos : 0 < low := mul_pos Real.pi_pos (by norm_num)

theorem residue_bounds (i : ZMod 120) :
    low ≤ residue 120 i ∧
    (residue 120 i ≤ low ↔ i.val ∈ ({50,70,80,100} : Finset ℕ)) := by
  change low ≤ Local.f 120 i.val ∧ (Local.f 120 i.val ≤ low ↔ _)
  rw [low,Local.f,mul_le_mul_iff_right₀ Real.pi_pos,mul_le_mul_iff_right₀ Real.pi_pos]
  exact ⟨(minimum120 i).1,⟨fun h => (minimum120 i).2.mp (le_antisymm h (minimum120 i).1),
    fun h => ((minimum120 i).2.mpr h).le⟩⟩

theorem small120 :
    H.real (small 120 low) = 1/30 ∧ small 120 (low/2) = ∅ := by
  constructor
  · let g (i : ZMod 120) := bit (i.val ∈ ({50,70,80,100} : Finset ℕ))
    have he : (small 120 low).indicator (1 : Zhat → ℝ) = (fun x => g (proj 120 x)) := by
      ext x
      change (small 120 low).indicator (1 : Zhat → ℝ) x =
        bit ((proj 120 x).val ∈ ({50,70,80,100} : Finset ℕ))
      have he : x ∈ small 120 low ↔ (proj 120 x).val ∈ ({50,70,80,100} : Finset ℕ) :=
        (residue_bounds (proj 120 x)).2
      rw [← he]
      by_cases h : x ∈ small 120 low <;> simp [bit,h]
    rw [← integral_indicator_one (μ := H) (small_measurable 120 low),he]
    refine (proj_integral 120 g).trans ?_
    change AC.avg g = 1/30
    unfold g
    rw [avg_bit (fun i : ZMod 120 => i.val ∈ ({50,70,80,100} : Finset ℕ)),ZMod.card]
    rw [show (univ.filter (fun i : ZMod 120 =>
      i.val ∈ ({50,70,80,100} : Finset ℕ))).card = 4 by decide]
    norm_num
  apply Set.eq_empty_iff_forall_notMem.mpr
  intro x hx
  exact (not_lt_of_ge (residue_bounds (proj 120 x)).1)
    (lt_of_le_of_lt hx (half_lt_self low_pos))

def minimal (n : ℕ) := Local.f 120 n ≤ low

def masked (n : ℕ) := if minimal n then 0 else Local.f 120 n

theorem mask_freq :
    Tendsto (windowOn minimal) atTop (𝓝 (1/30)) := by
  have ht := small_frequency 120 low
  rw [small120.1] at ht
  refine ht.congr fun X => ?_
  rw [empirical,windowOn,countOn]
  have hh (n : ℕ) : testSmall 120 low n = (if minimal n then (1:ℝ) else 0) := rfl
  simp only [hh,sum_boole]

theorem mask_error :
    Tendsto (empirical (errorAt masked 120)) atTop (𝓝 (low^2 * (1/30))) := by
  refine (mask_freq.const_mul (low^2)).congr fun X => ?_
  have he (n : ℕ) : errorAt masked 120 n = low^2 * (if minimal n then 1 else 0) := by
    change (masked n - Local.f 120 n)^2 = _
    by_cases h : minimal n
    · have hle : low ≤ Local.f 120 n := (residue_nat 120 n) ▸ (residue_bounds n).1
      have ha : Local.f 120 n = low := le_antisymm h hle
      rw [masked,ite_eq_left h,ite_eq_left h,ha,zero_sub,neg_sq,mul_one]
    simp [masked,h]
  simp only [empirical,windowOn,countOn,he,← mul_sum,sum_boole,mul_div_assoc]

theorem mask_test :
    limsup (windowOn minimal) atTop = 1/30 ∧
    limsup (windowOn minimal) atTop ≤ 2/15 ∧
    (eLpNorm (finite 120) 2 H).toReal^2 = Real.pi^2 * (107/96) := by
  refine ⟨mask_freq.limsup_eq,?_,(integral_sq (finite_L2 120)).symm.trans profinite120.2.2.2⟩
  have h := I4a_fixed minimal masked (fun n h => by simp [masked,h])
    120 mask_error (half_pos low_pos)
  rw [small120.2,measureReal_empty,zero_add] at h
  refine h.trans_eq ?_
  have hne := low_pos.ne'
  field_simp
  ring

end AC.Small
