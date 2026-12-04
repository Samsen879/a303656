import A303656Menu
import LiteralSix3557

namespace ArchivedMenuPruning

open A303656Menu
open SplitReflection3557
open NativeSplit3557 (base stride)
open LiteralSix3557 (labels archived_six six_for_labels archived_no_representation)

def target (r : Nat) : Nat :=
  (height (orbit (base+stride*r))).toNat

def excludedShifts : List Nat :=
  labels.map shift

theorem excluded_shift_values : excludedShifts=[2,6,10,34,52,754] := by decide

private theorem cast_shift (cd : Label) :
    (shift cd:Int)=SplitLabels3563.label cd.1 cd.2 := by
  simp [shift,SplitLabels3563.label,Int.natCast_pow]

theorem target_cast (r : Nat) :
    (target r:Int)=height (orbit (base+stride*r)) := by
  have hp := (archived_six r).2.1.1
  exact Int.toNat_of_nonneg (by omega)

private theorem excluded_on_archived (r s : Nat) (hs : s∈excludedShifts) :
    ¬ ∃ x y : Nat, target r=x*x+y*y+s := by
  obtain ⟨cd,hcd,hvalue⟩ := List.mem_map.mp hs
  have he : SplitNoTwoSquares3557.Excluded (s:Int) (base+stride*r) := by
    rw [← hvalue,cast_shift]
    exact six_for_labels (archived_six r).2 cd hcd
  rintro ⟨x,y,h⟩
  have hc : (target r:Int)=(x:Int)*(x:Int)+(y:Int)*(y:Int)+(s:Int) := by exact_mod_cast h
  rw [target_cast r] at hc
  exact he.2 ⟨(x:Int),(y:Int),by omega⟩

def prunedMenu (r : Nat) : List Label :=
  pruneShifts (menu (target r)) excludedShifts

/-- The returned list retains exactly the legal labels whose literal shift
    has not been certified excluded. -/
theorem mem_pruned_menu {r : Nat} {cd : Label} :
    cd∈prunedMenu r ↔ shift cd≤target r ∧ shift cd∉excludedShifts := by
  rw [prunedMenu,mem_pruneShifts,mem_menu]

/-- Use the six valuations only to prune a pointwise search. The executable
    checker remains logically equivalent to checking the entire menu. -/
theorem archived_prune_preserves (r : Nat) :
    checkRows (target r) (prunedMenu r)=check (target r) :=
  pruneShifts_preserves (target r) (menu (target r)) excludedShifts (excluded_on_archived r)

theorem archived_pruned_correct (r : Nat) :
    checkRows (target r) (prunedMenu r)=true ↔ Represents (target r) := by
  rw [archived_prune_preserves,check_correct]

/-- Both original labels at shift 28 survive the six-shift pruning. -/
theorem keeps_both_shift28_labels (r : Nat) :
    (1,2)∈prunedMenu r ∧ (3,0)∈prunedMenu r := by
  have h754 := (archived_no_representation r (c:=6) (d:=2) (by decide)).1
  have hcast : (754:Int)<(target r:Int) := by
    rw [target_cast]
    exact h754
  have hb : 754 < target r := Int.ofNat_lt.mp hcast
  have h28 : 28≤target r := by omega
  exact ⟨mem_pruned_menu.mpr ⟨h28,by decide⟩,mem_pruned_menu.mpr ⟨h28,by decide⟩⟩

end ArchivedMenuPruning

#print axioms ArchivedMenuPruning.target_cast
#print axioms ArchivedMenuPruning.excluded_shift_values
#print axioms ArchivedMenuPruning.mem_pruned_menu
#print axioms ArchivedMenuPruning.archived_prune_preserves
#print axioms ArchivedMenuPruning.archived_pruned_correct
#print axioms ArchivedMenuPruning.keeps_both_shift28_labels
