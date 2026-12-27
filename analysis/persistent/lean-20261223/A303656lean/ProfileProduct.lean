module

public import A303656lean.Profile

/-! Combining coprime moduli combines the factors pointwise. Only
after this combination are the common exponents averaged. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset

theorem factor_one (p : ℕ) (A : ℤ) (x y : ℕ) : factor p 0 A x y = 1 := by
  exact beta1 _

theorem summand_pow {p : ℕ} (hp : p.Prime) (k : ℕ) (A : ℤ) (x y : ℕ) :
    summand (p^k) A x y = factor p k A x y := by
  by_cases hk : k = 0
  · subst k
    rw [factor_one,summand,pow_zero,Nat.primeFactors_one,prod_empty]
  rw [summand,Nat.primeFactors_prime_pow hk hp,prod_singleton,Nat.factorization_pow_self hp]

theorem axis_pow {p : ℕ} (hp : p.Prime) {k : ℕ} (hk : k ≠ 0) (b : ℕ) :
    axis (p^k) b = termPeriod p k b := by
  rw [axis,Nat.primeFactors_prime_pow hk hp,lcm_singleton,Nat.factorization_pow_self hp]
  simp

variable {u v : ℕ}

theorem depth_left (hu : u ≠ 0) (hv : v ≠ 0) (hc : Nat.Coprime u v)
    {p : ℕ} (hp : p ∈ u.primeFactors) :
    (u*v).factorization p = u.factorization p := by
  have hd := hc.of_dvd_left (Nat.dvd_of_mem_primeFactors hp)
  have hn := (Nat.prime_of_mem_primeFactors hp).coprime_iff_not_dvd.mp hd
  rw [Nat.factorization_mul hu hv,add_apply,Nat.factorization_eq_zero_of_not_dvd hn,add_zero]

theorem depth_right (hu : u ≠ 0) (hv : v ≠ 0) (hc : Nat.Coprime u v)
    {p : ℕ} (hp : p ∈ v.primeFactors) :
    (u*v).factorization p = v.factorization p := by
  rw [mul_comm,depth_left hv hu hc.symm hp]

theorem summand_mul (hu : u ≠ 0) (hv : v ≠ 0) (hc : Nat.Coprime u v) (A : ℤ) (x y : ℕ) :
    summand (u*v) A x y = summand u A x y * summand v A x y := by
  rw [summand,Nat.primeFactors_mul hu hv,prod_union hc.disjoint_primeFactors]
  exact congrArg₂ (· * ·)
    (prod_congr rfl (fun _ hp => by rw [depth_left hu hv hc hp]))
    (prod_congr rfl (fun _ hp => by rw [depth_right hu hv hc hp]))

theorem axis_mul (hu : u ≠ 0) (hv : v ≠ 0) (hc : Nat.Coprime u v) (b : ℕ) :
    axis (u*v) b = Nat.lcm (axis u b) (axis v b) := by
  rw [axis,Nat.primeFactors_mul hu hv,lcm_union]
  exact congrArg₂ Nat.lcm
    (lcm_congr rfl (fun _ hp => by rw [depth_left hu hv hc hp]))
    (lcm_congr rfl (fun _ hp => by rw [depth_right hu hv hc hp]))

theorem factor_two (k : ℕ) (A : ℤ) (x y : ℕ) :
    factor 2 k A x y = beta ((A:ZMod (2^k)) - 3^x - 5^y) := by
  simp only [factor,term,ite_eq_right (by decide : ¬2 ∣ 3),ite_eq_right (by decide : ¬2 ∣ 5),
    Nat.cast_ofNat]

theorem factor_three (k : ℕ) (A : ℤ) (x y : ℕ) :
    factor 3 k A x y = beta ((A:ZMod (3^k)) - 5^y) := by
  simp only [factor,term,ite_eq_left (dvd_refl 3),ite_eq_right (by decide : ¬3 ∣ 5),
    Nat.cast_ofNat,sub_zero]

theorem factor_inert (p : IP) (k : ℕ) (A : ℤ) (x y : ℕ) :
    factor p.val k A x y = beta ((A:ZMod (p.val^k)) - 3^x - 5^y) := by
  have h := p.ge_seven
  have h₃ : ¬ p.val ∣ 3 := fun e => by have := Nat.le_of_dvd (by decide) e; omega
  have h₅ : ¬ p.val ∣ 5 := fun e => by have := Nat.le_of_dvd (by decide) e; omega
  simp only [factor,term,ite_eq_right h₃,ite_eq_right h₅,Nat.cast_ofNat]

end AC.Local
