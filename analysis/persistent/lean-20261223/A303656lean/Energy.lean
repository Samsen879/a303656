module

public import A303656lean.EnergyPair
public import A303656lean.NativeCounts

/-! ENERGY (E2). The signed sum runs over one finite order cutoff M.
The index set S can be the complete X_M or a smaller list of occupied cells. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

def heads (M : ℕ) := (upto M).filter fun k => k.Prime ∧ Odd k
def row (S : Finset Grid) (k : ℕ) := S.filter fun A => A.top = k

theorem mem_row {S : Finset Grid} {k : ℕ} {A : Grid} :
    A ∈ row S k ↔ A ∈ S ∧ A.top = k := mem_filter

theorem mem_heads {M : ℕ} {k : ℕ} :
    k ∈ heads M ↔ k.Prime ∧ Odd k ∧ k ≤ M := by
  rw [heads,mem_filter,mem_upto]
  exact ⟨fun h => ⟨h.2.1,h.2.2,h.1.2⟩,fun ⟨h,o,l⟩ => ⟨⟨h.pos,l⟩,h,o⟩⟩

theorem top_mem_heads {M : ℕ} {A : Grid} (ha : A ∈ cells M) : A.top ∈ heads M := by
  obtain ⟨h,hM⟩ := mem_cells.mp ha
  exact mem_heads.mpr ⟨h.top_prime,h.top_odd,h.top_le.trans hM⟩

theorem cellBill_rows {S : Finset Grid} {M : ℕ} (hs : S ⊆ cells M) (c : Grid → ℝ) :
    cellBill S c = ∑ k ∈ heads M, κ (schedC k) *
      ∑ A ∈ row S k, ∑ B ∈ row S k, c A * c B * A.core B k := by
  rw [cellBill,← sum_fiberwise_of_maps_to (s := S) (t := heads M) (g := Grid.top)
    (fun A h => top_mem_heads (hs h)) (fun A => ∑ B ∈ S, c A * c B * A.edge B)]
  apply sum_congr rfl
  intro k _
  rw [mul_sum]
  apply sum_congr rfl
  intro A ha
  rw [row,sum_filter,mul_sum]
  apply sum_congr rfl
  intro B _
  rw [edge,(mem_filter.mp ha).2]
  split <;> ring

namespace Energy

/-- A row's step function. The support may include additional zero cells. -/
def U (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) (z : ℝ) :=
  ∑ A ∈ S, price A c k *
    bit (a*d ∣ (A.low k).h ∧ b*e ∣ (A.low k).g ∧ f ∣ A.remD k ∧
      z * A.h ≤ d * (A.H : ℝ) ∧ z * A.g ≤ e * (A.H : ℝ))

def integral (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :=
  stepIntegral (S.image (fun A => height A d e)) (fun z => (U S c k d e a b f z)^2)

theorem U_eq (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) (z : ℝ) :
    U S c k d e a b f z =
      ∑ A ∈ S, cost A c k d e a b f * bit (z ≤ height A d e) := by
  apply sum_congr rfl
  intro A _
  rw [le_height, cost]
  simp only [bit_and,mul_assoc]

theorem integral_square (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :
    integral S c k d e a b f = ∑ A ∈ S, ∑ B ∈ S,
      cost A c k d e a b f * cost B c k d e a b f * overlap A B d e := by
  simp only [integral,U_eq]
  exact stair_square S (fun A => height A d e) (fun A => cost A c k d e a b f)
    (fun A _ => height_nonneg A d e)

def energyRow (M : ℕ) (S : Finset Grid) (c : Grid → ℝ) (k : ℕ) :=
  sum5 M fun d e a b f => coeff d e a b f * integral S c k d e a b f

theorem energyRow_eq {M : ℕ} {S : Finset Grid} (hs : S ⊆ cells M)
    (c : Grid → ℝ) (k : ℕ) :
    energyRow M S c k = ∑ A ∈ S, ∑ B ∈ S, c A * c B * A.core B k := by
  have e (d e a b f : ℕ) :
      coeff d e a b f * integral S c k d e a b f =
        ∑ A ∈ S, ∑ B ∈ S, packet A B c k d e a b f := by
    simp only [integral_square,mul_sum,packet]
  simp only [energyRow,e]
  rw [sum5_comm M S (fun d e a b f A => ∑ B ∈ S, packet A B c k d e a b f)]
  apply sum_congr rfl
  intro A ha
  rw [sum5_comm M S (fun d e a b f B => packet A B c k d e a b f)]
  exact sum_congr rfl fun _ _ => signed_pair (mem_cells.mp (hs ha)).2 c k

def J (M : ℕ) (c : Grid → ℝ) :=
  ∑ k ∈ heads M, κ (schedC k) * energyRow M (row (cells M) k) c k

theorem J_eq (M : ℕ) (c : Grid → ℝ) :
    J M c = cellBill (cells M) c := by
  rw [J,cellBill_rows (Subset.refl _)]
  apply sum_congr rfl
  intro k _
  rw [energyRow_eq (show row (cells M) k ⊆ cells M from filter_subset ..)]

theorem E2_finite {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    J M (multiplicity V) = tailBill V := by
  rw [J_eq,group_cells hv]

def EqualCondition (L : ℕ) (b : ℝ) := ∀ M : ℕ, 1 ≤ M → J M (E1 L) ≤ b

theorem P05 (L : ℕ) (b : ℝ) : TailBound L b ↔ EqualCondition L b := by
  rw [tail_iff_joint,EqualCondition,E1_eq]
  simp only [J_eq]

theorem T_iff_equal : TailCondition ↔ EqualCondition (10^7) (11 / 250) := by
  rw [TailCondition,show (44:ℝ) / 1000 = 11 / 250 by norm_num]
  exact P05 _ _

end Energy

end AC
