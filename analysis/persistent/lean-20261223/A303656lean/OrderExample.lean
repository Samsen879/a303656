module

public import A303656lean.OrderMoment
public import A303656lean.PSExample

/-! Finite smooth-order tests including the prime 2, both order ranges,
an excluded prime 5 and a prime power strictly above the sieve limit. -/

@[expose] public noncomputable section

namespace AC.Small

open Tail Tail.Sieve Local Real Finset

def at17 (p : ℕ) : ℕ :=
  if p = 2 then 1 else if p = 3 then 2 else if p = 7 then 6 else if p = 11 then 5
  else if p = 13 then 4 else 16

theorem table17 {p : ℕ} (h : p ∈ Nat.primesLE 17) (hn : ¬ p ∣ 5) :
    axis p 5 = at17 p := by
  have ht : ∀ p ∈ Nat.primesLE 17, ¬p ∣ 5 → HasOrder p 5 (at17 p) := by decide +kernel
  rw [axis_prime (Nat.mem_primesLE.mp h).2 hn]
  exact (hasOrder_iff.mp (ht p h hn)).2

theorem ps17 : psPrimes 17 2 = {2,3,13,17} := by
  have ht : ((Nat.primesLE 17).filter fun p => ¬p ∣ 5 ∧
    ∀ l ∈ (at17 p).primeFactors, l ≤ 2) = {2,3,13,17} := by decide +kernel
  rw [← ht]
  ext p
  rw [mem_ps_real (by norm_num),mem_filter]
  have h₀ : p ∈ Nat.primesLE 17 ↔ p.Prime ∧ (p:ℝ) ≤ 17 := by
    rw [Nat.mem_primesLE,and_comm]
    norm_cast
  constructor
  · rintro ⟨hp,hx,hn,h⟩
    have he := h₀.mpr ⟨hp,hx⟩
    rw [table17 he hn] at h
    exact ⟨he,hn,fun l hl => by exact_mod_cast h l hl⟩
  rintro ⟨he,hn,h⟩
  refine ⟨(h₀.mp he).1,(h₀.mp he).2,hn,?_⟩
  rw [table17 he hn]
  exact fun l hl => by exact_mod_cast h l hl

theorem power17 :
    height 17 2 = 2 ∧ occurrences 17 2 17 = 2 ∧
    Nat.factorization 16 2 = 4 ∧ (↑(Nat.factorization 16 2):ℝ) ≤ 3 * occurrences 17 2 17 ∧
    ∑ p ∈ psPrimes 17 2, occurrences 17 2 p ≤ 528 * 17 / log 17 / 2 := by
  have hs : (2:ℝ) ≤ √17 := (le_sqrt (by norm_num) (by norm_num)).mpr (by norm_num)
  have he : ⌊√(17:ℝ)⌋₊ = 4 := by
    apply Nat.floor_eq_iff (sqrt_nonneg _)|>.mpr
    exact ⟨(le_sqrt (by positivity) (by norm_num)).mpr (by norm_num),
      (sqrt_lt (by norm_num) (by positivity)).mpr (by norm_num)⟩
  have hh : height 17 2 = 2 := by rw [height,he]; decide
  refine ⟨hh,?_,?_,valuation_charge Nat.prime_two (by simpa using hs)
    (by decide) (by norm_num) (by decide),?_⟩
  · rw [occurrences,hh,show range 2 = {0,1} by decide]
    norm_num [bit]
    exact_mod_cast (by decide : (({0,1} : Finset ℕ).filter fun x => 2^(x+1) ∣ 16).card = 2)
  · exact Nat.factorization_pow_self (n := 4) Nat.prime_two
  have h := total_occurrences (by norm_num : (1:ℝ) < 17) Nat.prime_two
    (by simpa using hs) (psPrimes 17 2) (by
      intro p hp
      obtain ⟨h,h',_⟩ := (mem_ps_real (by norm_num)).mp hp
      exact ⟨h,h'⟩)
  simpa using h

theorem log17 :
    (∑ p ∈ psPrimes 17 2, log (axis p 5)) = 7 * log 2 ∧
    (∑ p ∈ psPrimes 17 2, log (axis p 5)) ≤ 3168 * 17 / log 17 * log 2 ∧
    (4:ℝ) ≤ 12800 * 17 * log 2 / (log 17)^2 := by
  have hv (p : ℕ) (hp : p ∈ psPrimes 17 2) : axis p 5 = at17 p := by
    obtain ⟨pr,h,hn,_⟩ := (mem_ps_real (by norm_num)).mp hp
    exact table17 (Nat.mem_primesLE.mpr ⟨by exact_mod_cast h,pr⟩) hn
  rw [sum_congr rfl (fun p hp => congrArg (fun n : ℕ => log n) (hv p hp)),ps17]
  have hw : ∀ p ∈ ({2,3,13,17}:Finset ℕ), p.Prime ∧ p ≤ 17 ∧ 0 < at17 p ∧
      at17 p ∣ p-1 ∧ ∀ l ∈ (at17 p).primeFactors, l ≤ 2 := by decide +kernel
  have hm := log_moment (by norm_num : (1:ℝ) < 17) (y := 2)
    (by rw [le_sqrt (by positivity) (by norm_num)]; norm_num)
    (by decide) {2,3,13,17} at17 (fun p hp =>
      ⟨(hw p hp).1,by exact_mod_cast (hw p hp).2.1,(hw p hp).2.2⟩)
  refine ⟨?_,by simpa using hm,?_⟩
  · norm_num [at17]
    rw [show (4:ℝ) = 2^2 by norm_num,show (16:ℝ) = 2^4 by norm_num,log_pow,log_pow]
    norm_num
    ring
  have hh := weak_count (by norm_num : (2:ℝ) ≤ 2) (by norm_num : (2:ℝ) ≤ 17)
  rw [ps17,show ({2,3,13,17}:Finset ℕ).card = 4 by decide] at hh
  simpa using hh

theorem cut17 :
    orderCut 17 = 2 ∧
    ((psPrimes 17 2).filter fun p => axis p 5 ≤ orderCut 17) = {2,3} ∧
    (2:ℝ)*(log 17)^2 ≤ 96*17*log 2 ∧
    ((psPrimes 17 2).filter fun p => ¬axis p 5 ≤ orderCut 17) = {13,17} ∧
    (2:ℝ)*(log 17)^2 ≤ 12672*17*log 2 := by
  have hz : orderCut 17 = 2 := by
    have h : ((17:ℝ)^(1/4:ℝ))^4 = 17 := by
      rw [← rpow_mul_natCast (by norm_num : (0:ℝ) ≤ 17)]
      norm_num
    apply (Nat.floor_eq_iff (by positivity : (0:ℝ) ≤ 17^(1/4:ℝ))).mpr
    constructor
    · apply le_of_pow_le_pow_left₀ (by decide : 4 ≠ 0) (by positivity)
      rw [h]
      norm_num
    apply lt_of_pow_lt_pow_left₀ 4 (by positivity)
    rw [h]
    norm_num
  have hv (p : ℕ) (hp : p ∈ psPrimes 17 2) : axis p 5 = at17 p := by
    obtain ⟨pr,h,hn,_⟩ := (mem_ps_real (by norm_num)).mp hp
    exact table17 (Nat.mem_primesLE.mpr ⟨by exact_mod_cast h,pr⟩) hn
  have h₁ : ((psPrimes 17 2).filter fun p => axis p 5 ≤ orderCut 17) = {2,3} := by
    rw [hz,filter_congr (q := fun p => at17 p ≤ 2) (fun p hp => by rw [hv p hp]),ps17]
    decide
  have h₂ : ((psPrimes 17 2).filter fun p => ¬axis p 5 ≤ orderCut 17) = {13,17} := by
    rw [hz,filter_congr (q := fun p => ¬at17 p ≤ 2) (fun p hp => by rw [hv p hp]),ps17]
    decide
  have ha := small_charge (by norm_num : (1:ℝ) < 17) (by norm_num : (2:ℝ) ≤ 2)
    ((psPrimes 17 2).filter fun p => axis p 5 ≤ orderCut 17) (fun _ h => mem_filter.mp h)
  have hb := large_charge (by norm_num : (1:ℝ) < 17) (by norm_num : (2:ℝ) ≤ 2)
    (by rw [le_sqrt (by norm_num) (by norm_num)]; norm_num)
    ((psPrimes 17 2).filter fun p => ¬axis p 5 ≤ orderCut 17)
    (fun _ h => ⟨(mem_filter.mp h).1,lt_of_not_ge (mem_filter.mp h).2⟩)
  rw [h₁,show ({2,3}:Finset ℕ).card = 2 by decide] at ha
  rw [h₂,show ({13,17}:Finset ℕ).card = 2 by decide] at hb
  exact ⟨hz,h₁,by simpa using ha,h₂,by simpa using hb⟩

end AC.Small
