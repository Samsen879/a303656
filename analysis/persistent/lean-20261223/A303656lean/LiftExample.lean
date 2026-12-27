module

public import A303656lean.LiftPanel
public import A303656lean.IntegerExample
public import A303656lean.ExtensionExample

/-! A common scale for a genuine finite test of the tame part of R4 L1(c).
The two ordinary primes fail the jointNR predicate. -/

@[expose] public noncomputable section

namespace AC.Small

open IntCRT Local Finset

def reductions : Targets := fun p => ((sampleLifts p).val : ZMod p.val)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1200000 in
theorem tame_panel :
    reductions p7 = 2 ∧ reductions p19 = 4 ∧ ¬jointNR p7 ∧ ¬jointNR p19 ∧
    ∀ p ∈ both,
      (∀ a : ZMod p.val, a ≠ 0 →
        sampleLifts p ≠ tame p a + tame p (reductions p-a)) ∧
      (3:ZMod (p.val^2))^1729 = 3^p.val ∧ (5:ZMod (p.val^2))^1729 = 5^p.val := by
  simp only [both,forall_mem_insert,mem_singleton,forall_eq,jointNR]
  decide

theorem scaled_equivalence :
    (∀ p ∈ both, ∀ x y : ℕ, obstructs p sampleLifts (1729*x) (1729*y) ↔
      (3:ZMod p.val)^x + 5^y = reductions p) ∧
    ((∀ x y : ℕ, ∃ p ∈ both, obstructs p sampleLifts (1729*x) (1729*y)) ↔
      (∀ c, ¬ Avoids c both reductions)) := by
  have h (p : IP) (hp : p ∈ both) (x y : ℕ) :
      obstructs p sampleLifts (1729*x) (1729*y) ↔ (3:ZMod p.val)^x + 5^y = reductions p := by
    obtain ⟨ha,h₃,h₅⟩ := tame_panel.2.2.2.2 p hp
    exact scale_test p (r := sampleLifts p) rfl ha h₃ h₅ x y
  exact ⟨h,cover_iff fun p hp c a b => by rw [value_exp]; exact h p hp _ _⟩

theorem tame_CRT :
    (∀ n : ℤ, (n:ZMod 17689) = 7604 → ∀ x y : ℕ,
      (3:ZMod 7)^x + 5^y = 2 ∨ (3:ZMod 19)^x + 5^y = 4 →
      ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^(1729*x) + 5^(1729*y)) ∧
    (∀ c : Parity, ∃ a b : ℕ, ∀ p ∈ both,
      ¬ obstructs p sampleLifts (c.1.val + 2*a) (c.2.val + 2*b)) ∧
    (∀ a b : ℤ, 7604 ≠ a^2 + b^2 + 3^1729 + 5^0) := by
  have hh (n : ℤ) (hn : (n:ZMod 17689) = 7604) (x y : ℕ)
      (h : (3:ZMod 7)^x + 5^y = 2 ∨ (3:ZMod 19)^x + 5^y = 4) :
      ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^(1729*x) + 5^(1729*y) := by
    have he : (n:ZMod (modulus both)) = crtRep both sampleLifts := by
      rw [crt_numbers.1,crt_numbers.2.1,Nat.cast_ofNat]
      exact hn
    apply integer_point he
    rcases h with h|h
    · have hp : p7 ∈ both := by simp [both]
      exact ⟨p7,hp,(scaled_equivalence.1 p7 hp x y).mpr (by rw [tame_panel.1]; exact h)⟩
    have hp : p19 ∈ both := by simp [both]
    exact ⟨p19,hp,(scaled_equivalence.1 p19 hp x y).mpr (by rw [tame_panel.2.1]; exact h)⟩
  exact ⟨hh,fun c => no_obstructions sampleLifts (restricted_tail.2.2 c both reductions rfl),
    hh 7604 (by decide) 1 0 (by decide)⟩

end AC.Small
