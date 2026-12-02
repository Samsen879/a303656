import Std

namespace D13StockSplit

/-- The exact prime-factor interface needed to exclude the isolated top block. -/
def PrimeBlock (p : Nat) : Prop :=
  1 < p ∧ ∀ c, c ∣ p → c = 1 ∨ c = p

theorem coprime_of_below_prime_block {e p : Nat}
    (hp : PrimeBlock p) (he : 0 < e) (hBelow : e < p) : e.Coprime p := by
  show e.gcd p = 1
  rcases hp.2 (e.gcd p) (Nat.gcd_dvd_right e p) with h | h
  · exact h
  · have hLe := Nat.le_of_dvd he (Nat.gcd_dvd_left e p)
    omega

/-- Exact complement support for any divisor of the three-block product. -/
theorem stock_support_iff {e N top known stock : Nat}
    (hN : N = (top*known)*stock) (hBlocks : (top*known).Coprime stock)
    (he : e ∣ N) :
    e.gcd stock = e ↔ e.Coprime top ∧ e.Coprime known := by
  constructor
  · intro h
    exact Nat.coprime_mul_iff_right.mp
      (hBlocks.symm.coprime_dvd_left (Nat.gcd_eq_left_iff_dvd.mp h))
  · intro h
    apply Nat.gcd_eq_left
    apply (Nat.coprime_mul_iff_right.mpr h).dvd_of_dvd_mul_left
    rwa [←hN]

/-- Restore the mandatory factor exactly after removing the p2 block as well. -/
theorem stock_gcd_after_forced {F p2 rest stock u : Nat}
    (hStock : stock = F*(p2*rest)) :
    (F*u).gcd stock = F * u.gcd (p2*rest) := by
  rw [hStock, Nat.gcd_mul_left]

/-- At a p2-free quotient, membership in the reduced stock is equivalent
to exact support in the original stock. -/
theorem reduced_support_iff {F p2 rest stock u : Nat}
    (hF : 0 < F) (hStock : stock = F*(p2*rest)) (hp2 : u.Coprime p2) :
    (F*u).gcd stock = F*u ↔ u ∣ rest := by
  rw [stock_gcd_after_forced hStock, Nat.gcd_mul_right_right_of_gcd_eq_one hp2]
  constructor
  · intro h
    exact Nat.gcd_eq_left_iff_dvd.mp (Nat.eq_of_mul_eq_mul_left hF h)
  · intro h
    rw [Nat.gcd_eq_left h]

end D13StockSplit
