module

public import A303656lean.T9
public import A303656lean.DetectionExample

/-! The prime and its square have different deleted orders. A genuine
CRT split modulo 147 exercises the weighted conditional bound. -/

@[expose] public noncomputable section

namespace AC.Small

open Tail Limit Local Precision Finset

theorem old3 : Smooth 0 3 := by
  unfold Smooth
  rw [Nat.Prime.primeFactors (by decide)]
  exact singleton_subset_iff.mpr (primes_iff.mpr ⟨by decide,by decide⟩)

theorem orders7 :
    Rough 0 7 ∧ Rough 0 49 ∧ axis 7 5 = 6 ∧ axis 49 5 = 42 ∧
    Smooth 0 (axis 7 5) ∧ orderTail 0 7 = 1 ∧ orderTail 0 49 = 7 := by
  have h₇ : Nat.Prime 7 := by decide
  have hr : Rough 0 7 := by simp [Rough,h₇.primeFactors]
  have hr' : Rough 0 49 := by
    unfold Rough
    rw [show 49 = 7^2 by decide,Nat.primeFactors_prime_pow (by decide) h₇]
    simp
  have ha : axis 7 5 = 6 := by
    have h := axis_pow h₇ (by decide : 1 ≠ (0:ℕ)) 5
    rw [pow_one] at h
    rw [h,termPeriod,ite_eq_right (by decide : ¬7 ∣ 5)]
    exact (hasOrder_iff.mp (by decide : HasOrder 7 5 6)).2
  have hb : axis 49 5 = 42 := by
    rw [show 49 = 7^2 by decide,axis_pow h₇ (by decide),termPeriod,
      ite_eq_right (by decide : ¬7 ∣ 5)]
    exact (hasOrder_iff.mp (by decide : HasOrder 49 5 42)).2
  have hs : Nat.primeFactors 6 = {2,3} := by
    rw [show 6 = 2*3 by decide,Nat.primeFactors_mul (by decide) (by decide),
      Nat.prime_two.primeFactors,Nat.Prime.primeFactors (by decide : Nat.Prime 3)]
    decide
  have he : Nat.primeFactors 42 = {2,3,7} := by
    rw [show 42 = 6*7 by decide,Nat.primeFactors_mul (by decide) (by decide),hs,h₇.primeFactors]
    decide
  have hv : Nat.factorization 42 7 = 1 := by
    have h₁ := h₇.factorization_pos_of_dvd (by decide : 42 ≠ 0) (by decide)
    have h₂ : ¬2 ≤ Nat.factorization 42 7 := by
      rw [← h₇.pow_dvd_iff_le_factorization (by decide)]
      decide
    omega
  refine ⟨hr,hr',ha,hb,?_,?_,?_⟩
  · rw [ha,Smooth,hs]
    intro p hp
    simp only [mem_insert,mem_singleton] at hp
    rcases hp with rfl|rfl <;> exact primes_iff.mpr ⟨by decide,by decide⟩
  · rw [orderTail,ha,largePart,hs,show ({2,3}:Finset ℕ).filter (fun p => ¬p ≤ 0+5) = ∅ by decide,
      prod_empty]
  rw [orderTail,hb,largePart,he,show ({2,3,7}:Finset ℕ).filter (fun p => ¬p ≤ 0+5) = {7} by decide,
    prod_singleton,hv,pow_one]

theorem sample_tail :
    (∑ d ∈ Nat.divisors 49, Tail.term 0 d) = 393/343 ∧
    orderTail 0 49 = 7 ∧
    (∑ p ∈ ({7} : Finset ℕ), 1/(p:ℝ)) = 1/7 ∧
    Romanoff.weight 49 ≤ Real.exp (2/7) * Romanoff.weight 1 := by
  have hd : Nat.divisors 49 = {1,7,49} := by decide
  have hp : axis 1 5 = 1 := by simp [axis]
  have he : orderTail 0 1 = 1 := by simp [orderTail,hp,largePart]
  obtain ⟨_,_,_,_,_,h₁,h₂⟩ := orders7
  refine ⟨?_,h₂,by simp,?_⟩
  · rw [hd,sum_insert (by decide),sum_insert (by decide),sum_singleton]
    norm_num [Tail.term,h₁,h₂,he]
  have h := weight_drop (by decide : 49 ≠ 0) (by decide : Nat.Prime 7)
  have hv : Nat.factorization 49 7 = 2 :=
    Nat.factorization_pow_self (n := 2) (by decide : Nat.Prime 7)
  rw [hv,show 49 / 7^2 = 1 by decide] at h
  simpa using h

theorem frozen147 :
    (∀ a : ZMod (3:ℕ+).val,
      AC.avg (fun b => (blend 147 3 49 a b)^2) ≤
        2 * (393/343) * (f 3 a.val)^2) ∧
    (∀ z : ZMod (147:ℕ+).val, f 147 z.val =
      blend 147 3 49 (Grid.red (by decide) z) (Grid.red (by decide) z)) ∧
    (∀ a : ZMod 7, AC.avg (fun j : ZMod 42 =>
      bit (Grid.red (by decide : 2 ∣ 42) j = 0) * bit (Grid.red (by decide : 7 ∣ 42) j = a))
      = 1/14) := by
  refine ⟨fun a => finite_local (q := 147) (m := 3) (r := 49) sample_tail.1.le old3
    (by decide) (by decide) a,fun z => mix_eq (by decide) (by decide) (by decide) (by decide) z,?_⟩
  intro a
  rw [crt_atom (by decide : 2 ∣ 42) (by decide : 7 ∣ 42) (by decide)
    (fun i => bit (i=0)) a,avg_quotient _ (Grid.red_surj _) (fun i => bit (i=0)),
    avg_bit,ZMod.card]
  rw [show (univ.filter (fun i : ZMod 2 => i=0)).card = 1 by decide]
  norm_num

end AC.Small
