import NativeFactorRoute

namespace D13FactorRoute

open RouteKernel PrimewiseOrder

private theorem five_prime : IsPrime 5 :=
  checkPrime_iff _ |>.mp (by decide +kernel)

private theorem prime_divisor_125 {p : Nat} (hp : IsPrime p) (hd : p∣125) : p=5 := by
  change p∣(5*5)*5 at hd
  have hd5 : p∣5 := by
    rcases prime_divides_mul hp hd with h | h
    · rcases prime_divides_mul hp h with h | h <;> exact h
    · exact h
  exact prime_divisor_eq five_prime hp.1 hd5

/-- Equality at the cube cutoff admits three occurrences of the same prime. -/
theorem cube_boundary_mutation :
    LargePrimeFactors 125 5 ∧
    ¬ (IsPrime 125 ∨ ∃ p q, IsPrime p ∧ IsPrime q ∧ 125=p*q) := by
  refine ⟨?_,?_⟩
  · intro p hp hd
    rw [prime_divisor_125 hp hd]
    exact Nat.le_refl _
  · rintro (h | ⟨p,q,hp,hq,he⟩)
    · exact h.2 5 (by decide) (by decide) (by decide)
    · have hp5 := prime_divisor_125 hp ⟨q,he⟩
      have hq5 := prime_divisor_125 hq ⟨p,he.trans (Nat.mul_comm _ _)⟩
      rw [hp5,hq5] at he
      contradiction

/-- Product route uses gcd, even when each prime has its own full residue. -/
theorem gcd_not_lcm_control :
    pairEntry 10 (30,6) (31,10) ∈ pairRoutes 10 [(30,6),(31,10)] ∧
    (pairEntry 10 (30,6) (31,10)).floor = 143 ∧
    (13*11)%(Nat.gcd 6 10) = 1%(Nat.gcd 6 10) ∧
    (13*11)%(Nat.lcm 6 10) ≠ 1%(Nat.lcm 6 10) := by
  decide +kernel

theorem repeated_block_control :
    pairEntry 10 (30,10) (30,10) ∈ pairRoutes 10 [(30,10)] ∧
    (pairEntry 10 (30,10) (30,10)).edge = [30,30] ∧
    (pairEntry 10 (30,10) (30,10)).floor = 11*11 := by
  decide +kernel

end D13FactorRoute
