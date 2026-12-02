import SparseWheel

namespace SparseWheel

/-- Lift a canonical period into each full block and clip the final block.
All block intervals are half-open in the offset coordinate. -/
def periodLifts (p width : Nat) (rs : List Nat) : List Nat :=
  ((List.range (width/p)).flatMap (fun k => rs.map (k*p+·))) ++
    (rs.filter (fun r => decide (r < width%p))).map ((width/p)*p+·)

theorem lifted_address {p k r : Nat} (hp : 0 < p) (hr : r < p) :
    (k*p+r)/p = k ∧ (k*p+r)%p = r := by
  rw [Nat.add_comm (k*p) r, Nat.mul_comm k p,
    Nat.add_mul_div_left r k hp, Nat.add_mul_mod_self_left,
    Nat.div_eq_of_lt hr, Nat.zero_add, Nat.mod_eq_of_lt hr]
  exact ⟨rfl, rfl⟩

/-- The seam comparison uses the exact quotient and remainder of the width. -/
theorem lifted_lt_width {p width k r : Nat} (hp : 0 < p) (hr : r < p) :
    k*p+r < width ↔ k < width/p ∨ (k = width/p ∧ r < width%p) := by
  have hwidth : width/p*p + width%p = width := by
    rw [Nat.add_comm, Nat.mul_comm (width/p) p, Nat.mod_add_div]
  have hw := Nat.mod_lt width hp
  rcases Nat.lt_trichotomy k (width/p) with h | h | h
  · have hmul := Nat.mul_le_mul_right p (show k+1 ≤ width/p by omega)
    rw [Nat.add_mul, Nat.one_mul] at hmul
    omega
  · rw [h]
    omega
  · have hmul := Nat.mul_le_mul_right p (show width/p+1 ≤ k by omega)
    rw [Nat.add_mul, Nat.one_mul] at hmul
    omega

theorem mem_periodLifts_iff {p width i : Nat} {rs : List Nat}
    (hp : 0 < p) (hc : Canonical p rs) :
    i ∈ periodLifts p width rs ↔ i < width ∧ i%p ∈ rs := by
  simp only [periodLifts, List.mem_append, List.mem_flatMap, List.mem_range,
    List.mem_map, List.mem_filter, decide_eq_true_eq]
  constructor
  · rintro (⟨k, hk, r, hr, rfl⟩ | ⟨r, ⟨hr, htail⟩, rfl⟩)
    · exact ⟨(lifted_lt_width hp (hc r hr)).mpr (Or.inl hk),
        by rwa [(lifted_address hp (hc r hr)).2]⟩
    · exact ⟨(lifted_lt_width hp (hc r hr)).mpr (Or.inr ⟨rfl, htail⟩),
        by rwa [(lifted_address hp (hc r hr)).2]⟩
  · rintro ⟨hi, hr⟩
    have he : i/p*p+i%p = i := by
      rw [Nat.add_comm, Nat.mul_comm (i/p) p, Nat.mod_add_div]
    have hl : i/p*p+i%p < width := by rwa [he]
    rcases (lifted_lt_width hp (hc _ hr)).mp hl with hfull | ⟨hblock, htail⟩
    · exact Or.inl ⟨i/p, hfull, i%p, hr, he⟩
    · exact Or.inr ⟨i%p, ⟨hr, htail⟩, by rwa [← hblock]⟩

/-- Addition of a constant preserves no-duplicate lists. -/
private theorem add_map_nodup {α : Type} [Add α] {rs : List α} (a : α)
    (cancel : ∀ {x y : α}, a+x = a+y → x = y) (hn : rs.Nodup) :
    (rs.map (a+·)).Nodup :=
  List.pairwise_map.mpr (hn.imp (fun hne he => hne (cancel he)))

/-- The quotient recovers the block label, even for the clipped final block. -/
private theorem disjoint_lifts {p k l : Nat} {xs ys : List Nat}
    (hp : 0 < p) (hk : k ≠ l) (hx : Canonical p xs) (hy : Canonical p ys) :
    ∀ x ∈ xs.map (k*p+·), ∀ y ∈ ys.map (l*p+·), x ≠ y := by
  intro x hm y hn he
  obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hm
  obtain ⟨b, hb, rfl⟩ := List.mem_map.mp hn
  have hdiv := congrArg (fun z : Nat => z/p) he
  exact hk ((lifted_address hp (hx a ha)).1.symm.trans
    (hdiv.trans (lifted_address hp (hy b hb)).1))

theorem periodLifts_nodup {p width : Nat} {rs : List Nat}
    (hp : 0 < p) (hc : Canonical p rs) (hn : rs.Nodup) :
    (periodLifts p width rs).Nodup := by
  have htail : Canonical p (rs.filter (fun r => decide (r < width%p))) :=
    fun _ h => hc _ (List.mem_filter.mp h).1
  apply List.nodup_append.mpr
  refine ⟨?_, add_map_nodup _ Nat.add_left_cancel (hn.sublist List.filter_sublist), ?_⟩
  · apply List.pairwise_flatMap.mpr
    exact ⟨fun k _ => add_map_nodup (k*p) Nat.add_left_cancel hn,
      List.nodup_range.imp (fun hne => disjoint_lifts hp hne hc hc)⟩
  · intro x hx y hy
    obtain ⟨k, hk, hrow⟩ := List.mem_flatMap.mp hx
    exact disjoint_lifts hp (Nat.ne_of_lt (List.mem_range.mp hk)) hc htail x hrow y hy

/-- Run the one-period wheel once, then lift its canonical representatives. -/
def periodicPrefix (m q inv width : Nat) (xs ys : List Nat) : List Nat :=
  if width ≤ m*q then join m q inv width xs ys
  else periodLifts (m*q) width (join m q inv (m*q) xs ys)

theorem mem_periodicPrefix_iff {m q inv width i : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) :
    i ∈ periodicPrefix m q inv width xs ys ↔ i < width ∧ i%m ∈ xs ∧ i%q ∈ ys := by
  by_cases hw : width ≤ m*q
  · simpa only [periodicPrefix, if_pos hw] using mem_join_iff (i := i) hm hq hinv hw hx hy
  rw [periodicPrefix, if_neg hw]
  have hm0 : Canonical (m*q) (join m q inv (m*q) xs ys) :=
    fun _ h => ((mem_join_iff hm hq hinv (Nat.le_refl _) hx hy).mp h).1
  rw [mem_periodLifts_iff (Nat.mul_pos hm hq) hm0,
    mem_join_iff hm hq hinv (Nat.le_refl _) hx hy, Nat.mod_mod_of_dvd i (Nat.dvd_mul_right m q),
    Nat.mod_mod_of_dvd i (Nat.dvd_mul_left q m)]
  exact and_congr_right (fun _ => ⟨fun h => h.2, fun h => ⟨Nat.mod_lt _ (Nat.mul_pos hm hq), h⟩⟩)

theorem periodicPrefix_nodup {m q inv width : Nat} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (periodicPrefix m q inv width xs ys).Nodup := by
  unfold periodicPrefix
  split
  · exact join_nodup hm hq hinv ‹_› hx hy hnx hny
  · exact periodLifts_nodup (Nat.mul_pos hm hq)
      (fun _ h => ((mem_join_iff hm hq hinv (Nat.le_refl _) hx hy).mp h).1)
      (join_nodup hm hq hinv (Nat.le_refl _) hx hy hnx hny)

/-- Euclidean residues of signed integers are canonical for positive moduli. -/
def residue (d : Nat) (x : Int) : Nat := (x % (d : Int)).toNat

theorem residue_add_offset {d : Nat} (hd : 0 < d) (lo : Int) (i : Nat) :
    residue d (lo + i) = (residue d lo + i)%d := by
  have hnonneg := Int.emod_nonneg lo (show (d : Int) ≠ 0 by omega)
  unfold residue
  rw [← Int.emod_add_emod lo (d : Int) (i : Int)]
  conv => lhs; rw [← Int.toNat_of_nonneg hnonneg, ← Int.natCast_add, Int.ofNat_mod_ofNat]
  rfl

/-- Inclusive [lo,hi], with arbitrary signed endpoints. Reversed endpoints
give width zero. The original tables remain canonical natural residues. -/
def periodicJoin (m q inv : Nat) (lo hi : Int) (xs ys : List Nat) : List Int :=
  let width := (hi+1-lo).toNat
  (periodicPrefix m q inv width (translate m (residue m lo) xs)
    (translate q (residue q lo) ys)).map (fun (i : Nat) => lo + (i : Int))

theorem mem_periodicJoin_iff {m q inv : Nat} {lo hi x : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) :
    x ∈ periodicJoin m q inv lo hi xs ys ↔
      lo ≤ x ∧ x ≤ hi ∧ residue m x ∈ xs ∧ residue q x ∈ ys := by
  have hl {i : Nat} : i%m ∈ translate m (residue m lo) xs ↔ residue m (lo+i) ∈ xs := by
    rw [residue_add_offset hm]
    exact translate_mem hm hx
  have hr {i : Nat} : i%q ∈ translate q (residue q lo) ys ↔ residue q (lo+i) ∈ ys := by
    rw [residue_add_offset hq]
    exact translate_mem hq hy
  simp only [periodicJoin, List.mem_map, mem_periodicPrefix_iff hm hq hinv
    (translate_range hm hx) (translate_range hq hy), hl, hr]
  constructor
  · rintro ⟨i, ⟨hi', hx', hy'⟩, rfl⟩
    exact ⟨by omega, by omega, hx', hy'⟩
  · rintro ⟨hlo, hhi, hx', hy'⟩
    obtain ⟨i, rfl⟩ := Int.exists_add_of_le hlo
    exact ⟨i, ⟨by omega, hx', hy'⟩, rfl⟩

theorem periodicJoin_nodup {m q inv : Nat} {lo hi : Int} {xs ys : List Nat}
    (hm : 0 < m) (hq : 0 < q) (hinv : m*inv%q = 1)
    (hx : Canonical m xs) (hy : Canonical q ys) (hnx : xs.Nodup) (hny : ys.Nodup) :
    (periodicJoin m q inv lo hi xs ys).Nodup := by
  unfold periodicJoin
  apply List.pairwise_map.mpr
  exact (periodicPrefix_nodup hm hq hinv (translate_range hm hx) (translate_range hq hy)
    (translate_nodup hm hx hnx) (translate_nodup hq hy hny)).imp (fun hne he => hne (by omega))

end SparseWheel
