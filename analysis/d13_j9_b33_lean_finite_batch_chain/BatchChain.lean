import BatchJoin

namespace BatchChain

open ClipLedger SmallerFactor PartialBatch ReceiptFold

structure Batch where
  stop : Nat
  receipts : List Receipt

def receipts : List Batch → List Receipt
  | [] => []
  | b :: bs => b.receipts ++ receipts bs

/-- Each boundary becomes the next batch's lower bound. Empty batches and
coverage gaps are allowed, including a final gap up to the lane stop. -/
def check (m start stop : Nat) : List Batch → Bool
  | [] => decide (start ≤ stop)
  | b :: bs =>
    (PartialBatch.check start b.stop (b.receipts.map Receipt.clip) &&
      decide (Nat.gcd (folded m b.receipts) m = 1)) && check m b.stop stop bs

/-- Combine already folded batches without enumerating progression terms. -/
def combine (m : Nat) : List Batch → Nat
  | [] => 1 % m
  | b :: bs => (folded m b.receipts * combine m bs) % m

theorem combine_eq (m : Nat) (bs : List Batch) :
    combine m bs = folded m (receipts bs) := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    rw [combine, receipts, folded_append, ih]

/-- A caller that already certified a prefix fold can use that value directly. -/
theorem combine_append (m : Nat) (xs ys : List Batch) :
    combine m (xs ++ ys) = (combine m xs * combine m ys) % m := by
  have flatten_append : receipts (xs ++ ys) = receipts xs ++ receipts ys := by
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      simp only [List.cons_append, receipts, ih, List.append_assoc]
  rw [combine_eq, flatten_append, folded_append, combine_eq, combine_eq]

theorem check_sound {m start stop : Nat} {bs : List Batch} (h : check m start stop bs = true) :
    Valid start stop ((receipts bs).map Receipt.clip) ∧
      Nat.gcd (folded m (receipts bs)) m = 1 := by
  induction bs generalizing start with
  | nil =>
    refine ⟨?_, ?_⟩
    · change start ≤ stop
      exact of_decide_eq_true h
    · simp [receipts, folded, gcd_modProduct, exactProduct]
  | cons b bs ih =>
    simp only [check, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨hv, hu⟩, ht⟩ := h
    obtain ⟨hTailValid, hTailUnit⟩ := ih ht
    refine ⟨?_, ?_⟩
    · rw [receipts, List.map_append]
      exact valid_append ((check_iff _ _ _).mp hv) hTailValid
    · rw [receipts, folded_append, ← Nat.gcd_rec, Nat.gcd_comm]
      exact Nat.Coprime.mul_left hu hTailUnit

theorem faithful_iff (m : Nat) (r : Progression) (bs : List Batch) :
    Authentic m r (receipts bs) ↔ ∀ b ∈ bs, Authentic m r b.receipts := by
  induction bs with
  | nil => simp [receipts, Authentic]
  | cons b bs ih => simp [receipts, authentic_append_iff, ih]

theorem divisor_requires_gap {m i : Nat} {r : Progression} {bs : List Batch}
    (hCheck : check m 0 r.count bs = true)
    (hAuth : ∀ b ∈ bs, Authentic m r b.receipts)
    (hi : i < r.count) (hx : 1 < r.term i) (hd : r.term i ∣ m) :
    Contains (gaps 0 r.count ((receipts bs).map Receipt.clip)) i := by
  obtain ⟨hv, hu⟩ := check_sound hCheck
  exact factor_requires_gap hv hu ((faithful_iff m r bs).mpr hAuth) hi hx hd

end BatchChain
