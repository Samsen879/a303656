module

public import A303656lean.Support

/-! The finite price as a sum over all ordered pairs, including self-pairs. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid

namespace Grid

def core (A B : Grid) (k : ℕ) : ℝ :=
  I ((A.remD k).lcm (B.remD k)) * A.star B k

def edge (A B : Grid) : ℝ :=
  if B.top = A.top then κ (schedC A.top) * A.core B A.top else 0

theorem core_diag (A : Grid) (k : ℕ) :
    A.core A k = I (A.remD k) / ((A.H : ℝ) * (A.primary k).H) := by
  rw [core,Nat.lcm_self,star_diag,← mul_div_assoc,mul_one]

theorem core_pos (A B : Grid) (k : ℕ) : 0 < A.core B k :=
  mul_pos (I_pos _) (A.star_pos B k)

theorem core_comm (A B : Grid) (k : ℕ) : A.core B k = B.core A k := by
  rw [core,core,Nat.lcm_comm,star_comm]

theorem edge_nonneg (A B : Grid) : 0 ≤ A.edge B := by
  unfold edge
  split
  · exact (mul_pos (κ_pos (validC _).1 (validC _).2) (core_pos ..)).le
  · exact le_rfl

theorem edge_self_pos (A : Grid) : 0 < A.edge A := by
  rw [edge,ite_eq_left rfl]
  exact mul_pos (κ_pos (validC _).1 (validC _).2) (core_pos ..)

theorem edge_comm (A B : Grid) : A.edge B = B.edge A := by
  by_cases h : B.top = A.top
  · rw [edge,edge,h,core_comm]
  · simp [edge,h,Ne.symm h]

end Grid

theorem IP.top_prime (p : IP) : p.grid.top.Prime := (mem_primes.mp p.top_mem).1

theorem diag_E4 (p : IP) {k : ℕ} (hp : p.grid.top = k) :
    infl schedC (p.grid.lower k) * periodWeight p / (p.grid.primary k).H =
      p.grid.core p.grid k := by
  have hk : k.Prime := hp ▸ p.top_prime
  rw [p.grid.lower_eq hk hp,core_diag,periodWeight,← mul_div_assoc,mul_one,div_div]
  rfl

theorem cross_E4 (p q : IP) {k : ℕ} (hp : p.grid.top = k) (hq : q.grid.top = k) :
    infl schedC (p.grid.lower k ∪ q.grid.lower k) *
      p.grid.C q.grid k (periodWeight p) (periodWeight q) = p.grid.core q.grid k := by
  have hk : k.Prime := hp ▸ p.top_prime
  rw [lower_union _ _ hk hp hq, periodWeight,periodWeight,C_eq_star]
  rfl

theorem round_E4 (V : Panel) (k : ℕ) :
    Psi IP.grid V schedC periodWeight k =
      ∑ p ∈ roundAt IP.grid V k, ∑ q ∈ roundAt IP.grid V k, p.grid.core q.grid k := by
  rw [Psi,psi,← sum_add_distrib]
  apply sum_congr rfl
  intro p hp
  rw [← add_sum_erase _ (fun q : IP => p.grid.core q.grid k) hp]
  refine congrArg₂ (· + ·) (diag_E4 p (mem_round.mp hp).2) ?_
  apply sum_congr rfl
  intro q hq
  exact cross_E4 p q (mem_round.mp hp).2 (mem_round.mp (mem_erase.mp hq).2).2

theorem tailBill_pairs (V : Panel) :
    tailBill V = ∑ p ∈ V, ∑ q ∈ V, p.grid.edge q.grid := by
  rw [tailBill,bill,← sum_fiberwise_of_maps_to
    (s := V) (t := tops V) (g := fun p => p.grid.top)
    (fun p hp => mem_image_of_mem _ hp) (fun p => ∑ q ∈ V, p.grid.edge q.grid)]
  apply sum_congr rfl
  intro k _
  rw [round_E4,mul_sum]
  apply sum_congr rfl
  intro p hp
  have ht := (mem_round.mp hp).2
  rw [roundAt,sum_filter,mul_sum]
  apply sum_congr rfl
  intro q _
  rw [edge,ht]
  split <;> simp

theorem tailBill_mono {U V : Panel} (hs : U ⊆ V) : tailBill U ≤ tailBill V := by
  rw [tailBill_pairs,tailBill_pairs]
  exact (sum_le_sum fun p _ => sum_le_sum_of_subset_of_nonneg hs
    (fun q _ _ => edge_nonneg p.grid q.grid)).trans
      (sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => sum_nonneg fun _ _ => edge_nonneg ..))

theorem tailBill_strict {U V : Panel} (hs : U ⊂ V) : tailBill U < tailBill V := by
  obtain ⟨p,hp,hn⟩ := exists_of_ssubset hs
  have hi : insert p U ⊆ V := insert_subset_iff.mpr ⟨hp,hs.1⟩
  refine lt_of_lt_of_le ?_ (tailBill_mono hi)
  rw [tailBill_pairs,tailBill_pairs,sum_insert hn]
  exact lt_add_of_pos_of_le (sum_pos' (fun _ _ => edge_nonneg ..)
    ⟨p,mem_insert_self ..,edge_self_pos _⟩)
    (sum_le_sum fun _ _ => sum_le_sum_of_subset_of_nonneg (subset_insert ..)
      (fun _ _ _ => edge_nonneg ..))

end AC
