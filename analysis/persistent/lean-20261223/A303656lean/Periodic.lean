module

public import A303656lean.Cylinder

/-! Finite quotient equidistribution on Lane V's closed windows. The normalizing factor is X, so the endpoint contributes an extra copy of the mean. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Function Finset

def empirical (u : ℕ → ℝ) (X : ℕ) := (∑ n ∈ Icc X (2*X), u n) / X

variable (q : ℕ+) (g : ZMod q.val → ℝ)

theorem full_period (a : ℕ) :
    ∑ k ∈ range q.val, g ((a+k:ℕ):ZMod q.val) = q.val * avg g := by
  rw [← avg_shift g (a:ZMod q.val),avg,ZMod.card,mul_div_cancel₀ _ (Nat.cast_ne_zero.mpr q.property.ne')]
  symm
  apply sum_bij (fun i _ => i.val)
  · exact fun i _ => mem_range.mpr i.val_lt
  · exact fun _ _ _ _ he => ZMod.val_injective _ he
  · exact fun k hk => ⟨k,mem_univ _,ZMod.val_natCast_of_lt (mem_range.mp hk)⟩
  exact fun i _ => by rw [Nat.cast_add,ZMod.natCast_zmod_val]

def deviation (n : ℕ) : ℝ := (∑ i ∈ range n, g i) - n*avg g

theorem dev_periodic : Periodic (deviation q g) q.val := by
  intro n
  rw [deviation,sum_range_add,full_period q g,Nat.cast_add,deviation]
  ring

def bound := ∑ k ∈ range q.val, |deviation q g k|

theorem dev_le (n : ℕ) : |deviation q g n| ≤ bound q g := by
  rw [← (dev_periodic q g).map_mod_nat n]
  exact single_le_sum (f := fun i => |deviation q g i|) (fun _ _ => abs_nonneg _)
    (mem_range.mpr (Nat.mod_lt _ q.property))

theorem window_error (X : ℕ) :
    |(∑ n ∈ Icc X (2*X), g n) - X*avg g| ≤ 2*bound q g + |avg g| := by
  have he : Ico X (2*X+1) = Icc X (2*X) := by
    ext
    simp only [mem_Ico,mem_Icc,Nat.lt_succ_iff]
  have hd := sum_range_add_sum_Ico (fun k : ℕ => g k) (show X ≤ 2*X+1 by omega)
  rw [he] at hd
  have heq : (∑ n ∈ Icc X (2*X), g n) - X*avg g =
      deviation q g (2*X+1) - deviation q g X + avg g := by
    rw [deviation,deviation,← hd]
    push_cast
    ring
  rw [heq,two_mul (bound q g)]
  exact (abs_add_le ..).trans (add_le_add (abs_sub .. |>.trans
    (add_le_add (dev_le q g _) (dev_le q g _))) le_rfl)

theorem periodic (q : ℕ+) (g : ZMod q.val → ℝ) :
    Tendsto (empirical (fun n => g n)) atTop (𝓝 (∫ x, g (proj q x) ∂H)) := by
  rw [proj_integral,Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨M,hM⟩ := exists_nat_gt ((2*bound q g + |avg g|)/ε)
  refine ⟨M+1,fun X hX => ?_⟩
  have hp : 0 < (X:ℝ) := Nat.cast_pos.mpr (by omega)
  rw [Real.dist_eq,empirical,div_sub' hp.ne',abs_div,abs_of_pos hp,div_lt_iff₀ hp]
  have hu := (div_lt_iff₀ hε).mp (hM.trans_le (Nat.cast_le.mpr (by omega : M ≤ X)))
  exact (window_error q g X).trans_lt (by linarith)

end AC.Limit
