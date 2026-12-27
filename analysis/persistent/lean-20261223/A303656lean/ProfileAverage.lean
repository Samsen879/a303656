module

public import A303656lean.Profile

/-! Common periods and translation invariance of the model.
Resampling the second exponent is sufficient for both truncations. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid

theorem F_over {q n m : ℕ} [NeZero n] [NeZero m]
    (hn : axis q 3 ∣ n) (hm : axis q 5 ∣ m) (A : ℤ) :
    F q A = avg (fun x : ZMod n => avg (fun y : ZMod m => summand q A x.val y.val)) := by
  have hr {u v : ℕ} [NeZero u] [NeZero v] (h : u ∣ v) (x : ZMod v) :
      (red h x).val ≡ x.val [MOD u] := by
    rw [red_val,ZMod.val_natCast]
    exact Nat.mod_modEq ..
  rw [F,← avg_quotient (red hn) (red_surj hn)
    (fun x => avg (fun y : ZMod (axis q 5) => summand q A x.val y.val))]
  refine avg_congr (fun x => ?_)
  rw [← avg_quotient (red hm) (red_surj hm) (fun y => summand q A (red hn x).val y.val)]
  exact avg_congr fun y => summand_periodic A (hr hn x) (hr hm y)

theorem row_shift {q m : ℕ} [NeZero m] (hm : axis q 5 ∣ m) (A : ℤ) (x r : ℕ) :
    avg (fun y : ZMod m => summand q A x (y.val + r)) =
      avg (fun y : ZMod m => summand q A x y.val) := by
  rw [← avg_shift (fun y : ZMod m => summand q A x y.val) (r : ZMod m)]
  apply avg_congr
  intro y
  apply summand_periodic A (Nat.ModEq.refl _)
  apply Nat.ModEq.of_dvd hm
  rw [← ZMod.natCast_eq_natCast_iff,Nat.cast_add,ZMod.natCast_zmod_val,
    ZMod.natCast_zmod_val,add_comm]

theorem f_resample {q q' : ℕ} {A : ℤ} {S : Type*} [Fintype S] [Nonempty S]
    (r : S → ℕ)
    (h : ∀ x y : ℕ, avg (fun t => summand q A x (y + r t)) = summand q' A x y) :
    f q A = f q' A := by
  let n := axis q 3 * axis q' 3
  let m := axis q 5 * axis q' 5
  have hn : axis q 3 ∣ n := dvd_mul_right ..
  have hm : axis q 5 ∣ m := dvd_mul_right ..
  have hn' : axis q' 3 ∣ n := dvd_mul_left ..
  have hm' : axis q' 5 ∣ m := dvd_mul_left ..
  rw [f,f,F_over hn hm,F_over hn' hm']
  apply congrArg (Real.pi * ·)
  refine avg_congr (fun x => ?_)
  simp_rw [← h x.val]
  rw [avg_comm (fun y : ZMod m => fun t => summand q A x.val (y.val + r t))]
  simp_rw [row_shift hm,avg_const]

end AC.Local
