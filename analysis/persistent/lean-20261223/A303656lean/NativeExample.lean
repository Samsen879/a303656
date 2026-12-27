module

public import A303656lean.CycloCounts
public import A303656lean.CellExample

/-! The joint gcd for (9,9) contains 7 and 19. Only 19 has the exact orders. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset Grid

theorem dividing9 : dividing 3 9 9 = both := by
  ext p
  constructor
  · intro h
    have hd := ((mem_inertFactors (jointGcd_pos (by decide : 0 < 9) 9).ne').mp h).2
    rw [show jointGcd 9 9 = 2^3 * 7 * 19 by decide] at hd
    rcases p.prime.dvd_mul.mp hd with hd|hd
    · rcases p.prime.dvd_mul.mp hd with hd|hd
      · have := Nat.le_of_dvd (by decide : 0 < 2) (p.prime.dvd_of_dvd_pow hd)
        have := p.ge_seven
        omega
      · have he : p = p7 := Subtype.ext ((Nat.prime_dvd_prime_iff_eq p.prime (by decide)).mp hd)
        exact mem_insert.mpr (Or.inl he)
    · have he : p = p19 := Subtype.ext ((Nat.prime_dvd_prime_iff_eq p.prime (by decide)).mp hd)
      exact mem_insert.mpr (Or.inr (mem_singleton.mpr he))
  · intro hp
    rw [mem_dividing (by decide)]
    rcases mem_insert.mp hp with h|h
    · subst p
      rw [periods7.1,periods7.2]
      decide
    · obtain rfl := mem_singleton.mp h
      rw [periods19.1,periods19.2]
      decide

theorem exact9 : exactOrders 3 9 9 = {p19} := by
  ext p
  rw [exactOrders,dividing9,mem_filter,mem_singleton]
  constructor
  · rintro ⟨hp,he,_⟩
    rcases mem_insert.mp hp with h|h
    · subst p
      rw [periods7.1] at he
      contradiction
    · exact mem_singleton.mp h
  · rintro rfl
    exact ⟨by simp [both],periods19⟩

theorem inversion9 :
    jointGcd 9 9 = 1064 ∧ Wcount 3 9 9 = 2 ∧
    E1 3 square9 = 1 ∧ cycloCell 3 9 9 = {p19} ∧
    (∑ a ∈ Nat.divisors 9, ∑ b ∈ Nat.divisors 9, mu (9/a) * mu (9/b) * Wcount 3 a b) = 1 := by
  have e : E1 3 square9 = 1 := by
    rw [E1_eq,native_eq_orders]
    change countOrders 3 9 9 = 1
    rw [countOrders,exact9,card_singleton,Nat.cast_one]
  refine ⟨by decide,?_,e,?_,e⟩
  · simp [Wcount,dividing9,both,ne719]
  · rw [cycloCell_eq 3 (by decide),exact9]

end AC.Small
