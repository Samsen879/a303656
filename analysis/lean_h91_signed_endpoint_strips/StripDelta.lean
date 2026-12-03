import SignedGate

namespace StripDelta

open AffineCycle SignedGate

structure Window where
  lo : Int
  hi : Int
  deriving DecidableEq

def Window.contains (w : Window) (x : Int) : Prop := w.lo ≤ x ∧ x ≤ w.hi

instance (w : Window) (x : Int) : Decidable (w.contains x) :=
  inferInstanceAs (Decidable (w.lo ≤ x ∧ x ≤ w.hi))

def empty : Window := ⟨0,-1⟩

def overlap (A B : Window) : Window := ⟨max A.lo B.lo,min A.hi B.hi⟩

structure Strips where
  left : Window
  right : Window

/-- Two slots for A minus B. An inverted slot represents the empty interval. -/
def difference (A B : Window) : Strips :=
  if B.lo ≤ B.hi then ⟨⟨A.lo,min A.hi (B.lo-1)⟩,⟨max A.lo (B.hi+1),A.hi⟩⟩
  else ⟨A,empty⟩

def Strips.contains (s : Strips) (x : Int) : Prop :=
  s.left.contains x ∨ s.right.contains x

theorem difference_mem (A B : Window) (x : Int) :
    (difference A B).contains x ↔ A.contains x ∧ ¬ B.contains x := by
  unfold difference
  split <;> simp only [Strips.contains,Window.contains,empty, Int.le_min, Int.max_le] <;> omega

theorem difference_sides_disjoint (A B : Window) (x : Int) :
    ¬ ((difference A B).left.contains x ∧ (difference A B).right.contains x) := by
  unfold difference
  split <;> simp only [Window.contains,empty,Int.le_min,Int.max_le] <;> omega

theorem overlap_mem (A B : Window) (x : Int) :
    (overlap A B).contains x ↔ A.contains x ∧ B.contains x := by
  simp only [overlap,Window.contains, Int.le_min, Int.max_le]
  omega

theorem overlap_comm (A B : Window) : overlap A B = overlap B A := by
  simp only [overlap,Int.max_comm A.lo B.lo,Int.min_comm A.hi B.hi]

def added (old new : Window) : Strips := difference new old
def removed (old new : Window) : Strips := difference old new

theorem signed_strip_membership (old new : Window) (x : Int) :
    ((added old new).contains x ↔ new.contains x ∧ ¬ old.contains x) ∧
    ((removed old new).contains x ↔ old.contains x ∧ ¬ new.contains x) ∧
    ¬ ((added old new).contains x ∧ (removed old new).contains x) := by
  refine ⟨difference_mem new old x,difference_mem old new x,?_⟩
  rintro ⟨ha,hr⟩
  exact ((difference_mem new old x).mp ha).2 ((difference_mem old new x).mp hr).1

/-- List semantics for a signed window; used only to state the specifications. -/
def Window.points (w : Window) : List Int := classHits 1 0 w.lo w.hi

def Strips.points (s : Strips) : List Int := s.left.points ++ s.right.points

theorem points_mem (w : Window) (x : Int) : x ∈ w.points ↔ w.contains x := by
  rw [Window.points,classHits_mem (by decide : (0 : Int) < 1)]
  simp [Window.contains,Congr]

theorem points_nodup (w : Window) : w.points.Nodup :=
  classHits_nodup (by decide)

theorem strips_points_mem (s : Strips) (x : Int) : x ∈ s.points ↔ s.contains x := by
  simp only [Strips.points,List.mem_append,points_mem,Strips.contains]

theorem difference_points_nodup (A B : Window) : (difference A B).points.Nodup := by
  apply List.nodup_append.mpr
  refine ⟨points_nodup _,points_nodup _,?_⟩
  intro x hx y hy he
  subst y
  exact difference_sides_disjoint A B x ⟨(points_mem _ _).mp hx,(points_mem _ _).mp hy⟩

theorem perm_of_nodup_membership {A B : List Int} (hA : A.Nodup) (hB : B.Nodup)
    (h : ∀ x, x ∈ A ↔ x ∈ B) : A.Perm B := by
  apply List.perm_iff_count.mpr
  intro x
  by_cases hx : x ∈ A
  · rw [hA.count,hB.count,if_pos hx,if_pos ((h x).mp hx)]
  · rw [hA.count,hB.count,if_neg hx,if_neg (fun hb => hx ((h x).mpr hb))]

private theorem decomposition (A B : Window) :
    A.points.Perm ((overlap A B).points ++ (difference A B).points) := by
  apply perm_of_nodup_membership (points_nodup A)
  · apply List.nodup_append.mpr
    refine ⟨points_nodup _,difference_points_nodup _ _,?_⟩
    intro x hx y hy he
    subst y
    have hBoth := (overlap_mem A B x).mp ((points_mem _ _).mp hx)
    have hOff := (difference_mem A B x).mp ((strips_points_mem _ _).mp hy)
    exact hOff.2 hBoth.2
  · intro x
    simp only [List.mem_append,points_mem,strips_points_mem,overlap_mem,difference_mem]
    by_cases h : B.contains x <;> simp [h]

def count (P : Int → Prop) [DecidablePred P] (w : Window) : Nat :=
  (w.points.filter fun x => decide (P x)).length

def stripCount (P : Int → Prop) [DecidablePred P] (s : Strips) : Nat :=
  count P s.left+count P s.right

theorem strip_count_points (P : Int → Prop) [DecidablePred P] (s : Strips) :
    stripCount P s = (s.points.filter fun x => decide (P x)).length := by
  simp only [stripCount,count,Strips.points,List.filter_append,List.length_append]

def delta (P : Int → Prop) [DecidablePred P] (old new : Window) : Int :=
  (stripCount P (added old new) : Int)-stripCount P (removed old new)

theorem count_decompose (P : Int → Prop) [DecidablePred P] (A B : Window) :
    count P A = count P (overlap A B)+stripCount P (difference A B) := by
  have h := ((decomposition A B).filter (fun x => decide (P x))).length_eq
  simp only [Strips.points,List.filter_append,List.length_append] at h
  simp only [stripCount,count]
  omega

/-- The signed strip total is the exact change for any fixed pointwise predicate. -/
theorem count_update (P : Int → Prop) [DecidablePred P] (old new : Window) :
    (count P new : Int) = (count P old : Int)+delta P old new := by
  have hOld := count_decompose P old new
  have hNew := count_decompose P new old
  rw [overlap_comm new old] at hNew
  unfold delta added removed
  omega

theorem delta_reverse (P : Int → Prop) [DecidablePred P] (old new : Window) :
    delta P new old = -(delta P old new) := by
  unfold delta added removed
  omega

theorem count_empty (P : Int → Prop) [DecidablePred P] {w : Window} (h : w.hi < w.lo) :
    count P w = 0 := by
  have he : w.points.filter (fun x => decide (P x)) = [] := by
    apply List.filter_eq_nil_iff.mpr
    intro x hx _
    have hIn := (points_mem w x).mp hx
    unfold Window.contains at hIn
    omega
  rw [count,he]
  rfl

/-- Independent arithmetic or finite certificates can supply the two strips' counts. -/
theorem update_from_counts (P : Int → Prop) [DecidablePred P] {old new : Window}
    {anchor addLeft addRight remLeft remRight : Nat}
    (hOld : count P old = anchor)
    (hAL : count P (added old new).left = addLeft)
    (hAR : count P (added old new).right = addRight)
    (hRL : count P (removed old new).left = remLeft)
    (hRR : count P (removed old new).right = remRight) :
    (count P new : Int) = (anchor : Int)+addLeft+addRight-remLeft-remRight := by
  have h := count_update P old new
  rw [hOld] at h
  simp only [delta,stripCount,hAL,hAR,hRL,hRR] at h
  omega

end StripDelta
