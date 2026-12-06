import Std

namespace ProgressionRetile

/-- Complete periods give one slot in every class. The initial classes in
the final period each receive one extra slot. -/
def classLength (n width r : Nat) : Nat :=
  n / width + if r < n % width then 1 else 0

def classIndices (n width r : Nat) : List Nat :=
  List.range' r (classLength n width r) width

def tiledIndices (n width : Nat) : List Nat :=
  (List.range width).flatMap (classIndices n width)

theorem index_lt_iff {n width r j : Nat} (hr : r < width) :
    j < classLength n width r ↔ r + width*j < n := by
  have hw : 0 < width := Nat.zero_lt_of_lt hr
  have ht := Nat.mod_lt n hw
  have hn := Nat.mod_add_div n width
  unfold classLength
  by_cases h : r < n % width
  · rw [if_pos h]
    constructor
    · intro hj
      have hm := Nat.mul_le_mul_left width (by omega : j ≤ n / width)
      omega
    · intro hi
      apply Nat.lt_of_not_ge
      intro hj
      have hm := Nat.mul_le_mul_left width hj
      rw [Nat.mul_add, Nat.mul_one] at hm
      omega
  · rw [if_neg h, Nat.add_zero]
    constructor
    · intro hj
      have hm := Nat.mul_le_mul_left width (Nat.succ_le_of_lt hj)
      rw [Nat.mul_succ] at hm
      omega
    · intro hi
      apply Nat.lt_of_not_ge
      intro hj
      have hm := Nat.mul_le_mul_left width hj
      omega


/-- A submitted length gives exact membership in this class iff it is the
clipped length. A missing or extra endpoint therefore fails coverage. -/
theorem supplied_length_iff {n width r k : Nat} (hr : r < width) :
    (∀ j, j < k ↔ r+width*j < n) ↔ k = classLength n width r := by
  constructor
  · intro h
    apply Nat.le_antisymm
    · apply Nat.le_of_not_gt
      intro hk
      exact Nat.lt_irrefl _ ((index_lt_iff hr).2 ((h _).1 hk))
    · apply Nat.le_of_not_gt
      intro hk
      exact Nat.lt_irrefl _ ((h _).2 ((index_lt_iff hr).1 hk))
  · rintro rfl j
    exact index_lt_iff hr

/-- The first index after each clipped class is outside the half-open interval.
This also applies to a class with zero indices. -/
theorem first_excluded {n width r : Nat} (hr : r < width) :
    n ≤ r + width * classLength n width r := by
  have h : ¬ r + width * classLength n width r < n :=
    fun hit => (Nat.lt_irrefl _) ((index_lt_iff hr).2 hit)
  omega

/-- Both directions of the index correspondence, including the unique
canonical residue and the unique position within it. -/
theorem coordinates_iff {n width i r j : Nat} (hw : 0 < width) :
    (r < width ∧ j < classLength n width r ∧ i = r+width*j) ↔
    (i < n ∧ r = i%width ∧ j = i/width) := by
  constructor
  · rintro ⟨hr,hj,hi⟩
    refine ⟨hi ▸ (index_lt_iff hr).1 hj, ?_, ?_⟩
    · rw [hi,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt hr]
    · rw [hi,Nat.add_mul_div_left _ _ hw,Nat.div_eq_of_lt hr,Nat.zero_add]
  · rintro ⟨hi,rfl,rfl⟩
    have he := Nat.mod_add_div i width
    exact ⟨Nat.mod_lt _ hw, (index_lt_iff (Nat.mod_lt i hw)).2 (by rw [he]; exact hi), he.symm⟩

theorem mem_class_iff {n width r i : Nat} (hr : r < width) :
    i ∈ classIndices n width r ↔ i < n ∧ i % width = r := by
  simp only [classIndices,List.mem_range']
  constructor
  · rintro ⟨j,hj,hi⟩
    have hc := (coordinates_iff (Nat.zero_lt_of_lt hr)).1 ⟨hr,hj,hi⟩
    exact ⟨hc.1,hc.2.1.symm⟩
  · rintro ⟨hi,hr'⟩
    have hc := (coordinates_iff (Nat.zero_lt_of_lt hr) (j := i/width)).2
      ⟨hi,hr'.symm,rfl⟩
    exact ⟨i/width,hc.2.1,hc.2.2⟩

theorem mem_tiled_iff {n width i : Nat} (hw : 0 < width) :
    i ∈ tiledIndices n width ↔ i < n := by
  simp only [tiledIndices,List.mem_flatMap,List.mem_range]
  constructor
  · rintro ⟨r,hr,h⟩
    exact ((mem_class_iff hr).1 h).1
  · intro hi
    have hr := Nat.mod_lt i hw
    exact ⟨i%width,hr,(mem_class_iff hr).2 ⟨hi,rfl⟩⟩

theorem tiled_nodup {n width : Nat} (hw : 0 < width) :
    (tiledIndices n width).Nodup := by
  rw [tiledIndices,List.nodup_iff_pairwise_ne,List.pairwise_flatMap]
  constructor
  · intro r _
    exact List.nodup_range' width hw
  · apply List.Pairwise.imp_of_mem _ List.nodup_range
    intro r s hr hs hrs i hi j hj hij
    have hri := ((mem_class_iff (List.mem_range.1 hr)).1 hi).2
    have hsj := ((mem_class_iff (List.mem_range.1 hs)).1 hj).2
    exact hrs (hri.symm.trans (hij ▸ hsj))

theorem tiled_perm {n width : Nat} (hw : 0 < width) :
    List.Perm (List.range n) (tiledIndices n width) := by
  apply List.perm_iff_count.mpr
  intro i
  simp only [List.nodup_range.count,(tiled_nodup hw).count,List.mem_range,mem_tiled_iff hw]

def intProduct (xs : List Int) : Int :=
  xs.foldr Int.mul 1

private theorem product_append (xs ys : List Int) :
    intProduct (xs++ys) = intProduct xs * intProduct ys := by
  induction xs with
  | nil => simp [intProduct]
  | cons x xs ih =>
    change x * intProduct (xs++ys) = (x*intProduct xs)*intProduct ys
    rw [ih,Int.mul_assoc]

private theorem product_flatMap {α : Type} (xs : List α) (f : α → List Int) :
    intProduct (xs.flatMap f) = intProduct (xs.map (fun i => intProduct (f i))) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.flatMap_cons,List.map_cons,product_append]
    change intProduct (f x) * intProduct (xs.flatMap f) =
      intProduct (f x) * intProduct (xs.map (fun i => intProduct (f i)))
    rw [ih]

private theorem perm_product {xs ys : List Int} (h : List.Perm xs ys) :
    intProduct xs = intProduct ys := by
  induction h with
  | nil => rfl
  | cons x _ h => exact congrArg (x * ·) h
  | swap x y l => simp [intProduct,Int.mul_left_comm]
  | trans _ _ h1 h2 => exact h1.trans h2

/-- The product formula actually holds for any integer-valued indexed terms. -/
theorem integer_retile {n width : Nat} (hw : 0 < width) (term : Nat → Int) :
    intProduct ((List.range n).map term) =
      intProduct ((List.range width).map
        (fun r => intProduct ((classIndices n width r).map term))) := by
  calc
    _ = intProduct ((tiledIndices n width).map term) :=
      perm_product ((tiled_perm hw).map term)
    _ = _ := by rw [tiledIndices,List.map_flatMap,product_flatMap]

/-- Reduce after each multiplication, including the empty product. -/
def modProduct (m : Int) (xs : List Int) : Int :=
  xs.foldr (fun x acc => (x*acc)%m) (1%m)

theorem modProduct_eq (m : Int) (xs : List Int) :
    modProduct m xs = intProduct xs % m := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change (x*modProduct m xs)%m = (x*intProduct xs)%m
    rw [ih,Int.mul_emod x (intProduct xs % m),Int.emod_emod,← Int.mul_emod]

private theorem reduce_factors (m : Int) (xs : List Int) :
    (intProduct (xs.map (fun x => x%m)))%m = (intProduct xs)%m := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change ((x%m)*intProduct (xs.map (fun y => y%m)))%m = (x*intProduct xs)%m
    rw [Int.mul_emod (x%m),Int.emod_emod,ih,← Int.mul_emod]

theorem mod_retile {n width : Nat} (hw : 0 < width) (m : Int) (term : Nat → Int) :
    modProduct m ((List.range n).map term) =
      modProduct m ((List.range width).map
        (fun r => modProduct m ((classIndices n width r).map term))) := by
  simp only [modProduct_eq,integer_retile hw term]
  simpa only [List.map_map,Function.comp_apply] using
    (reduce_factors m ((List.range width).map
      (fun r => intProduct ((classIndices n width r).map term)))).symm

def progression (a d : Int) (n : Nat) : List Int :=
  (List.range n).map (fun i : Nat => a+d*(i : Int))

theorem progression_mod_retile {n width : Nat} (hw : 0 < width) (a d m : Int) :
    modProduct m (progression a d n) =
      modProduct m ((List.range width).map
        (fun r => modProduct m ((classIndices n width r).map (fun i : Nat => a+d*(i : Int))))) :=
  mod_retile hw m (fun i : Nat => a+d*(i : Int))

/-- In class r the new start is a+d*r and the new step is d*width. -/
theorem class_term (a d : Int) (r width j : Nat) :
    a+d*((r+width*j : Nat) : Int) = (a+d*(r : Int))+(d*(width : Int))*(j : Int) := by
  simp [Int.mul_add,Int.mul_assoc,Int.add_assoc]


theorem class_as_progression (a d : Int) (n width r : Nat) :
    (classIndices n width r).map (fun i : Nat => a+d*(i : Int)) =
      progression (a+d*(r : Int)) (d*(width : Int)) (classLength n width r) := by
  apply List.ext_getElem
  · simp [classIndices,progression]
  · intro i hi hj
    simpa [classIndices,progression] using class_term a d r width i

/-- The executable child products are progressions with new start and step. -/
theorem progression_mod_split {n width : Nat} (hw : 0 < width) (a d m : Int) :
    modProduct m (progression a d n) =
      modProduct m ((List.range width).map (fun r : Nat =>
        modProduct m (progression (a+d*(r : Int)) (d*(width : Int)) (classLength n width r)))) := by
  simpa only [class_as_progression] using progression_mod_retile (n := n) hw a d m

theorem worked_example :
    classIndices 5 2 0 = [0,2,4] ∧ classIndices 5 2 1 = [1,3] ∧
    modProduct 11 ((classIndices 5 2 0).map (fun i : Nat => -2+3*(i : Int))) = 8 ∧
    modProduct 11 ((classIndices 5 2 1).map (fun i : Nat => -2+3*(i : Int))) = 7 ∧
    modProduct 11 (progression (-2) 3 5) = 1 := by decide

/-- Using two slots in both classes drops the factor 14 and changes the gcd. -/
theorem omitted_tail_control :
    modProduct 7 (progression 2 3 5) = 0 ∧
    modProduct 7 [modProduct 7 (progression 2 6 2), modProduct 7 (progression 5 6 2)] = 5 ∧
    Int.gcd 0 7 = 7 ∧ Int.gcd 5 7 = 1 := by decide

theorem empty_or_wide_control :
    tiledIndices 0 3 = [] ∧ tiledIndices 2 5 = [0,1] ∧
    modProduct 1 (progression 2 3 0) = 0 := by decide

end ProgressionRetile

#print axioms ProgressionRetile.index_lt_iff
#print axioms ProgressionRetile.first_excluded
#print axioms ProgressionRetile.coordinates_iff
#print axioms ProgressionRetile.mem_class_iff
#print axioms ProgressionRetile.mem_tiled_iff
#print axioms ProgressionRetile.tiled_nodup
#print axioms ProgressionRetile.tiled_perm
#print axioms ProgressionRetile.integer_retile
#print axioms ProgressionRetile.modProduct_eq
#print axioms ProgressionRetile.mod_retile
#print axioms ProgressionRetile.progression_mod_retile
#print axioms ProgressionRetile.class_term
#print axioms ProgressionRetile.worked_example
#print axioms ProgressionRetile.omitted_tail_control
#print axioms ProgressionRetile.empty_or_wide_control

#print axioms ProgressionRetile.supplied_length_iff
#print axioms ProgressionRetile.class_as_progression
#print axioms ProgressionRetile.progression_mod_split
