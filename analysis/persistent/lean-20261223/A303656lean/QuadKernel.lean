module

public import A303656lean.Entry
public import A303656lean.FiniteProjection

/-! The finite kernel identity in Lane V (16). The elementary bound uses all divisors, which is sufficient for convergence. -/

@[expose] public noncomputable section

namespace AC.Quad

open Function
open scoped Classical

open Finset Local Grid Limit

variable {q : ℕ+}

def kernel (q : ℕ+) (s t : ZMod q.val) : ℝ :=
  avg (fun r : ZMod q.val => beta (r-s) * beta (r-t))

theorem beta_fibre (q : ℕ+) (s r : ZMod q.val) :
    beta (r-s) = fibreAvg (fun x : Plane q => normForm x + s) (fun _ => 1) r := by
  rw [beta_avg,avg_prod',fibreAvg,ZMod.card]
  congr 1
  apply avg_congr
  intro x
  rw [mul_one,eq_sub_iff_add_eq]
  rfl

theorem kernel_identity (q : ℕ+) (s t : ZMod q.val) :
    kernel q s t = q.val * avg (fun a : Plane q => entry a (t-s)) := by
  unfold kernel
  simp_rw [beta_fibre q]
  rw [pair_expand,avg_prod,ZMod.card]
  simp only [mul_one]
  congr 1
  rw [avg_comm]
  unfold entry
  conv => rhs; rw [avg_comm]
  apply avg_congr
  intro x
  refine (avg_shift (fun u => bit (normForm u+s = normForm x+t)) x).symm.trans ?_
  apply avg_congr
  intro a
  rw [add_comm x a]
  apply congrArg bit
  apply propext
  rw [sub_eq_sub_iff_add_eq_add,add_comm t (normForm x)]

theorem kernel_le (q : ℕ+) (s t : ZMod q.val) :
    kernel q s t ≤ 2 * divSum q (t-s) := by
  rw [kernel_identity]
  exact pair_bound _ _

theorem expand_average {X Y : Type*} [Fintype X] [Fintype Y] (f : X → Y → ℝ) :
    avg (fun r => (avg (f r))^2) =
      avg (fun x => avg (fun y => avg (fun r => f r x * f r y))) := by
  have he (r : X) : (avg (f r))^2 = avg (fun x => avg (fun y => f r x * f r y)) := by
    simp only [sq,avg_mul,avg_mul_right]
  simp_rw [he]
  rw [avg_comm]
  exact avg_congr fun x => avg_comm (fun r y => f r x * f r y)

abbrev ExpPair (q : ℕ+) := ZMod (axis q.val 3) × ZMod (axis q.val 5)

def shiftAt (q : ℕ+) (z : ExpPair q) := powerAt q 3 z.1.val + powerAt q 5 z.2.val

theorem f_shift (q : ℕ+) (r : ZMod q.val) :
    f q.val r.val = Real.pi * avg (fun z : ExpPair q => beta (r - shiftAt q z)) := by
  rw [f,F,avg_prod]
  congr 1
  apply avg_congr
  intro x
  apply avg_congr
  intro y
  rw [summand_beta q r,sub_sub]
  rfl

theorem V16 (q : ℕ+) :
    second q = Real.pi^2 * avg (fun x : ExpPair q =>
      avg (fun y : ExpPair q => kernel q (shiftAt q x) (shiftAt q y))) := by
  refine (proj_integral q (fun r => (f q.val r.val)^2)).trans ?_
  simp_rw [f_shift q,mul_pow]
  rw [avg_mul]
  exact congrArg (Real.pi^2 * ·) (expand_average
    (fun r : ZMod q.val => fun z : ExpPair q => beta (r-shiftAt q z)))

end AC.Quad
