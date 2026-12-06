import PartialBatch

namespace CompleteLanes

open ClipLedger SmallerFactor PartialBatch ReceiptFold

private theorem gap_nil_iff (s t : Nat) : gap s t = [] ↔ t ≤ s := by
  by_cases h : s < t
  · simp [gap, h, Nat.not_le_of_gt h]
  · simp [gap, h, Nat.le_of_not_gt h]

/-- The exact-chain check is equivalent to validity and an empty complement. -/
theorem chain_iff_empty {s t : Nat} {cs : List Clip} :
    Chain s t cs ↔ Valid s t cs ∧ gaps s t cs = [] := by
  induction cs generalizing s with
  | nil =>
    change s = t ↔ s ≤ t ∧ gap s t = []
    rw [gap_nil_iff]
    omega
  | cons c cs ih =>
    change c.lo = s ∧ c.lo < c.hi ∧ Chain c.hi t cs ↔
      (s ≤ c.lo ∧ c.lo < c.hi ∧ Valid c.hi t cs) ∧
        gap s c.lo ++ gaps c.hi t cs = []
    rw [ih, List.append_eq_nil_iff, gap_nil_iff]
    constructor
    · rintro ⟨hl, hw, hv, hg⟩
      exact ⟨⟨Nat.le_of_eq hl.symm, hw, hv⟩, Nat.le_of_eq hl, hg⟩
    · rintro ⟨⟨hl, hw, hv⟩, hr, hg⟩
      exact ⟨Nat.le_antisymm hr hl, hw, hv, hg⟩

/-- The receipt fold equals the true progression fold on every exact segment. -/
theorem faithful_fold {m s t : Nat} {r : Progression} {rs : List Receipt}
    (h : Chain s t (rs.map Receipt.clip)) (ha : Authentic m r rs) :
    folded m rs = modProduct m (List.range' (r.term s) (t-s) r.step) := by
  induction rs generalizing s with
  | nil =>
    have hs : s = t := h
    simp [hs, folded]
  | cons a rs ih =>
    have ⟨hlo, hw, hTail⟩ : a.clip.lo = s ∧ a.clip.lo < a.clip.hi ∧
        Chain a.clip.hi t (rs.map Receipt.clip) := h
    have hlen : (a.clip.hi-s) + (t-a.clip.hi) = t-s := by
      have := chain_start_le_stop hTail
      omega
    have hterm : r.term s + r.step * (a.clip.hi-s) = r.term a.clip.hi := by
      unfold Progression.term
      rw [Nat.add_assoc, ← Nat.mul_add]
      congr 2
      omega
    have hA := ha a List.mem_cons_self
    have hBs := ih hTail (fun rec hr => ha rec (List.mem_cons_of_mem _ hr))
    have hSingleton : folded m [a] = modProduct m (List.range' (r.term s)
        (a.clip.hi-s) r.step) := by
      simp only [folded, List.map_cons, List.map_nil, modProduct_exact, exactProduct, Nat.mul_one,
        hA, Progression.clipTerms, hlo, Nat.mod_mod]
    have hCons : folded m ([a] ++ rs) = (folded m [a] * folded m rs) % m := by
      simp only [folded, List.map_append, modProduct_append]
    change folded m ([a] ++ rs) = _
    rw [hCons, hBs, hSingleton, ← hlen, ← List.range'_append, hterm, modProduct_append]

structure Lane where
  progression : Progression
  receipts : List Receipt

def Lane.clips (l : Lane) : List Clip := l.receipts.map Receipt.clip

def check (m : Nat) (ls : List Lane) : Bool :=
  decide (1 < m) && ls.all (fun l => reportUnit m l.progression l.receipts)

theorem checked_lane {m : Nat} {ls : List Lane} {l : Lane}
    (h : check m ls = true) (hl : l ∈ ls) :
    Chain 0 l.progression.count l.clips ∧ Nat.gcd (folded m l.receipts) m = 1 := by
  have hAll := (Bool.and_eq_true_iff.mp h).2
  have hLane := (List.all_eq_true.mp hAll) l hl
  obtain ⟨hc, hu⟩ := Bool.and_eq_true_iff.mp hLane
  exact ⟨(check_chain_iff ..).mp hc, (of_decide_eq_true hu).2⟩

theorem true_units {m : Nat} {ls : List Lane} (h : check m ls = true)
    (ha : ∀ l ∈ ls, Authentic m l.progression l.receipts)
    {l : Lane} (hl : l ∈ ls) :
    gaps 0 l.progression.count l.clips = [] ∧
      Nat.gcd (modProduct m (List.range' (l.progression.term 0)
        l.progression.count l.progression.step)) m = 1 := by
  obtain ⟨hc, hu⟩ := checked_lane h hl
  have hf := faithful_fold hc (ha l hl)
  exact ⟨(chain_iff_empty.mp hc).2, by simpa only [hf, Nat.sub_zero] using hu⟩

/-- An exact empty-complement check preempts any numerical unit claim. -/
theorem reject_gap {m : Nat} {ls : List Lane} {l : Lane} (hl : l ∈ ls)
    (hg : gaps 0 l.progression.count l.clips ≠ []) : check m ls = false := by
  cases hc : check m ls with
  | false => rfl
  | true => exact False.elim (hg (chain_iff_empty.mp (checked_lane hc hl).1).2)

/-- The source must place each eligible candidate at an in-range lane term
above one dividing the fixed stock. Receipt faithfulness is an independent premise. -/
theorem excludes {α : Type} {m : Nat} {ls : List Lane} {candidate : α → Prop}
    (h : check m ls = true) (ha : ∀ l ∈ ls, Authentic m l.progression l.receipts)
    (route : ∀ x, candidate x → ∃ l ∈ ls, ∃ i < l.progression.count,
      1 < l.progression.term i ∧ l.progression.term i ∣ m) :
    ∀ x, ¬ candidate x := by
  intro x hx
  obtain ⟨l, hl, i, hi, ht, hd⟩ := route x hx
  have hm : l.progression.term i ∈ List.range' (l.progression.term 0)
      l.progression.count l.progression.step := by
    exact List.mem_range'.mpr ⟨i, hi, by simp [Progression.term]⟩
  exact nonunit_of_shared_divisor ht hd (Nat.dvd_refl _) hm (true_units h ha hl).2

end CompleteLanes
