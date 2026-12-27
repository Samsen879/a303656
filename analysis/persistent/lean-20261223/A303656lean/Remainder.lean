module

public import A303656lean.Diagonal

/-! ENERGY (E8). Splitting the count inside a cell is allowed. -/

@[expose] public noncomputable section

namespace AC

open Grid Finset

theorem cross_comm (S : Finset Grid) (c c' : Grid → ℝ) :
    crossBill S c c' = crossBill S c' c := by
  rw [crossBill,crossBill,sum_comm]
  exact sum_congr rfl fun A _ => sum_congr rfl fun B _ => by rw [edge_comm,mul_comm (c B)]

theorem cellBill_add (S : Finset Grid) (c c' : Grid → ℝ) :
    cellBill S (c+c') = cellBill S c + 2 * crossBill S c c' + cellBill S c' := by
  rw [two_mul]
  rw (occs := .pos [2]) [cross_comm S c c']
  simp only [cellBill,crossBill,Pi.add_apply,← sum_add_distrib]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

namespace Positive

def indices (M : ℕ) := heads M ×ˢ odds M ×ˢ odds M

def feature (M : ℕ) (c : Grid → ℝ) (i : ℕ × ℕ × ℕ) : ℝ :=
  √(κ (schedC i.1) * b i.2.1 i.2.2) * Z (row (cells M) i.1) c i.1 i.2.1 i.2.2

theorem form_dot (M : ℕ) (c c' : Grid → ℝ) :
    form M c c' = ∑ i ∈ indices M, feature M c i * feature M c' i := by
  simp only [form,formRow,indices,sum_product,mul_sum,feature]
  refine sum_congr rfl fun k _ => sum_congr rfl fun d hd => sum_congr rfl fun e he => ?_
  have hp : 0 < b d e :=
    b_pos (odd_pos (mem_odds.mp hd).1) (odd_pos (mem_odds.mp he).1)
  rw [mul_mul_mul_comm (√_) _ (√_),← sq,Real.sq_sqrt
    (mul_pos (κ_pos (validC k).1 (validC k).2) hp).le]
  ring

theorem norm_sq (M : ℕ) (c : Grid → ℝ) :
    Tplus M c = ∑ i ∈ indices M, feature M c i ^ 2 := by
  simp only [Tplus_eq,form_dot,sq]

theorem Tplus_nonneg (M : ℕ) (c : Grid → ℝ) : 0 ≤ Tplus M c := by
  rw [norm_sq]
  exact sum_nonneg fun _ _ => sq_nonneg _

theorem cauchy {M : ℕ} {c c' : Grid → ℝ} {η ξ : ℝ}
    (ha : Tplus M c ≤ η) (hb : Tplus M c' ≤ ξ) :
    form M c c' ≤ √(η * ξ) := by
  apply Real.le_sqrt_of_sq_le
  apply le_trans _ (mul_le_mul ha hb (Tplus_nonneg ..) ((Tplus_nonneg ..).trans ha))
  rw [form_dot,norm_sq,norm_sq]
  exact sum_mul_sq_le_sq_mul_sq ..

theorem E8_finite {M : ℕ} {c c' : Grid → ℝ} {β η ξ : ℝ}
    (hc : ∀ A, 0 ≤ c A) (hc' : ∀ A, 0 ≤ c' A)
    (hβ : cellBill (cells M) c ≤ β) (hη : Tplus M c ≤ η) (hξ : Tplus M c' ≤ ξ) :
    cellBill (cells M) (c+c') ≤ β + 2 * √(η * ξ) + ξ := by
  rw [cellBill_add]
  exact add_le_add (add_le_add hβ (mul_le_mul_of_nonneg_left
    ((cross_le_form hc hc' _).trans (cauchy hη hξ)) (by norm_num)))
    ((E3_bound hc' M).trans hξ)

theorem Tplus_panel {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    Tplus M (multiplicity V) = ∑ p ∈ V, ∑ q ∈ V, price p.grid q.grid := by
  rw [Tplus_eq,form_pairs]
  exact (group_pairs (fun p hp => mem_cells.mpr ⟨p.valid,hv p hp⟩) price).symm

theorem multiplicity_union {U V : Panel} (hd : Disjoint U V) :
    multiplicity (U ∪ V) = multiplicity U + multiplicity V := by
  funext A
  rw [Pi.add_apply,multiplicity,multiplicity,multiplicity,agreeCell,filter_union,
    card_union_of_disjoint (hd.mono (filter_subset ..) (filter_subset ..)),Nat.cast_add]
  rfl

theorem E8_panels {M : ℕ} {U V : Panel} {β η ξ : ℝ} (hd : Disjoint U V)
    (hv : ∀ p ∈ U ∪ V, p.grid.D ≤ M) (hβ : tailBill U ≤ β)
    (hη : Tplus M (multiplicity U) ≤ η) (hξ : Tplus M (multiplicity V) ≤ ξ) :
    tailBill (U ∪ V) ≤ β + 2 * √(η * ξ) + ξ := by
  rw [group_cells hv,multiplicity_union hd]
  rw [group_cells (M := M) (fun p hp => hv p (mem_union_left _ hp))] at hβ
  exact E8_finite (multiplicity_nonneg U) (multiplicity_nonneg V) hβ hη hξ

theorem remainder_nonneg {L : ℕ} {V : Panel} (h : Beyond L V) (A : Grid) :
    0 ≤ (E1 L - multiplicity V) A := by
  rw [Pi.sub_apply,sub_nonneg,E1_eq,multiplicity,nativeCount,Nat.cast_le]
  apply card_le_card
  intro p hp
  obtain ⟨hp,he⟩ := mem_filter.mp hp
  exact mem_nativeCell.mpr ⟨h p hp,he⟩

theorem E8 {L M₀ : ℕ} {V : Panel} {β η ξ : ℝ} (h : Beyond L V)
    (hv : ∀ p ∈ V, p.grid.D ≤ M₀) (hβ : tailBill V ≤ β)
    (hη : Tplus M₀ (multiplicity V) ≤ η)
    (hξ : ∀ M, 1 ≤ M → Tplus M (E1 L - multiplicity V) ≤ ξ) :
    TailBound L (β + 2 * √(η * ξ) + ξ) := by
  rw [tail_iff_joint,← E1_eq]
  intro M hm
  let N := max M M₀
  have hn : ∀ p ∈ V, p.grid.D ≤ N := fun p hp => (hv p hp).trans (le_max_right ..)
  have h₁ : cellBill (cells N) (multiplicity V) ≤ β := (group_cells hn).symm.trans_le hβ
  have h₂ : Tplus N (multiplicity V) ≤ η := by rw [Tplus_panel hn,← Tplus_panel hv]; exact hη
  have h₃ := E8_finite (multiplicity_nonneg V) (remainder_nonneg h)
    h₁ h₂ (hξ N (hm.trans (le_max_left ..)))
  rw [add_sub_cancel] at h₃
  exact (cellBill_mono (cells_mono (le_max_left M M₀)) (E1_nonneg _)).trans h₃

end Positive

end AC
