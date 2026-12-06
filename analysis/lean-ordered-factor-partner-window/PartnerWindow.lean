import ClippedCRT

namespace PartnerWindow

structure Bounds where
  lo : Int
  hi : Int
  deriving DecidableEq, Repr

def Bounds.Contains (w : Bounds) (q : Int) : Prop :=
  w.lo ≤ q ∧ q ≤ w.hi

def Bounds.points (w : Bounds) (r D : Int) : List Int :=
  ClippedCRT.clip r D w.lo w.hi

def FloorHolds (floor : Option Int) (q : Int) : Prop :=
  match floor with
  | none => True
  | some q0 => q0 ≤ q

def baseBounds (B p L U : Int) (floor : Option Int) : Bounds :=
  ⟨max (max B (floor.getD B)) (ClippedCRT.lowIndex 0 p L),
    ClippedCRT.highIndex 0 p U⟩

inductive Order
  | unrestricted
  | pLeQ
  | qLeP
  | pLtQ
  | qLtP

def Order.Holds (mode : Order) (p q : Int) : Prop :=
  match mode with
  | .unrestricted => True
  | .pLeQ => p ≤ q
  | .qLeP => q ≤ p
  | .pLtQ => p < q
  | .qLtP => q < p

def restrictOrder (mode : Order) (p : Int) (w : Bounds) : Bounds :=
  match mode with
  | .unrestricted => w
  | .pLeQ => ⟨max w.lo p, w.hi⟩
  | .qLeP => ⟨w.lo, min w.hi p⟩
  | .pLtQ => ⟨max w.lo (p+1), w.hi⟩
  | .qLtP => ⟨w.lo, min w.hi (p-1)⟩

def orderedBounds (B p L U : Int) (floor : Option Int) (mode : Order) : Bounds :=
  restrictOrder mode p (baseBounds B p L U floor)

private theorem floor_iff (B q : Int) (floor : Option Int) :
    max B (floor.getD B) ≤ q ↔ B ≤ q ∧ FloorHolds floor q := by
  cases floor <;> simp [FloorHolds,Int.max_le]

theorem base_endpoints_iff {B p q L U : Int} (hp : 0 < p) (floor : Option Int) :
    (baseBounds B p L U floor).Contains q ↔
      B ≤ q ∧ FloorHolds floor q ∧ L ≤ p*q ∧ p*q ≤ U := by
  have h := ClippedCRT.signed_clip_iff (r := 0) (d := p) (lo := L) (hi := U) (j := q) hp
  simp only [Int.zero_add] at h
  unfold baseBounds Bounds.Contains
  rw [Int.max_le,floor_iff]
  constructor
  · rintro ⟨⟨⟨hB,hf⟩,hl⟩,hu⟩
    exact ⟨hB,hf,h.1 ⟨hl,hu⟩⟩
  · rintro ⟨hB,hf,hL,hU⟩
    obtain ⟨hl,hu⟩ := h.2 ⟨hL,hU⟩
    exact ⟨⟨⟨hB,hf⟩,hl⟩,hu⟩

theorem order_endpoints_iff (mode : Order) (p q : Int) (w : Bounds) :
    (restrictOrder mode p w).Contains q ↔ w.Contains q ∧ mode.Holds p q := by
  cases mode <;> simp [restrictOrder,Bounds.Contains,Order.Holds,Int.max_le,Int.le_min] <;>
    omega

/-- Both directions preserve the optional floor, the same closed product
cut, and the exact weak or strict ordering convention. -/
theorem ordered_endpoints_iff {B p q L U : Int} (hp : 0 < p)
    (floor : Option Int) (mode : Order) :
    (orderedBounds B p L U floor mode).Contains q ↔
      B ≤ q ∧ FloorHolds floor q ∧ L ≤ p*q ∧ p*q ≤ U ∧ mode.Holds p q := by
  rw [orderedBounds,order_endpoints_iff,base_endpoints_iff hp]
  constructor
  · rintro ⟨⟨hB,hf,hL,hU⟩,ho⟩
    exact ⟨hB,hf,hL,hU,ho⟩
  · rintro ⟨hB,hf,hL,hU,ho⟩
    exact ⟨⟨hB,hf,hL,hU⟩,ho⟩

/-- Original problem with positive floor B and positive residue period D. -/
theorem partner_iff {B p q L U r D : Int} (hB : 0 < B) (hp : B ≤ p) (hD : 0 < D)
    (floor : Option Int) (mode : Order) :
    q ∈ (orderedBounds B p L U floor mode).points r D ↔
      B ≤ q ∧ FloorHolds floor q ∧ L ≤ p*q ∧ p*q ≤ U ∧ mode.Holds p q ∧ D ∣ q-r := by
  change q ∈ ClippedCRT.clip r D _ _ ↔ _
  rw [ClippedCRT.mem_clip_iff hD]
  have h := ordered_endpoints_iff (B := B) (q := q) (L := L) (U := U)
    (by omega : 0 < p) floor mode
  constructor
  · rintro ⟨hl,hu,hd⟩
    obtain ⟨hB,hf,hL,hU,ho⟩ := h.1 ⟨hl,hu⟩
    exact ⟨hB,hf,hL,hU,ho,hd⟩
  · rintro ⟨hB,hf,hL,hU,ho,hd⟩
    obtain ⟨hl,hu⟩ := h.2 ⟨hB,hf,hL,hU,ho⟩
    exact ⟨hl,hu,hd⟩


/-- If both weak orderings are used, their common addresses are precisely
the admissible diagonal. Strict order excludes that diagonal. -/
theorem both_weak_iff {B p q L U r D : Int} (hB : 0 < B) (hp : B ≤ p) (hD : 0 < D)
    (floor : Option Int) :
    (q ∈ (orderedBounds B p L U floor .pLeQ).points r D ∧
     q ∈ (orderedBounds B p L U floor .qLeP).points r D) ↔
      q = p ∧ FloorHolds floor p ∧ L ≤ p*p ∧ p*p ≤ U ∧ D ∣ p-r := by
  rw [partner_iff hB hp hD floor .pLeQ,partner_iff hB hp hD floor .qLeP]
  simp only [Order.Holds]
  constructor
  · rintro ⟨⟨_,hf,hL,hU,hpq,hd⟩,⟨_,_,_,_,hqp,_⟩⟩
    obtain rfl : q = p := Int.le_antisymm hqp hpq
    exact ⟨rfl,hf,hL,hU,hd⟩
  · rintro ⟨rfl,hf,hL,hU,hd⟩
    exact ⟨⟨hp,hf,hL,hU,Int.le_refl _,hd⟩,⟨hp,hf,hL,hU,Int.le_refl _,hd⟩⟩

theorem points_nodup (w : Bounds) (r D : Int) (hD : 0 < D) :
    (w.points r D).Nodup :=
  ClippedCRT.clip_nodup hD

/-- The first address in the residue class at or above the lower bound. -/
def first (r D lo : Int) : Int := lo+(r-lo)%D

theorem first_bounds {r D lo : Int} (hD : 0 < D) :
    lo ≤ first r D lo ∧ first r D lo < lo+D := by
  unfold first
  have h0 := Int.emod_nonneg (r-lo) (by omega : D ≠ 0)
  have h1 := Int.emod_lt_of_pos (r-lo) hD
  omega

theorem first_residue (r D lo : Int) : D ∣ first r D lo-r := by
  unfold first
  rw [show lo+(r-lo)%D-r = (r-lo)%D-(r-lo) by omega]
  exact Int.dvd_emod_sub_self

theorem first_is_least {r D lo q : Int} (hD : 0 < D)
    (hq : lo ≤ q) (hm : D ∣ q-r) : first r D lo ≤ q := by
  have hd := Int.dvd_sub (first_residue r D lo) hm
  rw [show (first r D lo-r)-(q-r) = first r D lo-q by omega] at hd
  have hup := (first_bounds (r := r) (lo := lo) hD).2
  by_cases h : first r D lo ≤ q
  · exact h
  · have hdiff : 0 < first r D lo-q := by omega
    have hmult := Int.le_of_dvd hdiff hd
    omega

theorem points_nonempty_iff {w : Bounds} {r D : Int} (hD : 0 < D) :
    (∃ q, q ∈ w.points r D) ↔ first r D w.lo ≤ w.hi := by
  constructor
  · rintro ⟨q,hq⟩
    have h := (ClippedCRT.mem_clip_iff hD).1 hq
    exact Int.le_trans (first_is_least hD h.1 h.2.2) h.2.1
  · intro hi
    refine ⟨first r D w.lo,(ClippedCRT.mem_clip_iff hD).2 ⟨?_,hi,?_⟩⟩
    · exact (first_bounds hD).1
    · exact first_residue _ _ _

private theorem first_index (r D lo : Int) :
    first r D lo = r+D*ClippedCRT.lowIndex r D lo := by
  unfold first ClippedCRT.lowIndex
  rw [Int.mul_neg]
  have h := Int.emod_add_mul_ediv (r-lo) D
  omega

/-- Exact cardinality. The conversion to Nat clamps the empty count to zero. -/
theorem count (w : Bounds) (r D : Int) (hD : 0 < D) :
    (w.points r D).length = ((w.hi-first r D w.lo)/D+1).toNat := by
  rw [Bounds.points,ClippedCRT.clip_length,first_index,ClippedCRT.highIndex]
  rw [show w.hi-(r+D*ClippedCRT.lowIndex r D w.lo) =
    w.hi-r-D*ClippedCRT.lowIndex r D w.lo by omega]
  rw [Int.sub_mul_ediv_left _ _ (by omega : D ≠ 0)]

theorem exactly_one_iff {w : Bounds} {r D : Int} (hD : 0 < D) :
    (w.points r D).length = 1 ↔ first r D w.lo ≤ w.hi ∧ w.hi < first r D w.lo+D := by
  rw [count w r D hD]
  have h0 := Int.le_ediv_iff_mul_le (a := 0) (b := w.hi-first r D w.lo) hD
  have h1 := Int.ediv_lt_iff_lt_mul (a := w.hi-first r D w.lo) (b := 1) hD
  simp only [Int.zero_mul,Int.one_mul] at h0 h1
  omega

/-- A closed span of at least D-1 always contains an address of each class. -/
theorem wide_enough {w : Bounds} {r D : Int} (hD : 0 < D)
    (hw : w.lo+D-1 ≤ w.hi) : ∃ q, q ∈ w.points r D := by
  apply (points_nonempty_iff hD).2
  have h := (first_bounds (r := r) (lo := w.lo) hD).2
  omega

/-- Any closed span strictly shorter than D has at most one class address. -/
theorem short_enough {w : Bounds} {r D : Int} (hD : 0 < D)
    (hw : w.hi < w.lo+D) : (w.points r D).length ≤ 1 := by
  rw [count w r D hD]
  have h := (first_bounds (r := r) (lo := w.lo) hD).1
  have hd := (Int.ediv_lt_iff_lt_mul (a := w.hi-first r D w.lo) (b := 1) hD).2 (by omega)
  omega

theorem one_period {w : Bounds} {r D : Int} (hD : 0 < D)
    (hw : w.hi = w.lo+D-1) : (w.points r D).length = 1 := by
  apply (exactly_one_iff hD).2
  have h := first_bounds (r := r) (lo := w.lo) hD
  omega

def sample (mode : Order) (U : Int := 90) : List Int :=
  (orderedBounds 2 6 19 U (some 5) mode).points 0 3

theorem order_controls :
    sample .pLeQ = [6,9,12,15] ∧ sample .pLtQ = [9,12,15] ∧
    sample .qLeP = [6] ∧ sample .qLtP = [] := by decide

theorem endpoint_control :
    (sample .unrestricted).length = 4 ∧
    sample .unrestricted 89 = [6,9,12] ∧
    (sample .unrestricted 89).length = 3 := by decide

theorem floor_control :
    (orderedBounds 2 6 19 90 none .unrestricted).points 1 3 = [4,7,10,13] ∧
    (orderedBounds 2 6 19 90 (some 5) .unrestricted).points 1 3 = [7,10,13] := by decide

theorem width_controls :
    (Bounds.mk 10 13).points 4 5 = [] ∧ (Bounds.mk 10 14).points 4 5 = [14] ∧
    (Bounds.mk 10 15).points 0 5 = [10,15] := by decide

theorem empty_control :
    (orderedBounds 2 6 20 19 none .unrestricted).points 0 1 = [] := by decide

end PartnerWindow

#print axioms PartnerWindow.base_endpoints_iff
#print axioms PartnerWindow.order_endpoints_iff
#print axioms PartnerWindow.ordered_endpoints_iff
#print axioms PartnerWindow.partner_iff
#print axioms PartnerWindow.both_weak_iff
#print axioms PartnerWindow.points_nodup
#print axioms PartnerWindow.first_bounds
#print axioms PartnerWindow.first_residue
#print axioms PartnerWindow.first_is_least
#print axioms PartnerWindow.points_nonempty_iff
#print axioms PartnerWindow.count
#print axioms PartnerWindow.exactly_one_iff
#print axioms PartnerWindow.wide_enough
#print axioms PartnerWindow.short_enough
#print axioms PartnerWindow.one_period
#print axioms PartnerWindow.order_controls
#print axioms PartnerWindow.endpoint_control
#print axioms PartnerWindow.floor_control
#print axioms PartnerWindow.width_controls
#print axioms PartnerWindow.empty_control
