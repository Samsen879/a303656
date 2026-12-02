import Patterns

namespace LabelFourth

open LabelCube

private theorem order4_perm1342 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f x z t y) = order4 ss w f :=
  (order4_swap23 ss w (fun x y z t => f x y t z)).trans
    (order4_swap34 ss w f)

private theorem order4_perm2341 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f y z t x) = order4 ss w f :=
  (order4_swap12 ss w (fun x y z t => f x z t y)).trans
    (order4_perm1342 ss w f)

private theorem order4_perm1423 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f x t y z) = order4 ss w f :=
  (order4_swap34 ss w (fun x y z t => f x z y t)).trans
    (order4_swap23 ss w f)

private theorem order4_perm2314 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f y z x t) = order4 ss w f :=
  (order4_swap12 ss w (fun x y z t => f x z y t)).trans
    (order4_swap23 ss w f)

private theorem order4_perm2413 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f y t x z) = order4 ss w f :=
  (order4_swap12 ss w (fun x y z t => f x t y z)).trans
    (order4_perm1423 ss w f)

private theorem order4_perm3412 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f z t x y) = order4 ss w f :=
  (order4_swap23 ss w (fun x y z t => f y t x z)).trans
    (order4_perm2413 ss w f)

private theorem order4_perm3124 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f z x y t) = order4 ss w f :=
  (order4_swap23 ss w (fun x y z t => f y x z t)).trans
    (order4_swap12 ss w f)

private theorem order4_perm4123 (ss : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 ss w (fun x y z t => f t x y z) = order4 ss w f :=
  (order4_swap34 ss w (fun x y z t => f z x y t)).trans
    (order4_perm3124 ss w f)

theorem threeOne_4 (ss : List Int) (w : Int → Nat) :
    order4 ss w threeOne = 4 * order4 ss w tripleFirst := by
  have h := order4_congr ss w (fun x y z t => (pointwise_patterns x y z t).2.1)
  simp only [order4_add, 
    order4_swap34 ss w tripleFirst,
    order4_perm1342 ss w tripleFirst,
    order4_perm2341 ss w tripleFirst] at h
  omega

theorem twoTwo_6 (ss : List Int) (w : Int → Nat) :
    order4 ss w twoTwo = 6 * order4 ss w increasingPairs := by
  have placements := order4_congr ss w (fun x y z t => (pointwise_patterns x y z t).2.2.1)
  have orders := order4_congr ss w pair_orders
  simp only [order4_add, order4_swap23 ss w firstPairing, order4_perm1423 ss w firstPairing] at placements
  simp only [order4_add, order4_perm3412 ss w increasingPairs] at orders
  omega

theorem twoOneOne_12 (ss : List Int) (w : Int → Nat) :
    order4 ss w twoOneOne = 12 * order4 ss w increasingSingles := by
  have placements := order4_congr ss w (fun x y z t => (pointwise_patterns x y z t).2.2.2)
  have orders := order4_congr ss w singleton_orders
  simp only [order4_add, 
    order4_swap23 ss w pairFirst,
    order4_perm1423 ss w pairFirst,
    order4_perm2314 ss w pairFirst,
    order4_perm2413 ss w pairFirst,
    order4_perm3412 ss w pairFirst] at placements
  simp only [order4_add, order4_swap34 ss w increasingSingles] at orders
  omega

theorem distinct4_24 (ss : List Int) (w : Int → Nat) :
    order4 ss w distinct4 = 24 * order4 ss w increasing4 := by
  have placements := order4_congr ss w minimum_placements
  have tail := minimum_6 ss w
  simp only [order4_add, 
    order4_swap12 ss w minimumFirst,
    order4_perm3124 ss w minimumFirst,
    order4_perm4123 ss w minimumFirst] at placements
  omega

end LabelFourth
