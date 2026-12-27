module

public import A303656lean.Kernel
public import A303656lean.Coordinates
public import Mathlib.Data.Fintype.BigOperators
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Fintype.Prod
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Fintype.Card

/-! Finite averages over the uniform probability measure. -/

@[expose] public noncomputable section

namespace AC

open Finset
open scoped Classical

variable {X Y I : Type*} [Fintype X] [Fintype Y]

def avg (f : X → ℝ) : ℝ := (∑ x, f x) / Fintype.card X

theorem sum_div_by (s : Finset I) (f : I → ℝ) (c : ℝ) :
    (∑ i ∈ s, f i) / c = ∑ i ∈ s, f i / c := by
  simp only [div_eq_mul_inv, sum_mul]

theorem card_pos_real (X : Type*) [Fintype X] [Nonempty X] :
    0 < (Fintype.card X : ℝ) :=
  Nat.cast_pos.mpr Fintype.card_pos

theorem avg_congr {f g : X → ℝ} (h : ∀ x, f x = g x) : avg f = avg g :=
  congrArg avg (funext h)

theorem avg_equiv (e : X ≃ Y) (g : Y → ℝ) : avg (fun x => g (e x)) = avg g := by
  rw [avg, avg, Fintype.card_congr e, Equiv.sum_comp e g]

theorem avg_mono {f g : X → ℝ} (h : ∀ x, f x ≤ g x) : avg f ≤ avg g :=
  div_le_div_of_nonneg_right (sum_le_sum (fun x _ => h x)) (Nat.cast_nonneg _)

theorem avg_nonneg {f : X → ℝ} (h : ∀ x, 0 ≤ f x) : 0 ≤ avg f :=
  div_nonneg (sum_nonneg (fun x _ => h x)) (Nat.cast_nonneg _)

@[simp] theorem avg_zero : avg (fun _ : X => (0 : ℝ)) = 0 := by simp [avg]

@[simp] theorem avg_const [Nonempty X] (a : ℝ) : avg (fun _ : X => a) = a := by
  rw [avg, sum_const, card_univ, nsmul_eq_mul, mul_div_cancel_left₀ _ (card_pos_real X).ne']

theorem avg_add (f g : X → ℝ) : avg (fun x => f x + g x) = avg f + avg g := by
  rw [avg, avg, avg, sum_add_distrib, add_div]

theorem avg_sub (f g : X → ℝ) : avg (fun x => f x - g x) = avg f - avg g := by
  rw [avg, avg, avg, sum_sub_distrib, sub_div]

theorem avg_mul (a : ℝ) (f : X → ℝ) : avg (fun x => a * f x) = a * avg f := by
  rw [avg, avg, ← mul_sum, mul_div_assoc]

theorem avg_mul_right (f : X → ℝ) (a : ℝ) : avg (fun x => f x * a) = avg f * a := by
  rw [avg, avg, ← sum_mul, div_mul_eq_mul_div]

theorem avg_div (f : X → ℝ) (a : ℝ) : avg (fun x => f x / a) = avg f / a := by
  simp only [div_eq_mul_inv, avg_mul_right]

theorem avg_sum (s : Finset I) (f : I → X → ℝ) :
    avg (fun x => ∑ i ∈ s, f i x) = ∑ i ∈ s, avg (f i) := by
  simp only [avg, ← sum_div_by]
  rw [sum_comm]

theorem avg_comm (f : X → Y → ℝ) :
    avg (fun x => avg (f x)) = avg (fun y => avg (fun x => f x y)) := by
  simp only [avg, ← sum_div_by]
  rw [sum_comm, div_right_comm]

theorem avg_bit (P : X → Prop) [DecidablePred P] :
    avg (fun x => bit (P x)) = ((univ.filter P).card : ℝ) / Fintype.card X := by
  unfold avg
  congr 1
  rw [← sum_boole]
  apply sum_congr rfl
  intro x _
  by_cases h : P x <;> simp [h]

theorem avg_bit_le [Nonempty X] (P : X → Prop) :
    avg (fun x => bit (P x)) ≤ 1 :=
  (avg_mono (fun x => bit_le (P x))).trans_eq (avg_const _)

theorem avg_r [Nonempty X] (P : X → Prop) {d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) :
    avg (fun x => r (avg (fun y => bit (P y))) d (P x)) = 1 := by
  simp_rw [r_split]
  rw [avg_add, avg_mul_right, avg_mul_right, avg_sub, avg_const, normalize hd hu]

theorem avg_hit (P : X → Prop) {d : ℝ} (hd : 0 < d) :
    avg (fun x => r (avg (fun y => bit (P y))) d (P x) * bit (P x)) =
      charge (avg (fun y => bit (P y))) d := by
  simp_rw [r_hit]
  rw [avg_mul_right, badFactor_mass hd]

theorem avg_prod (f : X × Y → ℝ) :
    avg f = avg (fun x => avg (fun y => f (x,y))) := by
  simp only [avg, Fintype.sum_prod_type, Fintype.card_prod, Nat.cast_mul,
    ← sum_div_by, div_mul_eq_div_div_swap]

theorem avg_prod' (f : X → Y → ℝ) :
    avg (fun x => avg (f x)) = avg (fun z : X × Y => f z.1 z.2) :=
  (avg_prod (fun z : X × Y => f z.1 z.2)).symm

section Product

open Function

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
  {G : ι → Type*} [∀ i, Fintype (G i)] [∀ i, Nonempty (G i)]

theorem avg_resample (k : ι) (f : Point G → ℝ) :
    avg (fun x : Point G => avg (fun y : G k => f (update x k y))) = avg f := by
  have h := avg_equiv (exchange G k) (fun z => f z.1)
  rw [avg_prod, avg_prod] at h
  simpa only [exchange, Equiv.coe_fn_mk, avg_const] using h

theorem avg_projection (J : Finset ι) (f : (∀ j : J, G j) → ℝ) :
    avg (fun x : Point G => f (fun j => x j)) = avg f := by
  let e := Equiv.piEquivPiSubtypeProd (fun i => i ∈ J) G
  have h := avg_equiv e (fun z => f z.1)
  rw [avg_prod] at h
  simp only [avg_const] at h
  exact h

end Product

end AC
