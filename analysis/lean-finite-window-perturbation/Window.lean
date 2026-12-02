import SignedSupport

namespace WindowPerturb

open SignedSupport (Atom integral moment support indicator)

structure Row where
  source : Rat
  weighted : Rat
  mass : Rat
  deriving Repr, DecidableEq

def Row.Valid (r : Row) : Prop :=
  0 ≤ r.mass ∧ 0 ≤ r.source ∧ 0 ≤ r.weighted ∧ (0 < r.source ↔ 0 < r.weighted)

def Valid (xs : List Row) : Prop := ∀ r ∈ xs, r.Valid

def sourceAtoms (xs : List Row) : List Atom := xs.map (fun r => ⟨r.source, r.mass⟩)

def scoreAtoms (xs : List Row) : List Atom := xs.map (fun r => ⟨r.weighted, r.mass⟩)

theorem source_valid (xs : List Row) (h : Valid xs) : SignedSupport.Valid (sourceAtoms xs) := by
  intro a ha
  obtain ⟨r, hr, rfl⟩ := List.mem_map.mp ha
  exact ⟨(h r hr).2.1, (h r hr).1⟩

theorem score_valid (xs : List Row) (h : Valid xs) : SignedSupport.Valid (scoreAtoms xs) := by
  intro a ha
  obtain ⟨r, hr, rfl⟩ := List.mem_map.mp ha
  exact ⟨(h r hr).2.2.1, (h r hr).1⟩

theorem support_preserved (xs : List Row) (h : Valid xs) :
    support (scoreAtoms xs) = support (sourceAtoms xs) := by
  unfold support SignedSupport.integral scoreAtoms sourceAtoms
  simp only [List.map_map]
  apply congrArg List.sum
  apply List.map_congr_left
  intro r hr
  change r.mass * indicator r.weighted = r.mass * indicator r.source
  have hp := (h r hr).2.2.2
  by_cases hs : 0 < r.source
  · simp [indicator, hs, hp.mp hs]
  · have hw : ¬0 < r.weighted := fun ht => hs (hp.mpr ht)
    simp [indicator, hs, hw]

theorem source_zero_iff (r : Row) (h : r.Valid) : r.source = 0 ↔ r.weighted = 0 := by
  obtain ⟨_, ha, hb, hs⟩ := h
  constructor
  · intro h0
    have hn : ¬0 < r.weighted := fun hp => Rat.lt_irrefl (h0 ▸ hs.mpr hp)
    exact Rat.le_antisymm (Rat.not_lt.mp hn) hb
  · intro h0
    have hn : ¬0 < r.source := fun hp => Rat.lt_irrefl (h0 ▸ hs.mp hp)
    exact Rat.le_antisymm (Rat.not_lt.mp hn) ha

/-- Components are pairs of a nonnegative count and a strictly positive score. -/
def Row.ofCounts (mass : Rat) (xs : List (Rat × Rat)) : Row :=
  ⟨(xs.map Prod.fst).sum, (xs.map (fun p => p.1 * p.2)).sum, mass⟩

theorem of_counts_valid (mass : Rat) (hm : 0 ≤ mass) (xs : List (Rat × Rat))
    (h : ∀ p ∈ xs, 0 ≤ p.1 ∧ 0 < p.2) : (Row.ofCounts mass xs).Valid := by
  induction xs with
  | nil =>
    exact ⟨hm, Rat.le_refl, Rat.le_refl, Iff.rfl⟩
  | cons p xs ih =>
    obtain ⟨ha, hv⟩ := h p List.mem_cons_self
    obtain ⟨_, ht, hu, hi⟩ := ih (fun r hr => h r (List.mem_cons_of_mem p hr))
    change 0 ≤ (Row.ofCounts mass xs).source at ht
    change 0 ≤ (Row.ofCounts mass xs).weighted at hu
    change (0 < (Row.ofCounts mass xs).source ↔ 0 < (Row.ofCounts mass xs).weighted) at hi
    change 0 ≤ mass ∧ 0 ≤ p.1 + (Row.ofCounts mass xs).source ∧
      0 ≤ p.1 * p.2 + (Row.ofCounts mass xs).weighted ∧
      (0 < p.1 + (Row.ofCounts mass xs).source ↔ 0 < p.1 * p.2 + (Row.ofCounts mass xs).weighted)
    have hn := Rat.mul_nonneg ha (Rat.le_of_lt hv)
    have hp := Rat.mul_pos_iff_of_pos_right (a := p.1) hv
    exact ⟨hm, Rat.add_nonneg ha ht, Rat.add_nonneg hn hu, by grind⟩

theorem moment_nonneg (xs : List Atom) (h : SignedSupport.Valid xs) (k : Nat) :
    0 ≤ moment xs k := by
  induction xs with
  | nil => exact Rat.le_refl
  | cons a xs ih =>
    change 0 ≤ a.weight * a.height ^ k + moment xs k
    have ha := h a List.mem_cons_self
    exact Rat.add_nonneg (Rat.mul_nonneg ha.2 (Rat.pow_nonneg ha.1))
      (ih (fun b hb => h b (List.mem_cons_of_mem a hb)))

theorem second_positive_of_first (xs : List Atom) (h : SignedSupport.Valid xs)
    (hp : 0 < moment xs 1) : 0 < moment xs 2 := by
  induction xs with
  | nil =>
    exact False.elim (Rat.lt_irrefl hp)
  | cons a xs ih =>
    have ha := h a List.mem_cons_self
    have ht : SignedSupport.Valid xs := fun b hb => h b (List.mem_cons_of_mem a hb)
    change 0 < a.weight * a.height ^ 1 + moment xs 1 at hp
    rw [Rat.pow_one] at hp
    change 0 < a.weight * a.height ^ 2 + moment xs 2
    rw [Rat.pow_succ _ 1, Rat.pow_one, ← Rat.mul_assoc]
    have hn := Rat.mul_nonneg ha.2 ha.1
    by_cases hx : 0 < a.weight * a.height
    · have hh : 0 < a.height := by
        by_cases hh : 0 < a.height
        · exact hh
        · have hz := Rat.le_antisymm (Rat.not_lt.mp hh) ha.1
          rw [hz, Rat.mul_zero] at hx
          exact False.elim (Rat.lt_irrefl hx)
      have hp2 := Rat.mul_pos hx hh
      have hn2 := moment_nonneg xs ht 2
      grind
    · have h0 := Rat.le_antisymm (Rat.not_lt.mp hx) hn
      rw [h0, Rat.zero_add] at hp
      rw [h0, Rat.zero_mul, Rat.zero_add]
      exact ih ht hp

end WindowPerturb
