module

public import A303656lean.PS02

/-! The exact relaxation of (PS) used by the first proof of Lemma 8. -/

@[expose] public noncomputable section

namespace AC.Tail

open Real

/-- Weak consequence of Pomerance–Shparlinski, Smooth Orders and
Cryptographic Applications (ANTS-V 2002), Theorem 3 (p. 344) with the
fixed base 5 (p. 346). Same parameters and range as corrected (PS),
a2_agent__ps02_minimal_correction.md lines 7–27. The replacement of the
main term by 256 x log y / log²x is proved in psMain_upper. -/
def WeakBound (A x₀ : ℝ) : Prop :=
  ∀ x ≥ x₀, ∀ y ≥ (2:ℝ), exp (√(log x * log (log x))) ≤ y → y ≤ x →
    ((psPrimes x y).card : ℝ) ≤ A * (256 * x * log y / (log x)^2)

/-- The sufficiency interface H_PS for A2 Lemma 8 (pp. 8–9).
It follows from (PS), Pomerance–Shparlinski (2002), Theorem 3,
pp. 344 and 346. OrderMoment also gives an independent proof. -/
def H_PS : Prop := ∃ A > 0, ∃ x₀ : ℝ, WeakBound A x₀

theorem weak_of_bound {A x₀ : ℝ} (ha : 0 < A) (h : PSBound A x₀) :
    WeakBound A x₀ := by
  intro x hx y hy hr hxy
  exact (h x hx y hy hr hxy).trans (mul_le_mul_of_nonneg_left
    (psMain_upper (by linarith) hxy) ha.le)

theorem H_PS_of_PS02 (h : PS02) : H_PS := by
  obtain ⟨A,ha,x₀,hb⟩ := h
  exact ⟨A,ha,x₀,weak_of_bound ha hb⟩

end AC.Tail
