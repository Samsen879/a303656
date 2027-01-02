module

public import A303656lean.SieveMass

/-! Specialize the elementary upper bound to primes in the residue
class 1 modulo a prime power. Only moduli at most √x are needed. -/

@[expose] public noncomputable section

namespace AC.Tail.Sieve

open Finset Real

theorem admissible {p : ℕ} (hp : p.Prime) (z k : ℕ) :
    ∀ r ∈ levels p z, Squarefree r ∧ (p^k).Coprime r ∧ r ≤ z := by
  intro r hr
  obtain ⟨hu,hs⟩ := mem_filter.mp hr
  obtain ⟨hd,he⟩ := mem_filter.mp hu
  exact ⟨hs,(hp.coprime_iff_not_dvd.mpr he).pow_left k,(mem_Icc.mp hd).2⟩

theorem sift_primes {p z : ℕ} (hp : p.Prime) (hz : 0 < z) (k N : ℕ)
    (s : Finset ℕ) (hs : ∀ n ∈ s, n.Prime ∧ (n-1)/p^k < N ∧ p^k ∣ n-1) :
    (s.card:ℝ) ≤ z + (N:ℝ) / normalizer (levels p z) + (z:ℝ)^4 := by
  let t := s.filter fun n => ¬ n ≤ z
  let f (n : ℕ) := (n-1)/p^k
  have he {n : ℕ} (hn : n ∈ t) : progression (p^k) (f n) = n := by
    have h := hs n (mem_filter.mp hn).1
    unfold progression f
    rw [Nat.mul_div_cancel' h.2.2,Nat.sub_add_cancel h.1.pos]
  have hi : Set.InjOn f (↑t) :=
    fun _ hn _ hm h => (he hn).symm.trans ((congrArg (progression (p^k)) h).trans (he hm))
  have ht (j : ℕ) (hj : j ∈ t.image f) :
      j < N ∧ z < progression (p^k) j ∧ (progression (p^k) j).Prime := by
    obtain ⟨n,hn,rfl⟩ := mem_image.mp hj
    rw [he hn]
    obtain ⟨h₀,hu⟩ := mem_filter.mp hn
    exact ⟨(hs n h₀).2.1,lt_of_not_ge hu,(hs n h₀).1⟩
  have h := sift_bound (levels p z) (admissible hp z k) _ ht
  rw [card_image_of_injOn hi] at h
  let G := normalizer (levels p z)
  have hg : 1 ≤ G := levels_one hp hz
  have hg' : 0 < G := zero_lt_one.trans_le hg
  have hh : (t.card:ℝ) ≤ (N:ℝ)/G + (z:ℝ)^4 := by
    apply le_of_mul_le_mul_right _ (pow_pos hg' 2)
    refine h.trans ?_
    change (N:ℝ)*G + (z:ℝ)^4 ≤ _
    rw [add_mul,sq,← mul_assoc,div_mul_cancel₀ _ hg'.ne']
    exact add_le_add_right (le_mul_of_one_le_right (by positivity) (one_le_mul_of_one_le_of_one_le hg hg)) _
  have hc : (s.filter (· ≤ z)).card ≤ z := by
    have hsub : s.filter (· ≤ z) ⊆ Icc 1 z := fun n hn =>
      mem_Icc.mpr ⟨(hs n (mem_filter.mp hn).1).1.pos,(mem_filter.mp hn).2⟩
    simpa using card_le_card hsub
  rw [← card_filter_add_card_filter_not (s := s) (· ≤ z),Nat.cast_add,add_assoc (z:ℝ)]
  exact add_le_add (Nat.cast_le.mpr hc) hh

def depth (x : ℝ) := ⌊x^(1/16:ℝ)⌋₊

theorem depth_pos {x : ℝ} (hx : 1 ≤ x) : 0 < depth x :=
  (Nat.one_le_floor_iff _).mpr (one_le_rpow hx (by norm_num))

theorem depth_log {x : ℝ} (hx : 1 < x) : log x ≤ 16 * log ((depth x:ℝ)+1) := by
  have hp := zero_lt_one.trans hx
  have he := log_le_log (rpow_pos_of_pos hp _) (Nat.lt_floor_add_one (x^(1/16:ℝ))).le
  rw [log_rpow hp] at he
  unfold depth
  linarith

theorem depth_four {x : ℝ} (hx : 1 ≤ x) : (depth x:ℝ)^4 ≤ x^(1/4:ℝ) := by
  have hn := zero_le_one.trans hx
  have he := pow_le_pow_left₀ (Nat.cast_nonneg (depth x))
    (Nat.floor_le (rpow_nonneg hn (1/16:ℝ))) 4
  rwa [← rpow_mul_natCast hn,show (1/16:ℝ)*↑(4:ℕ) = 1/4 by norm_num] at he

theorem depth_cost {x : ℝ} (hx : 1 < x) :
    ((depth x:ℝ) + (depth x:ℝ)^4) * log x ≤ 8*√x := by
  have h₀ := (zero_lt_one.trans hx).le
  have hz : (depth x:ℝ) ≤ (depth x:ℝ)^4 := by exact_mod_cast Nat.le_self_pow (by decide) _
  have he := depth_four hx.le
  have hl := log_le_rpow_div h₀ (by norm_num : 0 < (1/4:ℝ))
  have hh : x^(1/4:ℝ) * x^(1/4:ℝ) = √x := by
    rw [← rpow_add (zero_lt_one.trans hx),sqrt_eq_rpow]
    norm_num
  refine (mul_le_mul (by linarith : (depth x:ℝ) + (depth x:ℝ)^4 ≤ 2*x^(1/4:ℝ))
    hl (log_pos hx).le (by positivity)).trans_eq ?_
  rw [← hh]
  ring

theorem prime_progression {x : ℝ} (hx : 1 < x) {p : ℕ} (hp : p.Prime)
    (k : ℕ) (hm : (↑(p^k:ℕ):ℝ) ≤ √x) (s : Finset ℕ)
    (hs : ∀ n ∈ s, n.Prime ∧ (n:ℝ) ≤ x ∧ p^k ∣ n-1) :
    (s.card:ℝ) ≤ 264 * x / (↑(p^k:ℕ):ℝ) / log x := by
  let d := p^k
  let N := ⌊x/d⌋₊ + 1
  have hd : 0 < (d:ℝ) := Nat.cast_pos.mpr (pow_pos hp.pos _)
  have h₀ := zero_lt_one.trans hx
  have ht (n : ℕ) (hn : n ∈ s) : n.Prime ∧ (n-1)/p^k < N ∧ p^k ∣ n-1 := by
    obtain ⟨h₁,h₂,h₃⟩ := hs n hn
    refine ⟨h₁,Nat.lt_succ_of_le (Nat.le_floor ?_),h₃⟩
    exact Nat.cast_div_le.trans (div_le_div_of_nonneg_right
      ((Nat.cast_le.mpr (Nat.sub_le n 1)).trans h₂) hd.le)
  have hw : √x ≤ x/d := by
    rw [le_div_iff₀ hd]
    exact (mul_le_mul_of_nonneg_left hm (sqrt_nonneg x)).trans_eq (mul_self_sqrt h₀.le)
  have hc : (N:ℝ) ≤ 2 * (x/d) := by
    have hh := one_le_sqrt.mpr hx.le
    unfold N
    rw [Nat.cast_add,Nat.cast_one]
    linarith [Nat.floor_le (div_nonneg h₀.le hd.le)]
  let G := normalizer (levels p (depth x))
  have hg : 0 < G := zero_lt_one.trans_le (levels_one hp (depth_pos hx.le))
  have hl : log x ≤ 128 * G := by
    unfold G
    linarith [depth_log hx,levels_bound hp (depth x)]
  have hn : (N:ℝ)/G * log x ≤ 256 * (x/d) := by
    refine (mul_le_mul_of_nonneg_left hl (show 0 ≤ (N:ℝ)/G by positivity)).trans ?_
    rw [mul_left_comm,div_mul_cancel₀ _ hg.ne']
    linarith
  refine (sift_primes hp (depth_pos hx.le) k N s ht).trans ?_
  rw [le_div_iff₀ (log_pos hx),mul_div_assoc (264:ℝ)]
  change ((depth x:ℝ) + (N:ℝ)/G + (depth x:ℝ)^4) * log x ≤ 264 * (x/d)
  linarith [depth_cost hx]

end AC.Tail.Sieve
