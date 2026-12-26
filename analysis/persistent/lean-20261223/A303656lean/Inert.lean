module

public import A303656lean.Trace
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.GroupTheory.OrderOfElement

/-! Periods of the two exponential sequences on one parity class. -/

@[expose] public section

namespace AC

open Finset

def Inert (n : ℕ) : Prop := n.Prime ∧ 3 < n ∧ n % 4 = 3
instance (n : ℕ) : Decidable (Inert n) := by unfold Inert; infer_instance

abbrev IP := {n : ℕ // Inert n}
abbrev Parity := Fin 2 × Fin 2

/-- Exponents a and b index the specified parity class. -/
def value (n : ℕ) (c : Parity) (a b : ℕ) : ZMod n :=
  3 ^ c.1.val * 9 ^ a + 5 ^ c.2.val * 25 ^ b

theorem value_exp (n : ℕ) (c : Parity) (a b : ℕ) :
    value n c a b = 3 ^ (c.1.val + 2 * a) + 5 ^ (c.2.val + 2 * b) := by
  rw [value, pow_add, pow_add, pow_mul, pow_mul]
  norm_num

namespace IP

variable (p : IP)

theorem prime : p.val.Prime := p.property.1
instance factPrime : Fact (p.val.Prime) := ⟨p.prime⟩

theorem mod4 : p.val % 4 = 3 := p.property.2.2

theorem ge_seven : 7 ≤ p.val := by
  have := p.property.2.1
  have := p.mod4
  omega

theorem half_odd : Odd ((p.val - 1) / 2) := by
  rw [Nat.odd_iff]
  have := p.mod4
  omega

theorem two_half : 2 * ((p.val - 1) / 2) = p.val - 1 := by
  have := p.mod4
  omega

theorem v2 : (p.val - 1).factorization 2 = 1 := by
  have := p.mod4
  have hp : p.val - 1 ≠ 0 := by omega
  have h1 := Nat.prime_two.factorization_pos_of_dvd hp (by omega)
  have h2 : ¬ 2 ≤ (p.val - 1).factorization 2 := by
    rw [← Nat.prime_two.pow_dvd_iff_le_factorization hp]
    norm_num
    omega
  omega

theorem base_ne_zero {m : ℕ} (h : 0 < m) (hm : m < p.val) : (m : ZMod p.val) ≠ 0 :=
  fun e => (Nat.not_dvd_of_pos_of_lt h hm) ((ZMod.natCast_eq_zero_iff ..).mp e)

theorem three_ne : (3 : ZMod p.val) ≠ 0 := by
  simpa using p.base_ne_zero (m := 3) (by decide) (by have := p.ge_seven; omega)

theorem five_ne : (5 : ZMod p.val) ≠ 0 := by
  simpa using p.base_ne_zero (m := 5) (by decide) (by have := p.ge_seven; omega)

theorem fermat {x : ZMod p.val} (hx : x ≠ 0) : x ^ (p.val - 1) = 1 := by
  have h := pow_card_eq_one (x := Units.mk0 x hx)
  rw [Fintype.card_units, ZMod.card] at h
  exact congrArg (fun y : (ZMod p.val)ˣ => (y : ZMod p.val)) h

theorem square_dvd {x : ZMod p.val} (hx : x ≠ 0) :
    orderOf (x ^ 2) ∣ (p.val - 1) / 2 := by
  rw [orderOf_dvd_iff_pow_eq_one, ← pow_mul, p.two_half]
  exact p.fermat hx

theorem square_oddpart {x : ZMod p.val} (hx : x ≠ 0) :
    orderOf (x ^ 2) = ordCompl[2] (orderOf x) := by
  have hd := orderOf_dvd_iff_pow_eq_one.mpr (p.fermat hx)
  have hp : p.val - 1 ≠ 0 := by have := p.ge_seven; omega
  have hn := Nat.pos_of_dvd_of_pos hd (Nat.pos_of_ne_zero hp)
  have hf := (Nat.factorization_le_iff_dvd hn.ne' hp).mpr hd 2
  rw [p.v2] at hf
  rw [orderOf_pow' _ (by decide)]
  by_cases he : 2 ∣ orderOf x
  · have hl := Nat.prime_two.factorization_pos_of_dvd hn.ne' he
    rw [Nat.gcd_eq_right he, show (orderOf x).factorization 2 = 1 by omega, pow_one]
  · have ho : Odd (orderOf x) := Nat.odd_iff.mpr (by omega)
    rw [(Nat.coprime_two_right.mpr ho).gcd_eq_one, Nat.factorization_eq_zero_of_not_dvd he,
      pow_zero]

noncomputable def h := orderOf (9 : ZMod p.val)
noncomputable def g := orderOf (25 : ZMod p.val)

theorem h_dvd : p.h ∣ (p.val - 1) / 2 := by
  rw [h, show (9 : ZMod p.val) = 3 ^ 2 by norm_num]
  exact p.square_dvd p.three_ne

theorem g_dvd : p.g ∣ (p.val - 1) / 2 := by
  rw [g, show (25 : ZMod p.val) = 5 ^ 2 by norm_num]
  exact p.square_dvd p.five_ne

theorem h_odd : Odd p.h := p.half_odd.of_dvd_nat p.h_dvd
theorem g_odd : Odd p.g := p.half_odd.of_dvd_nat p.g_dvd
theorem h_pos : 0 < p.h := Nat.pos_of_dvd_of_pos p.h_dvd (by have := p.ge_seven; omega)
theorem g_pos : 0 < p.g := Nat.pos_of_dvd_of_pos p.g_dvd (by have := p.ge_seven; omega)

theorem periods :
    p.h = ordCompl[2] (orderOf (3 : ZMod p.val)) ∧
    p.g = ordCompl[2] (orderOf (5 : ZMod p.val)) ∧
    Odd p.h ∧ Odd p.g ∧ p.h ∣ (p.val - 1) / 2 ∧ p.g ∣ (p.val - 1) / 2 := by
  refine ⟨?_, ?_, p.h_odd, p.g_odd, p.h_dvd, p.g_dvd⟩
  · rw [h, show (9 : ZMod p.val) = 3 ^ 2 by norm_num]
    exact p.square_oddpart p.three_ne
  · rw [g, show (25 : ZMod p.val) = 5 ^ 2 by norm_num]
    exact p.square_oddpart p.five_ne

noncomputable def grid : Grid := ⟨p.h, p.g, p.h_pos, p.g_pos⟩

theorem h_ne_one : p.h ≠ 1 := by
  intro he
  have he' : (9 : ZMod p.val) = 1 := orderOf_eq_one_iff.mp he
  have hz : ((8 : ℕ) : ZMod p.val) = 0 := by
    rw [show ((8 : ℕ) : ZMod p.val) = 9 - 1 by norm_num, he', sub_self]
  have hd : p.val ∣ 2 ^ 3 := (ZMod.natCast_eq_zero_iff 8 _).mp hz
  exact (Nat.not_dvd_of_pos_of_lt (by decide : 0 < 2)
    (by have := p.ge_seven; omega : 2 < p.val)) (p.prime.dvd_of_dvd_pow hd)

theorem support_nonempty : p.grid.primes.Nonempty := by
  obtain ⟨j, hj, hd⟩ := Nat.exists_prime_and_dvd p.h_ne_one
  exact ⟨j, Grid.mem_primes.mpr ⟨hj, dvd_mul_of_dvd_left hd _⟩⟩

theorem top_mem : p.grid.top ∈ p.grid.primes := Grid.top_mem p.support_nonempty

theorem support_odd {j : ℕ} (hj : j ∈ p.grid.primes) : Odd j :=
  (p.h_odd.mul p.g_odd).of_dvd_nat (Grid.mem_primes.mp hj).2

end IP

end AC
