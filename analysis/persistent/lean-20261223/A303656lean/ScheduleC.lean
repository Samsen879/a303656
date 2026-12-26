module

public import A303656lean.Criterion

/-! The schedule and cutoffs in TARGET §2. No large finite computation is assumed
by the general criterion or hidden in a structure. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

def schedC (k : ℕ) : ℝ := if k ≤ 31 then 1 / 4 else 1 / 2

theorem validC : Schedule schedC := by
  intro i
  unfold schedC
  split <;> norm_num

theorem valid_on {δ : ℕ → ℝ} (hd : Schedule δ) (M : Grid) :
    Schedule (onGrid M δ) := fun j => hd j.val

def initial (L : ℕ) : Panel := (range (L + 1)).subtype Inert

@[simp] theorem mem_initial {p : IP} {L : ℕ} : p ∈ initial L ↔ p.val ≤ L := by
  rw [initial, mem_subtype, mem_range, Nat.lt_succ_iff]

def Beyond (L : ℕ) (V : Panel) : Prop := ∀ p ∈ V, L < p.val

def tailBill (V : Panel) := bill V schedC periodWeight

def TailBound (L : ℕ) (b : ℝ) : Prop := ∀ V : Panel, Beyond L V → tailBill V < b

/-- The statement T, with a strict inequality for each individual finite panel. -/
def TailCondition : Prop := TailBound (10^7) (44 / 1000)

theorem tailBill_empty : tailBill ∅ = 0 := by
  simp [tailBill, bill, tops]

theorem cutoff_avoid (L : ℕ) {b : ℝ} (hc : tailBill (initial L) ≤ b)
    (hb : b < 1) (c : Parity) (V : Panel) (hv : ∀ p ∈ V, p.val ≤ L) (z : Targets) :
    Avoids c V z := by
  have h := dcrit_bill c (initial L) z (valid_on validC _) (W := periodWeight)
    (fun p _ => p.weight_bound c) (hc.trans_lt hb)
  exact h.restrict (fun p hp => mem_initial.mpr (hv p hp))

/-- The six-digit certificate is an input and is never evaluated by Lean. -/
theorem finite_certificate (L : ℕ)
    (hc : tailBill (initial L) ≤ 892035 / 1000000)
    (c : Parity) (V : Panel) (hv : ∀ p ∈ V, p.val ≤ L) (z : Targets) :
    Avoids c V z := by
  exact cutoff_avoid _ hc (by norm_num) c V hv z

end AC
