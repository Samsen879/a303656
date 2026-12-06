import Std

namespace SparseWheel

def Canonical (q : Nat) (xs : List Nat) : Prop := ∀ x ∈ xs, x < q

def scale (q inv x : Nat) : Nat := (x * inv) % q

/-- The nonnegative distance from z to t on the cyclic interval of length q. -/
def distance (q z t : Nat) : Nat := if z ≤ t then t - z else t + q - z

theorem distance_lt {q z t : Nat} (hz : z < q) (ht : t < q) :
    distance q z t < q := by
  unfold distance
  split <;> omega

theorem rotate_distance {q z t : Nat} (hz : z < q) (ht : t < q) :
    (z + distance q z t) % q = t := by
  unfold distance
  split
  · rw [show z + (t-z) = t by omega, Nat.mod_eq_of_lt ht]
  · rw [show z + (t+q-z) = t+q by omega, Nat.add_mod_right, Nat.mod_eq_of_lt ht]

theorem distance_rotate {q z j : Nat} (hz : z < q) (hj : j < q) :
    distance q z ((z+j)%q) = j := by
  by_cases h : z+j < q
  · rw [Nat.mod_eq_of_lt h, distance, if_pos (by omega : z ≤ z+j)]
    omega
  · have hh : z+j-q < q := by omega
    rw [Nat.mod_eq_sub_mod (by omega : q ≤ z+j), Nat.mod_eq_of_lt hh, distance,
      if_neg (by omega : ¬ z ≤ z+j-q)]
    omega

theorem scale_back {q m inv : Nat} (h : m*inv % q = 1) (x : Nat) :
    scale q m (scale q inv x) = x%q := by
  unfold scale
  rw [Nat.mod_mul_mod, Nat.mul_assoc, Nat.mul_comm inv m, ← Nat.mul_mod_mod, h, Nat.mul_one]

theorem scale_row {q m inv : Nat} (h : m*inv % q = 1) (a j : Nat) :
    scale q inv (a+m*j) = (scale q inv a + j)%q := by
  have hh : (m*inv*j)%q = j%q := by
    rw [← Nat.mod_mul_mod (m*inv) j q, h, Nat.one_mul]
  unfold scale
  rw [Nat.add_mul, Nat.mul_right_comm m j inv, Nat.add_mod (a*inv), hh, Nat.add_mod_mod]

private theorem take_lt (xs : List Nat) (b : Nat) (h : xs.Pairwise (· ≤ ·)) :
    xs.takeWhile (fun x => decide (x < b)) = xs.filter (fun x => decide (x < b)) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨hhead, htail⟩ := List.pairwise_cons.mp h
    by_cases hx : x < b
    · simp [hx, ih htail]
    · have ht : xs.filter (fun y => decide (y < b)) = [] := by
        apply List.filter_eq_nil_iff.mpr
        intro y hy hsmall
        have hxy := hhead y hy
        have hlt := of_decide_eq_true hsmall
        omega
      simp [hx, ht]

private theorem drop_lt (xs : List Nat) (b : Nat) (h : xs.Pairwise (· ≤ ·)) :
    xs.dropWhile (fun x => decide (x < b)) = xs.filter (fun x => decide (b ≤ x)) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    obtain ⟨hhead, htail⟩ := List.pairwise_cons.mp h
    by_cases hx : x < b
    · simp [hx, Nat.not_le_of_lt hx, ih htail]
    · have hb : b ≤ x := Nat.le_of_not_gt hx
      have ht : xs.filter (fun y => decide (b ≤ y)) = xs := by
        apply List.filter_eq_self.mpr
        intro y hy
        exact decide_eq_true (Nat.le_trans hb (hhead y hy))
      simp [hx, hb, ht]

/-- A slice between the first entries at least lo and at least hi.
The implementation here uses the list specification of these two cuts. -/
def slice (lo hi : Nat) (xs : List Nat) : List Nat :=
  (xs.dropWhile (fun x => decide (x < lo))).takeWhile (fun x => decide (x < hi))

theorem mem_slice {xs : List Nat} (hs : xs.Pairwise (· ≤ ·)) (lo hi t : Nat) :
    t ∈ slice lo hi xs ↔ t ∈ xs ∧ lo ≤ t ∧ t < hi := by
  rw [slice, take_lt _ _ (hs.sublist (List.dropWhile_sublist _)), drop_lt _ _ hs]
  simp only [List.mem_filter, decide_eq_true_eq, and_assoc]

private theorem slice_sublist (xs : List Nat) (lo hi : Nat) : (slice lo hi xs).Sublist xs :=
  (List.takeWhile_sublist _).trans (List.dropWhile_sublist _)

/-- Visit the tail slice first, and the head slice only when the interval wraps. -/
def cyclicSlice (q z width : Nat) (xs : List Nat) : List Nat :=
  if z+width ≤ q then slice z (z+width) xs
  else slice z q xs ++ slice 0 (z+width-q) xs

theorem mem_cyclic {xs : List Nat} (hs : xs.Pairwise (· ≤ ·)) {q z width t : Nat}
    (hb : Canonical q xs) (hz : z < q) :
    t ∈ cyclicSlice q z width xs ↔ t ∈ xs ∧ distance q z t < width := by
  unfold cyclicSlice
  by_cases hc : z+width ≤ q
  · rw [if_pos hc, mem_slice hs]
    by_cases ht : t ∈ xs
    · have htq := hb t ht
      simp only [ht, true_and, distance]
      split <;> omega
    · simp [ht]
  · rw [if_neg hc, List.mem_append, mem_slice hs, mem_slice hs]
    by_cases ht : t ∈ xs
    · have htq := hb t ht
      simp only [ht, true_and, distance]
      split <;> omega
    · simp [ht]

theorem cyclic_nodup {xs : List Nat} (hd : xs.Nodup) (hs : xs.Pairwise (· ≤ ·))
    (q z width : Nat) (hw : width ≤ q) :
    (cyclicSlice q z width xs).Nodup := by
  unfold cyclicSlice
  split
  · exact hd.sublist (slice_sublist ..)
  · apply List.nodup_append.mpr
    refine ⟨hd.sublist (slice_sublist ..), hd.sublist (slice_sublist ..), ?_⟩
    intro a ha b hb he
    have h₁ := (mem_slice hs ..).mp ha
    have h₂ := (mem_slice hs ..).mp hb
    omega

def sortedScaling (q inv : Nat) (ys : List Nat) : List Nat :=
  (ys.map (scale q inv)).mergeSort (fun a b => decide (a ≤ b))

theorem scaling_sorted (q inv : Nat) (ys : List Nat) :
    (sortedScaling q inv ys).Pairwise (· ≤ ·) := by
  have h := List.pairwise_mergeSort
    (le := fun a b : Nat => decide (a ≤ b))
    (fun _ _ _ h₁ h₂ => decide_eq_true (Nat.le_trans (of_decide_eq_true h₁) (of_decide_eq_true h₂)))
    (fun a b => by simp; omega) (ys.map (scale q inv))
  exact h.imp (fun hle => of_decide_eq_true hle)

/-- A concrete sorting witness can be checked without reducing merge sort. -/
theorem scaling_eq_of_sorted_perm {q inv : Nat} {ys ordered : List Nat}
    (hs : ordered.Pairwise (· ≤ ·)) (hp : (ys.map (scale q inv)).Perm ordered) :
    sortedScaling q inv ys = ordered :=
  List.Perm.eq_of_pairwise (fun _ _ _ _ => Nat.le_antisymm)
    (scaling_sorted q inv ys) hs ((List.mergeSort_perm ..).trans hp)

theorem mem_scaling {q inv t : Nat} {ys : List Nat} :
    t ∈ sortedScaling q inv ys ↔ ∃ b ∈ ys, scale q inv b = t := by
  simp only [sortedScaling, List.mem_mergeSort, List.mem_map]

private theorem nodup_map_on {α β : Type} {xs : List α} {f : α → β}
    (hn : xs.Nodup) (hi : ∀ x ∈ xs, ∀ y ∈ xs, f x = f y → x = y) :
    (xs.map f).Nodup := by
  apply List.pairwise_map.mpr
  exact hn.imp_of_mem (fun hx hy hne he => hne (hi _ hx _ hy he))

theorem scaling_nodup {m q inv : Nat} (hinv : m*inv%q = 1) {ys : List Nat}
    (hy : Canonical q ys) (hn : ys.Nodup) : (sortedScaling q inv ys).Nodup := by
  unfold sortedScaling
  apply (List.mergeSort_perm ..).symm.nodup
  apply nodup_map_on hn
  intro a ha b hb h
  have h' := congrArg (scale q m) h
  simpa only [scale_back hinv, Nat.mod_eq_of_lt (hy a ha), Nat.mod_eq_of_lt (hy b hb)] using h'

private theorem scaling_range {q inv : Nat} (hq : 0 < q) (ys : List Nat) :
    Canonical q (sortedScaling q inv ys) := by
  intro t ht
  obtain ⟨b, _, rfl⟩ := mem_scaling.mp ht
  exact Nat.mod_lt _ hq

def rowWidth (m n a : Nat) : Nat := (n-1-a)/m+1

theorem row_bound {m n a j : Nat} (hm : 0 < m) (ha : a < n) :
    a+m*j < n ↔ j < rowWidth m n a := by
  unfold rowWidth
  rw [Nat.lt_succ_iff, Nat.le_div_iff_mul_le hm, Nat.mul_comm j m]
  omega

theorem width_le_period {m n a q : Nat} (hm : 0 < m) (hn : n ≤ m*q) (ha : a < n) :
    rowWidth m n a ≤ q := by
  unfold rowWidth
  apply Nat.succ_le_of_lt
  apply (Nat.div_lt_iff_lt_mul hm).mpr
  rw [Nat.mul_comm q m]
  omega

def row (m q inv n : Nat) (ordered : List Nat) (a : Nat) : List Nat :=
  if a < n then
    let z := scale q inv a
    (cyclicSlice q z (rowWidth m n a) ordered).map
      (fun t => a+m*distance q z t)
  else []

/-- Both wheel tables contain canonical residues. n can be zero, and n=m*q
includes the last residue but does not repeat the first. -/
def join (m q inv n : Nat) (xs ys : List Nat) : List Nat :=
  let ordered := sortedScaling q inv ys
  xs.flatMap (row m q inv n ordered)

private theorem scale_mod {q inv x : Nat} : scale q inv (x%q) = scale q inv x := by
  simp [scale]

theorem mem_row_iff {m q inv n a i : Nat} {ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1) (hn : n ≤ m*q)
    (ha : a < m) (hy : Canonical q ys) :
    i ∈ row m q inv n (sortedScaling q inv ys) a ↔ i<n ∧ i%m=a ∧ i%q∈ys := by
  by_cases h : a<n
  · let z := scale q inv a
    have hz : z<q := Nat.mod_lt _ hq
    have hs := scaling_sorted q inv ys
    have hr := scaling_range (inv := inv) hq ys
    have hw := width_le_period (a := a) hm hn h
    unfold row
    rw [if_pos h]
    constructor
    · intro hi
      obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hi
      have ⟨hts, htwidth⟩ := (mem_cyclic hs hr hz).mp ht
      have htq := hr t hts
      obtain ⟨b, hb, hbt⟩ := mem_scaling.mp hts
      change distance q z t < rowWidth m n a at htwidth
      refine ⟨(row_bound hm h).mpr htwidth, ?_, ?_⟩
      · rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha]
      · have hscl : scale q inv (a+m*distance q z t) = scale q inv b := by
          rw [scale_row hinv, rotate_distance hz htq, hbt]
        have he := congrArg (scale q m) hscl
        rw [scale_back hinv, scale_back hinv, Nat.mod_eq_of_lt (hy b hb)] at he
        change (a+m*distance q z t)%q ∈ ys
        rw [he]
        exact hb
    · rintro ⟨hi, ha', hb⟩
      let j := i/m
      have he : a+m*j = i := by simpa only [ha'] using Nat.mod_add_div i m
      have hj : j < rowWidth m n a := (row_bound hm h).mp (he ▸ hi)
      have hjq : j<q := Nat.lt_of_lt_of_le hj hw
      let t := scale q inv (i%q)
      have ht : t = (z+j)%q := by
        rw [show t = scale q inv i from scale_mod, ← he, scale_row hinv]
      have hd : distance q z t = j := by rw [ht, distance_rotate hz hjq]
      have hmem : t ∈ sortedScaling q inv ys := mem_scaling.mpr ⟨i%q, hb, rfl⟩
      exact List.mem_map.mpr ⟨t, (mem_cyclic hs hr hz).mpr ⟨hmem, hd ▸ hj⟩, by
        change a+m*distance q z t = i
        rw [hd, he]⟩
  · rw [row, if_neg h]
    simp only [List.not_mem_nil, false_iff]
    rintro ⟨hi, he, _⟩
    have ha' := Nat.mod_le i m
    omega

theorem mem_join_iff {m q inv n i : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1) (hn : n ≤ m*q)
    (hx : Canonical m xs) (hy : Canonical q ys) :
    i ∈ join m q inv n xs ys ↔ i<n ∧ i%m∈xs ∧ i%q∈ys := by
  constructor
  · intro hi
    obtain ⟨a, ha, hi⟩ := List.mem_flatMap.mp hi
    obtain ⟨hb, he, hc⟩ := (mem_row_iff hm hq hinv hn (hx a ha) hy).mp hi
    exact ⟨hb, he ▸ ha, hc⟩
  · rintro ⟨hi, ha, hb⟩
    exact List.mem_flatMap.mpr ⟨i%m, ha,
      (mem_row_iff hm hq hinv hn (hx _ ha) hy).mpr ⟨hi, rfl, hb⟩⟩

theorem join_nodup {m q inv n : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1) (hn : n ≤ m*q)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (join m q inv n xs ys).Nodup := by
  unfold join List.Nodup
  apply List.pairwise_flatMap.mpr
  refine ⟨?_, hnx.imp_of_mem ?_⟩
  · intro a _
    by_cases ha : a<n
    · rw [row, if_pos ha]
      have hw := width_le_period hm hn ha
      have hs := scaling_sorted q inv ys
      have hr := scaling_range (inv := inv) hq ys
      have hz : scale q inv a<q := Nat.mod_lt _ hq
      apply nodup_map_on (cyclic_nodup (scaling_nodup hinv hy hny) hs _ _ _ hw)
      intro t ht u hu he
      have hdt := hr t ((mem_cyclic hs hr hz).mp ht).1
      have hdu := hr u ((mem_cyclic hs hr hz).mp hu).1
      have hd : distance q (scale q inv a) t = distance q (scale q inv a) u :=
        Nat.eq_of_mul_eq_mul_left hm (Nat.add_left_cancel he)
      have he' := congrArg (fun j => (scale q inv a+j)%q) hd
      simpa only [rotate_distance hz hdt, rotate_distance hz hdu] using he'
    · simp [row, ha]
  · intro a b ha hb hne i hi j hj he
    have h₁ := (mem_row_iff hm hq hinv hn (hx _ ha) hy).mp hi
    have h₂ := (mem_row_iff hm hq hinv hn (hx _ hb) hy).mp hj
    exact hne (h₁.2.1.symm.trans (he ▸ h₂.2.1))

def translate (q lo : Nat) (xs : List Nat) : List Nat :=
  xs.map (distance q (lo%q))

theorem translate_range {q lo : Nat} {xs : List Nat} (hq : 0 < q) (hx : Canonical q xs) :
    Canonical q (translate q lo xs) := by
  intro a ha
  obtain ⟨b, hb, rfl⟩ := List.mem_map.mp ha
  exact distance_lt (Nat.mod_lt _ hq) (hx b hb)

theorem translate_mem {q lo i : Nat} {xs : List Nat} (hq : 0 < q) (hx : Canonical q xs) :
    i%q ∈ translate q lo xs ↔ (lo+i)%q ∈ xs := by
  constructor
  · intro hi
    obtain ⟨b, hb, he⟩ := List.mem_map.mp hi
    have h : (lo+i)%q = b := by
      rw [Nat.add_mod lo i, ← he, rotate_distance (Nat.mod_lt _ hq) (hx b hb)]
    exact h.symm ▸ hb
  · intro h
    refine List.mem_map.mpr ⟨(lo+i)%q, h, ?_⟩
    rw [Nat.add_mod lo i, distance_rotate (Nat.mod_lt _ hq) (Nat.mod_lt i hq)]

theorem translate_nodup {q lo : Nat} {xs : List Nat}
    (hq : 0 < q) (hx : Canonical q xs) (hn : xs.Nodup) : (translate q lo xs).Nodup := by
  apply nodup_map_on hn
  intro a ha b hb he
  have h := congrArg (fun t => (lo%q+t)%q) he
  simpa only [rotate_distance (Nat.mod_lt lo hq) (hx a ha),
    rotate_distance (Nat.mod_lt lo hq) (hx b hb)] using h

/-- Inclusive [lo,hi]. Translate both wheels into the coordinate i=x-lo.
The width is zero for an empty interval. -/
def inclusiveJoin (m q inv lo hi : Nat) (xs ys : List Nat) : List Nat :=
  (join m q inv (hi+1-lo) (translate m lo xs) (translate q lo ys)).map (lo+·)

theorem mem_inclusiveJoin_iff {m q inv lo hi x : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1) (hw : hi+1-lo ≤ m*q)
    (hx : Canonical m xs) (hy : Canonical q ys) :
    x ∈ inclusiveJoin m q inv lo hi xs ys ↔ lo ≤ x ∧ x ≤ hi ∧ x%m∈xs ∧ x%q∈ys := by
  have hJoin {i : Nat} := mem_join_iff (i := i) hm hq hinv hw
    (translate_range (lo := lo) hm hx) (translate_range (lo := lo) hq hy)
  constructor
  · intro h
    obtain ⟨i, hi', rfl⟩ := List.mem_map.mp h
    obtain ⟨hnum, hm', hq'⟩ := hJoin.mp hi'
    exact ⟨by omega, by omega, (translate_mem hm hx).mp hm', (translate_mem hq hy).mp hq'⟩
  · rintro ⟨hlo, hhi, hm', hq'⟩
    let i := x-lo
    have he : lo+i = x := by dsimp [i]; omega
    refine List.mem_map.mpr ⟨i, hJoin.mpr ⟨by dsimp [i]; omega, ?_, ?_⟩, he⟩
    · exact (translate_mem hm hx).mpr (he ▸ hm')
    · exact (translate_mem hq hy).mpr (he ▸ hq')

theorem inclusiveJoin_nodup {m q inv lo hi : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1) (hw : hi+1-lo ≤ m*q)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (inclusiveJoin m q inv lo hi xs ys).Nodup := by
  apply nodup_map_on (join_nodup hm hq hinv hw (translate_range hm hx) (translate_range hq hy)
    (translate_nodup hm hx hnx) (translate_nodup hq hy hny))
  intro a _ b _ he
  exact Nat.add_left_cancel he

/-- Once the first, last and first excluded coordinates are pinned,
an inclusive value-height cut is exactly the indicated number of indices. -/
theorem band_height_iff {a d n lo hi i : Nat} (hn : 0<n) (hlo : lo ≤ a)
    (hlast : a+d*(n-1) ≤ hi) (hnext : hi < a+d*n) :
    (lo ≤ a+d*i ∧ a+d*i ≤ hi) ↔ i<n := by
  constructor
  · rintro ⟨_, hh⟩
    by_cases hx : i<n
    · exact hx
    · have h := Nat.mul_le_mul_left d (Nat.le_of_not_gt hx)
      omega
  · intro hx
    have h := Nat.mul_le_mul_left d (show i ≤ n-1 by omega)
    exact ⟨by omega, by omega⟩

end SparseWheel
