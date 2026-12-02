import ProgressionExclusion

namespace PartialBatch

open ClipLedger SmallerFactor ReceiptFold

/-- Sorted half-open receipts within the lane, allowing internal and endpoint gaps. -/
def Valid (start stop : Nat) : List Clip → Prop
  | [] => start ≤ stop
  | c :: cs => start ≤ c.lo ∧ c.lo < c.hi ∧ Valid c.hi stop cs

def check (start stop : Nat) : List Clip → Bool
  | [] => decide (start ≤ stop)
  | c :: cs => decide (start ≤ c.lo ∧ c.lo < c.hi) && check c.hi stop cs

theorem check_iff (start stop : Nat) (cs : List Clip) :
    check start stop cs = true ↔ Valid start stop cs := by
  induction cs generalizing start with
  | nil => simp [check, Valid]
  | cons c cs ih => simp [check, Valid, ih, and_assoc]

private theorem start_le_stop {start stop : Nat} {cs : List Clip}
    (h : Valid start stop cs) : start ≤ stop := by
  induction cs generalizing start with
  | nil => exact h
  | cons c cs ih =>
    have hTail := ih h.2.2
    have ⟨hLo, hSpan, _⟩ := h
    omega

theorem interval_bounds {start stop : Nat} {cs : List Clip} (h : Valid start stop cs)
    {c : Clip} (hc : c ∈ cs) : start ≤ c.lo ∧ c.lo < c.hi ∧ c.hi ≤ stop := by
  induction cs generalizing start with
  | nil => simp at hc
  | cons d ds ih =>
    obtain ⟨hLo, hSpan, hTail⟩ := h
    rcases List.mem_cons.mp hc with rfl | hc
    · exact ⟨hLo, hSpan, start_le_stop hTail⟩
    · obtain ⟨hAddr, hw, hz⟩ := ih hTail hc
      exact ⟨by omega, hw, hz⟩

def Contains (cs : List Clip) (i : Nat) : Prop := ∃ c ∈ cs, c.Covers i

theorem contains_cons (c : Clip) (cs : List Clip) (i : Nat) :
    Contains (c :: cs) i ↔ c.Covers i ∨ Contains cs i := by
  constructor
  · rintro ⟨d, hd, h⟩
    rcases List.mem_cons.mp hd with rfl | hd
    · exact Or.inl h
    · exact Or.inr ⟨d, hd, h⟩
  · rintro (h | ⟨d, hd, h⟩)
    · exact ⟨c, List.mem_cons_self, h⟩
    · exact ⟨d, List.mem_cons_of_mem _ hd, h⟩

theorem contains_append (cs ds : List Clip) (i : Nat) :
    Contains (cs ++ ds) i ↔ Contains cs i ∨ Contains ds i := by
  constructor
  · rintro ⟨c, hc, hi⟩
    rcases List.mem_append.mp hc with hc | hc
    · exact Or.inl ⟨c, hc, hi⟩
    · exact Or.inr ⟨c, hc, hi⟩
  · rintro (⟨c, hc, hi⟩ | ⟨c, hc, hi⟩)
    · exact ⟨c, List.mem_append_left _ hc, hi⟩
    · exact ⟨c, List.mem_append_right _ hc, hi⟩

/-- Gap clips only use the two endpoints. Their IDs carry no receipt identity. -/
def gap (start stop : Nat) : List Clip :=
  if start < stop then [⟨0, 0, start, stop⟩] else []

def gaps (start stop : Nat) : List Clip → List Clip
  | [] => gap start stop
  | c :: cs => gap start c.lo ++ gaps c.hi stop cs

private theorem contains_gap (start stop i : Nat) :
    Contains (gap start stop) i ↔ start ≤ i ∧ i < stop := by
  by_cases h : start < stop
  · simp [gap, h, Contains, Clip.Covers]
  · have hn : ¬ (start ≤ i ∧ i < stop) := by omega
    simp [gap, h, Contains, hn]

/-- Exactly the unreceipted addresses, with no enumeration of the lane. -/
theorem gaps_iff {start stop : Nat} {cs : List Clip} (h : Valid start stop cs) (i : Nat) :
    Contains (gaps start stop cs) i ↔ start ≤ i ∧ i < stop ∧ ¬ Contains cs i := by
  induction cs generalizing start with
  | nil =>
    rw [gaps, contains_gap]
    simp [Contains]
  | cons c cs ih =>
    obtain ⟨hLo, hSpan, ht⟩ := h
    have hStop := start_le_stop ht
    have hTail : Contains cs i → c.hi ≤ i := by
      rintro ⟨d, hd, hCovers⟩
      exact Nat.le_trans (interval_bounds ht hd).1 hCovers.1
    rw [gaps, contains_append, contains_gap, ih ht, contains_cons]
    unfold Clip.Covers
    by_cases hC : Contains cs i
    · have hBound := hTail hC
      have hn : ¬ (start ≤ i ∧ i < c.lo) := by omega
      constructor
      · rintro (hl | ⟨_, _, hNo⟩)
        · exact False.elim (hn hl)
        · exact False.elim (hNo hC)
      · intro h
        exact False.elim (h.2.2 (Or.inr hC))
    · simp only [hC, not_false_eq_true, and_true, or_false]
      omega

def spanCount (cs : List Clip) : Nat := (cs.map (fun c => c.hi-c.lo)).sum

private theorem span_append (cs ds : List Clip) :
    spanCount (cs ++ ds) = spanCount cs + spanCount ds := by
  simp only [spanCount, List.map_append, List.sum_append_nat]

private theorem span_gap (start stop : Nat) : spanCount (gap start stop) = stop-start := by
  by_cases h : start < stop
  · simp [spanCount, gap, h]
  · have hz : stop-start = 0 := by omega
    simp [spanCount, gap, h, hz]

theorem count_partition {start stop : Nat} {cs : List Clip} (h : Valid start stop cs) :
    spanCount cs + spanCount (gaps start stop cs) = stop-start := by
  induction cs generalizing start with
  | nil =>
    rw [gaps, span_gap]
    simp [spanCount]
  | cons c cs ih =>
    obtain ⟨hLo, hSpan, ht⟩ := h
    have hStop := start_le_stop ht
    have hCount := ih ht
    rw [gaps, span_append, span_gap]
    change c.hi-c.lo + spanCount cs + (c.lo-start + spanCount (gaps c.hi stop cs)) = stop-start
    omega

private theorem weaken_start {start earlier stop : Nat} {cs : List Clip}
    (h : Valid start stop cs) (he : earlier ≤ start) : Valid earlier stop cs := by
  cases cs with
  | nil => exact Nat.le_trans he h
  | cons c cs => exact ⟨Nat.le_trans he h.1, h.2⟩

theorem omit_valid {start stop : Nat} {left right : List Clip} {c : Clip}
    (h : Valid start stop (left ++ c :: right)) : Valid start stop (left ++ right) := by
  induction left generalizing start with
  | nil =>
    exact weaken_start h.2.2 (Nat.le_trans h.1 (Nat.le_of_lt h.2.1))
  | cons a as ih => exact ⟨h.1, h.2.1, ih h.2.2⟩

private theorem omitted_disjoint {start stop i : Nat} {left right : List Clip} {c : Clip}
    (h : Valid start stop (left ++ c :: right)) (hi : c.Covers i) :
    ¬ Contains (left ++ right) i := by
  induction left generalizing start with
  | nil =>
    rintro ⟨d, hd, hc⟩
    have hb := (interval_bounds h.2.2 hd).1
    have hs := Nat.le_trans hb hc.1
    exact Nat.not_le_of_gt hi.2 hs
  | cons a as ih =>
    intro hc
    rcases (contains_cons a (as ++ right) i).mp hc with hc | hc
    · have hb := (interval_bounds h.2.2 (c := c)
        (List.mem_append_right as List.mem_cons_self)).1
      exact Nat.not_le_of_gt hc.2 (Nat.le_trans hb hi.1)
    · exact ih h.2.2 hc

/-- Omitting a specific receipt restores precisely its own half-open interval. -/
theorem omission_gaps_iff {start stop i : Nat} {left right : List Clip} {c : Clip}
    (h : Valid start stop (left ++ c :: right)) :
    Contains (gaps start stop (left ++ right)) i ↔
      Contains (gaps start stop (left ++ c :: right)) i ∨ c.Covers i := by
  rw [gaps_iff (omit_valid h), gaps_iff h, contains_append, contains_append, contains_cons]
  constructor
  · rintro ⟨hs, hz, hNo⟩
    by_cases hc : c.Covers i
    · exact Or.inr hc
    · exact Or.inl ⟨hs, hz, fun hh => by
        rcases hh with hh | (hh | hh)
        · exact hNo (Or.inl hh)
        · exact hc hh
        · exact hNo (Or.inr hh)⟩
  · rintro (⟨hs, hz, hNo⟩ | hc)
    · exact ⟨hs, hz, fun hh => by
        rcases hh with hh | hh
        · exact hNo (Or.inl hh)
        · exact hNo (Or.inr (Or.inr hh))⟩
    · have hb := interval_bounds h (List.mem_append_right left List.mem_cons_self)
      exact ⟨Nat.le_trans hb.1 hc.1, Nat.lt_of_lt_of_le hc.2 hb.2.2,
        fun hh => omitted_disjoint h hc ((contains_append ..).mpr hh)⟩

def folded (modulus : Nat) (rs : List Receipt) : Nat := modProduct modulus (rs.map Receipt.residue)

/-- Unit receipts exclude a divisor at a covered index even when other indices remain open. -/
theorem no_factor_at_covered {m i : Nat} {r : Progression} {rs : List Receipt}
    (hUnit : Nat.gcd (folded m rs) m = 1) (hAuth : Authentic m r rs)
    (hCovered : Contains (rs.map Receipt.clip) i) (hx : 1 < r.term i)
    (hDiv : r.term i ∣ m) : False := by
  obtain ⟨c, hc, hi⟩ := hCovered
  obtain ⟨rec, hr, rfl⟩ := List.mem_map.mp hc
  have hR : r.term i ∣ rec.residue := by
    rw [hAuth rec hr, modProduct_exact]
    exact (Nat.dvd_mod_iff hDiv).mpr
      (dvd_exactProduct_of_mem (term_mem_clip hi) (Nat.dvd_refl _))
  exact nonunit_of_shared_divisor hx hDiv hR (List.mem_map_of_mem hr) hUnit

theorem factor_requires_gap {m i : Nat} {r : Progression} {rs : List Receipt}
    (hValid : Valid 0 r.count (rs.map Receipt.clip))
    (hUnit : Nat.gcd (folded m rs) m = 1) (hAuth : Authentic m r rs)
    (hi : i < r.count) (hx : 1 < r.term i) (hDiv : r.term i ∣ m) :
    Contains (gaps 0 r.count (rs.map Receipt.clip)) i :=
  (gaps_iff hValid i).mpr ⟨Nat.zero_le _, hi,
    fun h => no_factor_at_covered hUnit hAuth h hx hDiv⟩

end PartialBatch
