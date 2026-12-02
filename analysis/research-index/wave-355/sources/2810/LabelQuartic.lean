import Contraction

namespace LabelFourth

open LabelCube

structure Parts where
  same : Nat
  tripleSingle : Nat
  twoPairs : Nat
  pairSingles : Nat
  allDistinct : Nat
  deriving Repr, DecidableEq

def Parts.total (p : Parts) : Nat :=
  p.same + p.tripleSingle + p.twoPairs + p.pairSingles + p.allDistinct

/-- Count on the original list of labels, classifying by their numerical shifts. -/
def direct (xs : List α) (shift : α → Int) (w : α → Nat) : Parts :=
  ⟨order4 xs w (fun x y z t => allEqual4 (shift x) (shift y) (shift z) (shift t)),
   order4 xs w (fun x y z t => threeOne (shift x) (shift y) (shift z) (shift t)),
   order4 xs w (fun x y z t => twoTwo (shift x) (shift y) (shift z) (shift t)),
   order4 xs w (fun x y z t => twoOneOne (shift x) (shift y) (shift z) (shift t)),
   order4 xs w (fun x y z t => distinct4 (shift x) (shift y) (shift z) (shift t))⟩

/-- Count from a list of distinct shifts and their aggregate weights. -/
def groupParts (ss : List Int) (g : Int → Nat) : Parts :=
  ⟨sameShift ss g, 4 * tripleAndSingle ss g, 6 * pairedShifts ss g,
    12 * pairAndSingles ss g, 24 * order4 ss g increasing4⟩

def grouped (xs : List α) (shift : α → Int) (w : α → Nat) : Parts :=
  groupParts (support (xs.map shift)) (groupWeight xs shift w)

theorem direct_total (xs : List α) (shift : α → Int) (w : α → Nat) :
    (direct xs shift w).total = (sumOver xs w)^4 := by
  unfold direct Parts.total
  simp only
  rw [← order4_add, ← order4_add, ← order4_add, ← order4_add]
  exact (order4_congr xs w (fun x y z t =>
    (pointwise_patterns (shift x) (shift y) (shift z) (shift t)).1)).trans (order4_one xs w)

/-- Exact equality of each of the five pattern counts, including all label copies. -/
theorem exact_partition (xs : List α) (shift : α → Int) (w : α → Nat) :
    direct xs shift w = grouped xs shift w := by
  let ss := support (xs.map shift)
  let g := groupWeight xs shift w
  have unique : ss.Nodup := support_nodup _
  have covers : ∀ x ∈ xs, shift x ∈ ss :=
    fun x hx => (support_mem _ _).mpr (List.mem_map_of_mem hx)
  have push (f : Int → Int → Int → Int → Nat) :
      order4 xs w (fun x y z t => f (shift x) (shift y) (shift z) (shift t)) = order4 ss g f :=
    order4_group xs shift w ss unique covers f
  unfold direct grouped groupParts
  rw [push allEqual4, push threeOne, push twoTwo, push twoOneOne, push distinct4]
  rw [allEqual4_contract ss g unique, threeOne_4, tripleFirst_contract ss g unique,
    twoTwo_6, increasingPairs_contract ss g unique,
    twoOneOne_12, increasingSingles_contract ss g unique, distinct4_24]

theorem label_fourth (xs : List α) (shift : α → Int) (w : α → Nat) :
    (sumOver xs w)^4 = (grouped xs shift w).total :=
  (direct_total xs shift w).symm.trans (congrArg Parts.total (exact_partition xs shift w))

/-- If all copies at shift s have weight r s, each of its occurrences contributes r s. -/
theorem exact_partition_multiplicity (xs : List α) (shift : α → Int) (r : Int → Nat) :
    direct xs shift (fun x => r (shift x)) =
      groupParts (support (xs.map shift)) (fun s => multiplicity xs shift s * r s) := by
  rw [exact_partition]
  unfold grouped
  rw [show groupWeight xs shift (fun x => r (shift x)) =
      (fun s => multiplicity xs shift s * r s) from funext (groupWeight_from_multiplicity xs shift r)]

end LabelFourth
