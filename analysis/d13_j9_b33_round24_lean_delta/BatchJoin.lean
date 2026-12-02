import PartialBatch

namespace PartialBatch

open ClipLedger SmallerFactor ReceiptFold

/-- The two batches share a seam. Receipts may stop short of,
or start after, that seam. -/
theorem valid_append {start seam stop : Nat} {xs ys : List Clip}
    (hx : Valid start seam xs) (hy : Valid seam stop ys) :
    Valid start stop (xs ++ ys) := by
  induction xs generalizing start with
  | nil =>
    cases ys with
    | nil => exact Nat.le_trans hx hy
    | cons c cs => exact ⟨Nat.le_trans hx hy.1, hy.2⟩
  | cons c cs ih => exact ⟨hx.1, hx.2.1, ih hx.2.2⟩

theorem folded_append (m : Nat) (xs ys : List Receipt) :
    folded m (xs ++ ys) = (folded m xs * folded m ys) % m := by
  simp only [folded, List.map_append, modProduct_append]

theorem authentic_append_iff (m : Nat) (r : Progression) (xs ys : List Receipt) :
    Authentic m r (xs ++ ys) ↔ Authentic m r xs ∧ Authentic m r ys := by
  constructor
  · intro h
    exact ⟨fun rec hr => h rec (List.mem_append_left _ hr),
      fun rec hr => h rec (List.mem_append_right _ hr)⟩
  · rintro ⟨hx, hy⟩ rec hr
    exact (List.mem_append.mp hr).elim (hx rec) (hy rec)

/-- Unit status, interval validity, and conditional faithfulness compose
without expanding any progression terms. -/
theorem join_receipts {m seam : Nat} {r : Progression} {xs ys : List Receipt}
    (hx : Valid 0 seam (xs.map Receipt.clip))
    (hy : Valid seam r.count (ys.map Receipt.clip))
    (hux : Nat.gcd (folded m xs) m = 1) (huy : Nat.gcd (folded m ys) m = 1)
    (hax : Authentic m r xs) (hay : Authentic m r ys) :
    Valid 0 r.count ((xs ++ ys).map Receipt.clip) ∧
      Nat.gcd (folded m (xs ++ ys)) m = 1 ∧ Authentic m r (xs ++ ys) := by
  refine ⟨?_, ?_, (authentic_append_iff m r xs ys).mpr ⟨hax, hay⟩⟩
  · rw [List.map_append]
    exact valid_append hx hy
  · rw [folded_append, ← Nat.gcd_rec, Nat.gcd_comm]
    exact Nat.Coprime.mul_left hux huy

end PartialBatch
