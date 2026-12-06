import CenteredGain

namespace MultiLabel

def pairSum (ids : List ι) (f : ι → ι → Rat) : Rat :=
  sumOver ids (fun i => sumOver ids (f i))

theorem pair_congr (ids : List ι) {f g : ι → ι → Rat}
    (h : ∀ i ∈ ids, ∀ j ∈ ids, f i j = g i j) : pairSum ids f = pairSum ids g :=
  sum_congr ids (fun i hi => sum_congr ids (h i hi))

theorem pair_add (ids : List ι) (f g : ι → ι → Rat) :
    pairSum ids (fun i j => f i j + g i j) = pairSum ids f + pairSum ids g := by
  unfold pairSum
  simp only [sum_add]

theorem pair_scale (ids : List ι) (a : Rat) (f : ι → ι → Rat) :
    pairSum ids (fun i j => a * f i j) = a * pairSum ids f := by
  unfold pairSum
  simp only [sum_scale]

theorem pair_product (ids : List ι) (f g : ι → Rat) :
    pairSum ids (fun i j => f i * g j) = sumOver ids f * sumOver ids g := by
  unfold pairSum
  simp only [sum_scale, sum_scale_right]

theorem pair_nonneg (ids : List ι) (f : ι → ι → Rat)
    (h : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ f i j) : 0 ≤ pairSum ids f :=
  sum_nonneg ids _ (fun i hi => sum_nonneg ids _ (h i hi))

def rowSum (ids : List ι) (M : ι → ι → Rat) (i : ι) : Rat := sumOver ids (M i)

def diagForm (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) : Rat :=
  sumOver ids (fun i => rowSum ids M i * s i ^ 2)

def matrixForm (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) : Rat :=
  pairSum ids (fun i j => M i j * (s i * s j))

def pairedEnergy (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) : Rat :=
  (1 / 2) * pairSum ids (fun i j => M i j * (s i - s j) ^ 2)

/-- The quadratic form of diag(M1) - M, expressed with ordered pairs. -/
theorem matrix_gap_identity (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hs : ∀ i ∈ ids, ∀ j ∈ ids, M i j = M j i) :
    diagForm ids M s - matrixForm ids M s = pairedEnergy ids M s := by
  have hdiag : pairSum ids (fun i j => M i j * s i ^ 2) = diagForm ids M s := by
    unfold pairSum diagForm rowSum
    simp only [sum_scale_right]
  have hdiag' : pairSum ids (fun i j => M i j * s j ^ 2) = diagForm ids M s := by
    calc
      _ = pairSum ids (fun i j => M j i * s i ^ 2) := sum_swap ids ids _
      _ = pairSum ids (fun i j => M i j * s i ^ 2) :=
        pair_congr ids (fun i hi j hj => by rw [hs i hi j hj])
      _ = _ := hdiag
  have hexpand : pairSum ids (fun i j => M i j * (s i - s j) ^ 2) =
      pairSum ids (fun i j => M i j * s i ^ 2 + (-2 : Rat) * (M i j * (s i * s j)) +
        M i j * s j ^ 2) := by
    apply pair_congr
    intro i _ j _
    grind
  unfold pairedEnergy
  rw [hexpand, pair_add, pair_add, hdiag, hdiag', pair_scale]
  change diagForm ids M s - matrixForm ids M s =
    (1 / 2) * (diagForm ids M s + (-2) * matrixForm ids M s + diagForm ids M s)
  grind

theorem paired_energy_nonneg (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j) : 0 ≤ pairedEnergy ids M s :=
  Rat.mul_nonneg (by decide +kernel)
    (pair_nonneg ids _ (fun i hi j hj => Rat.mul_nonneg (hn i hi j hj) Lean.Grind.OrderedRing.sq_nonneg))

theorem row_sum_gap_psd (ids : List ι) (M : ι → ι → Rat)
    (hs : ∀ i ∈ ids, ∀ j ∈ ids, M i j = M j i)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j) (s : ι → Rat) :
    0 ≤ diagForm ids M s - matrixForm ids M s := by
  rw [matrix_gap_identity ids M s hs]
  exact paired_energy_nonneg ids M s hn

theorem constant_null (ids : List ι) (M : ι → ι → Rat) (c : Rat) :
    pairedEnergy ids M (fun _ => c) = 0 := by
  have hc : (c - c) ^ 2 = 0 := by grind
  unfold pairedEnergy pairSum
  simp only [hc, Rat.mul_zero, sum_zero]

/-- Entrywise matrix on distinct component labels. -/
def laplacian [DecidableEq ι] (ids : List ι) (M : ι → ι → Rat) (i j : ι) : Rat :=
  (if i = j then rowSum ids M i else 0) - M i j

private theorem sum_pick [DecidableEq ι] (ids : List ι) (h : ids.Nodup)
    (i : ι) (hi : i ∈ ids) (f : ι → Rat) :
    sumOver ids (fun j => if i = j then f j else 0) = f i := by
  induction ids with
  | nil => simp at hi
  | cons j ids ih =>
    obtain ⟨hn, hnd⟩ := List.nodup_cons.mp h
    by_cases he : i = j
    · subst i
      have hz : sumOver ids (fun k => if j = k then f k else 0) = 0 := by
        calc
          _ = sumOver ids (fun _ => 0) := by
            apply sum_congr
            intro k hk
            have hn' : j ≠ k := fun eq => hn (eq.symm ▸ hk)
            rw [if_neg hn']
          _ = 0 := sum_zero ids
      simp [hz, Rat.add_zero]
    · have ht := (List.mem_cons.mp hi).resolve_left he
      simp [he, ih hnd ht, Rat.zero_add]

theorem laplacian_form [DecidableEq ι] (ids : List ι) (h : ids.Nodup)
    (M : ι → ι → Rat) (s : ι → Rat) :
    matrixForm ids (laplacian ids M) s = diagForm ids M s - matrixForm ids M s := by
  have hd : pairSum ids (fun i j => if i = j then rowSum ids M i * (s i * s j) else 0) =
      diagForm ids M s := by
    unfold pairSum diagForm
    apply sum_congr
    intro i hi
    rw [sum_pick ids h i hi]
    grind
  have hexpand : matrixForm ids (laplacian ids M) s =
      pairSum ids (fun i j => (if i = j then rowSum ids M i * (s i * s j) else 0) +
        (-1 : Rat) * (M i j * (s i * s j))) := by
    unfold matrixForm
    apply pair_congr
    intro i _ j _
    by_cases he : i = j <;> simp only [laplacian, he, if_true, if_false] <;> grind
  rw [hexpand, pair_add, hd, pair_scale]
  unfold matrixForm
  grind

theorem laplacian_identity [DecidableEq ι] (ids : List ι) (h : ids.Nodup)
    (M : ι → ι → Rat) (s : ι → Rat) (hs : ∀ i ∈ ids, ∀ j ∈ ids, M i j = M j i) :
    matrixForm ids (laplacian ids M) s = pairedEnergy ids M s := by
  rw [laplacian_form ids h, matrix_gap_identity ids M s hs]

theorem laplacian_psd [DecidableEq ι] (ids : List ι) (h : ids.Nodup)
    (M : ι → ι → Rat) (hs : ∀ i ∈ ids, ∀ j ∈ ids, M i j = M j i)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j) (s : ι → Rat) :
    0 ≤ matrixForm ids (laplacian ids M) s := by
  rw [laplacian_identity ids h M s hs]
  exact paired_energy_nonneg ids M s hn

end MultiLabel
