import Weighted

namespace LabelCube

def allEqual (x y z : Int) : Nat := if x=y ∧ y=z then 1 else 0
def repeatedFirst (x y z : Int) : Nat := if x=y ∧ x≠z then 1 else 0
def exactlyTwo (x y z : Int) : Nat :=
  if (x=y ∧ x≠z) ∨ (x=z ∧ x≠y) ∨ (y=z ∧ y≠x) then 1 else 0
def distinct (x y z : Int) : Nat := if x≠y ∧ x≠z ∧ y≠z then 1 else 0
def increasing (x y z : Int) : Nat := if x<y ∧ y<z then 1 else 0

theorem pointwise_partition (x y z : Int) : allEqual x y z+exactlyTwo x y z+distinct x y z=1 := by
  by_cases xy : x=y <;> by_cases xz : x=z <;> by_cases yz : y=z <;>
    simp_all [allEqual,exactlyTwo,distinct,eq_comm]

theorem repeated_placements (x y z : Int) :
    exactlyTwo x y z=repeatedFirst x y z+repeatedFirst x z y+repeatedFirst y z x := by
  by_cases xy : x=y <;> by_cases xz : x=z <;> by_cases yz : y=z <;>
    simp_all [exactlyTwo,repeatedFirst,eq_comm]

theorem distinct_orders (x y z : Int) :
    distinct x y z=increasing x y z+increasing x z y+increasing y x z+
      increasing y z x+increasing z x y+increasing z y x := by
  by_cases hxy : x<y <;> by_cases hyx : y<x <;>
    by_cases hxz : x<z <;> by_cases hzx : z<x <;>
    by_cases hyz : y<z <;> by_cases hzy : z<y <;>
    simp [distinct,increasing,hxy,hyx,hxz,hzx,hyz,hzy] <;> omega

theorem exactlyTwo_3 (ss : List Int) (w : Int → Nat) :
    order3 ss w exactlyTwo=3*order3 ss w repeatedFirst := by
  have h₁ := order3_swap23 ss w repeatedFirst
  have h₂ := (order3_swap12 ss w (fun x y z => repeatedFirst x z y)).trans h₁
  rw [order3_congr ss w repeated_placements]
  simp only [order3_add,h₁,h₂]
  omega

theorem distinct_6 (ss : List Int) (w : Int → Nat) :
    order3 ss w distinct=6*order3 ss w increasing := by
  have h132 := order3_swap23 ss w increasing
  have h213 := order3_swap12 ss w increasing
  have h231 := (order3_swap12 ss w (fun x y z => increasing x z y)).trans h132
  have h312 := (order3_swap23 ss w (fun x y z => increasing y x z)).trans h213
  have h321 := (order3_swap12 ss w (fun x y z => increasing z x y)).trans h312
  rw [order3_congr ss w distinct_orders]
  simp only [order3_add,h132,h213,h231,h312,h321]
  omega

def diagonal (ss : List Int) (w : Int → Nat) : Nat := sumOver ss (fun s => (w s)^3)

/-- The first shift is the repeated one, so (s,t) and (t,s) are separate. -/
def oriented (ss : List Int) (w : Int → Nat) : Nat :=
  sumOver ss (fun s => (w s)^2*sumOver ss (fun t => if s=t then 0 else w t))

def ascending (ss : List Int) (w : Int → Nat) : Nat := order3 ss w increasing

theorem allEqual_group (ss : List Int) (w : Int → Nat) (unique : ss.Nodup) :
    order3 ss w allEqual=diagonal ss w := by
  unfold order3 diagonal
  apply sum_congr
  intro x mx
  have inner (y : Int) :
      sumOver ss (fun z => w z*allEqual x y z) = if x=y then w y else 0 := by
    by_cases eq : x=y
    · subst y
      simp only [allEqual,true_and]
      calc
        _ = sumOver ss (fun z => if x=z then w z else 0) := by
          apply sum_congr
          intro z _
          by_cases ez : x=z <;> simp [ez]
        _ = w x := sum_pick ss unique x mx w
    · simp [allEqual,eq,sum_zero]
  simp only [inner]
  have middle :
      sumOver ss (fun y => w y*(if x=y then w y else 0))=w x*w x := by
    calc
      _ = sumOver ss (fun y => if x=y then w y*w y else 0) := by
        apply sum_congr
        intro y _
        by_cases h : x=y <;> simp [h]
      _ = _ := sum_pick ss unique x mx (fun y => w y*w y)
  rw [middle]
  simp [Nat.pow_succ,Nat.mul_assoc]

theorem placement_group (ss : List Int) (w : Int → Nat) (unique : ss.Nodup) :
    order3 ss w repeatedFirst=oriented ss w := by
  unfold order3 oriented
  apply sum_congr
  intro x mx
  let t := sumOver ss (fun z => if x=z then 0 else w z)
  have inner (y : Int) : sumOver ss (fun z => w z*repeatedFirst x y z) = if x=y then t else 0 := by
    by_cases eq : x=y
    · subst y
      simp only [repeatedFirst,true_and,t]
      apply sum_congr
      intro z _
      by_cases ez : x=z <;> simp [ez]
    · simp [repeatedFirst,eq,sum_zero]
  simp only [inner]
  have middle :
      sumOver ss (fun y => w y*(if x=y then t else 0))=w x*t := by
    calc
      _ = sumOver ss (fun y => if x=y then w y*t else 0) := by
        apply sum_congr
        intro y _
        by_cases h : x=y <;> simp [h]
      _ = _ := sum_pick ss unique x mx (fun y => w y*t)
  rw [middle]
  simp [Nat.pow_succ,Nat.mul_assoc,t]

structure Parts where
  equal : Nat
  mixed : Nat
  distinct : Nat
  deriving Repr, DecidableEq

def Parts.total (p : Parts) : Nat := p.equal+p.mixed+p.distinct

def direct (xs : List α) (shift : α → Int) (w : α → Nat) : Parts :=
  ⟨order3 xs w (fun x y z => allEqual (shift x) (shift y) (shift z)),
   order3 xs w (fun x y z => exactlyTwo (shift x) (shift y) (shift z)),
   order3 xs w (fun x y z => distinct (shift x) (shift y) (shift z))⟩

def grouped (xs : List α) (shift : α → Int) (w : α → Nat) : Parts :=
  let ss := support (xs.map shift)
  let g := groupWeight xs shift w
  ⟨diagonal ss g,3*oriented ss g,6*ascending ss g⟩

theorem direct_total (xs : List α) (shift : α → Int) (w : α → Nat) :
    (direct xs shift w).total=(sumOver xs w)^3 := by
  unfold direct Parts.total
  simp only
  rw [← order3_add,← order3_add]
  exact (order3_congr xs w (fun x y z => pointwise_partition (shift x) (shift y) (shift z))).trans
    (order3_one xs w)

theorem exact_partition (xs : List α) (shift : α → Int) (w : α → Nat) :
    direct xs shift w=grouped xs shift w := by
  let ss := support (xs.map shift)
  let g := groupWeight xs shift w
  have unique : ss.Nodup := support_nodup _
  have covers : ∀ x ∈ xs, shift x ∈ ss := fun x hx => (support_mem _ _).mpr (List.mem_map.mpr ⟨x,hx,rfl⟩)
  have push (f : Int → Int → Int → Nat) :
      order3 xs w (fun x y z => f (shift x) (shift y) (shift z))=order3 ss g f :=
    order3_group xs shift w ss unique covers f
  unfold direct grouped
  rw [push allEqual,push exactlyTwo,push distinct]
  rw [allEqual_group ss g unique,exactlyTwo_3,placement_group ss g unique,distinct_6]
  rfl

theorem label_cube (xs : List α) (shift : α → Int) (w : α → Nat) :
    (sumOver xs w)^3=(grouped xs shift w).total :=
  (direct_total xs shift w).symm.trans (congrArg Parts.total (exact_partition xs shift w))

def multiplicity (xs : List α) (shift : α → Int) (s : Int) : Nat :=
  sumOver xs (fun x => if shift x=s then 1 else 0)

theorem multiplicity_counts (xs : List α) (shift : α → Int) (s : Int) :
    multiplicity xs shift s=(xs.filter (fun x => decide (shift x=s))).length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [multiplicity,sum_cons] at *
    by_cases h : shift x=s
    · simp [h,ih,Nat.add_comm]
    · simp [h,ih]

theorem groupWeight_from_multiplicity (xs : List α) (shift : α → Int) (r : Int → Nat) (s : Int) :
    groupWeight xs shift (fun x => r (shift x)) s=multiplicity xs shift s*r s := by
  induction xs with
  | nil => simp [groupWeight,multiplicity]
  | cons x xs ih =>
    simp only [groupWeight,multiplicity,sum_cons] at *
    by_cases h : shift x=s
    · simp [h,ih,Nat.add_mul]
    · simp [h,ih]

theorem oriented_sum (ss : List Int) (w : Int → Nat) :
    oriented ss w=sumOver ss (fun s => sumOver ss (fun t =>
      if s=t then 0 else (w s)^2*w t)) := by
  unfold oriented
  apply sum_congr
  intro s _
  rw [← sum_scale]
  apply sum_congr
  intro t _
  by_cases h : s=t <;> simp [h]

end LabelCube
