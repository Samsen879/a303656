module

public import A303656lean.SmallOrders
public import Mathlib.Analysis.SpecificLimits.Basic

/-! Dyadic summation of the all-modulus Romanoff series for the actual base-5 periods. The harmless index zero contributes zero. -/

@[expose] public noncomputable section

namespace AC.Romanoff

open Filter Topology
open scoped Classical

open Finset Real

open Local

def term5 (d : ℕ) : ℝ := 1 / ((d:ℝ) * axis d 5)
def layer (d : ℕ) := Nat.log 2 (axis d 5)
def cost (k : ℕ) : ℝ := 150 * (1 + (k:ℝ)^2) * (1/2)^k

theorem cost_sum : Summable cost := by
  have h := summable_pow_mul_geometric_of_norm_lt_one 2
    (by norm_num : ‖(1:ℝ)/2‖ < 1)
  have g := summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  exact ((g.add h).mul_left 150).congr (by intro n; simp only [cost]; ring)

theorem layer_cost (s : Finset ℕ) (k : ℕ) (hs : ∀ d ∈ s, d ≠ 0 ∧ layer d = k) :
    ∑ d ∈ s, term5 d ≤ cost k := by
  have hi (d : ℕ) (hd : d ∈ s) : 2^k ≤ axis d 5 := by
    rw [← (hs d hd).2]
    exact Nat.pow_log_le_self 2 (NeZero.ne _)
  have he (d : ℕ) (hd : d ∈ s) : d ≠ 0 ∧ axis d 5 ≤ 2^(k+1) := by
    refine ⟨(hs d hd).1,?_⟩
    rw [← (hs d hd).2]
    exact (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _).le
  refine le_trans ?_ (mul_le_mul_of_nonneg_right (horizon s k he)
    (by positivity : 0 ≤ ((1:ℝ)/2)^k))
  rw [sum_mul]
  apply sum_le_sum
  intro d hd
  have hp : 0 < d := Nat.pos_of_ne_zero (hs d hd).1
  rw [term5,div_pow,one_pow,one_div_mul_one_div]
  exact one_div_le_one_div_of_le (by positivity)
    (mul_le_mul_of_nonneg_left (by exact_mod_cast hi d hd) (by positivity))

theorem partial_le (s : Finset ℕ) : ∑ d ∈ s, term5 d ≤ ∑' k, cost k := by
  let u := s.erase 0
  have he : ∑ d ∈ s, term5 d = ∑ d ∈ u, term5 d := by
    symm
    apply sum_subset (erase_subset ..)
    intro i hi hn
    have : i = 0 := by_contra fun h => hn (mem_erase.mpr ⟨h,hi⟩)
    simp [this,term5]
  rw [he,← sum_fiberwise_of_maps_to (fun d hd => mem_image_of_mem layer hd)]
  refine (sum_le_sum ?_).trans (cost_sum.sum_le_tsum (u.image layer)
    (fun k _ => by unfold cost; positivity))
  intro k _
  exact layer_cost _ k fun d hd =>
    ⟨(mem_erase.mp (mem_filter.mp hd).1).1,(mem_filter.mp hd).2⟩

theorem summable5 : Summable term5 := by
  exact summable_of_sum_le (fun d => by change 0 ≤ term5 d; unfold term5; positivity) partial_le

theorem term5_nonneg (d : ℕ) : 0 ≤ term5 d := by unfold term5; positivity

theorem finite_le (s : Finset ℕ) : ∑ d ∈ s, term5 d ≤ ∑' d, term5 d := by
  exact summable5.sum_le_tsum s (fun _ _ => term5_nonneg _)

end AC.Romanoff
