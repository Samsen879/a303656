module

public import A303656lean.PositiveForm

/-! ENERGY (E3), in the paper's equivalent formulation by all finite cutoffs.
The bound on the bilinear extension also applies to two different panels. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

def crossBill (S : Finset Grid) (c c' : Grid → ℝ) :=
  ∑ A ∈ S, ∑ B ∈ S, c A * c' B * A.edge B

theorem cells_mono {M N : ℕ} (hm : M ≤ N) : cells M ⊆ cells N := by
  intro A ha
  obtain ⟨h,h'⟩ := mem_cells.mp ha
  exact mem_cells.mpr ⟨h,h'.trans hm⟩

theorem E1_nonneg (L : ℕ) (A : Grid) : 0 ≤ E1 L A := by
  rw [E1_eq,nativeCount]
  positivity

theorem multiplicity_nonneg (V : Panel) (A : Grid) : 0 ≤ multiplicity V A := by
  rw [multiplicity]
  positivity

namespace Positive

def form (M : ℕ) (c c' : Grid → ℝ) :=
  ∑ k ∈ heads M, κ (schedC k) * formRow M (row (cells M) k) c c' k

def Tplus (M : ℕ) (c : Grid → ℝ) :=
  ∑ k ∈ heads M, κ (schedC k) *
    ∑ d ∈ odds M, ∑ e ∈ odds M, b d e * Z (row (cells M) k) c k d e ^ 2

def price (A B : Grid) : ℝ :=
  if B.top = A.top then κ (schedC A.top) * cap A B A.top else 0

theorem edge_le_price (A B : Grid) : A.edge B ≤ price A B := by
  rw [edge,price]
  split
  · exact mul_le_mul_of_nonneg_left (cap_bound ..) (κ_pos (validC _).1 (validC _).2).le
  · exact le_rfl

theorem Tplus_eq (M : ℕ) (c : Grid → ℝ) : Tplus M c = form M c c := by
  simp only [Tplus,form,formRow,sq,mul_assoc]

theorem form_pairs (M : ℕ) (c c' : Grid → ℝ) :
    form M c c' = ∑ A ∈ cells M, ∑ B ∈ cells M, c A * c' B * price A B := by
  rw [form,← sum_fiberwise_of_maps_to (s := cells M) (t := heads M) (g := Grid.top)
    (fun _ h => top_mem_heads h) (fun A => ∑ B ∈ cells M, c A * c' B * price A B)]
  apply sum_congr rfl
  intro k _
  rw [formRow_eq (show row (cells M) k ⊆ cells M from filter_subset ..),mul_sum]
  apply sum_congr rfl
  intro A ha
  rw [row,sum_filter,mul_sum]
  apply sum_congr rfl
  intro B _
  rw [price,(mem_filter.mp ha).2]
  split <;> ring

theorem cross_le_form {c c' : Grid → ℝ} (hc : ∀ A, 0 ≤ c A)
    (hc' : ∀ A, 0 ≤ c' A) (M : ℕ) :
    crossBill (cells M) c c' ≤ form M c c' := by
  rw [form_pairs]
  exact sum_le_sum fun A _ => sum_le_sum fun B _ =>
    mul_le_mul_of_nonneg_left (edge_le_price ..) (mul_nonneg (hc A) (hc' B))

theorem E3_bound {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) (M : ℕ) :
    cellBill (cells M) c ≤ Tplus M c := by
  rw [Tplus_eq]
  exact cross_le_form hc hc M

theorem E3_exact {M : ℕ} {c : Grid → ℝ}
    (hs : ∀ A ∈ cells M, c A ≠ 0 → A.h = A.g) :
    cellBill (cells M) c = Tplus M c := by
  rw [Tplus_eq,form_pairs,cellBill]
  apply sum_congr rfl
  intro A ha
  apply sum_congr rfl
  intro B hb
  by_cases h : c A = 0
  · simp [h]
  by_cases h' : c B = 0
  · simp [h']
  rw [edge,price,cap_exact (hs _ ha h) (hs _ hb h')]

theorem E3_mono {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) : Monotone (fun M => Tplus M c) := by
  intro M N h
  have hp (A B : Grid) : 0 ≤ c A * c B * price A B :=
    mul_nonneg (mul_nonneg (hc _) (hc _)) ((edge_nonneg A B).trans (edge_le_price ..))
  simp only [Tplus_eq,form_pairs]
  exact (sum_le_sum fun A _ => sum_le_sum_of_subset_of_nonneg (cells_mono h)
    (fun B _ _ => hp A B)).trans (sum_le_sum_of_subset_of_nonneg (cells_mono h)
      (fun _ _ _ => sum_nonneg fun _ _ => hp ..))

def PlusCondition (L : ℕ) (t : ℝ) : Prop := ∀ M, 1 ≤ M → Tplus M (E1 L) ≤ t

theorem plus_implies_equal {L : ℕ} {t : ℝ} (h : PlusCondition L t) :
    Energy.EqualCondition L t := by
  intro M hm
  rw [Energy.J_eq]
  exact (E3_bound (E1_nonneg _) M).trans (h M hm)

theorem plus_implies_T (h : PlusCondition (10^7) (11/250)) : TailCondition := by
  exact Energy.T_iff_equal.mpr (plus_implies_equal h)

end Positive

end AC
