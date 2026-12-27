module

public import A303656lean.SievePrimes

/-! Test the Selberg upper bound on all of 1 + 4j for j < 13. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Real Tail.Sieve
open scoped ArithmeticFunction.Moebius

theorem diagonal35 :
    (∑ d ∈ Nat.divisors 3, ∑ e ∈ Nat.divisors 5,
      (μ (3/d):ℝ)*(μ (5/e):ℝ)*d.gcd e) = 0 ∧
    (∑ d ∈ Nat.divisors 3, ∑ e ∈ Nat.divisors 3,
      (μ (3/d):ℝ)*(μ (3/e):ℝ)*d.gcd e) = 2 := by
  rw [ramanujan_inner (by decide) (by decide),ramanujan_inner (by decide) (by decide),
    bit_of rfl,bit_not_of (by decide : 3 ≠ 5),show Nat.totient 3 = 2 by decide]
  norm_num

theorem discrepancy15 :
    ((range 13).filter fun j => 15 ∣ progression 4 j) = {11} ∧
    |(∑ j ∈ range 13, bit (15 ∣ progression 4 j)) - 13/15| = 2/15 ∧
    |(∑ j ∈ range 13, bit (15 ∣ progression 4 j)) - 13/15| ≤ 1 := by
  have he : ((range 13).filter fun j => 15 ∣ progression 4 j) = {11} := by decide
  have hn : (∑ j ∈ range 13, bit (15 ∣ progression 4 j)) =
      ((((range 13).filter fun j => 15 ∣ progression 4 j)).card:ℝ) := by
    rw [← sum_boole]
    exact sum_congr rfl fun j _ => by by_cases hj : 15 ∣ progression 4 j <;> simp [hj]
  refine ⟨he,by rw [hn,he]; norm_num,?_⟩
  exact_mod_cast discrepancy (by decide : 0 < 15) (by decide : Nat.Coprime 4 15) 13

theorem sieve13 :
    levels 2 6 = {1,3,5} ∧ normalizer (levels 2 6) = 23/15 ∧
    log 7 ≤ 8 * (23/15) ∧
    ((range 13).filter fun j => 6 < progression 4 j ∧ (progression 4 j).Prime) =
      {3,4,7,9,10} ∧ 5 * normalizer (levels 2 6)^2 ≤ 13 * (23/15) + 6^4 := by
  have hl : levels 2 6 = {1,3,5} := by decide +kernel
  have hn : normalizer (levels 2 6) = 23/15 := by rw [hl]; norm_num [normalizer]
  have hh := levels_bound Nat.prime_two 6
  rw [hn] at hh
  norm_num at hh
  refine ⟨hl,hn,by linarith,by decide,?_⟩
  have h := sift_bound (levels 2 6) (admissible Nat.prime_two 6 2)
    (N := 13) {3,4,7,9,10} (by decide)
  rw [hn]
  rw [hn,show ({3,4,7,9,10} : Finset ℕ).card = 5 by decide] at h
  exact_mod_cast h

theorem bt4 :
    ((Nat.primesLE 49).filter fun n => 4 ∣ n-1) = {5,13,17,29,37,41} ∧
    (6:ℝ) ≤ 264 * 49 / 4 / log 49 := by
  refine ⟨by decide +kernel,?_⟩
  have h : ∀ n ∈ ({5,13,17,29,37,41} : Finset ℕ), n.Prime ∧ n ≤ 49 ∧ 2^2 ∣ n-1 := by decide
  have hw := prime_progression (by norm_num : (1:ℝ) < 49) Nat.prime_two 2
    (by rw [le_sqrt (by positivity) (by norm_num)]; norm_num) {5,13,17,29,37,41}
    (fun n hn => ⟨(h n hn).1,by exact_mod_cast (h n hn).2.1,(h n hn).2.2⟩)
  norm_num at hw ⊢
  exact hw

end AC.Small
