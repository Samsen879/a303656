import SplitNoTwoSquares3557

namespace LiteralSix3557

open NestedSplit3557 SplitNoTwoSquares3557 SplitReflection3557 OddInertNorm
open NativeSplit3557
open SplitLabels3563 (label)
open PellReduction3558 (SquareTest)

/-- The residual at each literal shift is positive and has no two-square
    representation over the integers. -/
def SixExcluded (j : Nat) : Prop :=
  Excluded 2 j ∧ Excluded 6 j ∧ Excluded 10 j ∧
    Excluded 34 j ∧ Excluded 52 j ∧ Excluded 754 j

def labels : List (Nat × Nat) := [(0,0),(0,1),(2,0),(2,2),(3,2),(6,2)]

theorem label_values :
    labels.map (fun (c,d) => label c d) = ([2,6,10,34,52,754] : List Int) := by decide

theorem six_for_labels {j : Nat} (h : SixExcluded j) :
    ∀ cd ∈ labels, Excluded (label cd.1 cd.2) j := by
  intro cd hcd
  have hm : label cd.1 cd.2 ∈ ([2,6,10,34,52,754] : List Int) := by
    rw [← label_values]
    exact List.mem_map.mpr ⟨cd,hcd,rfl⟩
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hm
  rcases hm with h2 | h6 | h10 | h34 | h52 | h754
  · rw [h2]; exact h.1
  · rw [h6]; exact h.2.1
  · rw [h10]; exact h.2.2.1
  · rw [h34]; exact h.2.2.2.1
  · rw [h52]; exact h.2.2.2.2.1
  · rw [h754]; exact h.2.2.2.2.2

private theorem combine {j : Nat} (hb : BaseLocks j)
    (h34 : Excluded 34 j) (h52 : Excluded 52 j) (h754 : Excluded 754 j) :
    SixExcluded j :=
  ⟨mark_excludes hb.1,mark_excludes hb.2.1,mark_excludes hb.2.2,h34,h52,h754⟩

/-- All points of the fixed archived return have the six literal exclusions.
    This version uses the six already checked exact depth-one locks. -/
theorem archived_six (r : Nat) :
    MatrixReturn 30 (base+stride*r) ∧ SixExcluded (base+stride*r) := by
  obtain ⟨hr,hb,hs⟩ := actual_six_locks r
  exact ⟨hr,combine hb (mark_excludes hs.1) (mark_excludes hs.2.1) (mark_excludes hs.2.2)⟩

/-- The refinement from the arbitrary-modulus split theorem also carries the
    six literal exclusions, using its preserved 2, 6 and 10 locks. -/
theorem archived_nested_six :
    ∃ i h : Nat, 0<h ∧ MatrixReturn 30 (base+stride*i) ∧ MatrixReturn 30 (stride*h) ∧
      (∀ r, MatrixReturn 30 (base+stride*(i+h*r)) ∧
        BaseLocks (base+stride*(i+h*r)) ∧ SixExcluded (base+stride*(i+h*r))) ∧
      ∀ c d : Nat, 32<label c d → (∃ R : Int, SquareTest (label c d) R) →
        ∀ r, Excluded (label c d) (base+stride*(i+h*r)) := by
  obtain ⟨i,h,hh,he,hs,hpoints,hlabels⟩ := archived_split_exclusions
  refine ⟨i,h,hh,he,hs,?_,hlabels⟩
  intro r
  obtain ⟨hr,hb,h34,h52,h754⟩ := hpoints r
  exact ⟨hr,hb,combine hb h34 h52 h754⟩

/-- The original equation for the six labels, with arbitrary signed square coordinates. -/
theorem archived_no_representation (r : Nat) {c d : Nat} (hcd : (c,d)∈labels) :
    label c d<height (orbit (base+stride*r)) ∧
      ¬ ∃ x y : Int, height (orbit (base+stride*r))=x*x+y*y+label c d := by
  have hh := six_for_labels (archived_six r).2 (c,d) hcd
  refine ⟨by exact Int.lt_of_sub_pos hh.1,?_⟩
  rintro ⟨x,y,h⟩
  exact hh.2 ⟨x,y,by change height (orbit (base+stride*r))-label c d=x*x+y*y; omega⟩

end LiteralSix3557

#print axioms SplitNoTwoSquares3557.split_exclusions_on_returns
#print axioms LiteralSix3557.label_values
#print axioms LiteralSix3557.six_for_labels
#print axioms LiteralSix3557.archived_six
#print axioms LiteralSix3557.archived_nested_six
#print axioms LiteralSix3557.archived_no_representation
