import PairEnergy

namespace MultiLabel

def EdgeAgreement (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) : Prop :=
  ∀ i ∈ ids, ∀ j ∈ ids, 0 < M i j → s i = s j

def SeparatingEdge (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) : Prop :=
  ∃ i ∈ ids, ∃ j ∈ ids, 0 < M i j ∧ s i ≠ s j

def edgeScan (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) : Bool :=
  ids.any (fun i => ids.any (fun j => decide (0 < M i j ∧ s i ≠ s j)))

theorem edge_scan_true (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat) :
    edgeScan ids M s = true ↔ SeparatingEdge ids M s := by
  simp [edgeScan, SeparatingEdge]

def edgeTerm (M : ι → ι → Rat) (s : ι → Rat) (i j : ι) : Rat :=
  M i j * (s i - s j) ^ 2

private theorem edge_term_nonneg (M : ι → ι → Rat) (s : ι → Rat) (i j : ι)
    (h : 0 ≤ M i j) : 0 ≤ edgeTerm M s i j :=
  Rat.mul_nonneg h Lean.Grind.OrderedRing.sq_nonneg

private theorem le_sum_pair (ids : List ι) (f : ι → Rat)
    (h : ∀ k ∈ ids, 0 ≤ f k) (i j : ι) (hi : i ∈ ids) (hj : j ∈ ids) (hne : i ≠ j) :
    f i + f j ≤ sumOver ids f := by
  induction ids with
  | nil => simp at hi
  | cons k ks ih =>
    have htail : ∀ a ∈ ks, 0 ≤ f a := fun a ha => h a (List.mem_cons_of_mem k ha)
    have hk := h k List.mem_cons_self
    simp only [sum_cons]
    rcases List.mem_cons.mp hi with he | hi
    · subst i
      have hj' := (List.mem_cons.mp hj).resolve_left hne.symm
      exact Rat.add_le_add_left.mpr (le_sum_of_mem ks f htail j hj')
    · rcases List.mem_cons.mp hj with he | hj
      · subst j
        rw [Rat.add_comm (f i)]
        exact Rat.add_le_add_left.mpr (le_sum_of_mem ks f htail i hi)
      · have ht := ih htail hi hj
        grind

theorem half_edge_le_energy (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j)
    (i j : ι) (hi : i ∈ ids) (hj : j ∈ ids) :
    (1 / 2) * edgeTerm M s i j ≤ pairedEnergy ids M s := by
  have hinner k hk := edge_term_nonneg M s i k (hn i hi k hk)
  have h1 := le_sum_of_mem ids (edgeTerm M s i) hinner j hj
  have houter k hk : 0 ≤ sumOver ids (edgeTerm M s k) :=
    sum_nonneg ids _ (fun a ha => edge_term_nonneg M s k a (hn k hk a ha))
  have h2 := le_sum_of_mem ids (fun k => sumOver ids (edgeTerm M s k)) houter i hi
  exact Rat.mul_le_mul_of_nonneg_left (Rat.le_trans h1 h2) (by decide +kernel)

/-- For a symmetric matrix, a single unordered pair contributes its full edge term. -/
theorem edge_le_energy (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hs : ∀ i ∈ ids, ∀ j ∈ ids, M i j = M j i)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j)
    (i j : ι) (hi : i ∈ ids) (hj : j ∈ ids) (hne : i ≠ j) :
    edgeTerm M s i j ≤ pairedEnergy ids M s := by
  let row (k : ι) := sumOver ids (edgeTerm M s k)
  have row_nonneg (k : ι) (hk : k ∈ ids) : 0 ≤ row k :=
    sum_nonneg ids _ (fun a ha => edge_term_nonneg M s k a (hn k hk a ha))
  have hiTerm : edgeTerm M s i j ≤ row i :=
    le_sum_of_mem ids _ (fun a ha => edge_term_nonneg M s i a (hn i hi a ha)) j hj
  have hjTerm : edgeTerm M s j i ≤ row j :=
    le_sum_of_mem ids _ (fun a ha => edge_term_nonneg M s j a (hn j hj a ha)) i hi
  have htop := le_sum_pair ids row row_nonneg i j hi hj hne
  have heq : edgeTerm M s j i = edgeTerm M s i j := by
    unfold edgeTerm
    rw [hs j hj i hi]
    grind
  have hsum : edgeTerm M s i j + edgeTerm M s i j ≤ pairSum ids (edgeTerm M s) := by
    change row i + row j ≤ pairSum ids (edgeTerm M s) at htop
    rw [heq] at hjTerm
    grind
  have hhalf := Rat.mul_le_mul_of_nonneg_left hsum (show 0 ≤ (1 / 2 : Rat) by decide +kernel)
  change (1 / 2 : Rat) * (edgeTerm M s i j + edgeTerm M s i j) ≤ pairedEnergy ids M s at hhalf
  grind

theorem energy_positive_of_edge (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j)
    (i j : ι) (hi : i ∈ ids) (hj : j ∈ ids) (hM : 0 < M i j) (hne : s i ≠ s j) :
    0 < pairedEnergy ids M s := by
  have hd : s i - s j ≠ 0 := by grind
  have he : 0 < edgeTerm M s i j := Rat.mul_pos hM (Lean.Grind.OrderedRing.sq_pos hd)
  have hp := Rat.mul_pos (show 0 < (1 / 2 : Rat) by decide +kernel) he
  have hu := half_edge_le_energy ids M s hn i j hi hj
  grind

theorem energy_zero_iff (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j) :
    pairedEnergy ids M s = 0 ↔ EdgeAgreement ids M s := by
  constructor
  · intro hz i hi j hj hp
    by_cases he : s i = s j
    · exact he
    · have hp := energy_positive_of_edge ids M s hn i j hi hj hp he
      rw [hz] at hp
      exact False.elim (Rat.lt_irrefl hp)
  · intro h
    have hzero : pairSum ids (edgeTerm M s) = pairSum ids (fun _ _ => 0) := by
      apply pair_congr
      intro i hi j hj
      by_cases hp : 0 < M i j
      · unfold edgeTerm
        rw [h i hi j hj hp]
        grind
      · have hz := Rat.le_antisymm (Rat.not_lt.mp hp) (hn i hi j hj)
        unfold edgeTerm
        rw [hz, Rat.zero_mul]
    change (1 / 2 : Rat) * pairSum ids (edgeTerm M s) = 0
    rw [hzero]
    simp only [pairSum, sum_zero, Rat.mul_zero]

theorem energy_positive_iff (ids : List ι) (M : ι → ι → Rat) (s : ι → Rat)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j) :
    0 < pairedEnergy ids M s ↔ SeparatingEdge ids M s := by
  constructor
  · intro hp
    by_cases he : SeparatingEdge ids M s
    · exact he
    · have hc : EdgeAgreement ids M s := by
        intro i hi j hj hM
        by_cases heq : s i = s j
        · exact heq
        · exact False.elim (he ⟨i, hi, j, hj, hM, heq⟩)
      have hz := (energy_zero_iff ids M s hn).mpr hc
      rw [hz] at hp
      exact False.elim (Rat.lt_irrefl hp)
  · rintro ⟨i, hi, j, hj, hM, hne⟩
    exact energy_positive_of_edge ids M s hn i j hi hj hM hne

theorem laplacian_zero_iff [DecidableEq ι] (ids : List ι) (nd : ids.Nodup)
    (M : ι → ι → Rat) (s : ι → Rat) (hs : ∀ i ∈ ids, ∀ j ∈ ids, M i j = M j i)
    (hn : ∀ i ∈ ids, ∀ j ∈ ids, 0 ≤ M i j) :
    matrixForm ids (laplacian ids M) s = 0 ↔ EdgeAgreement ids M s := by
  rw [laplacian_identity ids nd M s hs]
  exact energy_zero_iff ids M s hn

end MultiLabel
