module

public import A303656lean.SieveResult

/-! SHAPES line 66: floor before aggregation and count the very same labels.
More than one label may map to a given y. -/

@[expose] public noncomputable section

namespace AC.Sieve

open Finset

variable {α R : Type*} [AddCommGroup R]

def byLabel (S : Finset α) (y : α → ℕ) (w : α → R) (l : ℕ) :=
  ∑ i ∈ S with l ∣ y i, w i

theorem grouped_filter (S : Finset α) (y : α → ℕ) (w : α → R)
    (P : ℕ → Prop) [DecidablePred P] :
    (∑ a ∈ S.image y with P a, ∑ i ∈ S with y i = a, w i) =
      ∑ i ∈ S with P (y i), w i := by
  have h : ∀ i ∈ S, y i ∈ S.image y := fun _ hi => mem_image_of_mem _ hi
  rw [sum_filter,sum_filter,← sum_fiberwise_of_maps_to h (fun i => if P (y i) then w i else 0)]
  refine sum_congr rfl fun a _ => ?_
  split
  next ha =>
    exact sum_congr rfl fun i hi => (ite_eq_left (by rw [(mem_filter.mp hi).2]; exact ha)).symm
  next ha =>
    symm
    exact sum_eq_zero fun i hi => ite_eq_right (by rw [(mem_filter.mp hi).2]; exact ha)

theorem byLabel_eq (S : Finset α) (y : α → ℕ) (w : α → R) {r l : ℕ}
    (hl : l ∈ r.divisors) :
    compute r (byLabel S y w) l = ∑ i ∈ S with (y i).gcd r = l, w i := by
  let f := fun a => ∑ i ∈ S with y i = a, w i
  have he : byLabel S y w = initialArray (S.image y) f :=
    funext fun d => (grouped_filter S y w (fun a => d ∣ a)).symm
  rw [he,compute_eq _ _ hl]
  exact grouped_filter S y w (fun a => a.gcd r = l)

theorem round_bounds (S : Finset α) (y : α → ℕ) (w : α → ℝ) (K : ℝ)
    {r l : ℕ} (hl : l ∈ r.divisors) :
    let a := compute r (byLabel S y (fun i => ⌊K * w i⌋)) l
    let n := compute r (byLabel S y (fun _ => (1:ℤ))) l
    (a:ℝ) ≤ K * (∑ i ∈ S with (y i).gcd r = l, w i) ∧
      K * (∑ i ∈ S with (y i).gcd r = l, w i) ≤ (a:ℝ) + n := by
  dsimp only
  rw [byLabel_eq S y _ hl,byLabel_eq S y _ hl,Int.cast_sum,Int.cast_sum,mul_sum,
    ← sum_add_distrib]
  simp only [Int.cast_one]
  exact ⟨sum_le_sum fun i _ => Int.floor_le _,sum_le_sum fun i _ => (Int.lt_floor_add_one _).le⟩

end AC.Sieve

namespace AC.Small

open Finset Sieve

theorem duplicate_labels :
    let w := fun _ : Fin 2 => (11:ℝ) / 3
    let y := fun _ : Fin 2 => 15
    let a := compute 45 (byLabel univ y (fun i => ⌊2 * w i⌋)) 15
    let n := compute 45 (byLabel univ y (fun _ => (1:ℤ))) 15
    a = 14 ∧ n = 2 ∧ (a:ℝ) ≤ 2 * (∑ i, w i) ∧
      2 * (∑ i, w i) ≤ (a:ℝ) + n := by
  have hl : 15 ∈ Nat.divisors 45 := Nat.mem_divisors.mpr (by decide)
  have e : ⌊2 * ((11:ℝ) / 3)⌋ = (7:ℤ) := Int.floor_eq_iff.mpr (by norm_num)
  dsimp only
  rw [byLabel_eq _ _ _ hl,byLabel_eq _ _ _ hl]
  norm_num [e,Fin.sum_univ_succ,filter_true]

end AC.Small
