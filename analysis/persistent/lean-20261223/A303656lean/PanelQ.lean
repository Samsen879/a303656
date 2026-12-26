module

public import A303656lean.P1
public import A303656lean.ExtensionExample

/-! A nonempty panel at a composite q with all local cases present:
2, 3, a split prime, two deep inert primes and one shallow inert prime. -/

@[expose] public noncomputable section

namespace AC.Small

open Local Finset

def testQ := 2^5 * 3^3 * 5^2 * 7^2 * 19^2 * 11

theorem panelQ : active testQ = both := by
  ext p
  rw [mem_active (by decide),both,mem_insert,mem_singleton]
  constructor
  · intro hp
    have hd := (dvd_pow_self _ (by decide : 2 ≠ 0)).trans hp
    have h₇ := p.ge_seven
    simp only [testQ,p.prime.dvd_mul] at hd
    rcases hd with ((((h|h)|h)|h)|h)|h
    · have := Nat.prime_eq_prime_of_dvd_pow p.prime (by decide) h
      omega
    · have := Nat.prime_eq_prime_of_dvd_pow p.prime (by decide) h
      omega
    · have := Nat.prime_eq_prime_of_dvd_pow p.prime (by decide) h
      omega
    · exact Or.inl (Subtype.ext (Nat.prime_eq_prime_of_dvd_pow p.prime (by decide) h))
    · exact Or.inr (Subtype.ext (Nat.prime_eq_prime_of_dvd_pow p.prime (by decide) h))
    · rw [(Nat.prime_dvd_prime_iff_eq p.prime (by decide)).mp h] at hp
      exact absurd hp (by decide)
  rintro (rfl|rfl) <;> decide

theorem twoPhaseQ : Safe 2 (0,0) := by
  refine ⟨fun k => ?_,by decide⟩
  exact ((L2_two (le_max_left 3 k) 2 (0,0)).2.mpr (by decide)).mono (le_max_right ..)

theorem avoidsQ (c : Parity) (z : Targets) : Avoids c (active testQ) z := by
  rw [panelQ]
  exact restricted_tail.2.2 c _ z rfl

theorem composeQ (A : ℤ) : 0 < f testQ A := by
  exact P1_panel (by decide) panelQ.le (fun c z => restricted_tail.2.2 c _ z rfl) A

theorem jointQ :
    Safe 2 (0,0) ∧
    (∀ p ∈ active testQ, value p.val (0,0) 0 0 = output 2 p) ∧
    (∃ a b : ℕ, 0 < beta (((2:ℤ):ZMod (2^5)) - value (2^5) (0,0) a b) ∧
      ∀ p ∈ active testQ, value p.val (0,0) a b ≠ output 2 p) ∧
    (∃ a b : ℕ, ∀ p ∈ testQ.primeFactors,
      0 < factor p (testQ.factorization p) 2 ((0:Fin 2).val+2*a) ((0:Fin 2).val+2*b)) ∧
    0 < f testQ 2 := by
  have h := avoidsQ (0,0) (output 2)
  refine ⟨twoPhaseQ,?_,glue (twoPhaseQ.1 5) h,
    synchronize (q := testQ) (A := 2) (c := (0,0)) (by decide) (twoPhaseQ.1 (testQ.factorization 2)) twoPhaseQ.2 h,
    P1_positive (q := testQ) (by decide) twoPhaseQ h⟩
  intro p _
  norm_num [output,value]

end AC.Small
