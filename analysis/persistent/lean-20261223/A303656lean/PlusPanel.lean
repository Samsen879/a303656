module

public import A303656lean.Plus

@[expose] public noncomputable section

namespace AC

open Finset Grid AC.Positive

theorem occupied {V : Panel} {A : Grid} (hc : multiplicity V A ≠ 0) :
    ∃ p ∈ V, p.grid = A := by
  have h : (agreeCell V A).Nonempty := card_pos.mp (Nat.pos_of_ne_zero
    (fun h => hc (by rw [multiplicity,h,Nat.cast_zero])))
  obtain ⟨p,hp⟩ := h
  exact ⟨p,mem_filter.mp hp⟩

theorem Positive.E3_panel {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    tailBill V ≤ Tplus M (multiplicity V) := by
  rw [group_cells hv]
  exact E3_bound (multiplicity_nonneg _) _

theorem Positive.E3_equal_panel {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M)
    (he : ∀ p ∈ V, p.h = p.g) : tailBill V = Tplus M (multiplicity V) := by
  rw [group_cells hv]
  apply E3_exact
  intro A _ h
  obtain ⟨p,hp,rfl⟩ := occupied h
  exact he _ hp

theorem Positive.Tplus_congr {M : ℕ} {c c' : Grid → ℝ}
    (h : ∀ A ∈ cells M, c A = c' A) : Tplus M c = Tplus M c' := by
  rw [Tplus_eq,Tplus_eq,form_pairs,form_pairs]
  exact sum_congr rfl fun A ha => sum_congr rfl fun B hb => by rw [h A ha,h B hb]

theorem Positive.E3_cut (L M : ℕ) :
    tailBill (jointCut L M) ≤ Tplus M (E1 L) := by
  rw [jointCut_bill,← E1_eq]
  exact E3_bound (E1_nonneg _) M

end AC
