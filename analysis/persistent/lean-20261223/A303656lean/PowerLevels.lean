module

public import A303656lean.SievePrimes
public import A303656lean.ExactOrders

/-! First logarithmic moment of smooth divisors of p−1.
A prime power above √x can be charged to smaller powers of the same
prime when the prime itself is at most √x. -/

@[expose] public noncomputable section

namespace AC.Tail.Sieve

open Finset Real

def height (x : ℝ) (l : ℕ) := Nat.log l ⌊√x⌋₊

def occurrences (x : ℝ) (l p : ℕ) :=
  ∑ j ∈ range (height x l), bit (l^(j+1) ∣ p-1)

theorem powers_le {x : ℝ} {l j : ℕ} (hl : l.Prime) (hm : (l:ℝ) ≤ √x)
    (hj : j ∈ range (height x l)) : (↑(l^(j+1):ℕ):ℝ) ≤ √x := by
  have hn := hl.pos.trans_le (Nat.le_floor hm)
  exact (Nat.cast_le.mpr (((Nat.pow_le_pow_iff_right hl.one_lt).mpr (mem_range.mp hj)).trans
    (Nat.pow_log_le_self l hn.ne'))).trans (Nat.floor_le (sqrt_nonneg x))

theorem valuation_cap {x : ℝ} {l d : ℕ} (hl : l.Prime) (hm : (l:ℝ) ≤ √x)
    (hd : 0 < d) (hx : (d:ℝ) ≤ x) :
    d.factorization l ≤ 3 * min (d.factorization l) (height x l) := by
  have hk : 0 < height x l := Nat.log_pos hl.one_lt (Nat.le_floor hm)
  have hb : √x < (↑(l^(height x l+1):ℕ):ℝ) :=
    Nat.lt_of_floor_lt (Nat.lt_pow_succ_log_self hl.one_lt _)
  have hu : d < (l^(height x l+1))^2 := by
    have h := hx.trans_lt ((sqrt_lt ((Nat.cast_pos.mpr hd).le.trans hx)
      (Nat.cast_nonneg _)).mp hb)
    exact_mod_cast h
  rw [← pow_mul] at hu
  have he := (Nat.pow_lt_pow_iff_right hl.one_lt).mp
    ((Nat.le_of_dvd hd (Nat.ordProj_dvd d l)).trans_lt hu)
  omega

theorem valuation_charge {x : ℝ} {l d p : ℕ} (hl : l.Prime) (hm : (l:ℝ) ≤ √x)
    (hd : 0 < d) (hx : (d:ℝ) ≤ x) (ht : d ∣ p-1) :
    (d.factorization l:ℝ) ≤ 3 * occurrences x l p := by
  let M := min (d.factorization l) (height x l)
  have he (j : ℕ) (hj : j ∈ range M) : bit (l^(j+1) ∣ p-1) = 1 :=
    bit_of ((pow_dvd_pow l ((mem_range.mp hj).trans_le (min_le_left _ _))).trans
      ((Nat.ordProj_dvd d l).trans ht))
  have hc : (M:ℝ) ≤ occurrences x l p := by
    calc
      _ = ∑ _j ∈ range M, (1:ℝ) := by simp
      _ = ∑ j ∈ range M, bit (l^(j+1) ∣ p-1) :=
        sum_congr rfl fun j hj => (he j hj).symm
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg
        (range_mono (min_le_right _ _)) (fun _ _ _ => bit_nonneg _)
  exact le_trans (by exact_mod_cast valuation_cap hl hm hd hx : (d.factorization l:ℝ) ≤ 3*M)
    (mul_le_mul_of_nonneg_left hc (by norm_num))

theorem reciprocal_powers {l : ℕ} (hl : l.Prime) (K : ℕ) :
    (∑ j ∈ range K, 1 / (↑(l^(j+1):ℕ):ℝ)) ≤ 2 / (l:ℝ) := by
  let f (j : ℕ) := 2/(l:ℝ)^(j+1)
  have h₀ : 0 < (l:ℝ) := Nat.cast_pos.mpr hl.pos
  have h₁ : 2 ≤ (l:ℝ) := by exact_mod_cast hl.two_le
  calc
    _ ≤ ∑ j ∈ range K, (f j - f (j+1)) := by
      refine sum_le_sum fun j _ => ?_
      unfold f
      rw [Nat.cast_pow,pow_succ _ (j+1),← div_div]
      field_simp
      linarith
    _ = f 0 - f K := sum_range_sub' f K
    _ ≤ f 0 := sub_le_self _ (by unfold f; positivity)
    _ = _ := by simp [f]

theorem total_occurrences {x : ℝ} {l : ℕ} (hx : 1 < x) (hl : l.Prime) (hm : (l:ℝ) ≤ √x)
    (s : Finset ℕ) (hs : ∀ p ∈ s, p.Prime ∧ (p:ℝ) ≤ x) :
    ∑ p ∈ s, occurrences x l p ≤ 528 * x / log x / l := by
  unfold occurrences
  rw [sum_comm]
  have h₀ := zero_lt_one.trans hx
  have h₁ := log_pos hx
  calc
    _ ≤ ∑ j ∈ range (height x l), 264 * x / log x * (1/(↑(l^(j+1):ℕ):ℝ)) := by
      refine sum_le_sum fun j hj => ?_
      let t := s.filter fun n => l^(j+1) ∣ n-1
      have ht : ∑ p ∈ s, bit (l^(j+1) ∣ p-1) = (t.card:ℝ) := by
        unfold t
        rw [← sum_boole]
        exact sum_congr rfl fun p _ => by by_cases h : l^(j+1) ∣ p-1 <;> simp [h]
      rw [ht]
      have hh (n : ℕ) (hn : n ∈ t) : n.Prime ∧ (n:ℝ) ≤ x ∧ l^(j+1) ∣ n-1 :=
        ⟨(hs n (mem_filter.mp hn).1).1,(hs n (mem_filter.mp hn).1).2,(mem_filter.mp hn).2⟩
      exact (prime_progression hx hl _ (powers_le hl hm hj) t hh).trans_eq (by ring)
    _ = 264 * x / log x * (∑ j ∈ range (height x l), 1/(↑(l^(j+1):ℕ):ℝ)) :=
      (mul_sum ..).symm
    _ ≤ 264 * x / log x * (2/l) :=
      mul_le_mul_of_nonneg_left (reciprocal_powers hl _) (by positivity)
    _ = _ := by ring

theorem smooth_log {x : ℝ} {p d y : ℕ} (hy : (y:ℝ) ≤ √x)
    (hd : 0 < d) (hx : (d:ℝ) ≤ x) (ht : d ∣ p-1)
    (hs : ∀ l ∈ d.primeFactors, l ≤ y) :
    log d ≤ ∑ l ∈ Nat.primesLE y, 3 * occurrences x l p * log l := by
  rw [Romanoff.log_split (Nat.mem_divisors.mpr ⟨dvd_refl _,hd.ne'⟩)]
  have hu : d.primeFactors ⊆ Nat.primesLE y := fun l h =>
    Nat.mem_primesLE.mpr ⟨hs l h,Nat.prime_of_mem_primeFactors h⟩
  calc
    _ ≤ ∑ l ∈ d.primeFactors, 3 * occurrences x l p * log l := by
      refine sum_le_sum fun l h => mul_le_mul_of_nonneg_right ?_ (log_natCast_nonneg _)
      exact valuation_charge (Nat.prime_of_mem_primeFactors h)
        ((Nat.cast_le.mpr (hs l h)).trans hy) hd hx ht
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg hu fun l _ _ =>
      mul_nonneg (mul_nonneg (by norm_num) (sum_nonneg fun _ _ => bit_nonneg _))
        (log_natCast_nonneg _)

theorem log_moment {x : ℝ} {y : ℕ} (hx : 1 < x) (hy : (y:ℝ) ≤ √x) (hy' : 0 < y)
    (s : Finset ℕ) (d : ℕ → ℕ) (hs : ∀ p ∈ s, p.Prime ∧ (p:ℝ) ≤ x ∧
      0 < d p ∧ d p ∣ p-1 ∧ ∀ l ∈ (d p).primeFactors, l ≤ y) :
    ∑ p ∈ s, log (d p) ≤ 3168 * x / log x * log y := by
  have h₀ := zero_lt_one.trans hx
  have h₁ := log_pos hx
  have hw (p : ℕ) (hp : p ∈ s) : (d p:ℝ) ≤ x := by
    obtain ⟨h,h',_,ht,_⟩ := hs p hp
    exact (Nat.cast_le.mpr ((Nat.le_of_dvd (Nat.sub_pos_of_lt h.one_lt) ht).trans
      (Nat.sub_le p 1))).trans h'
  have hlog := prime_log hy' (Nat.primesLE y) (fun l hl => (Nat.mem_primesLE.mp hl).symm)
  calc
    _ ≤ ∑ p ∈ s, ∑ l ∈ Nat.primesLE y, 3 * occurrences x l p * log l := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨_,_,hd,ht,hu⟩ := hs p hp
      exact smooth_log hy hd (hw p hp) ht hu
    _ = ∑ l ∈ Nat.primesLE y, 3 * (∑ p ∈ s, occurrences x l p) * log l := by
      rw [sum_comm]
      simp only [← sum_mul,← mul_sum]
    _ ≤ ∑ l ∈ Nat.primesLE y, 1584 * x / log x * (log l / l) := by
      refine sum_le_sum fun l hl => ?_
      obtain ⟨hly,hl'⟩ := Nat.mem_primesLE.mp hl
      have h := total_occurrences hx hl' ((Nat.cast_le.mpr hly).trans hy) s
        (fun p hp => ⟨(hs p hp).1,(hs p hp).2.1⟩)
      exact (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left h (by norm_num : (0:ℝ) ≤ 3))
        (log_natCast_nonneg l)).trans_eq (by ring)
    _ = 1584 * x / log x * (∑ l ∈ Nat.primesLE y, log l / l) := (mul_sum ..).symm
    _ ≤ 1584 * x / log x * (2 * log y) := mul_le_mul_of_nonneg_left hlog (by positivity)
    _ = _ := by ring

end AC.Tail.Sieve
