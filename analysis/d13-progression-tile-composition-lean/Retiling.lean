import ProgressionExclusion

namespace ProgressionRetiling

open ReceiptFold

def product (m a d n : Nat) : Nat := modProduct m (List.range' a n d)

/-- An adjacent split of any length, including empty pieces and a short right piece. -/
theorem product_split (m a d left right : Nat) :
    product m a d (left + right) =
      (product m a d left * product m (a + d * left) d right) % m := by
  simp only [product, ← List.range'_append (m := left), modProduct_append]

/-- The identity for P_(2h)(X) at the displayed first term a + d*X. -/
theorem product_double (m a d x h : Nat) :
    product m (a + d * x) d (2 * h) =
      (product m (a + d * x) d h * product m (a + d * (x + h)) d h) % m := by
  rw [Nat.two_mul, product_split, Nat.mul_add, ← Nat.add_assoc]

private theorem exactProduct_perm {xs ys : List Nat} (h : xs.Perm ys) :
    exactProduct xs = exactProduct ys := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp [exactProduct, ih]
  | swap x y zs => simp [exactProduct, Nat.mul_left_comm x y]
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

private theorem modProduct_cons (m x : Nat) (xs : List Nat) :
    modProduct m (x :: xs) = (x % m * modProduct m xs) % m := by
  rw [modProduct_exact m (x :: xs), exactProduct, Nat.mul_mod, ← modProduct_exact]

theorem modProduct_flatMap {α : Type} (m : Nat) (xs : List α) (f : α → List Nat) :
    modProduct m (xs.flatMap f) = modProduct m (xs.map (fun x => modProduct m (f x))) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.flatMap_cons, modProduct_append, List.map_cons, modProduct_cons, ih]
    simp only [modProduct_exact m (f x), Nat.mod_mod]

/-- First n/k full consecutive tiles, then exactly the remainder of length n%k.
When the remainder is zero the last residue is the multiplicative identity. -/
theorem consecutive_fold (m a d n k : Nat) :
    product m a d n =
      modProduct m (((List.range (n / k)).map
        (fun j => product m (a + d * (k * j)) d k)) ++
        [product m (a + d * (k * (n / k))) d (n % k)]) := by
  have hFull (q : Nat) : (List.range q).flatMap (fun j => List.range' (a + d * (k * j)) k d) =
      List.range' a (k * q) d := by
    induction q with
    | zero => simp
    | succ q ih =>
      rw [List.range_succ, List.flatMap_append, ih, Nat.mul_succ]
      simp only [List.flatMap_cons, List.flatMap_nil, List.append_nil, List.range'_append]
  have hCount : k * (n / k) + n % k = n := (Nat.add_comm _ _).trans (Nat.mod_add_div n k)
  calc
    product m a d n =
        (product m a d (k * (n / k)) *
          product m (a + d * (k * (n / k))) d (n % k)) % m := by
      rw [← product_split, hCount]
    _ = _ := by
      simp only [product, modProduct_append, ← modProduct_flatMap, hFull]
      simp [modProduct_exact, exactProduct]

/-- A residue class has one extra entry precisely if it intersects the last short row. -/
def classLength (n k r : Nat) : Nat := n / k + if r < n % k then 1 else 0

def classIndices (n k r : Nat) : List Nat := List.range' r (classLength n k r) k

def classTerms (a d n k r : Nat) : List Nat :=
  List.range' (a + d * r) (classLength n k r) (d * k)

theorem class_rank_lt_iff {n k r i : Nat} (hk : 0 < k) (hr : r < k) :
    r + k * i < n ↔ i < classLength n k r := by
  have hn := Nat.mod_add_div n k
  have hm := Nat.mod_lt n hk
  rcases Nat.lt_trichotomy i (n / k) with hi | hi | hi
  · have hMul := Nat.mul_le_mul_left k (show i + 1 ≤ n / k by omega)
    rw [Nat.mul_succ] at hMul
    unfold classLength
    by_cases hh : r < n % k <;> simp only [hh, if_true, if_false] <;> omega
  · subst i
    unfold classLength
    by_cases hh : r < n % k <;> simp only [hh, if_true, if_false] <;> omega
  · have hMul := Nat.mul_le_mul_left k (show n / k + 1 ≤ i by omega)
    rw [Nat.mul_succ] at hMul
    unfold classLength
    by_cases hh : r < n % k <;> simp only [hh, if_true, if_false] <;> omega

theorem mem_classIndices {n k r i : Nat} (hk : 0 < k) (hr : r < k) :
    i ∈ classIndices n k r ↔ i < n ∧ i % k = r := by
  rw [classIndices, List.mem_range']
  constructor
  · rintro ⟨j, hj, rfl⟩
    exact ⟨(class_rank_lt_iff hk hr).mpr hj, by rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]⟩
  · rintro ⟨hi, hm⟩
    have he := Nat.mod_add_div i k
    rw [hm] at he
    have hLt : r + k * (i / k) < n := by rw [he]; exact hi
    exact ⟨i / k, (class_rank_lt_iff hk hr).mp hLt, he.symm⟩

private theorem class_concat_nodup (n k : Nat) (hk : 0 < k) (rs : List Nat)
    (h : rs.Nodup) (hLabels : ∀ r ∈ rs, r < k) : (rs.flatMap (classIndices n k)).Nodup := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    obtain ⟨hr, hrs⟩ := List.nodup_cons.mp h
    have hHead := hLabels r List.mem_cons_self
    have hTail : ∀ s ∈ rs, s < k := fun s hs => hLabels s (List.mem_cons_of_mem r hs)
    rw [List.flatMap_cons, List.nodup_append]
    refine ⟨List.nodup_range' k hk, ih hrs hTail, ?_⟩
    intro i hi j hj hEq
    subst j
    obtain ⟨s, hs, his⟩ := List.mem_flatMap.mp hj
    have he := (mem_classIndices hk hHead).mp hi
    have he' := (mem_classIndices hk (hTail s hs)).mp his
    exact hr ((he.2.symm.trans he'.2) ▸ hs)

theorem disjoint_retiling {n k : Nat} (hk : 0 < k) :
    ((List.range k).flatMap (classIndices n k)).Perm (List.range n) := by
  have hLabels : ∀ r ∈ List.range k, r < k := fun _ => List.mem_range.mp
  have hN := class_concat_nodup n k hk _ List.nodup_range hLabels
  have hMem (i : Nat) : i ∈ (List.range k).flatMap (classIndices n k) ↔ i ∈ List.range n := by
    rw [List.mem_flatMap, List.mem_range]
    constructor
    · rintro ⟨r, hr, hi⟩
      exact ((mem_classIndices hk (List.mem_range.mp hr)).mp hi).1
    · intro hi
      have hr := Nat.mod_lt i hk
      exact ⟨i % k, List.mem_range.mpr hr, (mem_classIndices hk hr).mpr ⟨hi, rfl⟩⟩
  apply List.perm_iff_count.mpr
  intro i
  simp only [hN.count, List.nodup_range.count, hMem]

private theorem map_affine_range (a d r n k : Nat) :
    (List.range' r n k).map (fun i => a + d * i) = List.range' (a + d * r) n (d * k) := by
  induction n generalizing r with
  | zero => rfl
  | succ n ih =>
    rw [List.range', List.map_cons, List.range', ih, Nat.mul_add, Nat.add_assoc]

/-- Each of the k residue classes contributes its exact number of affine factors.
The theorem is about occurrence indices, so coincident factor values are harmless. -/
theorem residue_fold (m a d n : Nat) {k : Nat} (hk : 0 < k) :
    product m a d n = modProduct m
      ((List.range k).map (fun r => modProduct m (classTerms a d n k r))) := by
  have hPerm := (disjoint_retiling (n := n) hk).map (fun i => a + d * i)
  have hRange : (List.range n).map (fun i => a + d * i) = List.range' a n d := by
    rw [List.range_eq_range', map_affine_range, Nat.mul_zero, Nat.add_zero, Nat.mul_one]
  rw [hRange] at hPerm
  simp only [List.map_flatMap, classIndices, map_affine_range] at hPerm
  rw [product, ← modProduct_flatMap, modProduct_exact, modProduct_exact]
  exact congrArg (fun x => x % m) (exactProduct_perm hPerm).symm

/-- Exact class receipts supply the authenticity equation for one prior ledger clip. -/
theorem authentic_clip_from_classes {m k : Nat} {r : SmallerFactor.Progression}
    {receipt : SmallerFactor.Receipt} (hk : 0 < k) (claimed : Nat → Nat)
    (hClasses : ∀ j < k, claimed j =
      modProduct m (classTerms (r.term receipt.clip.lo) r.step
        (receipt.clip.hi - receipt.clip.lo) k j))
    (hFold : receipt.residue = modProduct m ((List.range k).map claimed)) :
    receipt.residue = modProduct m (r.clipTerms receipt.clip) := by
  rw [hFold]
  change _ = product m (r.term receipt.clip.lo) r.step (receipt.clip.hi - receipt.clip.lo)
  rw [residue_fold _ _ _ _ hk]
  congr 1
  apply List.map_congr_left
  intro j hj
  exact hClasses j (List.mem_range.mp hj)

end ProgressionRetiling
