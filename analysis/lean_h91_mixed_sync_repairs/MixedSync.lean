import Std

namespace MixedSync

/-- Each synchronized row has its own cap, depth and veto rule. -/
structure Row (α : Type) where
  cap : Nat
  depth : α → Nat
  veto : Nat → Bool
  hit : α → Bool

def Row.clipped (r : Row α) (x : α) : Bool := r.veto (min (r.depth x) r.cap)
def Row.literal (r : Row α) (x : α) : Bool := r.veto (r.depth x)

/-- Only missed next-layer events need to be certified for soundness. -/
def NextSound (rs : List (Row α)) (x : α) : Prop :=
  ∀ r ∈ rs, r.hit x = false → r.depth x ≤ r.cap

theorem next_sound_of_exact {rs : List (Row α)} {x : α}
    (h : ∀ r ∈ rs, r.hit x = decide (r.cap+1 ≤ r.depth x)) : NextSound rs x := by
  intro r hr hm
  have hFalse : decide (r.cap+1 ≤ r.depth x) = false := (h r hr).symm.trans hm
  have hBound := of_decide_eq_false hFalse
  omega

def CommonClips (rs : List (Row α)) (x y : α) : Prop :=
  ∀ r ∈ rs, min (r.depth x) r.cap = min (r.depth y) r.cap

def clippedOR (rs : List (Row α)) (x : α) : Bool := rs.any fun r => r.clipped x
def literalOR (rs : List (Row α)) (x : α) : Bool := rs.any fun r => r.literal x
def highSeen (rs : List (Row α)) (x : α) : Bool := rs.any fun r => r.hit x

/-- A miss keeps the clipped veto; a hit requests the literal veto. -/
def retainedOR (rs : List (Row α)) (x : α) : Bool :=
  rs.any fun r => !r.hit x && r.clipped x

def highOR (rs : List (Row α)) (x : α) : Bool :=
  rs.any fun r => r.hit x && r.literal x

def bit (b : Bool) : Int := if b then 1 else 0

private theorem any_agree {xs : List β} {f g : β → Bool}
    (h : ∀ z ∈ xs, f z = g z) : xs.any f = xs.any g := by
  induction xs with
  | nil => rfl
  | cons z zs ih =>
    simp only [List.any_cons, h z List.mem_cons_self,
      ih (fun w hw => h w (List.mem_cons_of_mem z hw))]

private theorem clipped_on_miss (r : Row α) (x : α) (h : r.depth x ≤ r.cap) :
    r.clipped x = r.literal x := by
  rw [Row.clipped, Row.literal, Nat.min_eq_left h]

theorem common_or {rs : List (Row α)} {x y : α} (h : CommonClips rs x y) :
    clippedOR rs x = clippedOR rs y :=
  any_agree (fun r hr => congrArg r.veto (h r hr))

theorem miss_or {rs : List (Row α)} {x : α} (hs : NextSound rs x)
    (hm : highSeen rs x = false) : literalOR rs x = clippedOR rs x := by
  apply any_agree
  intro r hr
  have hh : r.hit x = false := by
    have hn := List.any_eq_false.mp hm r hr
    cases hb : r.hit x <;> simp_all
  exact (clipped_on_miss r x (hs r hr hh)).symm

private theorem any_join (f g : β → Bool) (xs : List β) :
    xs.any (fun r => f r || g r) = (xs.any f || xs.any g) := by
  induction xs with
  | nil => rfl
  | cons z zs ih =>
    simp only [List.any_cons, ih]
    ac_rfl

theorem select_exact {rs : List (Row α)} {x : α} (hs : NextSound rs x) :
    (retainedOR rs x || highOR rs x) = literalOR rs x := by
  unfold retainedOR highOR literalOR
  rw [← any_join]
  apply any_agree
  intro r hr
  cases hh : r.hit x
  · simp [clipped_on_miss r x (hs r hr hh)]
  · simp

/-- A veto from an unsynchronized row or a retained row settles the endpoint. -/
def repair (rs : List (Row α)) (u : Bool) (x : α) : Int :=
  if u || retainedOR rs x then 0 else bit (highOR rs x) - bit (clippedOR rs x)

theorem repair_formula {rs : List (Row α)} {x : α} (hs : NextSound rs x) (u : Bool) :
    repair rs u x = (1-bit u)*(bit (literalOR rs x)-bit (clippedOR rs x)) := by
  have hExact := select_exact hs
  cases u
  · cases hk : retainedOR rs x
    · simp [repair,hk,← hExact,bit]
    · have hg : clippedOR rs x = true := by
        obtain ⟨r,hr,hh⟩ := List.any_eq_true.mp hk
        exact List.any_eq_true.mpr ⟨r,hr,(Bool.and_eq_true_iff.mp hh).2⟩
      simp [repair,hk,hg,← hExact,bit]
  · simp [repair,bit]

theorem repair_miss {rs : List (Row α)} {x : α} (hs : NextSound rs x)
    (hm : highSeen rs x = false) (u : Bool) : repair rs u x = 0 := by
  rw [repair_formula hs,miss_or hs hm,Int.sub_self,Int.mul_zero]

theorem repair_retained {rs : List (Row α)} {x : α} {r : Row α}
    (hr : r ∈ rs) (hh : r.hit x = false) (hv : r.clipped x = true) (u : Bool) :
    repair rs u x = 0 := by
  have he : retainedOR rs x = true := List.any_eq_true.mpr ⟨r,hr,by simp [hh,hv]⟩
  simp [repair,he]

theorem repair_unsynced (rs : List (Row α)) (x : α) : repair rs true x = 0 := rfl

def baseline (g uOut uIn : Bool) : Int := (1-bit g)*(bit uOut-bit uIn)

def literalStep (rs : List (Row α)) (u : α → Bool) (out enter : α) : Int :=
  bit (u out || literalOR rs out) - bit (u enter || literalOR rs enter)

def mixedStep (rs : List (Row α)) (u : α → Bool) (out enter : α) : Int :=
  baseline (clippedOR rs out) (u out) (u enter) + repair rs (u out) out - repair rs (u enter) enter

private theorem bit_or (u s : Bool) : bit (u || s) = bit u + (1-bit u)*bit s := by
  cases u <;> cases s <;> decide

/-- Outgoing minus incoming is the pass-count increment. The two repairs are atomic. -/
theorem mixed_exact {rs : List (Row α)} {out enter : α} (u : α → Bool)
    (hc : CommonClips rs out enter) (ho : NextSound rs out) (hi : NextSound rs enter) :
    mixedStep rs u out enter = literalStep rs u out enter := by
  have hg := common_or hc
  unfold mixedStep literalStep baseline
  rw [repair_formula ho,repair_formula hi,← hg,bit_or,bit_or]
  generalize bit (clippedOR rs out) = g
  generalize bit (u out) = a
  generalize bit (u enter) = b
  generalize bit (literalOR rs out) = c
  generalize bit (literalOR rs enter) = d
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_comm]
  omega

theorem all_miss_step {rs : List (Row α)} {out enter : α} (u : α → Bool)
    (hc : CommonClips rs out enter) (ho : NextSound rs out) (hi : NextSound rs enter)
    (hmo : highSeen rs out = false) (hmi : highSeen rs enter = false) :
    literalStep rs u out enter = baseline (clippedOR rs out) (u out) (u enter) := by
  rw [← mixed_exact u hc ho hi,mixedStep,repair_miss ho hmo,repair_miss hi hmi,
    Int.add_zero,Int.sub_zero]

/-- A step outside the unsynchronized changes and both next-layer supports is quiet. -/
theorem outside_event_union {rs : List (Row α)} {out enter : α} (u : α → Bool)
    (hc : CommonClips rs out enter) (ho : NextSound rs out) (hi : NextSound rs enter)
    (hmo : highSeen rs out = false) (hmi : highSeen rs enter = false)
    (hu : u out = u enter) : literalStep rs u out enter = 0 := by
  rw [all_miss_step u hc ho hi hmo hmi,baseline,hu,Int.sub_self,Int.mul_zero]

/-- Thresholds through the cap determine the entire clipped depth. -/
theorem clipped_eq_of_thresholds (c v w : Nat)
    (h : ∀ i, 0 < i → i ≤ c → (i ≤ v ↔ i ≤ w)) : min v c = min w c := by
  apply Nat.le_antisymm
  · have hv : min v c ≤ v := Nat.min_le_left _ _
    have hc : min v c ≤ c := Nat.min_le_right _ _
    have hw : min v c ≤ w := by
      by_cases h0 : min v c = 0
      · omega
      · exact (h (min v c) (by omega) hc).mp hv
    exact Nat.le_min.mpr ⟨hw,hc⟩
  · have hw : min w c ≤ w := Nat.min_le_left _ _
    have hc : min w c ≤ c := Nat.min_le_right _ _
    have hv : min w c ≤ v := by
      by_cases h0 : min w c = 0
      · omega
      · exact (h (min w c) (by omega) hc).mpr hw
    exact Nat.le_min.mpr ⟨hv,hc⟩

/-- Source premise: each indicated depth threshold depends on its own residue class. -/
def ThresholdByResidue (r : Row Int) (period : Nat → Int) : Prop :=
  ∀ i, 0 < i → i ≤ r.cap → ∀ x y,
    x % period i = y % period i → (i ≤ r.depth x ↔ i ≤ r.depth y)

theorem clips_of_periods (rs : List (Row Int)) (period : Row Int → Nat → Int) (x width : Int)
    (hSource : ∀ r ∈ rs, ThresholdByResidue r (period r))
    (hWidth : ∀ r ∈ rs, ∀ i, 0 < i → i ≤ r.cap → period r i ∣ width) :
    CommonClips rs x (x+width) := by
  intro r hr
  apply clipped_eq_of_thresholds
  intro i hi hc
  apply hSource r hr i hi hc x (x+width)
  rw [Int.add_emod x width,Int.emod_eq_zero_of_dvd (hWidth r hr i hi hc),Int.add_zero,Int.emod_emod]

theorem mixed_exact_at_width (rs : List (Row Int)) (period : Row Int → Nat → Int)
    (u : Int → Bool) (x width : Int)
    (hSource : ∀ r ∈ rs, ThresholdByResidue r (period r))
    (hWidth : ∀ r ∈ rs, ∀ i, 0 < i → i ≤ r.cap → period r i ∣ width)
    (ho : NextSound rs x) (hi : NextSound rs (x+width)) :
    mixedStep rs u x (x+width) = literalStep rs u x (x+width) :=
  mixed_exact u (clips_of_periods rs period x width hSource hWidth) ho hi

end MixedSync
