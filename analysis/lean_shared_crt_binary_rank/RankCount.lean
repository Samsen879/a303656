import BinaryRank
import SharedWheel

namespace RankCount

open SparseWheel BinaryRank SharedWheel

/-- One left row uses rank differences in the scaled, sorted right table. -/
def rowCount (m q inv width : Nat) (ordered : Array Nat) (a : Nat) : Nat :=
  if a < width then cyclicCount ordered q (scale q inv a) (rowWidth m width a) else 0

def rowsCount (m q inv width : Nat) (xs : List Nat) (ordered : Array Nat) : Nat :=
  (xs.map (rowCount m q inv width ordered)).sum

def clipCount (m q inv width : Nat) (xs ys : List Nat) : Nat :=
  rowsCount m q inv width xs (sortedScaling q inv ys).toArray

theorem rowCount_correct {m q inv width a : Nat} {ordered : Array Nat}
    (hs : ordered.toList.Pairwise (· ≤ ·)) :
    rowCount m q inv width ordered a = (row m q inv width ordered.toList a).length := by
  unfold rowCount row
  split <;> simp only [cyclicCount_correct hs, List.length_map, List.length_nil]

theorem clipCount_correct (m q inv width : Nat) (xs ys : List Nat) :
    clipCount m q inv width xs ys = (join m q inv width xs ys).length := by
  unfold clipCount rowsCount join
  rw [List.length_flatMap]
  congr 1
  apply List.map_congr_left
  intro a _
  simpa only [List.toList_toArray] using rowCount_correct (m := m) (q := q) (inv := inv)
    (width := width) (a := a) (ordered := (sortedScaling q inv ys).toArray)
    (by simpa only [List.toList_toArray] using scaling_sorted q inv ys)

theorem full_cycle {a : Array Nat} {q start : Nat} (hs : a.toList.Pairwise (· ≤ ·))
    (hc : Canonical q a.toList) :
    cyclicCount a q start q = a.size := by
  have h0 : rank a 0 = 0 := by
    rw [rank_eq_count hs, List.countP_eq_zero]
    simp
  have hq : rank a q = a.size := by
    rw [rank_eq_count hs, ← Array.length_toList, List.countP_eq_length]
    exact fun t ht => decide_eq_true (hc t ht)
  have hBound := (rank_spec hs (key := start)).1
  unfold cyclicCount sliceCount
  split
  · rename_i hb
    have hStart : start = 0 := by omega
    rw [hStart, Nat.zero_add, h0, hq, Nat.sub_zero]
  · rw [Nat.add_sub_cancel, hq, h0]
    omega

private theorem full_row_width {m q a : Nat} (hm : 0 < m) (hq : 0 < q) (ha : a < m) :
    rowWidth m (m*q) a = q := by
  have hp : m*q = m*(q-1)+m := by
    conv => lhs; rw [show q = q-1+1 by omega]
    rw [Nat.mul_add, Nat.mul_one]
  have ht : a+m*(q-1) < m*q := by omega
  have hPos : a < m*q := by omega
  have hLower := (row_bound hm hPos (j := q-1)).mp ht
  have hUpper := width_le_period hm (Nat.le_refl (m*q)) hPos
  omega

/-- Multiplicity over a complete quotient period comes from the product of the bucket sizes. -/
theorem fullJoin_length {m q inv : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hx : Canonical m xs) :
    (join m q inv (m*q) xs ys).length = xs.length*ys.length := by
  rw [← clipCount_correct]
  let ordered := (sortedScaling q inv ys).toArray
  have hs : ordered.toList.Pairwise (· ≤ ·) := by
    simpa [ordered] using scaling_sorted q inv ys
  have hc : Canonical q ordered.toList := by
    intro t ht
    change t ∈ (sortedScaling q inv ys).toArray.toList at ht
    rw [List.toList_toArray] at ht
    obtain ⟨b, _, rfl⟩ := mem_scaling.mp ht
    exact Nat.mod_lt _ hq
  have hSize : ordered.size = ys.length := by
    simp [ordered, sortedScaling]
  unfold clipCount rowsCount
  have he : xs.map (rowCount m q inv (m*q) ordered) = xs.map (fun _ => ys.length) := by
    apply List.map_congr_left
    intro a ha
    have hA := hx a ha
    have hWidth := full_row_width hm hq hA
    have hBound : a < m*q := Nat.lt_of_lt_of_le hA (by
      simpa using Nat.mul_le_mul_left m (show 1 ≤ q by omega))
    rw [rowCount, if_pos hBound, hWidth, full_cycle hs hc, hSize]
  change (xs.map (rowCount m q inv (m*q) ordered)).sum = _
  rw [he, List.map_const', List.sum_replicate_nat]

private theorem clipped_full_length {m q inv tail : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : m*inv%q = 1) (ht : tail ≤ m*q)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    ((join m q inv (m*q) xs ys).filter (fun r => decide (r < tail))).length =
      (join m q inv tail xs ys).length := by
  let full := (join m q inv (m*q) xs ys).filter (fun r => decide (r < tail))
  let short := join m q inv tail xs ys
  have hFull : full.Nodup :=
    (join_nodup hm hq hInv (Nat.le_refl _) hx hy hnx hny).sublist List.filter_sublist
  have hShort : short.Nodup := join_nodup hm hq hInv ht hx hy hnx hny
  have hmem (r : Nat) : r ∈ full ↔ r ∈ short := by
    simp only [full, short, List.mem_filter, decide_eq_true_eq,
      mem_join_iff hm hq hInv (Nat.le_refl _) hx hy, mem_join_iff hm hq hInv ht hx hy]
    exact ⟨fun ⟨⟨_, hall⟩, htail⟩ => ⟨htail,hall⟩,
      fun ⟨htail,hall⟩ => ⟨⟨Nat.lt_of_lt_of_le htail ht,hall⟩,htail⟩⟩
  have hp : full.Perm short := List.perm_iff_count.mpr (fun r => by
    by_cases h : r ∈ full
    · simp only [hFull.count, hShort.count, if_pos h, if_pos ((hmem r).mp h)]
    · simp only [hFull.count, hShort.count, if_neg h, if_neg (fun hh => h ((hmem r).mpr hh))])
  exact hp.length_eq

def tailCount (m q inv width : Nat) (xs ys : List Nat) : Nat :=
  if width = 0 then 0 else clipCount m q inv width xs ys

theorem tailCount_correct (m q inv width : Nat) (xs ys : List Nat) :
    tailCount m q inv width xs ys = (join m q inv width xs ys).length := by
  by_cases h : width = 0
  · subst width
    simp [tailCount, join, row, List.map_const']
  · rw [tailCount, if_neg h, clipCount_correct]

/-- Count whole quotient periods by multiplication and the remaining offsets by ranks. -/
def periodicCount (m q inv : Nat) (lo hi : Int) (xs ys : List Nat) : Nat :=
  let width := (hi+1-lo).toNat
  let p := m*q
  (width/p)*(xs.length*ys.length) +
    tailCount m q inv (width%p) (translate m (residue m lo) xs) (translate q (residue q lo) ys)

theorem periodicCount_correct {m q inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    periodicCount m q inv lo hi xs ys = (periodicJoin m q inv lo hi xs ys).length := by
  have hxc := translate_range hm (lo := residue m lo) hx
  have hyc := translate_range hq (lo := residue q lo) hy
  have hxnd := translate_nodup hm (lo := residue m lo) hx hnx
  have hynd := translate_nodup hq (lo := residue q lo) hy hny
  rw [periodicJoin_length hm hq hInv hx hy hnx hny]
  dsimp only [periodicCount]
  rw [fullJoin_length hm hq hxc, clipped_full_length hm hq hInv
    (Nat.le_of_lt (Nat.mod_lt _ (Nat.mul_pos hm hq))) hxc hyc hxnd hynd, tailCount_correct]
  simp only [translate,List.length_map]

/-- Same degenerate branches as the pinned quotient enumerator. -/
def quotientCount (m q inv : Nat) (lo hi : Int) (xs ys : List Nat) : Nat :=
  if q = 1 then
    if m = 1 then
      if xs.contains 0 && ys.contains 0 then (hi+1-lo).toNat else 0
    else periodicCount 1 m 1 lo hi ys xs
  else periodicCount m q inv lo hi xs ys

theorem quotientCount_correct {m q inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hInv : q = 1 ∨ m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    quotientCount m q inv lo hi xs ys = (quotientJoin m q inv lo hi xs ys).length := by
  by_cases hq1 : q = 1
  · by_cases hm1 : m = 1
    · simp only [quotientCount, quotientJoin, if_pos hq1, if_pos hm1]
      by_cases hb : (xs.contains 0 && ys.contains 0) = true
      · simp only [if_pos hb]
        change (hi+1-lo).toNat =
          ((List.range (hi+1-lo).toNat).map (fun (i : Nat) => lo+(i : Int))).length
        simp
      · simp only [if_neg hb, List.length_nil]
    · simp only [quotientCount, quotientJoin, if_pos hq1, if_neg hm1]
      subst q
      exact periodicCount_correct (by decide : 0 < 1) hm
        (by simpa using Nat.mod_eq_of_lt (show 1 < m by omega)) hy hx hny hnx
  · simp only [quotientCount, quotientJoin, if_neg hq1]
    exact periodicCount_correct hm hq (hInv.resolve_left hq1) hx hy hnx hny

def sharedCount (M N inv : Nat) (lo hi : Int) (xs ys : List Nat) : Nat :=
  let g := M.gcd N
  ((matchingKeys g xs ys).map fun r =>
    quotientCount (M/g) (N/g) inv (lower g r lo) (upper g r hi)
      (bucket g r xs) (bucket g r ys)).sum

/-- Count the exact signed join without constructing its address list. -/
theorem sharedCount_correct {M N inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hM : 0 < M) (hN : 0 < N)
    (hInv : N/(M.gcd N) = 1 ∨ (M/(M.gcd N))*inv%(N/(M.gcd N)) = 1)
    (hx : Canonical M xs) (hy : Canonical N ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    sharedCount M N inv lo hi xs ys = (sharedJoin M N inv lo hi xs ys).length := by
  obtain ⟨hg,hm,hq,eM,eN,_⟩ := gcd_quotients hM hN
  have hx' : Canonical (M.gcd N*(M/(M.gcd N))) xs := by rw [eM]; exact hx
  have hy' : Canonical (M.gcd N*(N/(M.gcd N))) ys := by rw [eN]; exact hy
  rw [sharedJoin_length_sum]
  simp only [sharedCount]
  apply congrArg (List.sum : List Nat → Nat)
  apply List.map_congr_left
  intro r hr
  obtain ⟨⟨a, _, hrem⟩, _⟩ := mem_matchingKeys.mp hr
  have hlt : r < M.gcd N := hrem ▸ Nat.mod_lt a hg
  exact quotientCount_correct hm hq hInv (bucket_canonical hg hlt hx')
    (bucket_canonical hg hlt hy') (bucket_nodup hnx) (bucket_nodup hny)

end RankCount
