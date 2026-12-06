import MultiLabel
import PairEnergy

namespace MultiLabel

open SignedSupport (moment support indicator)

def momentMatrix (xs : List (Row ι)) (i j : ι) : Rat :=
  sumOver xs (fun r => r.weight * (r.count i * r.count j))

theorem moment_matrix_symm (xs : List (Row ι)) (i j : ι) :
    momentMatrix xs i j = momentMatrix xs j i := by
  apply sum_congr
  intro r _
  rw [Rat.mul_comm (r.count i) (r.count j)]

theorem moment_matrix_nonneg (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) (j : ι) (hj : j ∈ ids) : 0 ≤ momentMatrix xs i j :=
  sum_nonneg xs _ (fun r hr =>
    Rat.mul_nonneg (h r hr).1 (Rat.mul_nonneg ((h r hr).2.1 i hi) ((h r hr).2.1 j hj)))

theorem row_sum_eq_second (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) :
    rowSum ids (momentMatrix xs) i = moment (cell xs i) 2 := by
  unfold rowSum momentMatrix
  rw [sum_swap, cell_moment ids xs h i hi 1]
  simp only [Rat.pow_one]
  apply sum_congr
  intro r hr
  rw [sum_scale, sum_scale, (h r hr).2.2]

theorem moment_gap_psd (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) (s : ι → Rat) :
    0 ≤ diagForm ids (momentMatrix xs) s - matrixForm ids (momentMatrix xs) s :=
  row_sum_gap_psd ids (momentMatrix xs)
    (fun i _ j _ => moment_matrix_symm xs i j) (moment_matrix_nonneg ids xs h) s

theorem moment_laplacian_psd [DecidableEq ι] (ids : List ι) (nd : ids.Nodup)
    (xs : List (Row ι)) (h : Valid ids xs) (s : ι → Rat) :
    0 ≤ matrixForm ids (laplacian ids (momentMatrix xs)) s :=
  laplacian_psd ids nd (momentMatrix xs) (fun i _ j _ => moment_matrix_symm xs i j)
    (moment_matrix_nonneg ids xs h) s

def score (ids : List ι) (s : ι → Rat) (r : Row ι) : Rat :=
  sumOver ids (fun i => r.count i * s i)

theorem score_zero_at_zero (ids : List ι) (r : Row ι) (s : ι → Rat)
    (hn : ∀ i ∈ ids, 0 ≤ r.count i) (hz : sumOver ids r.count = 0) :
    score ids s r = 0 := by
  unfold score
  calc
    _ = sumOver ids (fun _ => 0) := by
      apply sum_congr
      intro i hi
      rw [term_eq_zero ids r.count hn hz i hi, Rat.zero_mul]
    _ = 0 := sum_zero ids

theorem score_pointwise (ids : List ι) (r : Row ι) (s : ι → Rat)
    (hn : ∀ i ∈ ids, 0 ≤ r.count i) (hs : sumOver ids r.count = r.total) :
    2 * score ids s r - score ids s r ^ 2 ≤ indicator r.total := by
  by_cases hp : 0 < r.total
  · rw [indicator, if_pos hp]
    have hsq : 0 ≤ (1 - score ids s r) ^ 2 := Lean.Grind.OrderedRing.sq_nonneg
    grind
  · have htot := sum_nonneg ids r.count hn
    rw [hs] at htot
    have hz := Rat.le_antisymm (Rat.not_lt.mp hp) htot
    rw [hz] at hs
    rw [score_zero_at_zero ids r s hn hs, indicator, if_neg hp]
    decide +kernel

theorem score_mean (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) (s : ι → Rat) :
    sumOver xs (fun r => r.weight * score ids s r) =
      sumOver ids (fun i => moment (cell xs i) 1 * s i) := by
  simp only [score, ← sum_scale]
  rw [sum_swap]
  apply sum_congr
  intro i hi
  rw [cell_moment ids xs h i hi 0]
  simp only [Rat.pow_zero, Rat.mul_one, ← sum_scale_right, Rat.mul_assoc]

private theorem sum_pair_swap (xs : List α) (ids : List ι) (f : α → ι → ι → Rat) :
    sumOver xs (fun r => pairSum ids (f r)) =
      pairSum ids (fun i j => sumOver xs (fun r => f r i j)) := by
  unfold pairSum
  rw [sum_swap]
  apply sum_congr
  intro i _
  exact sum_swap xs ids (fun r j => f r i j)

theorem score_second (ids : List ι) (xs : List (Row ι)) (s : ι → Rat) :
    sumOver xs (fun r => r.weight * score ids s r ^ 2) = matrixForm ids (momentMatrix xs) s := by
  have h : ∀ r : Row ι, r.weight * score ids s r ^ 2 =
      pairSum ids (fun i j => r.weight * (r.count i * r.count j) * (s i * s j)) := by
    intro r
    rw [Rat.pow_succ _ 1, Rat.pow_one]
    change r.weight * (sumOver ids (fun i => r.count i * s i) *
      sumOver ids (fun i => r.count i * s i)) = _
    rw [← pair_product, ← pair_scale]
    apply pair_congr
    intro i _ j _
    grind
  have hexpand := sum_congr xs (fun r _ => h r)
  rw [hexpand, sum_pair_swap]
  unfold matrixForm momentMatrix
  exact pair_congr ids (fun i _ j _ => sum_scale_right xs _ (s i * s j))

def meanForm (ids : List ι) (xs : List (Row ι)) (s : ι → Rat) : Rat :=
  sumOver ids (fun i => moment (cell xs i) 1 * s i)

def linearSupport (ids : List ι) (xs : List (Row ι)) (s : ι → Rat) : Rat :=
  2 * meanForm ids xs s - matrixForm ids (momentMatrix xs) s

theorem linear_support_le (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) (s : ι → Rat) :
    linearSupport ids xs s ≤ support (whole xs) := by
  have heval : linearSupport ids xs s =
      sumOver xs (fun r => r.weight * (2 * score ids s r - score ids s r ^ 2)) := by
    unfold linearSupport meanForm
    rw [← score_mean ids xs h s, ← score_second]
    have eq : sumOver xs (fun r => r.weight * (2 * score ids s r - score ids s r ^ 2)) =
        sumOver xs (fun r => 2 * (r.weight * score ids s r) +
          (-1 : Rat) * (r.weight * score ids s r ^ 2)) := by
      apply sum_congr
      intro r _
      grind
    rw [eq, sum_add, sum_scale, sum_scale]
    grind
  rw [heval, support, whole_integral]
  exact sum_mono xs (fun r hr => Rat.mul_le_mul_of_nonneg_left
    (score_pointwise ids r s (h r hr).2.1 (h r hr).2.2) (h r hr).1)

def fractionalSupport (ids : List ι) (xs : List (Row ι)) : Rat :=
  sumOver ids (fun i => moment (cell xs i) 1 ^ 2 / moment (cell xs i) 2)

def fractionalScores (xs : List (Row ι)) (i : ι) : Rat :=
  moment (cell xs i) 1 / moment (cell xs i) 2

private theorem diagonal_score (m z : Rat) :
    2 * (m * (m / z)) - z * (m / z) ^ 2 = m ^ 2 / z := by
  by_cases hz : z = 0
  · have h0 : (0 : Rat)⁻¹ = 0 := by decide +kernel
    rw [hz]
    simp only [Rat.div_def, h0, Rat.mul_zero]
    grind
  · let c := m / z
    have hc : c * z = m := Rat.div_mul_cancel hz
    have hv : c * m = m ^ 2 / z := by
      dsimp only [c]
      rw [Rat.div_def, Rat.div_def]
      grind
    change 2 * (m * c) - z * c ^ 2 = m ^ 2 / z
    calc
      _ = 2 * (m * c) - c * (c * z) := by grind
      _ = c * m := by rw [hc]; grind
      _ = _ := hv

theorem linear_minus_fractional (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    linearSupport ids xs (fractionalScores xs) - fractionalSupport ids xs =
      pairedEnergy ids (momentMatrix xs) (fractionalScores xs) := by
  let s := fractionalScores xs
  have hd : 2 * sumOver ids (fun i => moment (cell xs i) 1 * s i) -
      diagForm ids (momentMatrix xs) s = fractionalSupport ids xs := by
    unfold diagForm fractionalSupport
    have eq : 2 * sumOver ids (fun i => moment (cell xs i) 1 * s i) -
        sumOver ids (fun i => rowSum ids (momentMatrix xs) i * s i ^ 2) =
        sumOver ids (fun i => 2 * (moment (cell xs i) 1 * s i) +
          (-1 : Rat) * (rowSum ids (momentMatrix xs) i * s i ^ 2)) := by
      rw [sum_add, sum_scale, sum_scale]
      grind
    rw [eq]
    apply sum_congr
    intro i hi
    rw [row_sum_eq_second ids xs h i hi]
    have ha := diagonal_score (moment (cell xs i) 1) (moment (cell xs i) 2)
    change 2 * (moment (cell xs i) 1 * s i) - moment (cell xs i) 2 * s i ^ 2 = _ at ha
    grind
  have he := matrix_gap_identity ids (momentMatrix xs) s (fun i _ j _ => moment_matrix_symm xs i j)
  change linearSupport ids xs s - fractionalSupport ids xs = pairedEnergy ids (momentMatrix xs) s
  unfold linearSupport meanForm
  grind

/-- The explicit diagonal scores yield a finite linear certificate at least as strong as the split. -/
theorem fractional_le_linear_le_support (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    fractionalSupport ids xs ≤ linearSupport ids xs (fractionalScores xs) ∧
      linearSupport ids xs (fractionalScores xs) ≤ support (whole xs) := by
  have he := paired_energy_nonneg ids (momentMatrix xs) (fractionalScores xs)
    (moment_matrix_nonneg ids xs h)
  rw [← linear_minus_fractional ids xs h] at he
  exact ⟨(Rat.le_iff_sub_nonneg _ _).mpr he, linear_support_le ids xs h _⟩

def scoreRatio (ids : List ι) (xs : List (Row ι)) (s : ι → Rat) : Rat :=
  meanForm ids xs s ^ 2 / matrixForm ids (momentMatrix xs) s

theorem scaled_linear (ids : List ι) (xs : List (Row ι)) (s : ι → Rat) (a : Rat) :
    linearSupport ids xs (fun i => a * s i) =
      2 * (meanForm ids xs s * a) - matrixForm ids (momentMatrix xs) s * a ^ 2 := by
  have hm : meanForm ids xs (fun i => a * s i) = a * meanForm ids xs s := by
    unfold meanForm
    rw [← sum_scale]
    apply sum_congr
    intro i _
    grind
  have hq : matrixForm ids (momentMatrix xs) (fun i => a * s i) =
      a ^ 2 * matrixForm ids (momentMatrix xs) s := by
    unfold matrixForm
    rw [← pair_scale]
    apply pair_congr
    intro i _ j _
    grind
  unfold linearSupport
  rw [hm, hq]
  grind

theorem score_ratio_le_support (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (s : ι → Rat) : scoreRatio ids xs s ≤ support (whole xs) := by
  let m := meanForm ids xs s
  let z := matrixForm ids (momentMatrix xs) s
  have hb := linear_support_le ids xs h (fun i => (m / z) * s i)
  rw [scaled_linear] at hb
  change 2 * (m * (m / z)) - z * (m / z) ^ 2 ≤ support (whole xs) at hb
  rw [diagonal_score] at hb
  exact hb

theorem linear_le_score_ratio (ids : List ι) (xs : List (Row ι)) (s : ι → Rat)
    (hz : 0 < matrixForm ids (momentMatrix xs) s) :
    linearSupport ids xs s ≤ scoreRatio ids xs s := by
  let m := meanForm ids xs s
  let z := matrixForm ids (momentMatrix xs) s
  change 2 * m - z ≤ m ^ 2 / z
  apply (Lean.Grind.Field.IsOrdered.mul_le_mul_iff_of_pos_right hz).mp
  rw [Rat.div_mul_cancel (Rat.ne_of_gt hz)]
  have hsq : 0 ≤ (m - z) ^ 2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

theorem fractional_le_ratio_le_support (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hz : 0 < matrixForm ids (momentMatrix xs) (fractionalScores xs)) :
    fractionalSupport ids xs ≤ scoreRatio ids xs (fractionalScores xs) ∧
      scoreRatio ids xs (fractionalScores xs) ≤ support (whole xs) :=
  ⟨Rat.le_trans (fractional_le_linear_le_support ids xs h).1 (linear_le_score_ratio ids xs _ hz),
    score_ratio_le_support ids xs h _⟩

end MultiLabel
