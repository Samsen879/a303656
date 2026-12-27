module

public import A303656lean.Energy
public import A303656lean.NativeExample
import Mathlib.Tactic.NormNum.Prime

/-! Finite energy checks with a repeated endpoint, and with a prime shared
between opposite axes only. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Grid Energy

def heights (i : Fin 3) : ℝ := if i = 0 then 3 else 2
def weights (i : Fin 3) : ℝ := if i = 0 then 1 else 2

theorem stair_example :
    stepIntegral (univ.image heights)
      (fun z => (∑ i, weights i * bit (z ≤ heights i))^2) = 51 := by
  rw [stair_square univ heights weights (by intro i _; unfold heights; split <;> norm_num)]
  norm_num [Fin.sum_univ_succ,weights,heights]

abbrev horizontal : Grid := ⟨15,5,by decide,by decide⟩
abbrev vertical : Grid := ⟨5,15,by decide,by decide⟩

theorem threeI : I 3 = 4/3 := by
  rw [I, (by decide : Nat.Prime 3).primeFactors]
  norm_num [infl,schedC]

theorem split_low :
    horizontal.low 5 = ⟨3,1,by decide,by decide⟩ ∧
    vertical.low 5 = ⟨1,3,by decide,by decide⟩ := by
  have e (i : ℕ) := (by decide : Nat.Prime 5).pow_dvd_iff_le_factorization (k := i) (by decide : 15 ≠ 0)
  have hl : 1 ≤ Nat.factorization 15 5 := (e 1).mp (by decide)
  have hu : ¬2 ≤ Nat.factorization 15 5 := mt (e 2).mpr (by decide)
  have he : Nat.factorization 15 5 = 1 := by omega
  simp [low,he,(by decide : Nat.Prime 5).factorization_self]

theorem opposite_axes :
    (horizontal.shared vertical 5).size = 1 ∧
    (horizontal.remD 5).gcd (vertical.remD 5) = 3 ∧
    sum5 15 (packet horizontal vertical (fun _ => 1) 5) = 4 / 675 := by
  rw [signed_pair (by decide : horizontal.D ≤ 15)]
  simp only [core,Grid.star,numerator,shared,remD,split_low.1,split_low.2]
  norm_num [D,common,size,relative,H,horizontal,vertical,threeI,min_def]

theorem cancellation_example :
    (∑ a ∈ upto 9, if a*3 ∣ 9 then mu a else 0) = 0 ∧
    (∑ a ∈ upto 9, if a*9 ∣ 9 then mu a else 0) = 1 ∧
    (1 / I 1) * (∑ f ∈ upto 15, if f ∣ 3 then
      (if f.Coprime 1 then mu f * deltaProd f else 0) else 0) = 3 / 4 := by
  rw [cancel_axis (by decide) le_rfl, cancel_axis (by decide) le_rfl,
    cancel_shared (by decide) (by decide) (by decide) (by simp),threeI]
  norm_num

theorem E2_example :
    J 9 (multiplicity both) = 64 / 243 ∧ J 3 (E1 3) = 4 / 27 ∧
    ¬ EqualCondition 3 (4/27) := by
  refine ⟨(E2_finite (M := 9) (V := both) (by simp [both,D7,D19])).trans both_price,?_,
    mt (P05 ..).mpr cut_example.2.2.2.1⟩
  rw [J_eq,E1_eq]
  exact cut_example.2.2.1

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1000000 in
def large : IP := ⟨10000019, by unfold Inert; norm_num⟩

theorem actual_tail_nonempty :
    Beyond (10^7) {large} ∧ (0 < tailBill {large}) ∧
    J large.grid.D (multiplicity {large}) = tailBill {large} := by
  refine ⟨?_,?_,E2_finite (by simp)⟩
  · intro p hp
    obtain rfl := mem_singleton.mp hp
    decide
  · rw [tailBill_pairs,sum_singleton,sum_singleton]
    exact edge_self_pos _

end AC.Small
