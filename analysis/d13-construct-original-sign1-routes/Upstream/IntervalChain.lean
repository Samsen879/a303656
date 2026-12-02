import Std

namespace ClipLedger

structure Clip where
  plan : Nat
  id : Nat
  lo : Nat
  hi : Nat
  deriving Repr, DecidableEq

def Clip.key (c : Clip) : Nat × Nat := (c.plan, c.id)

def Clip.Covers (c : Clip) (i : Nat) : Prop := c.lo ≤ i ∧ i < c.hi

/-- A chain of positive half-open intervals with exact first and last endpoints. -/
def Chain (start stop : Nat) : List Clip → Prop
  | [] => start = stop
  | c :: cs => c.lo = start ∧ c.lo < c.hi ∧ Chain c.hi stop cs

def checkChain (start stop : Nat) : List Clip → Bool
  | [] => decide (start = stop)
  | c :: cs => decide (c.lo = start ∧ c.lo < c.hi) && checkChain c.hi stop cs

theorem check_chain_iff (start stop : Nat) (clips : List Clip) :
    checkChain start stop clips = true ↔ Chain start stop clips := by
  induction clips generalizing start with
  | nil => simp [checkChain, Chain]
  | cons c cs ih => simp [checkChain, Chain, ih, and_assoc]

theorem chain_start_le_stop {start stop : Nat} {clips : List Clip} (h : Chain start stop clips) :
    start ≤ stop := by
  induction clips generalizing start with
  | nil =>
    change start = stop at h
    omega
  | cons c cs ih =>
    obtain ⟨hlo, hlen, htail⟩ := h
    have hs := ih htail
    omega

theorem clip_bounds {start stop : Nat} {clips : List Clip} (h : Chain start stop clips)
    (c : Clip) (hc : c ∈ clips) : start ≤ c.lo ∧ c.lo < c.hi ∧ c.hi ≤ stop := by
  induction clips generalizing start with
  | nil => simp at hc
  | cons d ds ih =>
    obtain ⟨hlo, hlen, htail⟩ := h
    rcases List.mem_cons.mp hc with rfl | hc
    · exact ⟨by omega, hlen, chain_start_le_stop htail⟩
    · have hs := ih htail hc
      exact ⟨by omega, hs.2⟩

theorem chain_ordered_disjoint {start stop : Nat} {clips : List Clip} (h : Chain start stop clips) :
    clips.Pairwise (fun c d => c.hi ≤ d.lo) := by
  induction clips generalizing start with
  | nil => exact List.Pairwise.nil
  | cons c cs ih =>
    obtain ⟨_, _, ht⟩ := h
    exact List.pairwise_cons.mpr ⟨fun d hd => (clip_bounds ht d hd).1, ih ht⟩

theorem chain_coverage {start stop : Nat} {clips : List Clip} (h : Chain start stop clips) (i : Nat) :
    (start ≤ i ∧ i < stop) ↔ ∃ c ∈ clips, c.Covers i := by
  constructor
  · induction clips generalizing start with
    | nil =>
      change start = stop at h
      intro hi
      omega
    | cons c cs ih =>
      obtain ⟨hlo, _, ht⟩ := h
      intro hi
      by_cases hend : i < c.hi
      · exact ⟨c, List.mem_cons_self, by omega, hend⟩
      · obtain ⟨d, hd, hc⟩ := ih ht ⟨by omega, hi.2⟩
        exact ⟨d, List.mem_cons_of_mem c hd, hc⟩
  · rintro ⟨c, hc, hcover⟩
    have hb := clip_bounds h c hc
    obtain ⟨hlo, hhi⟩ := hcover
    omega

theorem chain_unique {start stop : Nat} {clips : List Clip} (h : Chain start stop clips) (i : Nat)
    {c d : Clip} (hc : c ∈ clips) (hd : d ∈ clips) (hi : c.Covers i) (hj : d.Covers i) : c = d := by
  induction clips generalizing start with
  | nil => simp at hc
  | cons a as ih =>
    obtain ⟨_, _, ht⟩ := h
    rcases List.mem_cons.mp hc with he | hcTail
    · subst c
      rcases List.mem_cons.mp hd with hdHead | hdTail
      · exact hdHead.symm
      · have hb := (clip_bounds ht d hdTail).1
        obtain ⟨_, hic⟩ := hi
        obtain ⟨hjd, _⟩ := hj
        omega
    · rcases List.mem_cons.mp hd with hdHead | hdTail
      · subst d
        have hb := (clip_bounds ht c hcTail).1
        obtain ⟨hic, _⟩ := hi
        obtain ⟨_, hjd⟩ := hj
        omega
      · exact ih ht hcTail hdTail

end ClipLedger
