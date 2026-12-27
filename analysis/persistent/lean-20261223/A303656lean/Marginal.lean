module

public import A303656lean.Output

/-! Identification of the cylinder masses of the output law with F7's computed finite profile. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Local Grid

theorem summand_beta (q : ℕ+) (a : ZMod q.val) (i j : ℕ) :
    summand q.val a.val i j =
      beta (a - powerAt q 3 i - powerAt q 5 j) := by
  rw [beta_crt q,summand]
  apply Finset.prod_congr rfl
  intro p hp
  rw [map_sub,map_sub,powerAt_part q 3 i hp,powerAt_part q 5 j hp,factor,Int.cast_natCast,red_val]

theorem finite_count (q : ℕ+) (a : ZMod q.val) :
    F q.val a.val = q.val *
      avg (fun i => avg (fun j => avg (fun u =>
        avg (fun v => bit (valueAt q i j u v = a))))) := by
  rw [F,← avg_mul]
  apply avg_congr
  intro i
  rw [← avg_mul]
  apply avg_congr
  intro j
  rw [summand_beta q a,beta_avg]
  congr 1
  apply avg_congr
  intro u
  apply avg_congr
  intro v
  rw [valueAt,eq_sub_iff_add_eq,eq_sub_iff_add_eq]

theorem rho_cylinder (q : ℕ+) (a : ZMod q.val) :
    F q.val a.val = q.val * rho.real (cylinder q a) := by
  have he : (cylinder q a).indicator (1 : Zhat → ℝ) =
      (fun x => bit (proj q x = a)) := by
    ext x
    change _ = bit (x ∈ cylinder q a)
    by_cases hx : x ∈ cylinder q a <;> simp [bit,hx]
  rw [← integral_indicator_one (μ := rho) (cylinder_open q a).measurableSet,he,
    output_integral q (fun r => bit (r = a))]
  exact finite_count q a

theorem finite_eq_mass (q : ℕ+) (x : Zhat) :
    finite q x = Real.pi * (q.val * rho.real (cylinder q (proj q x))) := by
  rw [finite,f,rho_cylinder]

theorem finite_zero_iff (q : ℕ+) (x : Zhat) :
    finite q x = 0 ↔ rho (cylinder q (proj q x)) = 0 := by
  have hp : (q.val : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr q.property.ne'
  rw [finite_eq_mass,measureReal_def,mul_eq_zero,or_iff_right Real.pi_ne_zero,
    mul_eq_zero,or_iff_right hp,
    ENNReal.toReal_eq_zero_iff,or_iff_left (measure_ne_top _ _)]

end AC.Limit
