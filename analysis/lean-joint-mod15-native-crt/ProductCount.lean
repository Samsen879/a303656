import MatrixCRT

namespace JointCRT

def cartesian (xs : List α) (ys : List β) : List (α × β) :=
  xs.flatMap (fun x => ys.map (Prod.mk x))

theorem cartesian_length (xs : List α) (ys : List β) :
    (cartesian xs ys).length=xs.length*ys.length := by
  induction xs with
  | nil => simp [cartesian]
  | cons x xs ih =>
    change (ys.map (Prod.mk x) ++ cartesian xs ys).length=(xs.length+1)*ys.length
    rw [List.length_append,List.length_map,ih,Nat.add_mul,Nat.one_mul,Nat.add_comm]

theorem mem_cartesian {x : α} {y : β} {xs : List α} {ys : List β} :
    (x,y) ∈ cartesian xs ys ↔ x ∈ xs ∧ y ∈ ys := by
  simp [cartesian,List.mem_flatMap,List.mem_map]

private theorem map_unique (f : α → β) {xs : List α}
    (inj : ∀ ⦃x y⦄, f x=f y → x=y) (h : xs.Nodup) : (xs.map f).Nodup :=
  List.pairwise_map.mpr (h.imp (fun ne eq => ne (inj eq)))

theorem cartesian_unique {xs : List α} {ys : List β} (hx : xs.Nodup) (hy : ys.Nodup) :
    (cartesian xs ys).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro x _
    exact map_unique (Prod.mk x) (fun {_ _} eq => congrArg Prod.snd eq) hy
  · apply hx.imp
    intro a b ne p hp q hq eq
    obtain ⟨u,_,rfl⟩ := List.mem_map.mp hp
    obtain ⟨v,_,rfl⟩ := List.mem_map.mp hq
    exact ne (congrArg Prod.fst eq)

theorem filter_cartesian (xs : List α) (ys : List β) (p : α → Bool) (q : β → Bool) :
    (cartesian xs ys).filter (fun t => p t.1 && q t.2)=
      cartesian (xs.filter p) (ys.filter q) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change ((ys.map (Prod.mk x)) ++ cartesian xs ys).filter
      (fun t => p t.1 && q t.2)=_
    rw [List.filter_append,ih,List.filter_map]
    cases h : p x <;>
      simp [cartesian,h,Function.comp_def]

/-- This list enumerates the CRT pullback, including arbitrary local filters. -/
def mergeLists (xs : List (Matrix R3)) (ys : List (Matrix R5)) : List (Matrix R15) :=
  (cartesian xs ys).map (fun t => joinMatrix t.1 t.2)

theorem merge_member {xs : List (Matrix R3)} {ys : List (Matrix R5)} {m : Matrix R15} :
    m ∈ mergeLists xs ys ↔ (splitMatrix m).1 ∈ xs ∧ (splitMatrix m).2 ∈ ys := by
  constructor
  · intro h
    obtain ⟨⟨x,y⟩,eligible,rfl⟩ := List.mem_map.mp h
    rw [matrix_split_join]
    exact mem_cartesian.mp eligible
  · intro eligible
    exact List.mem_map.mpr ⟨splitMatrix m,mem_cartesian.mpr eligible,matrix_join_split m⟩

theorem merge_unique {xs : List (Matrix R3)} {ys : List (Matrix R5)} (hx : xs.Nodup)
    (hy : ys.Nodup) : (mergeLists xs ys).Nodup := by
  apply map_unique _ _ (cartesian_unique hx hy)
  intro x y eq
  have h := congrArg splitMatrix eq
  rw [matrix_split_join,matrix_split_join] at h
  exact h

theorem merge_filter (xs : List (Matrix R3)) (ys : List (Matrix R5))
    (p : Matrix R3 → Bool) (q : Matrix R5 → Bool) :
    (mergeLists xs ys).filter (fun m => p (splitMatrix m).1 && q (splitMatrix m).2)=
      mergeLists (xs.filter p) (ys.filter q) := by
  simp only [mergeLists,List.filter_map]
  rw [← filter_cartesian xs ys p q]
  congr 1
  apply List.filter_congr
  intro t _
  simp [matrix_split_join]

theorem joint_count (xs : List (Matrix R3)) (ys : List (Matrix R5))
    (p : Matrix R3 → Bool) (q : Matrix R5 → Bool) :
    ((mergeLists xs ys).filter (fun m => p (splitMatrix m).1 && q (splitMatrix m).2)).length=
      (xs.filter p).length*(ys.filter q).length := by
  rw [merge_filter]
  simp only [mergeLists,List.length_map,cartesian_length]

private theorem finRange_unique (n : Nat) : (List.finRange n).Nodup := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.finRange_succ,List.nodup_cons]
    constructor
    · intro h
      obtain ⟨_,_,eq⟩ := List.mem_map.mp h
      exact Fin.succ_ne_zero _ eq
    · exact map_unique Fin.succ (fun {_ _} eq => Fin.succ_inj.mp eq) ih

def matrices (n : Nat) : List (Matrix (Fin n)) :=
  let rows := cartesian (List.finRange n) (List.finRange n)
  (cartesian rows rows).map (fun t => ⟨t.1.1,t.1.2,t.2.1,t.2.2⟩)

theorem matrices_once (n : Nat) : (matrices n).Nodup ∧ ∀ m, m ∈ matrices n := by
  have rows := cartesian_unique (finRange_unique n) (finRange_unique n)
  constructor
  · apply map_unique _ _ (cartesian_unique rows rows)
    intro a b eq
    exact Prod.ext (Prod.ext (congrArg Matrix.a eq) (congrArg Matrix.b eq))
      (Prod.ext (congrArg Matrix.c eq) (congrArg Matrix.d eq))
  · intro m
    exact List.mem_map.mpr ⟨((m.a,m.b),(m.c,m.d)),
      mem_cartesian.mpr ⟨mem_cartesian.mpr ⟨List.mem_finRange _,List.mem_finRange _⟩,
        mem_cartesian.mpr ⟨List.mem_finRange _,List.mem_finRange _⟩⟩,by cases m; rfl⟩

def allJoint : List (Matrix R15) := mergeLists (matrices 3) (matrices 5)

theorem allJoint_once : allJoint.Nodup ∧ ∀ m, m ∈ allJoint := by
  exact ⟨merge_unique (matrices_once 3).1 (matrices_once 5).1,
    fun m => merge_member.mpr ⟨(matrices_once 3).2 _,(matrices_once 5).2 _⟩⟩

instance constraintsDecidable [Add α] [Sub α] [Mul α] [OfNat α 0] [DecidableEq α]
    (half : α) (k : Chart) (m : Matrix α) (d u v : α) :
    Decidable (constraints half k m d u v) := by
  unfold constraints
  infer_instance

/-- Intersect a chart fiber with any additional independent local restrictions. -/
def accept [Add α] [Sub α] [Mul α] [OfNat α 0] [DecidableEq α]
    (half : α) (k : Chart) (d u v : α) (extra : Matrix α → Bool) (m : Matrix α) : Bool :=
  decide (constraints half k m d u v) && extra m

def jointFiber (k : Chart) (d u v : R15) (p : Matrix R3 → Bool) (q : Matrix R5 → Bool)
    (m : Matrix R15) : Bool :=
  decide (constraints 8 k m d u v) && p (splitMatrix m).1 && q (splitMatrix m).2

theorem jointFiber_split (k : Chart) (d u v : R15)
    (p : Matrix R3 → Bool) (q : Matrix R5 → Bool) (m : Matrix R15) :
    jointFiber k d u v p q m=
      (accept 2 k (reduce3 d) (reduce3 u) (reduce3 v) p (splitMatrix m).1 &&
        accept 3 k (reduce5 d) (reduce5 u) (reduce5 v) q (splitMatrix m).2) := by
  apply Bool.eq_iff_iff.mpr
  simp only [jointFiber,accept,Bool.and_eq_true,decide_eq_true_eq,constraints_iff]
  constructor
  · rintro ⟨⟨⟨h3,h5⟩,hp⟩,hq⟩
    exact ⟨⟨h3,hp⟩,⟨h5,hq⟩⟩
  · rintro ⟨⟨h3,hp⟩,⟨h5,hq⟩⟩
    exact ⟨⟨⟨h3,h5⟩,hp⟩,hq⟩

theorem constrained_count (k : Chart) (d u v : R15)
    (p : Matrix R3 → Bool) (q : Matrix R5 → Bool) :
    (allJoint.filter (jointFiber k d u v p q)).length=
      ((matrices 3).filter (accept 2 k (reduce3 d) (reduce3 u) (reduce3 v) p)).length *
      ((matrices 5).filter (accept 3 k (reduce5 d) (reduce5 u) (reduce5 v) q)).length := by
  rw [show jointFiber k d u v p q = _ from funext (jointFiber_split k d u v p q)]
  exact joint_count _ _ _ _

end JointCRT
