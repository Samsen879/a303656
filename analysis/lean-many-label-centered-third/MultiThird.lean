import MultiLabel
import TwoPoint

namespace MultiLabel

open SignedSupport (moment)

def first (xs : List (Row ι)) (i : ι) : Rat := moment (cell xs i) 1

def second (xs : List (Row ι)) (i : ι) : Rat := moment (cell xs i) 2

def fineThird (ids : List ι) (xs : List (Row ι)) : Rat :=
  sumOver ids (fun i => second xs i ^ 2 / first xs i)

def coarseThird (xs : List (Row ι)) : Rat :=
  moment (whole xs) 2 ^ 2 / moment (whole xs) 1

def centeredThird (ids : List ι) (xs : List (Row ι)) : Rat :=
  sumOver ids (fun i => (second xs i -
    (moment (whole xs) 2 / moment (whole xs) 1) * first xs i) ^ 2 / first xs i)

/-- The original total moments serve as the center for the fine third-moment gain. -/
theorem centered_third_identity (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hM : 0 < moment (whole xs) 1) : fineThird ids xs - coarseThird xs = centeredThird ids xs := by
  have hm : sumOver ids (first xs) = moment (whole xs) 1 := moment_split ids xs h 0
  have hz : sumOver ids (second xs) = moment (whole xs) 2 := moment_split ids xs h 1
  have hmpos : 0 < sumOver ids (first xs) := by rw [hm]; exact hM
  have hzero (i : ι) (hi : i ∈ ids) (h0 : first xs i = 0) : second xs i = 0 :=
    zero_first_moments ids xs h i hi h0 1
  unfold fineThird coarseThird centeredThird
  rw [← hm, ← hz]
  exact centered_gain_identity ids (first xs) (second xs) hzero hmpos

theorem centered_third_nonneg (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    0 ≤ centeredThird ids xs :=
  centered_gain_nonneg ids (first xs) (second xs) _
    (fun i hi => first_nonneg ids xs h i hi)

theorem cell_third_lower (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) : second xs i ^ 2 / first xs i ≤ moment (cell xs i) 3 := by
  by_cases hm : first xs i = 0
  · have hz : second xs i = 0 := zero_first_moments ids xs h i hi hm 1
    have hc : moment (cell xs i) 3 = 0 := zero_first_moments ids xs h i hi hm 2
    rw [hm, hz, hc]
    decide +kernel
  · have hp : 0 < first xs i := Rat.lt_of_le_of_ne (first_nonneg ids xs h i hi) (Ne.symm hm)
    exact SignedSupport.cauchy_third (cell xs i) (cell_valid ids xs h i hi) hp rfl rfl

theorem fine_third_le_actual (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    fineThird ids xs ≤ moment (whole xs) 3 := by
  rw [← moment_split ids xs h 2]
  exact sum_mono ids (fun i hi => cell_third_lower ids xs h i hi)

theorem centered_third_bound (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hM : 0 < moment (whole xs) 1) : coarseThird xs + centeredThird ids xs ≤ moment (whole xs) 3 := by
  rw [← centered_third_identity ids xs h hM]
  have he : coarseThird xs + (fineThird ids xs - coarseThird xs) = fineThird ids xs := by grind
  rw [he]
  exact fine_third_le_actual ids xs h

end MultiLabel
