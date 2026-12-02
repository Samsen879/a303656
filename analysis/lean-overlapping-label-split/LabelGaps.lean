import MixedLabel
import TwoCell
import TwoPoint

namespace MixedLabel

open SignedSupport (moment support)

structure PositiveCells (xs : List Sample) : Prop where
  mL_pos : 0 < moment (low xs) 1
  mH_pos : 0 < moment (high xs) 1
  zL_pos : 0 < moment (low xs) 2
  zH_pos : 0 < moment (high xs) 2

def twoCell (xs : List Sample) (p : PositiveCells xs) : TwoCell.Split :=
  ⟨moment (low xs) 1, moment (high xs) 1, moment (low xs) 2, moment (high xs) 2,
    p.mL_pos, p.mH_pos, p.zL_pos, p.zH_pos⟩

/-- The share of the first moment attributable to the subcount B. -/
def rho (xs : List Sample) : Rat :=
  expect xs (fun r => r.subcount) / expect xs (fun r => r.total)

/-- Signed contrast between the observed overlap and proportional sharing. -/
def H (xs : List Sample) : Rat :=
  expect xs (fun r => r.total * (r.subcount - rho xs * r.total))

theorem H_expanded (xs : List Sample) :
    H xs = expect xs (fun r => r.total * r.subcount) -
      rho xs * expect xs (fun r => r.total ^ 2) := by
  unfold H
  have hs : expect xs (fun r => r.total * (r.subcount - rho xs * r.total)) =
      expect xs (fun r => r.total * r.subcount + (-rho xs) * (r.total ^ 2)) := by
    apply expect_congr
    intro r _
    grind
  rw [hs, expect_add, expect_scale]
  grind

theorem two_cell_totals (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    (twoCell xs p).m = moment (whole xs) 1 ∧ (twoCell xs p).Z = moment (whole xs) 2 := by
  constructor
  · change moment (low xs) 1 + moment (high xs) 1 = _
    rw [Rat.add_comm]
    exact moment_split xs h 0
  · change moment (low xs) 2 + moment (high xs) 2 = _
    rw [Rat.add_comm]
    exact moment_split xs h 1

theorem rho_eq (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    (twoCell xs p).rho = rho xs := by
  unfold TwoCell.Split.rho rho
  rw [(two_cell_totals xs h p).1, moment_whole]
  change moment (high xs) 1 / expect xs (fun r => r.total ^ 1) = _
  rw [(first_moments xs h).1]
  simp only [Rat.pow_one]

theorem H_eq_defect (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    H xs = (twoCell xs p).defect := by
  unfold TwoCell.Split.defect
  rw [H_expanded, (two_cell_totals xs h p).2, moment_whole, rho_eq xs h p]
  rw [← (second_moments xs h).1]
  rfl

theorem scaled_H (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    let s := twoCell xs p
    s.m * H xs = s.mL * s.zH - s.mH * s.zL := by
  rw [H_eq_defect xs h p]
  exact (twoCell xs p).scaled_defect

theorem gap_equations (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    let s := twoCell xs p
    s.cauchyGap = s.m ^ 2 * (H xs) ^ 2 / (s.Z * s.zH * s.zL) ∧
      s.thirdGap = (H xs) ^ 2 * (1 / s.mL + 1 / s.mH) := by
  rw [H_eq_defect xs h p]
  exact ⟨(twoCell xs p).cauchy_gap_identity, (twoCell xs p).third_gap_identity⟩

private theorem scale_sq_pos {k x : Rat} (hk : 0 < k) : 0 < k * x ^ 2 ↔ x ≠ 0 := by
  constructor
  · intro h hx
    rw [hx] at h
    have hz : (0 : Rat) ^ 2 = 0 := by decide
    rw [hz, Rat.mul_zero] at h
    exact Rat.lt_irrefl h
  · intro hx
    exact Rat.mul_pos hk (Lean.Grind.OrderedRing.sq_pos hx)

theorem strict_iff_contrast (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    let s := twoCell xs p
    (0 < s.cauchyGap ↔ H xs ≠ 0) ∧ (0 < s.thirdGap ↔ H xs ≠ 0) := by
  let s := twoCell xs p
  change (0 < s.cauchyGap ↔ H xs ≠ 0) ∧ (0 < s.thirdGap ↔ H xs ≠ 0)
  obtain ⟨hc, ht⟩ := gap_equations xs h p
  have hc' : s.cauchyGap = (s.m ^ 2 / (s.Z * s.zH * s.zL)) * (H xs) ^ 2 := by
    rw [hc, Rat.div_def, Rat.div_def]
    grind
  have hden := Rat.mul_pos (Rat.mul_pos s.Z_pos s.zH_pos) s.zL_pos
  have hC : 0 < s.m ^ 2 / (s.Z * s.zH * s.zL) := Rat.mul_pos
    (Rat.pow_pos s.m_pos) (Rat.inv_pos.mpr hden)
  have hL : 0 < 1 / s.mL := Rat.mul_pos (by decide) (Rat.inv_pos.mpr s.mL_pos)
  have hH : 0 < 1 / s.mH := Rat.mul_pos (by decide) (Rat.inv_pos.mpr s.mH_pos)
  have hT : 0 < 1 / s.mL + 1 / s.mH := by grind
  rw [hc', ht, Rat.mul_comm ((H xs) ^ 2)]
  exact ⟨scale_sq_pos hC, scale_sq_pos hT⟩

/-- Fine Cauchy and Jensen floors apply to the original weighted sample. -/
theorem original_floors (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    let s := twoCell xs p
    s.m ^ 2 / s.Z + s.cauchyGap ≤ support (whole xs) ∧
      s.Z ^ 2 / s.m + s.thirdGap ≤ moment (whole xs) 3 := by
  let s := twoCell xs p
  change s.m ^ 2 / s.Z + s.cauchyGap ≤ _ ∧ s.Z ^ 2 / s.m + s.thirdGap ≤ _
  have hCL : s.mL ^ 2 / s.zL ≤ support (low xs) :=
    SignedSupport.cauchy_support (low xs) (low_valid xs h) s.zL_pos rfl rfl
  have hCH : s.mH ^ 2 / s.zH ≤ support (high xs) :=
    SignedSupport.cauchy_support (high xs) (high_valid xs h) s.zH_pos rfl rfl
  have hTL : s.zL ^ 2 / s.mL ≤ moment (low xs) 3 :=
    SignedSupport.cauchy_third (low xs) (low_valid xs h) s.mL_pos rfl rfl
  have hTH : s.zH ^ 2 / s.mH ≤ moment (high xs) 3 :=
    SignedSupport.cauchy_third (high xs) (high_valid xs h) s.mH_pos rfl rfl
  constructor
  · rw [← support_split xs h]
    have eq : s.m ^ 2 / s.Z + s.cauchyGap = s.mL ^ 2 / s.zL + s.mH ^ 2 / s.zH := by
      unfold TwoCell.Split.cauchyGap TwoCell.squareGap TwoCell.Split.m TwoCell.Split.Z
      grind
    rw [eq]
    grind
  · rw [← moment_split xs h 2]
    have eq : s.Z ^ 2 / s.m + s.thirdGap = s.zL ^ 2 / s.mL + s.zH ^ 2 / s.mH := by
      unfold TwoCell.Split.thirdGap TwoCell.squareGap TwoCell.Split.m TwoCell.Split.Z
      grind
    rw [eq]
    grind

theorem original_contrast_floors (xs : List Sample) (h : Valid xs) (p : PositiveCells xs) :
    let s := twoCell xs p
    s.m ^ 2 / s.Z + s.m ^ 2 * (H xs) ^ 2 / (s.Z * s.zH * s.zL) ≤ support (whole xs) ∧
      s.Z ^ 2 / s.m + (H xs) ^ 2 * (1 / s.mL + 1 / s.mH) ≤ moment (whole xs) 3 := by
  dsimp only
  obtain ⟨hc, ht⟩ := gap_equations xs h p
  rw [← hc, ← ht]
  exact original_floors xs h p

end MixedLabel
