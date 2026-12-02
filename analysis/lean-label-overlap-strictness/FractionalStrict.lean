import EdgeStrict
import LinearSupport

namespace MultiLabel

open SignedSupport (moment support indicator)

theorem total_masses (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    sumOver ids (fun i => moment (cell xs i) 1) = moment (whole xs) 1 ∧
    sumOver ids (fun i => moment (cell xs i) 2) = moment (whole xs) 2 ∧
    sumOver ids (fun i => support (cell xs i)) = support (whole xs) :=
  ⟨moment_split ids xs h 0, moment_split ids xs h 1, support_split ids xs h⟩

theorem zero_first_zero_overlap (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) (hm : moment (cell xs i) 1 = 0) (j : ι) :
    momentMatrix xs i j = 0 ∧ momentMatrix xs j i = 0 := by
  rw [cell_moment ids xs h i hi 0] at hm
  simp only [Rat.pow_zero, Rat.mul_one] at hm
  have hz : momentMatrix xs i j = 0 := by
    unfold momentMatrix
    calc
      _ = sumOver xs (fun _ => 0) := by
        apply sum_congr
        intro r hr
        have hz := term_eq_zero xs (fun r => r.weight * r.count i)
          (fun r hr => Rat.mul_nonneg (h r hr).1 ((h r hr).2.1 i hi)) hm r hr
        change r.weight * r.count i = 0 at hz
        rw [← Rat.mul_assoc, hz, Rat.zero_mul]
      _ = 0 := sum_zero xs
  exact ⟨hz, (moment_matrix_symm xs j i).trans hz⟩

theorem zero_first_zero_score (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i : ι) (hi : i ∈ ids) (hm : moment (cell xs i) 1 = 0) :
    fractionalScores xs i = 0 := by
  unfold fractionalScores
  rw [hm, zero_first_moments ids xs h i hi hm 1]
  decide +kernel

/-- One positive sample row can certify a positive overlap edge. -/
theorem overlap_positive_of_row (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i j : ι) (hi : i ∈ ids) (hj : j ∈ ids) (r : Row ι) (hr : r ∈ xs)
    (hw : 0 < r.weight) (hri : 0 < r.count i) (hrj : 0 < r.count j) :
    0 < momentMatrix xs i j := by
  have hp := Rat.mul_pos hw (Rat.mul_pos hri hrj)
  have hle := le_sum_of_mem xs (fun r => r.weight * (r.count i * r.count j))
    (fun r hr => Rat.mul_nonneg (h r hr).1
      (Rat.mul_nonneg ((h r hr).2.1 i hi) ((h r hr).2.1 j hj))) r hr
  change r.weight * (r.count i * r.count j) ≤ momentMatrix xs i j at hle
  grind

theorem overlap_laplacian_zero_iff [DecidableEq ι] (ids : List ι) (nd : ids.Nodup)
    (xs : List (Row ι)) (h : Valid ids xs) (s : ι → Rat) :
    matrixForm ids (laplacian ids (momentMatrix xs)) s = 0 ↔
      EdgeAgreement ids (momentMatrix xs) s :=
  laplacian_zero_iff ids nd _ s (fun i _ j _ => moment_matrix_symm xs i j)
    (moment_matrix_nonneg ids xs h)

theorem overlap_laplacian_positive_iff [DecidableEq ι] (ids : List ι) (nd : ids.Nodup)
    (xs : List (Row ι)) (h : Valid ids xs) (s : ι → Rat) :
    0 < matrixForm ids (laplacian ids (momentMatrix xs)) s ↔
      SeparatingEdge ids (momentMatrix xs) s := by
  rw [laplacian_identity ids nd _ s (fun i _ j _ => moment_matrix_symm xs i j)]
  exact energy_positive_iff ids _ s (moment_matrix_nonneg ids xs h)

theorem fractional_mean (ids : List ι) (xs : List (Row ι)) :
    meanForm ids xs (fractionalScores xs) = fractionalSupport ids xs := by
  unfold meanForm fractionalSupport
  apply sum_congr
  intro i _
  unfold fractionalScores
  rw [Rat.div_def, Rat.div_def]
  grind

theorem fractional_minus_quadratic (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    fractionalSupport ids xs - matrixForm ids (momentMatrix xs) (fractionalScores xs) =
      pairedEnergy ids (momentMatrix xs) (fractionalScores xs) := by
  have he := linear_minus_fractional ids xs h
  unfold linearSupport at he
  rw [fractional_mean] at he
  grind

theorem polynomial_strict_iff (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    fractionalSupport ids xs < linearSupport ids xs (fractionalScores xs) ↔
      SeparatingEdge ids (momentMatrix xs) (fractionalScores xs) := by
  rw [Rat.lt_iff_sub_pos, linear_minus_fractional ids xs h]
  exact energy_positive_iff ids _ _ (moment_matrix_nonneg ids xs h)

theorem polynomial_equal_iff (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs) :
    linearSupport ids xs (fractionalScores xs) = fractionalSupport ids xs ↔
      EdgeAgreement ids (momentMatrix xs) (fractionalScores xs) := by
  have he := linear_minus_fractional ids xs h
  have ht := energy_zero_iff ids (momentMatrix xs) (fractionalScores xs)
    (moment_matrix_nonneg ids xs h)
  rw [← he] at ht
  constructor
  · intro heq
    apply ht.mp
    grind
  · intro hc
    have := ht.mpr hc
    grind

theorem fractional_ratio_gap (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hq : 0 < matrixForm ids (momentMatrix xs) (fractionalScores xs)) :
    scoreRatio ids xs (fractionalScores xs) - fractionalSupport ids xs =
      fractionalSupport ids xs / matrixForm ids (momentMatrix xs) (fractionalScores xs) *
        pairedEnergy ids (momentMatrix xs) (fractionalScores xs) := by
  let F := fractionalSupport ids xs
  let Q := matrixForm ids (momentMatrix xs) (fractionalScores xs)
  let E := pairedEnergy ids (momentMatrix xs) (fractionalScores xs)
  have hQ : Q ≠ 0 := Rat.ne_of_gt hq
  have hE : F - Q = E := fractional_minus_quadratic ids xs h
  have h1 : F ^ 2 / Q * Q = F ^ 2 := Rat.div_mul_cancel hQ
  have h2 : F / Q * Q = F := Rat.div_mul_cancel hQ
  unfold scoreRatio
  rw [fractional_mean]
  change F ^ 2 / Q - F = (F / Q) * E
  have he : (F ^ 2 / Q - F) * Q = ((F / Q) * E) * Q := by
    calc
      _ = F ^ 2 - F * Q := by grind
      _ = F * E := by rw [← hE]; grind
      _ = _ := by grind
  simpa only [Rat.mul_div_cancel hQ] using congrArg (fun r : Rat => r / Q) he

/-- The ordinary score ratio improves strictly exactly when an overlap edge separates the scores. -/
theorem ratio_strict_iff (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hq : 0 < matrixForm ids (momentMatrix xs) (fractionalScores xs)) :
    fractionalSupport ids xs < scoreRatio ids xs (fractionalScores xs) ↔
      SeparatingEdge ids (momentMatrix xs) (fractionalScores xs) := by
  have he := paired_energy_nonneg ids (momentMatrix xs) (fractionalScores xs)
    (moment_matrix_nonneg ids xs h)
  rw [← fractional_minus_quadratic ids xs h] at he
  have hF : 0 < fractionalSupport ids xs := by grind
  have hfactor : 0 < fractionalSupport ids xs / matrixForm ids (momentMatrix xs) (fractionalScores xs) :=
    Rat.mul_pos hF (Rat.inv_pos.mpr hq)
  rw [Rat.lt_iff_sub_pos, fractional_ratio_gap ids xs h hq]
  exact (Rat.mul_pos_iff_of_pos_left hfactor).trans
    (energy_positive_iff ids _ _ (moment_matrix_nonneg ids xs h))

theorem ratio_equal_iff (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hq : 0 < matrixForm ids (momentMatrix xs) (fractionalScores xs)) :
    scoreRatio ids xs (fractionalScores xs) = fractionalSupport ids xs ↔
      EdgeAgreement ids (momentMatrix xs) (fractionalScores xs) := by
  have ht := energy_zero_iff ids (momentMatrix xs) (fractionalScores xs)
    (moment_matrix_nonneg ids xs h)
  have he := fractional_ratio_gap ids xs h hq
  have hn := paired_energy_nonneg ids (momentMatrix xs) (fractionalScores xs)
    (moment_matrix_nonneg ids xs h)
  rw [← fractional_minus_quadratic ids xs h] at hn
  have hF : 0 < fractionalSupport ids xs := by grind
  have hfactor : 0 < fractionalSupport ids xs / matrixForm ids (momentMatrix xs) (fractionalScores xs) :=
    Rat.mul_pos hF (Rat.inv_pos.mpr hq)
  constructor
  · intro hEq
    apply ht.mp
    have hzero : fractionalSupport ids xs / matrixForm ids (momentMatrix xs) (fractionalScores xs) *
        pairedEnergy ids (momentMatrix xs) (fractionalScores xs) = 0 := by
      rw [← he, hEq]
      grind
    exact (Rat.mul_eq_zero.mp hzero).resolve_left (Rat.ne_of_gt hfactor)
  · intro ha
    rw [ht.mpr ha, Rat.mul_zero] at he
    grind

theorem single_edge_gain (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (i j : ι) (hi : i ∈ ids) (hj : j ∈ ids) (hne : i ≠ j) :
    edgeTerm (momentMatrix xs) (fractionalScores xs) i j ≤
      linearSupport ids xs (fractionalScores xs) - fractionalSupport ids xs := by
  rw [linear_minus_fractional ids xs h]
  exact edge_le_energy ids _ _ (fun i _ j _ => moment_matrix_symm xs i j)
    (moment_matrix_nonneg ids xs h) i j hi hj hne

theorem scan_iff_ratio_strict (ids : List ι) (xs : List (Row ι)) (h : Valid ids xs)
    (hq : 0 < matrixForm ids (momentMatrix xs) (fractionalScores xs)) :
    edgeScan ids (momentMatrix xs) (fractionalScores xs) = true ↔
      fractionalSupport ids xs < scoreRatio ids xs (fractionalScores xs) :=
  (edge_scan_true ids _ _).trans (ratio_strict_iff ids xs h hq).symm

end MultiLabel
