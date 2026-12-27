module

public import A303656lean.SieveQuadratic

/-! Lower bound for the sieve denominator. Delete multiples of the
single prime in the modulus, then count the remaining nonsquarefree
integers by the sum of reciprocals of squares starting at two. -/

@[expose] public noncomputable section

namespace AC.Tail.Sieve

open Finset Real

def units (p z : ℕ) := (Icc 1 z).filter fun n => ¬p ∣ n

def levels (p z : ℕ) := (units p z).filter Squarefree

theorem normalizer_nn (s : Finset ℕ) : 0 ≤ normalizer s :=
  sum_nonneg (fun _ _ => by positivity)

theorem multiples {s t : Finset ℕ} {k : ℕ}
    (ht : ∀ n ∈ t, k ∣ n ∧ n/k ∈ s) :
    normalizer t ≤ 1/(k:ℝ) * normalizer s := by
  let f (n : ℕ) := n/k
  have hi : Set.InjOn f (↑t) := by
    intro n hn m hm he
    have he' := congrArg (· * k) he
    dsimp only [f] at he'
    rwa [Nat.div_mul_cancel (ht n hn).1,Nat.div_mul_cancel (ht m hm).1] at he'
  have hs : t.image f ⊆ s := by
    intro a ha
    obtain ⟨n,hn,rfl⟩ := mem_image.mp ha
    exact (ht n hn).2
  have h : normalizer (t.image f) ≤ normalizer s :=
    sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ 1/(k:ℝ)))
  rw [normalizer,normalizer,sum_image hi,mul_sum]
  refine le_of_eq (sum_congr rfl fun n hn => ?_)
  rw [one_div_mul_one_div,← Nat.cast_mul,show k * f n = n from Nat.mul_div_cancel' (ht n hn).1]

theorem omit_prime {p : ℕ} (hp : p.Prime) (z : ℕ) :
    normalizer (Icc 1 z) ≤ 2 * normalizer (units p z) := by
  let t := (Icc 1 z).filter fun n => p ∣ n
  have he : normalizer t + normalizer (units p z) = normalizer (Icc 1 z) :=
    sum_filter_add_sum_filter_not _ (fun n => p ∣ n) _
  have ht : normalizer t ≤ 1/(p:ℝ) * normalizer (Icc 1 z) := by
    apply multiples
    intro n hn
    obtain ⟨hn,hd⟩ := mem_filter.mp hn
    obtain ⟨hl,hu⟩ := mem_Icc.mp hn
    exact ⟨hd,mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd hl hd) hp.pos,
      (Nat.div_le_self n p).trans hu⟩⟩
  have hn : (1:ℝ)/p ≤ 1/2 := one_div_le_one_div_of_le (by norm_num) (by exact_mod_cast hp.two_le)
  linarith [mul_le_mul_of_nonneg_right hn (normalizer_nn (Icc 1 z))]

theorem square_sum_le (z : ℕ) : (∑ k ∈ Icc 2 z, 1 / (k:ℝ)^2) ≤ 3/4 := by
  by_cases hz : z < 2
  · rw [Icc_eq_empty_of_lt hz,sum_empty]
    norm_num
  have h (n : ℕ) (hn : 2 ≤ n) :
      (∑ k ∈ Icc 2 n, 1/(k:ℝ)^2) ≤ 3/4 - 1/(n:ℝ) := by
    induction n,hn using Nat.le_induction with
    | base => norm_num
    | succ n hn ih =>
      rw [sum_Icc_succ_top (by omega),Nat.cast_add,Nat.cast_one]
      have hp : 0 < (n:ℝ) := by positivity
      have he : 1/((n:ℝ)+1)^2 ≤ 1/n - 1/((n:ℝ)+1) := by
        field_simp
        linarith
      linarith
  exact (h z (by omega)).trans (sub_le_self _ (by positivity))

theorem omit_squares (p z : ℕ) : normalizer (units p z) ≤ 4 * normalizer (levels p z) := by
  let t := (units p z).filter fun n => ¬ Squarefree n
  let u (k : ℕ) := t.filter fun n => k*k ∣ n
  have he : normalizer (levels p z) + normalizer t = normalizer (units p z) :=
    sum_filter_add_sum_filter_not _ Squarefree _
  have ht : normalizer t ≤ ∑ k ∈ Icc 2 z, normalizer (u k) := by
    simp only [normalizer,u,sum_filter (s := t)]
    rw [sum_comm (s := Icc 2 z)]
    apply sum_le_sum
    intro n hn
    obtain ⟨hs,hns⟩ := mem_filter.mp hn
    rw [Nat.squarefree_iff_prime_squarefree] at hns
    push Not at hns
    obtain ⟨k,hk,hd⟩ := hns
    have hh := mem_Icc.mp (mem_filter.mp hs).1
    have hm : k ∈ Icc 2 z :=
      mem_Icc.mpr ⟨hk.two_le,(Nat.le_of_dvd hh.1 ((dvd_mul_right k k).trans hd)).trans hh.2⟩
    refine le_trans ?_ (single_le_sum (f := fun k => if k*k ∣ n then 1/(n:ℝ) else 0)
      (fun _ _ => by split <;> positivity) hm)
    rw [ite_eq_left hd]
  have hu (k : ℕ) (hk : k ∈ Icc 2 z) :
      normalizer (u k) ≤ 1/(k:ℝ)^2 * normalizer (units p z) := by
    rw [← Nat.cast_pow,sq]
    apply multiples
    intro n hn
    obtain ⟨hs,hd⟩ := mem_filter.mp hn
    obtain ⟨h₁,h₂⟩ := mem_filter.mp (mem_filter.mp hs).1
    obtain ⟨hl,hr⟩ := mem_Icc.mp h₁
    have h₀ := (mem_Icc.mp hk).1
    refine ⟨hd,mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.div_pos (Nat.le_of_dvd hl hd) (by positivity),
      (Nat.div_le_self ..).trans hr⟩,?_⟩⟩
    exact fun h => h₂ (h.trans (Nat.div_dvd_of_dvd hd))
  have hb := ht.trans (sum_le_sum hu)
  rw [← sum_mul] at hb
  linarith [mul_le_mul_of_nonneg_right (square_sum_le z) (normalizer_nn (units p z))]

theorem levels_bound {p : ℕ} (hp : p.Prime) (z : ℕ) :
    log ((z:ℝ)+1) ≤ 8 * normalizer (levels p z) := by
  have h := log_add_one_le_harmonic z
  rw [Nat.cast_add,Nat.cast_one,harmonic_eq_sum_Icc,Rat.cast_sum] at h
  simp only [Rat.cast_inv,Rat.cast_natCast] at h
  simp only [← one_div] at h
  change log ((z:ℝ)+1) ≤ normalizer (Icc 1 z) at h
  linarith [omit_prime hp z,omit_squares p z]

theorem levels_one {p z : ℕ} (hp : p.Prime) (hz : 0 < z) :
    1 ≤ normalizer (levels p z) := by
  have h : 1 ∈ levels p z :=
    mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨le_rfl,hz⟩,hp.not_dvd_one⟩,squarefree_one⟩
  simpa [normalizer] using single_le_sum (f := fun r : ℕ => 1/(r:ℝ)) (fun _ _ => by positivity) h

end AC.Tail.Sieve
