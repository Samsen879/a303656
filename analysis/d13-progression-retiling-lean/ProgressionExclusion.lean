import IntervalChain
import ModularFold

namespace SmallerFactor

structure Progression where
  first : Nat
  step : Nat
  count : Nat

def Progression.term (r : Progression) (i : Nat) : Nat := r.first + r.step * i

/-- An exact nonempty progression in an inclusive value window. -/
structure ExactWindow (r : Progression) (lower upper residue : Nat) : Prop where
  step_pos : 0 < r.step
  count_pos : 0 < r.count
  lower_le_first : lower ≤ r.first
  first_lt_next : r.first < lower + r.step
  first_mod : r.first % r.step = residue
  last_le_upper : r.term (r.count - 1) ≤ upper
  upper_lt_end : upper < r.term r.count

theorem ExactWindow.address_iff {r : Progression} {lower upper residue x : Nat}
    (h : ExactWindow r lower upper residue) :
    (lower ≤ x ∧ x ≤ upper ∧ x % r.step = residue) ↔
      ∃ i < r.count, x = r.term i := by
  constructor
  · rintro ⟨hLower, hUpper, hMod⟩
    have hSame : x % r.step = r.first % r.step := hMod.trans h.first_mod.symm
    have hFirst : r.first ≤ x := by
      apply Classical.byContradiction
      intro hNot
      have hLt : x < r.first := by omega
      have hDiff : r.first - x < r.step := by
        have := h.first_lt_next
        omega
      have hZero := Nat.sub_mod_eq_zero_of_mod_eq hSame.symm
      rw [Nat.mod_eq_of_lt hDiff] at hZero
      omega
    obtain ⟨i, hDiff⟩ := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hSame)
    have hEq : x = r.term i := by
      unfold Progression.term
      omega
    refine ⟨i, ?_, hEq⟩
    apply Classical.byContradiction
    intro hNot
    have hLe := Nat.mul_le_mul_left r.step (show r.count ≤ i by omega)
    have hEnd := h.upper_lt_end
    unfold Progression.term at hEq hEnd
    omega
  · rintro ⟨i, hi, rfl⟩
    have hLast := h.last_le_upper
    have hLe := Nat.mul_le_mul_left r.step (show i ≤ r.count - 1 by omega)
    have hFirst := h.lower_le_first
    unfold Progression.term at hLast ⊢
    refine ⟨by omega, by omega, ?_⟩
    rw [Nat.add_mul_mod_self_left, h.first_mod]

/-- The actual smaller factor is present in its own branch. -/
theorem smaller_address {r : Progression} {lower upper residue x y cutoff : Nat}
    (h : ExactWindow r lower upper residue) (hFloor : lower ≤ x)
    (hOrder : x ≤ y) (hCut : x * y ≤ cutoff)
    (hSqrt : cutoff < (upper + 1) * (upper + 1))
    (hMod : x % r.step = residue) :
    ∃ i < r.count, x = r.term i := by
  apply h.address_iff.mp
  refine ⟨hFloor, ?_, hMod⟩
  apply Classical.byContradiction
  intro hNot
  have hx : upper + 1 ≤ x := by omega
  have hxy := Nat.mul_le_mul hx (Nat.le_trans hx hOrder)
  omega

structure Receipt where
  clip : ClipLedger.Clip
  residue : Nat

def Progression.clipTerms (r : Progression) (c : ClipLedger.Clip) : List Nat :=
  List.range' (r.term c.lo) (c.hi - c.lo) r.step

/-- The equality a receipt producer must authenticate, regardless of its algorithm. -/
def Authentic (modulus : Nat) (r : Progression) (rs : List Receipt) : Prop :=
  ∀ t ∈ rs, t.residue = ReceiptFold.modProduct modulus (r.clipTerms t.clip)

def covered {r : Progression} (rs : List Receipt) : Bool :=
  ClipLedger.checkChain 0 r.count (rs.map Receipt.clip)

def reportUnit (modulus : Nat) (r : Progression) (rs : List Receipt) : Bool :=
  covered (r := r) rs &&
    decide (1 < modulus ∧ Nat.gcd (ReceiptFold.modProduct modulus (rs.map Receipt.residue)) modulus = 1)

theorem term_mem_clip {r : Progression} {c : ClipLedger.Clip} {i : Nat}
    (hi : c.Covers i) : r.term i ∈ r.clipTerms c := by
  obtain ⟨hlo, hhi⟩ := hi
  apply List.mem_range'.mpr
  refine ⟨i - c.lo, by omega, ?_⟩
  have he : i = c.lo + (i - c.lo) := by omega
  simp only [Progression.term]
  conv => lhs; rw [he, Nat.mul_add]
  rw [Nat.add_assoc]

theorem no_factor_of_reportUnit {modulus x i : Nat} {r : Progression} {rs : List Receipt}
    (hReport : reportUnit modulus r rs = true) (hAuth : Authentic modulus r rs)
    (hi : i < r.count) (hx : 1 < x) (hDiv : x ∣ modulus) (hTerm : x = r.term i) : False := by
  have ⟨hCov, hUnit⟩ := Bool.and_eq_true_iff.mp hReport
  have hChain := (ClipLedger.check_chain_iff ..).mp hCov
  have hGcd := (of_decide_eq_true hUnit).2
  obtain ⟨c, hc, hCovers⟩ := (ClipLedger.chain_coverage hChain i).mp ⟨Nat.zero_le _, hi⟩
  obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hc
  have hTermMem : x ∈ r.clipTerms t.clip := hTerm ▸ term_mem_clip hCovers
  have hResDiv : x ∣ t.residue := by
    rw [hAuth t ht, ReceiptFold.modProduct_exact]
    exact (Nat.dvd_mod_iff hDiv).mpr
      (ReceiptFold.dvd_exactProduct_of_mem hTermMem (Nat.dvd_refl x))
  exact ReceiptFold.nonunit_of_shared_divisor hx hDiv hResDiv (List.mem_map_of_mem ht) hGcd

theorem distinct_of_coprime_blocks {x y m n : Nat} (hx : 1 < x)
    (hXm : x ∣ m) (hYn : y ∣ n) (hCoprime : Nat.gcd m n = 1) : x ≠ y := by
  intro h
  exact Nat.ne_of_gt hx (Nat.gcd_eq_one_iff.mp hCoprime x hXm (h ▸ hYn))

/-- Exclusion for an exact factor pair, using the receipt attached to its smaller factor. -/
theorem exclude_pair {rx ry : Progression} {lower upper ax ay cutoff x y m n : Nat}
    {xs ys : List Receipt}
    (hWx : ExactWindow rx lower upper ax) (hWy : ExactWindow ry lower upper ay)
    (hx : 1 < x) (hy : 1 < y) (hFx : lower ≤ x) (hFy : lower ≤ y)
    (hDx : x ∣ m) (hDy : y ∣ n) (hCoprime : Nat.gcd m n = 1)
    (hCut : x * y ≤ cutoff) (hSqrt : cutoff < (upper + 1) * (upper + 1))
    (hMx : x % rx.step = ax) (hMy : y % ry.step = ay)
    (hRx : reportUnit m rx xs = true) (hRy : reportUnit n ry ys = true)
    (hAx : Authentic m rx xs) (hAy : Authentic n ry ys) : False := by
  have hNe := distinct_of_coprime_blocks hx hDx hDy hCoprime
  rcases Nat.lt_or_gt_of_ne hNe with hLt | hGt
  · obtain ⟨i, hi, he⟩ := smaller_address hWx hFx (Nat.le_of_lt hLt) hCut hSqrt hMx
    exact no_factor_of_reportUnit hRx hAx hi hx hDx he
  · have hCut' : y * x ≤ cutoff := Nat.mul_comm x y ▸ hCut
    obtain ⟨i, hi, he⟩ := smaller_address hWy hFy (Nat.le_of_lt hGt) hCut' hSqrt hMy
    exact no_factor_of_reportUnit hRy hAy hi hy hDy he

end SmallerFactor
