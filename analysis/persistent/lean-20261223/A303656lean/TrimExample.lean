module

public import A303656lean.Trim
public import A303656lean.SmallPrimes

@[expose] public noncomputable section

namespace AC.Small

open Local Finset

theorem inertMod_pow (p : IP) (k : ℕ) : InertMod (p.val^k) := by
  refine ⟨pow_ne_zero k p.prime.ne_zero,fun q hq => ?_⟩
  by_cases hk : k = 0
  · subst k
    simp at hq
  rw [Nat.primeFactors_prime_pow hk p.prime,mem_singleton] at hq
  exact hq.symm ▸ p.property

theorem depths :
    (InertMod 1 ∧ periodM 1 = 1 ∧ depthM 1 = 0) ∧
    (InertMod 49 ∧ periodM 49 = 21 ∧ depthM 49 = 1) ∧
    (InertMod 19 ∧ periodM 19 = 9 ∧ depthM 19 = 2) := by
  have h₁ : periodM 1 = 1 := (hasOrder_iff.mp (by decide : HasOrder 1 25 1)).2
  have h₄₉ : periodM 49 = 21 := (hasOrder_iff.mp (by decide : HasOrder 49 25 21)).2
  have h₁₉ : periodM 19 = 9 := periods19.2
  refine ⟨⟨by simp [InertMod],h₁,by simp [depthM,h₁]⟩,
    ⟨inertMod_pow p7 2,h₄₉,?_⟩,⟨inertMod_pow p19 1,h₁₉,?_⟩⟩
  · rw [depthM,h₄₉]
    have e (i : ℕ) := (by decide : Nat.Prime 3).pow_dvd_iff_le_factorization
      (k := i) (by decide : 21 ≠ 0)
    have hl := (e 1).mp (by decide)
    have hu := mt (e 2).mpr (by decide)
    omega
  · rw [depthM,h₁₉,show 9 = 3^2 by decide,Nat.factorization_pow_self (by decide)]

theorem trim_both (A : ℤ) :
    f (2^6 * 3^5 * 19) A = f (2^3 * 3^3 * 19) A ∧
    (0 < f (2^6 * 3^5 * 19) A ↔ 0 < f (2^3 * 3^2 * 19) A) := by
  have hm := depths.2.2.1
  have hd := depths.2.2.2.2
  have h := L2_truncate hm 6 5 A
  have e := L2_truncate_pos hm 6 5 A
  rw [hd] at h e
  exact ⟨h,e⟩

theorem trim_power (A : ℤ) :
    f (2^4 * 3^4 * 49) A = f (2^3 * 3^2 * 49) A := by
  have h := L2_truncate depths.2.1.1 4 4 A
  rw [depths.2.1.2.2] at h
  exact h

theorem trim_empty (A : ℤ) :
    f (2^5 * 3^3 * 1) A = f 24 A ∧
    (0 < f (2^5 * 3^3 * 1) A ↔ 0 < f 8 A) := by
  have h := L2_truncate depths.1.1 5 3 A
  have e := L2_truncate_pos depths.1.1 5 3 A
  rw [depths.1.2.2] at h e
  exact ⟨h,e⟩

theorem trim_witness : 0 < f (2^6 * 3^5 * 19) 2 := by
  apply (trim_both 2).2.mpr
  apply (f_pos_summand ..).mpr
  refine ⟨0,0,?_⟩
  rw [split_summand depths.2.2.1,factor_two,factor_three,
    show 19 = 19^1 by decide,summand_pow (by decide)]
  refine mul_pos (mul_pos ?_ ?_) ?_
  · rw [show ((2:ℤ) : ZMod (2^3)) - 3^0 - 5^0 = 0 by decide]
    exact beta_zero_residue
  · have h := beta_unit (p := 3) (a := 1) (by decide) (by decide) 2
    rwa [show ((2:ℤ) : ZMod (3^2)) - 5^0 = ((1:ℤ) : ZMod (3^2)) by decide]
  · have : Fact (Nat.Prime 19) := ⟨by decide⟩
    exact beta_prime (p := 19) _

end AC.Small
