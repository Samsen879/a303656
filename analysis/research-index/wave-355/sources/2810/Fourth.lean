import Partition

namespace LabelFourth

open LabelCube

/-- Weight an ordered quadruple of list occurrences by the product of its weights. -/
def order4 (xs : List α) (w : α → Nat) (f : α → α → α → α → Nat) : Nat :=
  sumOver xs (fun x => w x * order3 xs w (f x))

theorem order4_add (xs : List α) (w : α → Nat) (f g : α → α → α → α → Nat) :
    order4 xs w (fun x y z t => f x y z t + g x y z t) = order4 xs w f + order4 xs w g := by
  simp only [order4, order3_add, Nat.mul_add, sum_add]

theorem order4_congr (xs : List α) (w : α → Nat) {f g : α → α → α → α → Nat}
    (h : ∀ x y z t, f x y z t = g x y z t) : order4 xs w f = order4 xs w g := by
  have e : f = g := funext (fun x => funext (fun y => funext (fun z => funext (h x y z))))
  rw [e]

theorem order4_expand (xs : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 xs w f = sumOver xs (fun x => sumOver xs (fun y => sumOver xs (fun z =>
      sumOver xs (fun t => w x * (w y * (w z * (w t * f x y z t))))))) := by
  simp only [order4, order3, sum_scale]

theorem order4_one (xs : List α) (w : α → Nat) :
    order4 xs w (fun _ _ _ _ => 1) = (sumOver xs w)^4 := by
  simp only [order4, order3_one, Nat.pow_succ (sumOver xs w) 3]
  simpa only [Nat.mul_comm] using sum_scale xs ((sumOver xs w)^3) w

theorem order4_swap12 (xs : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 xs w (fun x y z t => f y x z t) = order4 xs w f := by
  rw [order4_expand, order4_expand, sum_swap xs xs]
  apply sum_congr
  intro x _
  apply sum_congr
  intro y _
  apply sum_congr
  intro z _
  apply sum_congr
  intro t _
  rw [Nat.mul_left_comm (w y) (w x)]

theorem order4_swap23 (xs : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 xs w (fun x y z t => f x z y t) = order4 xs w f := by
  simp only [order4, order3_swap12]

theorem order4_swap34 (xs : List α) (w : α → Nat) (f : α → α → α → α → Nat) :
    order4 xs w (fun x y z t => f x y t z) = order4 xs w f := by
  simp only [order4, order3_swap23]

theorem order4_group {σ : Type v} [DecidableEq σ]
    (xs : List α) (shift : α → σ) (w : α → Nat) (ss : List σ)
    (unique : ss.Nodup) (covers : ∀ x ∈ xs, shift x ∈ ss) (f : σ → σ → σ → σ → Nat) :
    order4 xs w (fun x y z t => f (shift x) (shift y) (shift z) (shift t)) =
      order4 ss (groupWeight xs shift w) f := by
  have inner (s : σ) := order3_group xs shift w ss unique covers (f s)
  simp only [order4, inner]
  exact group_sum xs shift w ss unique covers (fun s => order3 ss (groupWeight xs shift w) (f s))

end LabelFourth
