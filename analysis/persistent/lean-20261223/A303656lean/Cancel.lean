module

public import A303656lean.Stair

/-! The three independent divisor cancellations in ENERGY (E2). -/

@[expose] public noncomputable section

namespace AC

open Finset

def upto (M : ℕ) := Icc 1 M

theorem mem_upto {a M : ℕ} : a ∈ upto M ↔ 0 < a ∧ a ≤ M := mem_Icc

theorem win_dvd {n M : ℕ} (hn : 0 < n) (hM : n ≤ M) :
    (upto M).filter (· ∣ n) = n.divisors := by
  ext i
  rw [mem_filter,mem_upto,Nat.mem_divisors]
  exact ⟨fun h => ⟨h.2,hn.ne'⟩,fun h => ⟨⟨Nat.pos_of_dvd_of_pos h.1 hn,
    (Nat.le_of_dvd hn h.1).trans hM⟩,h.1⟩⟩

theorem win_sum {n M : ℕ} (hn : 0 < n) (hM : n ≤ M) (f : ℕ → ℝ) :
    (∑ i ∈ upto M, if i ∣ n then f i else 0) = ∑ i ∈ n.divisors, f i := by
  rw [← sum_filter, win_dvd hn hM]

theorem cancel_axis {u M : ℕ} (hu : 0 < u) (hm : u ≤ M) (d : ℕ) :
    (∑ a ∈ upto M, if a*d ∣ u then mu a else 0) = if d = u then 1 else 0 := by
  by_cases hd : d ∣ u
  · have hp := Nat.pos_of_dvd_of_pos hd hu
    have hq := Nat.div_pos (Nat.le_of_dvd hu hd) hp
    have h (a : ℕ) : a*d ∣ u ↔ a ∣ u/d := by rw [Nat.dvd_div_iff_mul_dvd hd,mul_comm]
    have he : u/d = 1 ↔ d = u := by rw [Nat.div_eq_iff_eq_mul_left hp hd,one_mul,eq_comm]
    simp_rw [h]
    rw [win_sum hq ((Nat.div_le_self ..).trans hm),mu_sum hq]
    simp only [he]
  · have h (a : ℕ) : ¬a*d ∣ u := fun ha => hd (dvd_of_mul_left_dvd ha)
    simp [h,show d ≠ u from fun e => hd (dvd_of_eq e)]

def deltaProd (n : ℕ) := ∏ p ∈ n.primeFactors, schedC p

def away (m q : ℕ) : ℝ := if q ∈ m.primeFactors then 0 else schedC q

theorem away_prod {n m : ℕ} (hn : n ≠ 0) (hm : m ≠ 0) :
    (∏ p ∈ n.primeFactors, away m p) = if n.Coprime m then deltaProd n else 0 := by
  by_cases h : n.Coprime m
  · rw [ite_eq_left h,deltaProd]
    exact prod_congr rfl fun _ hp => ite_eq_right (disjoint_left.mp h.disjoint_primeFactors hp)
  · obtain ⟨p,hp,hp'⟩ := not_disjoint_iff.mp (mt (Nat.disjoint_primeFactors hn hm).mp h)
    rw [ite_eq_right h]
    exact prod_eq_zero hp (ite_eq_left hp')

theorem inv_I (n : ℕ) : 1 / I n = ∏ p ∈ n.primeFactors, (1-schedC p) := by
  simp [I,infl,one_div,prod_inv_distrib]

theorem weighted_mu_sum {n m : ℕ} (hn : n ≠ 0) (hm : m ≠ 0) :
    (∑ f ∈ n.divisors, if f.Coprime m then mu f * deltaProd f else 0) =
      ∏ p ∈ n.primeFactors \ m.primeFactors, (1-schedC p) := by
  let g := ArithmeticFunction.prodPrimeFactors (away m)
  have hg : g.IsMultiplicative := ArithmeticFunction.IsMultiplicative.prodPrimeFactors _
  have e (p : ℕ) (hp : p ∈ n.primeFactors) : g p = away m p := by
    have h := (Nat.mem_primeFactors.mp hp).1
    simp only [g,ArithmeticFunction.prodPrimeFactors_apply h.ne_zero,h.primeFactors,prod_singleton]
  calc
    _ = ∑ f ∈ n.divisors, mu f * g f := by
      apply sum_congr rfl
      intro f hf
      rw [show g f = _ from ArithmeticFunction.prodPrimeFactors_apply
        (f := away m) (Nat.pos_of_mem_divisors hf).ne',away_prod (Nat.pos_of_mem_divisors hf).ne' hm]
      split <;> simp
    _ = ∏ p ∈ n.primeFactors, (1 - g p) := (hg.prodPrimeFactors_one_sub g hn).symm
    _ = _ := by
      rw [show n.primeFactors \ m.primeFactors = n.primeFactors.filter
        (fun p => p ∉ m.primeFactors) by ext; simp,prod_filter]
      apply prod_congr rfl
      intro p hp
      rw [e p hp,away]
      by_cases he : p ∈ m.primeFactors <;> simp [he]

theorem cancel_shared {r m M : ℕ} (hr : 0 < r) (hM : r ≤ M)
    (hm : 0 < m) (hs : m.primeFactors ⊆ r.primeFactors) :
    (1 / I m) * (∑ f ∈ upto M,
      if f ∣ r then (if f.Coprime m then mu f * deltaProd f else 0) else 0) = 1 / I r := by
  rw [win_sum hr hM (fun f => if f.Coprime m then mu f * deltaProd f else 0),
    weighted_mu_sum hr.ne' hm.ne', inv_I, inv_I, mul_comm,prod_sdiff hs]

end AC
