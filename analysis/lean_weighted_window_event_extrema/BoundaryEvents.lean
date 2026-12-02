import Std

namespace BoundaryEvents

/-- Sum exactly width weights on the signed interval [first, first + width). -/
def window (f : Int → Int) (first : Int) : Nat → Int
  | 0 => 0
  | n+1 => f first + window f (first+1) n

private theorem window_snoc (f : Int → Int) (first : Int) (width : Nat) :
    window f first (width+1) = window f first width + f (first+(width : Int)) := by
  induction width generalizing first with
  | zero => simp [window]
  | succ n ih =>
    change f first + window f (first+1) (n+1) =
      (f first + window f (first+1) n) + f (first+((n+1 : Nat) : Int))
    have h : first+((n+1 : Nat) : Int) = first+1+(n : Int) := by omega
    rw [ih (first+1), h]
    ac_rfl

/-- One step right drops the old lower point and adds the old upper successor. -/
theorem step_right (f : Int → Int) (first : Int) (width : Nat) :
    window f (first+1) width - window f first width = f (first+width) - f first := by
  have h := window_snoc f first width
  change f first + window f (first+1) width = window f first width + f (first+width) at h
  omega

/-- One step left adds the old lower predecessor and drops the old upper point. -/
theorem step_left (f : Int → Int) (first : Int) (width : Nat) :
    window f (first-1) width - window f first width = f (first-1) - f (first+width-1) := by
  have h := step_right f (first-1) width
  rw [show first-1+1 = first by omega, show first-1+width = first+width-1 by omega] at h
  omega

def inclusive (f : Int → Int) (L U : Int) : Int :=
  window f L (U+1-L).toNat

theorem inclusive_step_right {f : Int → Int} {L U : Int} (h : L ≤ U+1) :
    inclusive f (L+1) (U+1) - inclusive f L U = f (U+1)-f L := by
  unfold inclusive
  rw [show U+1+1-(L+1) = U+1-L by omega, step_right,
    Int.toNat_of_nonneg (show 0 ≤ U+1-L by omega)]
  congr 2
  omega

theorem inclusive_step_left {f : Int → Int} {L U : Int} (h : L ≤ U+1) :
    inclusive f (L-1) (U-1) - inclusive f L U = f (L-1)-f U := by
  unfold inclusive
  rw [show U-1+1-(L-1) = U+1-L by omega, step_left,
    Int.toNat_of_nonneg (show 0 ≤ U+1-L by omega)]
  congr 2
  omega

inductive Direction where
  | left | right
  deriving DecidableEq

def start (d : Direction) (L : Int) (t : Nat) : Int :=
  match d with
  | .left => L-t
  | .right => L+t

def entering (d : Direction) (L : Int) (width t : Nat) : Int :=
  match d with
  | .left => start d L t-1
  | .right => start d L t+width

def leaving (d : Direction) (L : Int) (width t : Nat) : Int :=
  match d with
  | .left => start d L t+width-1
  | .right => start d L t

def state (f : Int → Int) (d : Direction) (L : Int) (width t : Nat) : Int :=
  window f (start d L t) width

def delta (f : Int → Int) (d : Direction) (L : Int) (width t : Nat) : Int :=
  f (entering d L width t) - f (leaving d L width t)

abbrev Step (s change : Nat → Int) : Prop := ∀ t, s (t+1) = s t + change t

theorem sweep_step (f : Int → Int) (d : Direction) (L : Int) (width : Nat) :
    Step (state f d L width) (delta f d L width) := by
  intro t
  cases d
  · change window f (L-(((t+1 : Nat) : Int))) width =
      window f (L-t) width + (f (L-t-1)-f (L-t+width-1))
    rw [show L-(((t+1 : Nat) : Int)) = L-t-1 by omega]
    have h := step_left f (L-t) width
    omega
  · change window f (L+(((t+1 : Nat) : Int))) width =
      window f (L+t) width + (f (L+t+width)-f (L+t))
    rw [show L+(((t+1 : Nat) : Int)) = L+t+1 by omega]
    have h := step_right f (L+t) width
    omega

/-- Subtracting a fixed comparator from every state keeps the same event increments. -/
theorem subtract_constant {s change : Nat → Int} (hStep : Step s change) (c : Int) :
    Step (fun t => s t-c) change := by
  intro t
  change s (t+1)-c = (s t-c)+change t
  rw [hStep t]
  omega

/-- An event t describes the step from state t to state t+1. A zero event is allowed. -/
structure Complete (change : Nat → Int) (events : List Nat) (horizon : Nat) : Prop where
  sorted : events.Pairwise (· < ·)
  inRange : ∀ t ∈ events, t < horizon
  quiet : ∀ t, t < horizon → t ∉ events → change t = 0

private theorem constant_interval {s change : Nat → Int} (hStep : Step s change)
    {a b : Nat} (hab : a ≤ b) (hQuiet : ∀ t, a ≤ t → t < b → change t = 0) :
    s b = s a := by
  induction b with
  | zero =>
    have h : a = 0 := by omega
    rw [h]
  | succ b ih =>
    by_cases h : a = b+1
    · rw [h]
    · have hab' : a ≤ b := by omega
      rw [hStep b, hQuiet b hab' (by omega), Int.add_zero]
      exact ih hab' (fun t h₁ h₂ => hQuiet t h₁ (by omega))

/-- A complete ledger has no change on a gap [a,b) in step coordinates. -/
theorem constant_between {s change : Nat → Int} {events : List Nat} {horizon a b : Nat}
    (hStep : Step s change) (hEvents : Complete change events horizon) (hab : a ≤ b)
    (hb : b ≤ horizon) (hGap : ∀ t, a ≤ t → t < b → t ∉ events) :
    s b = s a :=
  constant_interval hStep hab (fun t ht hu => hEvents.quiet t (by omega) (hGap t ht hu))

/-- The initial value and the exact running sums of the event increments. -/
def scan (initial : Int) : List Int → List Int
  | [] => [initial]
  | d::ds => initial :: scan (initial+d) ds

theorem scan_length (initial : Int) (ds : List Int) : (scan initial ds).length = ds.length+1 := by
  induction ds generalizing initial with
  | nil => rfl
  | cons d ds ih => simp [scan, ih]

theorem scan_prefix (initial : Int) (ds : List Int) (k : Nat) (hk : k ≤ ds.length) :
    (scan initial ds)[k]'(by rw [scan_length]; omega) = initial+(ds.take k).sum := by
  induction ds generalizing initial k with
  | nil =>
    have hz : k = 0 := by simpa using hk
    subst k
    simp [scan]
  | cons d ds ih =>
    cases k with
    | zero => simp [scan]
    | succ k =>
      have h : k ≤ ds.length := by simpa using hk
      change (scan (initial+d) ds)[k]'(by rw [scan_length]; omega) = _
      rw [ih (initial+d) k h, List.take_succ_cons, List.sum_cons, Int.add_assoc]

private theorem scan_checkpoints_from {s change : Nat → Int} {horizon : Nat}
    (hStep : Step s change) (events : List Nat) (a : Nat)
    (hs : events.Pairwise (· < ·)) (hBefore : ∀ e ∈ events, a ≤ e)
    (hAfter : ∀ e ∈ events, e < horizon)
    (hQuiet : ∀ t, a ≤ t → t < horizon → t ∉ events → change t = 0) :
    scan (s a) (events.map change) = s a :: events.map (fun e => s (e+1)) := by
  induction events generalizing a with
  | nil => rfl
  | cons e rest ih =>
    obtain ⟨hle, hsort⟩ := List.pairwise_cons.mp hs
    have hae : a ≤ e := hBefore e (by simp)
    have heH : e < horizon := hAfter e (by simp)
    have hFlat := constant_interval hStep hae (fun t ht he => by
      apply hQuiet t ht (by omega)
      intro hm
      rcases List.mem_cons.mp hm with rfl | hm
      · omega
      · have hh := hle t hm
        omega)
    have hNext : s a+change e = s (e+1) := by rw [hStep e, hFlat]
    simp only [List.map_cons, scan, hNext]
    rw [ih (e+1) hsort (fun t ht => by have hh := hle t ht; omega)
      (fun t ht => hAfter t (List.mem_cons_of_mem e ht))
      (fun t ht hu hm => hQuiet t (by omega) hu (by simpa [List.mem_cons, show t ≠ e by omega] using hm))]

theorem scan_checkpoints {s change : Nat → Int} {events : List Nat} {horizon : Nat}
    (hStep : Step s change) (hEvents : Complete change events horizon) :
    scan (s 0) (events.map change) = s 0 :: events.map (fun e => s (e+1)) :=
  scan_checkpoints_from hStep events 0 hEvents.sorted (fun _ _ => Nat.zero_le _) hEvents.inRange
    (fun t _ => hEvents.quiet t)

theorem mem_scan_iff {s change : Nat → Int} {events : List Nat} {horizon : Nat} {v : Int}
    (hStep : Step s change) (hEvents : Complete change events horizon) :
    v ∈ scan (s 0) (events.map change) ↔ ∃ t ≤ horizon, s t = v := by
  rw [scan_checkpoints hStep hEvents]
  constructor
  · intro hv
    rcases List.mem_cons.mp hv with rfl | hv
    · exact ⟨0,Nat.zero_le _,rfl⟩
    · obtain ⟨e,he,rfl⟩ := List.mem_map.mp hv
      exact ⟨e+1,hEvents.inRange e he,rfl⟩
  · rintro ⟨t,ht,rfl⟩
    induction t with
    | zero => exact List.mem_cons_self
    | succ t ih =>
      by_cases hm : t ∈ events
      · exact List.mem_cons_of_mem _ (List.mem_map.mpr ⟨t,hm,rfl⟩)
      · rw [hStep t, hEvents.quiet t (by omega) hm, Int.add_zero]
        exact ih (by omega)

/-- Both extremal scan values occur at allowed steps and bound all allowed steps. -/
theorem extrema_from_scan {s change : Nat → Int} {events : List Nat} {horizon : Nat}
    (hStep : Step s change) (hEvents : Complete change events horizon) :
    ∃ low high : Int,
      (scan (s 0) (events.map change)).min? = some low ∧
      (scan (s 0) (events.map change)).max? = some high ∧
      (∀ t ≤ horizon, low ≤ s t ∧ s t ≤ high) ∧
      (∃ t ≤ horizon, s t = low) ∧ (∃ t ≤ horizon, s t = high) := by
  let vals := scan (s 0) (events.map change)
  have hMem (x : Int) : x ∈ vals ↔ ∃ t ≤ horizon, s t = x := mem_scan_iff hStep hEvents
  have h0 := (hMem (s 0)).mpr ⟨0, Nat.zero_le _, rfl⟩
  obtain ⟨low,hLow⟩ := Option.isSome_iff_exists.mp (List.isSome_min?_of_mem h0)
  obtain ⟨high,hHigh⟩ := Option.isSome_iff_exists.mp (List.isSome_max?_of_mem h0)
  have hL := List.min?_eq_some_iff.mp hLow
  letI : Std.LawfulOrderMax Int := .of_max_le_iff (fun _ _ _ => Int.max_le) (fun a b => by
    rw [Int.max_def]
    split
    · exact Or.inr rfl
    · exact Or.inl rfl)
  have hH := List.max?_eq_some_iff.mp hHigh
  exact ⟨low,high,hLow,hHigh,fun t ht =>
    ⟨hL.2 _ ((hMem _).mpr ⟨t,ht,rfl⟩), hH.2 _ ((hMem _).mpr ⟨t,ht,rfl⟩)⟩,
    (hMem _).mp hL.1,(hMem _).mp hH.1⟩

/-- Row numerators and neutral numerators after a constant denominator is cleared. -/
structure Row where
  neutral : Int
  atPoint : Int → Int

def product : List Int → Int
  | [] => 1
  | x::xs => x*product xs

def weight (rows : List Row) (x : Int) : Int :=
  product (rows.map (fun r => r.atPoint x))

def hit (x : Int) (r : Row) : Bool :=
  decide (r.atPoint x ≠ r.neutral)

def activeProduct (rows : List Row) (x : Int) : Int :=
  product ((rows.filter (hit x)).map (fun r => r.atPoint x))

def neutralProduct (rows : List Row) (x : Int) : Int :=
  product ((rows.filter (fun r => !hit x r)).map Row.neutral)

/-- Every hit at a boundary contributes its own factor, with multiplicity. -/
theorem weight_split (rows : List Row) (x : Int) :
    weight rows x = activeProduct rows x*neutralProduct rows x := by
  induction rows with
  | nil => rfl
  | cons r rest ih =>
    have hVal : weight (r::rest) x = r.atPoint x*weight rest x := rfl
    rw [hVal, ih]
    by_cases h : r.atPoint x = r.neutral
    · have hh : hit x r = false := by simp [hit,h]
      have ha : activeProduct (r::rest) x = activeProduct rest x := by
        simp [activeProduct, hh]
      have hn : neutralProduct (r::rest) x = r.neutral*neutralProduct rest x := by
        simp [neutralProduct, hh,product]
      rw [ha, hn, h]
      ac_rfl
    · have hh : hit x r = true := by simp [hit,h]
      have ha : activeProduct (r::rest) x = r.atPoint x*activeProduct rest x := by
        simp [activeProduct, hh,product]
      have hn : neutralProduct (r::rest) x = neutralProduct rest x := by
        simp [neutralProduct, hh]
      rw [ha, hn]
      ac_rfl

private theorem quiet_weight {rows : List Row} {x : Int}
    (h : ∀ r ∈ rows, r.atPoint x = r.neutral) :
    weight rows x = product (rows.map Row.neutral) := by
  induction rows with
  | nil => rfl
  | cons r rest ih =>
    change r.atPoint x*weight rest x = r.neutral*product (rest.map Row.neutral)
    rw [h r (by simp), ih (fun b hb => h b (List.mem_cons_of_mem r hb))]

/-- A tie between sides contributes two grouped products, with opposite signs. -/
theorem factorized_delta (rows : List Row) (d : Direction) (L : Int) (width t : Nat) :
    delta (weight rows) d L width t =
      activeProduct rows (entering d L width t)*neutralProduct rows (entering d L width t) -
        activeProduct rows (leaving d L width t)*neutralProduct rows (leaving d L width t) := by
  rw [delta, weight_split rows (entering d L width t), weight_split rows (leaving d L width t)]

/-- A complete event-position list may be justified one row and one side at a time. -/
theorem complete_from_rows {rows : List Row} {d : Direction} {L : Int} {width horizon : Nat}
    {events : List Nat} (hs : events.Pairwise (· < ·)) (hr : ∀ t ∈ events, t < horizon)
    (hCover : ∀ t, t < horizon → ∀ r ∈ rows,
      r.atPoint (entering d L width t) ≠ r.neutral ∨
      r.atPoint (leaving d L width t) ≠ r.neutral → t ∈ events) :
    Complete (delta (weight rows) d L width) events horizon := by
  refine ⟨hs,hr,?_⟩
  intro t ht hNone
  have hEnter (r : Row) (h₁ : r ∈ rows) : r.atPoint (entering d L width t) = r.neutral := by
    by_cases h : r.atPoint (entering d L width t) = r.neutral
    · exact h
    · exact (hNone (hCover t ht r h₁ (Or.inl h))).elim
  have hLeave (r : Row) (h₁ : r ∈ rows) : r.atPoint (leaving d L width t) = r.neutral := by
    by_cases h : r.atPoint (leaving d L width t) = r.neutral
    · exact h
    · exact (hNone (hCover t ht r h₁ (Or.inr h))).elim
  rw [delta, quiet_weight hEnter, quiet_weight hLeave, Int.sub_self]

end BoundaryEvents
