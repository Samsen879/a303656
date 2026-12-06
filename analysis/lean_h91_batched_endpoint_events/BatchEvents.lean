import BoundaryEvents

namespace BatchEvents

open BoundaryEvents

structure Event where
  shift : Int
  change : Int
  deriving DecidableEq

private def total (p : Int → Prop) [DecidablePred p] : List Event → Int
  | [] => 0
  | e::es => (if p e.shift then e.change else 0) + total p es

private theorem total_append (p : Int → Prop) [DecidablePred p] (xs ys : List Event) :
    total p (xs ++ ys) = total p xs + total p ys := by
  induction xs with
  | nil => simp [total]
  | cons e xs ih => simp [total,ih,Int.add_assoc]

private theorem total_perm (p : Int → Prop) [DecidablePred p] {xs ys : List Event}
    (h : xs.Perm ys) : total p xs = total p ys := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [total,ih]
  | swap => simp only [total]; ac_rfl
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

/-- A bucket includes all signed occurrences at its shift. -/
def net (es : List Event) (s : Int) : Int := total (· = s) es

def prefixValue (es : List Event) (a initial s : Int) : Int :=
  initial + total (fun x => a < x ∧ x ≤ s) es

theorem net_perm {xs ys : List Event} (h : xs.Perm ys) (s : Int) :
    net xs s = net ys s := total_perm (· = s) h

theorem prefix_perm {xs ys : List Event} (h : xs.Perm ys) (a initial s : Int) :
    prefixValue xs a initial s = prefixValue ys a initial s :=
  congrArg (initial + ·) (total_perm (fun x => a < x ∧ x ≤ s) h)

theorem prefix_at_start (es : List Event) (a initial : Int) : prefixValue es a initial a = initial := by
  have h : total (fun x => a < x ∧ x ≤ a) es = 0 := by
    induction es with
    | nil => rfl
    | cons e es ih =>
      rw [total,if_neg (show ¬ (a < e.shift ∧ e.shift ≤ a) by omega),ih,Int.zero_add]
  simp [prefixValue,h]

theorem prefix_step (es : List Event) (a initial s : Int) (ha : a < s) :
    prefixValue es a initial s = prefixValue es a initial (s-1) + net es s := by
  suffices h : total (fun x => a < x ∧ x ≤ s) es =
      total (fun x => a < x ∧ x ≤ s-1) es + net es s by
    simp [prefixValue,h,Int.add_assoc]
  induction es with
  | nil => rfl
  | cons e es ih =>
    by_cases he : e.shift = s
    · have h₁ : a < e.shift ∧ e.shift ≤ s := by omega
      have h₂ : ¬ (a < e.shift ∧ e.shift ≤ s-1) := by omega
      simp only [net,total,if_pos he,if_pos h₁,if_neg h₂,Int.zero_add] at ih ⊢
      omega
    · have h₁ : (a < e.shift ∧ e.shift ≤ s) ↔ (a < e.shift ∧ e.shift ≤ s-1) := by omega
      simp only [net,total,if_neg he,Int.zero_add] at ih ⊢
      by_cases h₂ : a < e.shift ∧ e.shift ≤ s-1
      · rw [if_pos (h₁.mpr h₂),if_pos h₂,ih,Int.add_assoc]
      · rw [if_neg (fun h => h₂ (h₁.mp h)),if_neg h₂,ih,Int.add_assoc]

/-- Masks hold physical blocked addresses. Each side contributes its own occurrence. -/
def endpointEvents (L R : Int) (depart arrive : List Int) : List Event :=
  (depart.map fun x => ⟨x-L+1,1⟩) ++ (arrive.map fun x => ⟨x-R,-1⟩)

private theorem total_mask (time : Int → Int) (s x w : Int)
    (h : ∀ k, time k = s ↔ k = x) (xs : List Int) :
    total (· = s) (xs.map fun k => ⟨time k,w⟩) = (xs.count x : Int)*w := by
  induction xs with
  | nil => simp [total]
  | cons k xs ih =>
    by_cases hk : k = x
    · subst k
      simp [total,h,ih,Int.add_mul,Int.add_comm]
    · simp [total,h,hk,ih]

def bit (b : Bool) : Int := if b then 1 else 0

theorem net_endpoints (L R : Int) (depart arrive : List Int) (s : Int)
    (hd : depart.Nodup) (hr : arrive.Nodup) :
    net (endpointEvents L R depart arrive) s =
      bit (decide (L+s-1 ∈ depart)) - bit (decide (R+s ∈ arrive)) := by
  rw [net,endpointEvents,total_append,
    total_mask (fun x => x-L+1) s (L+s-1) 1 (fun x => by change x-L+1 = s ↔ x = L+s-1; omega) depart,
    total_mask (fun x => x-R) s (R+s) (-1) (fun x => by change x-R = s ↔ x = R+s; omega) arrive,
    hd.count,hr.count]
  by_cases hl : L+s-1 ∈ depart <;> by_cases hu : R+s ∈ arrive <;> simp [bit,hl,hu]

/-- Shift s names the step arriving at s, from s-1. -/
def state (blocked : Int → Bool) (L R offset s : Int) : Int :=
  inclusive (fun x => 1 - bit (blocked x)) (L+s) (R+s) - offset

theorem state_step (blocked : Int → Bool) {L R : Int} (h : L ≤ R) (offset s : Int) :
    state blocked L R offset s =
      state blocked L R offset (s-1) + (bit (blocked (L+s-1)) - bit (blocked (R+s))) := by
  have he := inclusive_step_right (f := fun x => 1 - bit (blocked x))
    (L := L+(s-1)) (U := R+(s-1)) (by omega)
  rw [show L+(s-1)+1 = L+s by omega,show R+(s-1)+1 = R+s by omega,
    show L+(s-1) = L+s-1 by omega] at he
  dsimp only at he
  unfold state
  rw [show L+(s-1) = L+s-1 by omega]
  omega


private def insertKey (k : Nat) : List Nat → List Nat
  | [] => [k]
  | j::js => if k < j then k::j::js else if k = j then j::js else j::insertKey k js

private theorem mem_insertKey (k t : Nat) (js : List Nat) :
    t ∈ insertKey k js ↔ t = k ∨ t ∈ js := by
  induction js with
  | nil => simp [insertKey]
  | cons j js ih =>
    by_cases hlt : k < j
    · simp [insertKey,hlt]
    · by_cases he : k = j
      · subst k
        simp [insertKey]
      · simp [insertKey,hlt,he,ih,List.mem_cons,or_left_comm]

private theorem insertKey_sorted (k : Nat) {js : List Nat}
    (h : js.Pairwise (· < ·)) : (insertKey k js).Pairwise (· < ·) := by
  induction js with
  | nil => simp [insertKey]
  | cons j js ih =>
    obtain ⟨hj,hs⟩ := List.pairwise_cons.mp h
    by_cases hk : k < j
    · rw [insertKey,if_pos hk,List.pairwise_cons]
      refine ⟨?_,h⟩
      intro t ht
      rcases List.mem_cons.mp ht with rfl | ht
      · exact hk
      · exact Nat.lt_trans hk (hj t ht)
    · by_cases he : k = j
      · simpa [insertKey,hk,he] using h
      · rw [insertKey,if_neg hk,if_neg he,List.pairwise_cons]
        refine ⟨?_,ih hs⟩
        intro t ht
        rcases (mem_insertKey k t js).mp ht with rfl | ht
        · omega
        · exact hj t ht

private def keyCandidates (es : List Event) (a : Int) (n : Nat) : List Nat :=
  es.filterMap fun e =>
    if a < e.shift ∧ e.shift ≤ a+n ∧ net es e.shift ≠ 0 then
      some (e.shift-a-1).toNat else none

/-- Unique ascending offsets t whose entire bucket, at a+t+1, has a nonzero sum. -/
def keys (es : List Event) (a : Int) (n : Nat) : List Nat :=
  (keyCandidates es a n).foldr insertKey []

private theorem mem_fold_keys (xs : List Nat) (t : Nat) :
    t ∈ xs.foldr insertKey [] ↔ t ∈ xs := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [mem_insertKey,ih]

private theorem fold_keys_sorted (xs : List Nat) :
    (xs.foldr insertKey []).Pairwise (· < ·) := by
  induction xs with
  | nil => simp
  | cons x xs ih => exact insertKey_sorted x ih

private theorem shift_mem_of_net {es : List Event} {s : Int} (h : net es s ≠ 0) :
    ∃ e ∈ es, e.shift = s := by
  induction es with
  | nil => exact False.elim (h rfl)
  | cons e es ih =>
    by_cases he : e.shift = s
    · exact ⟨e,List.mem_cons_self,he⟩
    · have ht : net es s ≠ 0 := by simpa [net,total,he] using h
      obtain ⟨ee,hm,heq⟩ := ih ht
      exact ⟨ee,List.mem_cons_of_mem e hm,heq⟩

theorem keys_mem (es : List Event) (a : Int) (n t : Nat) :
    t ∈ keys es a n ↔ t < n ∧ net es (a+t+1) ≠ 0 := by
  rw [keys,mem_fold_keys,keyCandidates]
  simp only [List.mem_filterMap]
  constructor
  · rintro ⟨e,_,he⟩
    split at he
    next h =>
      have ht : (e.shift-a-1).toNat = t := Option.some.inj he
      have hs : e.shift = a+t+1 := by omega
      exact ⟨by omega,hs ▸ h.2.2⟩
    next => contradiction
  · rintro ⟨ht,hn⟩
    obtain ⟨e,hm,hs⟩ := shift_mem_of_net hn
    refine ⟨e,hm,?_⟩
    simp only [hs,if_pos (show a < a+t+1 ∧ a+t+1 ≤ a+n ∧ net es (a+t+1) ≠ 0 from
      ⟨by omega,by omega,hn⟩),Option.some.injEq]
    omega

theorem keys_complete (es : List Event) (a : Int) (n : Nat) :
    Complete (fun t => net es (a+t+1)) (keys es a n) n := by
  refine ⟨fold_keys_sorted _,fun t ht => ((keys_mem es a n t).mp ht).1,?_⟩
  intro t ht hm
  exact Decidable.byContradiction (fun h => hm ((keys_mem es a n t).mpr ⟨ht,h⟩))

private theorem keys_congr {xs ys : List Event} (h : ∀ s, net xs s = net ys s) (a : Int) (n : Nat) :
    keys xs a n = keys ys a n := by
  have hx := (keys_complete xs a n).sorted
  have hy := (keys_complete ys a n).sorted
  apply List.Perm.eq_of_pairwise (le := (· < ·)) (fun a b _ _ h₁ h₂ => by omega) hx hy
  apply List.perm_iff_count.mpr
  intro t
  have hxn : (keys xs a n).Nodup := hx.imp Nat.ne_of_lt
  have hyn : (keys ys a n).Nodup := hy.imp Nat.ne_of_lt
  rw [hxn.count,hyn.count]
  simp only [keys_mem,h]

/-- Scan one exact net value per nonzero bucket in increasing shift order. -/
def batchScan (es : List Event) (a initial : Int) (n : Nat) : List Int :=
  scan initial ((keys es a n).map fun (t : Nat) => net es (a+t+1))

theorem batch_scan_congr {xs ys : List Event} (h : ∀ s, net xs s = net ys s)
    (a initial : Int) (n : Nat) :
    batchScan xs a initial n = batchScan ys a initial n := by
  simp only [batchScan,keys_congr h,h]

theorem batch_scan_perm {xs ys : List Event} (h : xs.Perm ys) (a initial : Int) (n : Nat) :
    batchScan xs a initial n = batchScan ys a initial n :=
  batch_scan_congr (net_perm h) a initial n

/-- Opposite occurrences at one shift can be dropped before recording any state. -/
theorem cancel_pair (es : List Event) (s d a initial : Int) (n : Nat) :
    batchScan (⟨s,d⟩::⟨s,-d⟩::es) a initial n = batchScan es a initial n := by
  apply batch_scan_congr
  intro x
  by_cases h : s = x <;> simp [net,total,h,← Int.add_assoc] <;> omega

private theorem offset_step (es : List Event) (a initial : Int) :
    Step (fun t => prefixValue es a initial (a+t)) (fun t => net es (a+t+1)) := by
  intro t
  have hCast : a+((t+1 : Nat) : Int) = a+t+1 := by omega
  have hPrev : a+t+1-1 = a+t := by omega
  simpa only [hCast,hPrev] using prefix_step es a initial (a+t+1) (by omega)

theorem batch_scan_prefixes (es : List Event) (a initial : Int) (n : Nat) :
    batchScan es a initial n =
      initial :: (keys es a n).map (fun (t : Nat) => prefixValue es a initial (a+t+1)) := by
  have hc := scan_checkpoints (offset_step es a initial) (keys_complete es a n)
  simpa only [Int.natCast_zero,Int.add_zero,Int.natCast_succ,← Int.add_assoc,
    prefix_at_start,batchScan] using hc

/-- External mask premise, only on the requested steps. Occurrences are unique within each side. -/
def ExactMasks (blocked : Int → Bool) (L R a : Int) (n : Nat) (depart arrive : List Int) : Prop :=
  depart.Nodup ∧ arrive.Nodup ∧
    ∀ t : Nat, t < n →
      decide (L+(a+t+1)-1 ∈ depart) = blocked (L+(a+t+1)-1) ∧
      decide (R+(a+t+1) ∈ arrive) = blocked (R+(a+t+1))

private theorem exact_step {blocked : Int → Bool} {L R a : Int} {n : Nat}
    {depart arrive : List Int} (h : L ≤ R)
    (hm : ExactMasks blocked L R a n depart arrive) (offset : Int) :
    ∀ t : Nat, t < n →
      state blocked L R offset (a+(t+1 : Nat)) =
        state blocked L R offset (a+t) + net (endpointEvents L R depart arrive) (a+t+1) := by
  intro t ht
  have hNext := state_step blocked h offset (a+t+1)
  rw [net_endpoints L R depart arrive _ hm.1 hm.2.1,(hm.2.2 t ht).1,(hm.2.2 t ht).2]
  have h₁ : a+((t+1 : Nat) : Int) = a+t+1 := by omega
  have h₂ : a+t+1-1 = a+t := by omega
  rw [h₂] at hNext
  simpa only [h₁] using hNext

theorem offset_prefix_exact {blocked : Int → Bool} {L R a : Int} {n : Nat}
    {depart arrive : List Int} (h : L ≤ R)
    (hm : ExactMasks blocked L R a n depart arrive) (offset : Int) (t : Nat) (ht : t ≤ n) :
    prefixValue (endpointEvents L R depart arrive) a (state blocked L R offset a) (a+t) =
      state blocked L R offset (a+t) := by
  induction t with
  | zero => simp [prefix_at_start]
  | succ t ih =>
    have h₁ := offset_step (endpointEvents L R depart arrive) a (state blocked L R offset a) t
    have h₂ := exact_step h hm offset t (by omega)
    dsimp only at h₁
    exact h₁.trans (by rw [ih (by omega),← h₂])

/-- Translate a known interior anchor to the left endpoint without counting the window. -/
theorem left_value_from_anchor {blocked : Int → Bool} {L R a : Int} {n : Nat}
    {depart arrive : List Int} (h : L ≤ R)
    (hm : ExactMasks blocked L R a n depart arrive) (offset : Int) (t : Nat) (ht : t ≤ n) :
    state blocked L R offset a = state blocked L R offset (a+t) -
      prefixValue (endpointEvents L R depart arrive) a 0 (a+t) := by
  have he := offset_prefix_exact h hm offset t ht
  simp only [prefixValue,Int.zero_add] at he ⊢
  omega

theorem window_scan_values {blocked : Int → Bool} {L R a : Int} {n : Nat}
    {depart arrive : List Int} (h : L ≤ R)
    (hm : ExactMasks blocked L R a n depart arrive) (offset v : Int) :
    v ∈ batchScan (endpointEvents L R depart arrive) a (state blocked L R offset a) n ↔
      ∃ s : Int, a ≤ s ∧ s ≤ a+n ∧ state blocked L R offset s = v := by
  have hv := mem_scan_iff (v := v) (offset_step (endpointEvents L R depart arrive) a
      (state blocked L R offset a)) (keys_complete (endpointEvents L R depart arrive) a n)
  simp only [Int.natCast_zero,Int.add_zero,prefix_at_start] at hv
  rw [batchScan,hv]
  constructor
  · rintro ⟨t,ht,hv⟩
    exact ⟨a+t,by omega,by omega,(offset_prefix_exact h hm offset t ht).symm.trans hv⟩
  · rintro ⟨s,hl,hu,hv⟩
    let t := (s-a).toNat
    have hAt : a+(t : Int) = s := by dsimp [t]; omega
    have ht : t ≤ n := by omega
    exact ⟨t,ht,(offset_prefix_exact h hm offset t ht).trans (hAt ▸ hv)⟩

/-- Exact extrema and attainment over the signed closed window of shifts. -/
theorem window_scan_extrema {blocked : Int → Bool} {L R a : Int} {n : Nat}
    {depart arrive : List Int} (h : L ≤ R)
    (hm : ExactMasks blocked L R a n depart arrive) (offset : Int) :
    let values := batchScan (endpointEvents L R depart arrive) a (state blocked L R offset a) n
    ∃ low high,
      values.min? = some low ∧ values.max? = some high ∧
      (∀ s : Int, a ≤ s → s ≤ a+n →
        low ≤ state blocked L R offset s ∧ state blocked L R offset s ≤ high) ∧
      (∃ s : Int, a ≤ s ∧ s ≤ a+n ∧ state blocked L R offset s = low) ∧
      (∃ s : Int, a ≤ s ∧ s ≤ a+n ∧ state blocked L R offset s = high) := by
  have he := extrema_from_scan (offset_step (endpointEvents L R depart arrive) a
      (state blocked L R offset a)) (keys_complete (endpointEvents L R depart arrive) a n)
  simp only [Int.natCast_zero,Int.add_zero,prefix_at_start] at he
  obtain ⟨low,high,hlo,hhi,hBounds,⟨tl,htl,hl⟩,⟨th,hth,hh⟩⟩ := he
  refine ⟨low,high,hlo,hhi,?_,?_,?_⟩
  · intro s hl hu
    let t := (s-a).toNat
    have hAt : a+(t : Int) = s := by dsimp [t]; omega
    have ht : t ≤ n := by omega
    have hAtBounds := hBounds t ht
    rw [offset_prefix_exact h hm offset t ht,hAt] at hAtBounds
    exact hAtBounds
  · exact ⟨a+tl,by omega,by omega,(offset_prefix_exact h hm offset tl htl).symm.trans hl⟩
  · exact ⟨a+th,by omega,by omega,(offset_prefix_exact h hm offset th hth).symm.trans hh⟩

end BatchEvents
