module

public import A303656lean.JointCut
public import Mathlib.NumberTheory.ArithmeticFunction.Moebius

/-! Finite divisor inversion, in the orientation μ(n/d) used by ENERGY. -/

@[expose] public noncomputable section

namespace AC

open Finset

def mu (a : ℕ) : ℝ := ArithmeticFunction.moebius a

def invDiv (f : ℕ → ℝ) (n : ℕ) := ∑ d ∈ n.divisors, mu (n/d) * f d

theorem invDiv_iff (f g : ℕ → ℝ) :
    (∀ n, 0 < n → ∑ d ∈ n.divisors, f d = g n) ↔
    (∀ n, 0 < n → invDiv g n = f n) := by
  rw [ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq]
  simp only [invDiv,mu,Nat.sum_divisorsAntidiagonal' (fun a b =>
    (ArithmeticFunction.moebius a : ℝ) * g b)]

theorem sum_invDiv (g : ℕ → ℝ) {n : ℕ} (hn : 0 < n) :
    ∑ d ∈ n.divisors, invDiv g d = g n :=
  (invDiv_iff (invDiv g) g).mpr (fun _ _ => rfl) _ hn

theorem mu_sum {n : ℕ} (hn : 0 < n) :
    ∑ d ∈ n.divisors, mu d = if n = 1 then 1 else 0 := by
  have hz : ∀ m : ℕ, 0 < m → ∑ d ∈ m.divisors, (if d = 1 then (1:ℝ) else 0) = 1 := by
    intro m hm
    simp [Nat.mem_divisors,hm.ne']
  have h := ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq.mp hz n hn
  rw [Nat.sum_divisorsAntidiagonal (fun a _ => (ArithmeticFunction.moebius a : ℝ) * 1)] at h
  simpa only [mu, mul_one] using h

def invPair (f : ℕ → ℕ → ℝ) (h g : ℕ) :=
  ∑ a ∈ h.divisors, ∑ b ∈ g.divisors, mu (h/a) * mu (g/b) * f a b

theorem invPair_eq (f : ℕ → ℕ → ℝ) (h g : ℕ) :
    invPair f h g = invDiv (fun a => invDiv (f a) g) h := by
  simp only [invPair,invDiv,mul_sum,mul_assoc]

theorem sum_invPair (f : ℕ → ℕ → ℝ) {h g : ℕ} (hh : 0 < h) (hg : 0 < g) :
    ∑ a ∈ h.divisors, ∑ b ∈ g.divisors, invPair f a b = f h g := by
  rw [sum_comm]
  simp_rw [invPair_eq,fun b => sum_invDiv (fun a => invDiv (f a) b) hh]
  exact sum_invDiv (f h) hg

theorem invPair_of_sum {f g : ℕ → ℕ → ℝ}
    (he : ∀ m n : ℕ, 0 < m → 0 < n → ∑ a ∈ m.divisors, ∑ b ∈ n.divisors, f a b = g m n)
    {m n : ℕ} (hm : 0 < m) (hn : 0 < n) : invPair g m n = f m n := by
  have h (a : ℕ) (ha : 0 < a) : invDiv (g a) n = ∑ u ∈ a.divisors, f u n := by
    apply (invDiv_iff (fun b => ∑ u ∈ a.divisors, f u b) (g a)).mp _ n hn
    intro b hb
    rw [sum_comm]
    exact he a b ha hb
  rw [invPair_eq]
  apply (invDiv_iff (fun a => f a n) (fun a => invDiv (g a) n)).mp _ m hm
  exact fun a ha => (h a ha).symm

end AC
