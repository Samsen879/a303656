import SharedCap

namespace SharedCap

def profile (rows : List Row) : List (Rat × Rat) :=
  rows.map (fun r => (r.loss, r.cap))

def ProfileValid (rows : List Row) : Prop :=
  ∀ r ∈ rows, 0 ≤ r.loss ∧ 0 ≤ r.cap

def totalCapacity (rows : List Row) : Rat := (rows.map Row.cap).sum

def zeroMasses (rows : List Row) : List Row := rows.map (fun r => { r with mass := 0 })

structure Fill where
  rows : List Row
  threshold : Rat
  deriving Repr

/-- Fill the next cap or finish at its loss, whichever the remaining mass permits. -/
def greedy : List Row → Rat → Fill
  | [], _ => ⟨[], 0⟩
  | r :: rs, Q =>
    if Q ≤ r.cap then
      ⟨{ r with mass := Q } :: zeroMasses rs, r.loss⟩
    else
      let rest := greedy rs (Q - r.cap)
      ⟨{ r with mass := r.cap } :: rest.rows, rest.threshold⟩

private theorem zero_profile (rows : List Row) : profile (zeroMasses rows) = profile rows := by
  simp only [profile, zeroMasses, List.map_map]
  rfl

theorem zero_mass_totals (rows : List Row) :
    totalMass (zeroMasses rows) = 0 ∧ totalLoss (zeroMasses rows) = 0 := by
  induction rows with
  | nil => exact ⟨rfl, rfl⟩
  | cons r rs ih =>
    change 0 + totalMass (zeroMasses rs) = 0 ∧ r.loss * 0 + totalLoss (zeroMasses rs) = 0
    simp only [ih.1, ih.2, Rat.mul_zero, Rat.zero_add, and_self]

private theorem zero_valid (rows : List Row) (h : ProfileValid rows) : Valid (zeroMasses rows) := by
  intro r hr
  obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hr
  exact ⟨(h a ha).1, Rat.le_refl, (h a ha).2⟩

theorem greedy_profile (rows : List Row) (Q : Rat) :
    profile (greedy rows Q).rows = profile rows := by
  induction rows generalizing Q with
  | nil => rfl
  | cons r rs ih =>
    by_cases h : Q ≤ r.cap
    · rw [greedy, if_pos h]
      change (r.loss, r.cap) :: profile (zeroMasses rs) = (r.loss, r.cap) :: profile rs
      rw [zero_profile]
    · rw [greedy, if_neg h]
      change (r.loss, r.cap) :: profile (greedy rs (Q - r.cap)).rows =
        (r.loss, r.cap) :: profile rs
      rw [ih]

theorem greedy_valid (rows : List Row) (Q : Rat) (h : ProfileValid rows) (hQ : 0 ≤ Q) :
    Valid (greedy rows Q).rows := by
  induction rows generalizing Q with
  | nil =>
    intro r hr
    simp [greedy] at hr
  | cons r rs ih =>
    have hr := h r List.mem_cons_self
    have ht : ProfileValid rs := fun a ha => h a (List.mem_cons_of_mem r ha)
    by_cases hc : Q ≤ r.cap
    · rw [greedy, if_pos hc]
      intro a ha
      rcases List.mem_cons.mp ha with he | hm
      · subst a
        exact ⟨hr.1, hQ, hc⟩
      · exact zero_valid rs ht a hm
    · have hrem : 0 ≤ Q - r.cap := by grind
      rw [greedy, if_neg hc]
      intro a ha
      rcases List.mem_cons.mp ha with he | hm
      · subst a
        exact ⟨hr.1, hr.2, Rat.le_refl⟩
      · exact ih (Q - r.cap) ht hrem a hm

private theorem capacity_nonneg (rows : List Row) (h : ProfileValid rows) :
    0 ≤ totalCapacity rows := by
  induction rows with
  | nil => exact Rat.le_refl
  | cons r rs ih =>
    exact Rat.add_nonneg (h r List.mem_cons_self).2
      (ih (fun a ha => h a (List.mem_cons_of_mem r ha)))

private theorem add_min (a b c : Rat) : a + min b c = min (a + b) (a + c) := by
  simp only [Rat.min_def, Rat.add_le_add_left]
  split <;> rfl

theorem greedy_total (rows : List Row) (Q : Rat) (h : ProfileValid rows) (hQ : 0 ≤ Q) :
    totalMass (greedy rows Q).rows = min Q (totalCapacity rows) := by
  induction rows generalizing Q with
  | nil =>
    change (0 : Rat) = min Q 0
    rw [Rat.min_def]
    split
    next hn => exact (Rat.le_antisymm hn hQ).symm
    next => rfl
  | cons r rs ih =>
    have ht : ProfileValid rs := fun a ha => h a (List.mem_cons_of_mem r ha)
    by_cases hc : Q ≤ r.cap
    · have hn := capacity_nonneg rs ht
      have hm : Q ≤ r.cap + totalCapacity rs := by grind
      rw [greedy, if_pos hc]
      change Q + totalMass (zeroMasses rs) = min Q (r.cap + totalCapacity rs)
      rw [(zero_mass_totals rs).1, Rat.add_zero, Rat.min_def, if_pos hm]
    · have hrem : 0 ≤ Q - r.cap := by grind
      rw [greedy, if_neg hc]
      change r.cap + totalMass (greedy rs (Q - r.cap)).rows = min Q (r.cap + totalCapacity rs)
      rw [ih (Q - r.cap) ht hrem, add_min]
      have he : r.cap + (Q - r.cap) = Q := by grind
      rw [he]

theorem greedy_under_cap (rows : List Row) (Q : Rat) (h : ProfileValid rows) (hQ : 0 ≤ Q) :
    totalMass (greedy rows Q).rows ≤ Q := by
  rw [greedy_total rows Q h hQ, Rat.min_def]
  split
  next => exact Rat.le_refl
  next hn => exact Rat.le_of_lt (Rat.not_le.mp hn)

theorem threshold_origin (rows : List Row) (Q : Rat) :
    (greedy rows Q).threshold = 0 ∨ ∃ r ∈ rows, (greedy rows Q).threshold = r.loss := by
  induction rows generalizing Q with
  | nil => exact Or.inl rfl
  | cons r rs ih =>
    by_cases hc : Q ≤ r.cap
    · rw [greedy, if_pos hc]
      exact Or.inr ⟨r, List.mem_cons_self, rfl⟩
    · rw [greedy, if_neg hc]
      rcases ih (Q - r.cap) with hz | ⟨a, ha, he⟩
      · exact Or.inl hz
      · exact Or.inr ⟨a, List.mem_cons_of_mem r ha, he⟩

theorem threshold_nonnegative (rows : List Row) (Q : Rat) (h : ProfileValid rows) :
    0 ≤ (greedy rows Q).threshold := by
  rcases threshold_origin rows Q with hz | ⟨r, hr, he⟩
  · rw [hz]; exact Rat.le_refl
  · rw [he]; exact (h r hr).1

end SharedCap
