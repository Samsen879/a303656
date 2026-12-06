import Std

namespace SignMasks

abbrev Mask := BitVec 4
abbrev Bag := List (Mask × Nat)

def sumBy (f : α → Nat) (xs : List α) : Nat :=
  xs.foldr (fun x s => f x + s) 0

def weighted (f : Mask → Nat) (bag : Bag) : Nat :=
  sumBy (fun (m,n) => n * f m) bag

def addresses (xs : List α) (ys : List β) : List (α × β) :=
  xs.flatMap (fun x => ys.map (fun y => (x,y)))

def combine (xs ys : List Mask) : List Mask :=
  (addresses xs ys).map (fun (s,t) => s &&& t)

def convolve (xs ys : Bag) : Bag :=
  (addresses xs ys).map (fun ((s,n),(t,m)) => (s &&& t,n*m))

def decode (bag : Bag) : List Mask :=
  bag.flatMap (fun (m,n) => List.replicate n m)

def Represents (bag : Bag) (xs : List Mask) : Prop :=
  ∀ f, weighted f bag = sumBy f xs

theorem sumBy_append (f : α → Nat) (xs ys : List α) :
    sumBy f (xs ++ ys) = sumBy f xs + sumBy f ys := by
  induction xs with
  | nil => simp [sumBy]
  | cons x xs ih =>
    change f x + sumBy f (xs ++ ys) = (f x + sumBy f xs) + sumBy f ys
    rw [ih, Nat.add_assoc]

theorem sumBy_map (f : β → Nat) (g : α → β) (xs : List α) :
    sumBy f (xs.map g) = sumBy (fun x => f (g x)) xs := by
  induction xs with
  | nil => rfl
  | cons _ _ ih => simp only [List.map_cons, sumBy, List.foldr_cons] at *; rw [ih]

theorem sumBy_constMul (n : Nat) (f : α → Nat) (xs : List α) :
    sumBy (fun x => n * f x) xs = n * sumBy f xs := by
  induction xs with
  | nil => simp [sumBy]
  | cons x xs ih =>
    change n * f x + sumBy (fun y => n * f y) xs = n * (f x + sumBy f xs)
    rw [ih, Nat.mul_add]

theorem sumBy_addresses (f : α × β → Nat) (xs : List α) (ys : List β) :
    sumBy f (addresses xs ys) = sumBy (fun x => sumBy (fun y => f (x,y)) ys) xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change sumBy f (ys.map (fun y => (x,y)) ++ addresses xs ys) =
      sumBy (fun y => f (x,y)) ys + sumBy (fun a => sumBy (fun b => f (a,b)) ys) xs
    rw [sumBy_append, sumBy_map, ih]

theorem sumBy_perm (f : α → Nat) {xs ys : List α} (p : xs.Perm ys) :
    sumBy f xs = sumBy f ys := by
  induction p with
  | nil => rfl
  | cons x p ih => simpa only [sumBy, List.foldr_cons] using congrArg (f x + ·) ih
  | swap x y tail => simp only [sumBy, List.foldr_cons, Nat.add_left_comm]
  | trans _ _ first rest => exact first.trans rest

private theorem sumBy_replicate (f : α → Nat) (x : α) (n : Nat) :
    sumBy f (List.replicate n x) = n * f x := by
  induction n with
  | zero => simp [sumBy]
  | succ n ih =>
    change f x + sumBy f (List.replicate n x) = (n+1) * f x
    rw [ih, Nat.add_mul, Nat.one_mul, Nat.add_comm]

theorem decode_represents (bag : Bag) : Represents bag (decode bag) := by
  intro f
  induction bag with
  | nil => rfl
  | cons p rest ih =>
    change p.2 * f p.1 + weighted f rest =
      sumBy f (List.replicate p.2 p.1 ++ decode rest)
    rw [sumBy_append, sumBy_replicate, ih]

theorem countsDecode_certifies (bag : Bag) (xs : List Mask)
    (h : ∀ m : Mask, (decode bag).count m = xs.count m) : Represents bag xs := by
  have perm := List.perm_iff_count.mpr h
  intro f
  exact (decode_represents bag f).trans (sumBy_perm f perm)

theorem convolve_sound (xs ys : Bag) (f : Mask → Nat) :
    weighted f (convolve xs ys) =
      weighted (fun s => weighted (fun t => f (s &&& t)) ys) xs := by
  unfold weighted convolve
  rw [sumBy_map, sumBy_addresses]
  apply congrArg (fun g => sumBy g xs)
  funext p
  simp only [Nat.mul_assoc, sumBy_constMul]

theorem convolve_represents {bx bys : Bag} {xs ys : List Mask}
    (hx : Represents bx xs) (hy : Represents bys ys) :
    Represents (convolve bx bys) (combine xs ys) := by
  intro f
  rw [convolve_sound, hx]
  unfold combine
  rw [sumBy_map, sumBy_addresses]
  apply congrArg (fun g => sumBy g xs)
  funext s
  exact hy _

theorem masks_product (f : α → Mask) (g : β → Mask)
    (xs : List α) (ys : List β) :
    combine (xs.map f) (ys.map g) = (addresses xs ys).map (fun (x,y) => f x &&& g y) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [combine, addresses, List.map_cons, List.flatMap_cons, List.map_append,
      List.map_map, Function.comp_def] at *
    rw [ih]

theorem addresses_nodup {xs : List α} {ys : List β}
    (hx : xs.Nodup) (hy : ys.Nodup) : (addresses xs ys).Nodup := by
  induction xs with
  | nil => simp [addresses]
  | cons x xs ih =>
    rw [List.nodup_cons] at hx
    unfold addresses
    rw [List.flatMap_cons, List.Nodup, List.pairwise_append]
    refine ⟨List.pairwise_map.mpr (hy.imp (fun ne eq => ne (congrArg Prod.snd eq))),
      ih hx.2,?_⟩
    intro a ha b hb eq
    obtain ⟨y,_,rfl⟩ := List.mem_map.mp ha
    obtain ⟨t,ht,hm⟩ := List.mem_flatMap.mp hb
    obtain ⟨z,_,rfl⟩ := List.mem_map.mp hm
    have xt : x = t := congrArg Prod.fst eq
    subst t
    exact hx.1 ht

def indicator (p : α → Bool) (x : α) : Nat := if p x then 1 else 0

theorem sumBy_indicator (p : α → Bool) (xs : List α) :
    sumBy (indicator p) xs = (xs.filter p).length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : p x <;> simp [sumBy, indicator, h] at * <;> omega

def live (m : Mask) : Bool := m != 0

theorem live_iff (m : Mask) : live m = true ↔ ∃ i : Fin 4, m.getLsbD i = true := by
  have h : ∀ m : BitVec 4, live m = true ↔ ∃ i : Fin 4, m.getLsbD i = true := by decide +kernel
  exact h m

theorem survivor_count {xs : List α} {f : α → Mask} {bag : Bag}
    (h : Represents bag (xs.map f)) :
    weighted (indicator live) bag = (xs.filter (fun x => live (f x))).length := by
  rw [h, sumBy_map, ← sumBy_indicator]
  rfl

/-- Each address has one place in the list. The exact mask only determines
whether that place contributes one or zero. -/
theorem survivors_count_once {xs : List α} {f : α → Mask} {bag : Bag}
    (unique : xs.Nodup) (h : Represents bag (xs.map f)) :
    weighted (indicator live) bag = (xs.filter (fun x => live (f x))).length ∧
      (xs.filter (fun x => live (f x))).Nodup ∧
      ∀ x, x ∈ xs.filter (fun x => live (f x)) ↔
        x ∈ xs ∧ ∃ i : Fin 4, (f x).getLsbD i = true := by
  exact ⟨survivor_count h,(List.filter_sublist).nodup unique,fun x => by
    simp only [List.mem_filter, live_iff]⟩

end SignMasks
