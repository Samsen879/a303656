import SparseWheel

namespace BinaryRank

/-- Fuel bounds the current interval width. Each recursive call bisects it. -/
private def search (a : Array Nat) (key : Nat) :
    Nat → (lo hi : Nat) → hi ≤ a.size → Nat
  | 0, lo, _, _ => lo
  | fuel+1, lo, hi, hSize =>
    if h : lo < hi then
      let mid := lo+(hi-lo)/2
      have hm : mid < hi := by dsimp [mid]; omega
      if a[mid]'(by omega) < key then search a key fuel (mid+1) hi hSize
      else search a key fuel lo mid (by omega)
    else lo

def rank (a : Array Nat) (key : Nat) : Nat :=
  search a key a.size 0 a.size (Nat.le_refl _)

/-- Both possible successor widths are at most half of the current width. -/
theorem bisect_width (lo hi : Nat) :
    let mid := lo+(hi-lo)/2
    mid-lo = (hi-lo)/2 ∧ hi-(mid+1) ≤ (hi-lo)/2 := by
  dsimp
  omega

private theorem sorted_le {a : Array Nat} (hs : a.toList.Pairwise (· ≤ ·))
    {i j : Nat} (hi : i < a.size) (hj : j < a.size) (hij : i ≤ j) :
    a[i] ≤ a[j] := by
  rcases Nat.lt_or_eq_of_le hij with h | rfl
  · simpa only [Array.getElem_toList] using
      (List.pairwise_iff_getElem.mp hs) i j (by simpa using hi) (by simpa using hj) h
  · exact Nat.le_refl _

private theorem closed {a : Array Nat} {key lo hi : Nat} (he : hi = lo)
    (hLow : ∀ i (hi : i < a.size), i < lo → a[i] < key)
    (hHigh : ∀ i (hj : i < a.size), hi ≤ i → key ≤ a[i]) :
    lo ≤ lo ∧ lo ≤ hi ∧ ∀ i (h : i < a.size), a[i] < key ↔ i < lo := by
  refine ⟨Nat.le_refl _, by omega, fun i h => ⟨?_, hLow i h⟩⟩
  intro hx
  by_cases hn : i < lo
  · exact hn
  · have hy := hHigh i h (by omega)
    omega

private theorem search_spec {a : Array Nat} {key : Nat} (hs : a.toList.Pairwise (· ≤ ·))
    (fuel lo hi : Nat) (hSize : hi ≤ a.size) (hOrder : lo ≤ hi) (hFuel : hi-lo ≤ fuel)
    (hLow : ∀ i (hi : i < a.size), i < lo → a[i] < key)
    (hHigh : ∀ i (hj : i < a.size), hi ≤ i → key ≤ a[i]) :
    let r := search a key fuel lo hi hSize
    lo ≤ r ∧ r ≤ hi ∧ ∀ i (h : i < a.size), a[i] < key ↔ i < r := by
  induction fuel generalizing lo hi with
  | zero =>
    exact closed (by omega) hLow hHigh
  | succ fuel ih =>
    simp only [search]
    split
    · rename_i h
      let mid := lo+(hi-lo)/2
      have hml : lo ≤ mid := by omega
      have hmh : mid < hi := by dsimp [mid]; omega
      have hma : mid < a.size := by omega
      change _ ≤ (if a[mid] < key then search a key fuel (mid+1) hi hSize
        else search a key fuel lo mid (by omega)) ∧ _
      split
      · rename_i hlt
        have newLow (i : Nat) (hi' : i < a.size) (hiMid : i < mid+1) : a[i] < key :=
          Nat.lt_of_le_of_lt (sorted_le hs hi' hma (by omega)) hlt
        obtain ⟨h₁,h₂,h₃⟩ := ih (mid+1) hi hSize (by omega) (by omega) newLow hHigh
        exact ⟨by omega,h₂,h₃⟩
      · rename_i hge
        have newHigh (i : Nat) (hi' : i < a.size) (hiMid : mid ≤ i) : key ≤ a[i] :=
          Nat.le_trans (by omega) (sorted_le hs hma hi' hiMid)
        obtain ⟨h₁,h₂,h₃⟩ := ih lo mid (by omega) hml (by omega) hLow newHigh
        exact ⟨h₁,Nat.le_trans h₂ (Nat.le_of_lt hmh),h₃⟩
    · rename_i h
      exact closed (by omega) hLow hHigh

theorem rank_spec {a : Array Nat} {key : Nat} (hs : a.toList.Pairwise (· ≤ ·)) :
    rank a key ≤ a.size ∧ ∀ i (h : i < a.size), a[i] < key ↔ i < rank a key := by
  exact (search_spec hs a.size 0 a.size (Nat.le_refl _) (Nat.zero_le _) (by simp)
    (fun _ _ h => (Nat.not_lt_zero _ h).elim) (fun _ h hi => (Nat.not_lt_of_ge hi h).elim)).2

private theorem prefixFacts {l : List Nat} {p : Nat → Bool} {k : Nat}
    (h : ∀ i (hi : i < l.length), p l[i] = true ↔ i < k) :
    (∀ x ∈ l.take k, p x) ∧ (∀ x ∈ l.drop k, ¬ p x) := by
  constructor
  · intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp hx
    have hi' : i < l.length := Nat.lt_of_lt_of_le hi (List.length_take_le' k l)
    have hik : i < k := Nat.lt_of_lt_of_le hi (List.length_take_le k l)
    simpa only [List.getElem_take] using (h i hi').mpr hik
  · intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_iff_getElem.mp hx
    have hi' : k+i < l.length := by rw [List.length_drop] at hi; omega
    rw [List.getElem_drop, h (k+i) hi']
    omega

private theorem prefixCut {l : List Nat} {p : Nat → Bool} {k : Nat}
    (h : ∀ i (hi : i < l.length), p l[i] = true ↔ i < k) :
    l.takeWhile p = l.take k ∧ l.dropWhile p = l.drop k := by
  obtain ⟨hp, hn⟩ := prefixFacts h
  have hTail : (l.drop k).takeWhile p = [] ∧ (l.drop k).dropWhile p = l.drop k := by
    generalize hEq : l.drop k = tail at hn ⊢
    cases tail with
    | nil => exact ⟨rfl,rfl⟩
    | cons x xs =>
      have hx : p x = false := by
        cases hpx : p x
        · rfl
        · exact (hn x (by simp) hpx).elim
      simp [hx]
  constructor
  · conv => lhs; rw [← List.take_append_drop k l]
    rw [List.takeWhile_append_of_pos hp, hTail.1, List.append_nil]
  · conv => lhs; rw [← List.take_append_drop k l]
    rw [List.dropWhile_append_of_pos hp, hTail.2]

private theorem list_rank_spec {a : Array Nat} {key : Nat}
    (hs : a.toList.Pairwise (· ≤ ·)) :
    ∀ i (h : i < a.toList.length), decide (a.toList[i] < key) = true ↔ i < rank a key := by
  intro i h
  have hi : i < a.size := by simpa using h
  simpa only [Array.getElem_toList, decide_eq_true_eq] using (rank_spec hs).2 i hi

theorem rank_eq_count {a : Array Nat} {key : Nat} (hs : a.toList.Pairwise (· ≤ ·)) :
    rank a key = a.toList.countP (fun x => decide (x < key)) := by
  obtain ⟨hp, hn⟩ := prefixFacts (p := fun x => decide (x < key)) (list_rank_spec hs (key := key))
  conv => rhs; rw [← List.take_append_drop (rank a key) a.toList]
  rw [List.countP_append, List.countP_eq_length.mpr hp, List.countP_eq_zero.mpr hn,
    Nat.add_zero, List.length_take_of_le]
  simpa using (rank_spec hs (key := key)).1

def sliceCount (a : Array Nat) (lo hi : Nat) : Nat := rank a hi-rank a lo

/-- This is literal equality of lists, so it also preserves boundary duplicates. -/
theorem slice_eq_take_drop {a : Array Nat} {lo hi : Nat} (hs : a.toList.Pairwise (· ≤ ·)) :
    SparseWheel.slice lo hi a.toList = (a.toList.drop (rank a lo)).take (sliceCount a lo hi) := by
  rw [SparseWheel.slice, (prefixCut (list_rank_spec hs (key := lo))).2]
  apply (prefixCut (p := fun x => decide (x < hi)) (k := sliceCount a lo hi) ?_).1
  intro i h
  have hi' : rank a lo+i < a.toList.length := by rw [List.length_drop] at h; omega
  rw [List.getElem_drop, list_rank_spec hs (rank a lo+i) hi']
  unfold sliceCount
  omega

theorem sliceCount_correct {a : Array Nat} {lo hi : Nat} (hs : a.toList.Pairwise (· ≤ ·)) :
    sliceCount a lo hi = (SparseWheel.slice lo hi a.toList).length := by
  rw [slice_eq_take_drop hs]
  symm
  apply List.length_take_of_le
  rw [List.length_drop]
  have h := (rank_spec hs (key := hi)).1
  simp only [Array.length_toList] at *
  unfold sliceCount
  omega

/-- One cyclic slice, with a separate head count only when it crosses the seam. -/
def cyclicCount (a : Array Nat) (q start width : Nat) : Nat :=
  if start+width ≤ q then sliceCount a start (start+width)
  else sliceCount a start q + sliceCount a 0 (start+width-q)

theorem cyclicCount_correct {a : Array Nat} {q start width : Nat}
    (hs : a.toList.Pairwise (· ≤ ·)) :
    cyclicCount a q start width = (SparseWheel.cyclicSlice q start width a.toList).length := by
  unfold cyclicCount SparseWheel.cyclicSlice
  split <;> simp only [sliceCount_correct hs, List.length_append]

end BinaryRank
