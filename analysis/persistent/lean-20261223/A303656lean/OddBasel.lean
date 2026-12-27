module

public import A303656lean.QuadKernel
public import Mathlib.NumberTheory.ZetaValues

/-! A finite lower bound for the odd part of the primitive vector
density. Sieve a finite set of primes out of the Basel sum. -/

@[expose] public noncomputable section

namespace AC.Quad

open Finset Real
open scoped Classical

def primitiveFactor (s : Finset ℕ) := ∏ p ∈ s, (1 - 1/(p:ℝ)^2)

def sifted (s : Finset ℕ) (n : ℕ) : ℝ :=
  if ∀ p ∈ s, ¬p ∣ n then 1/(n:ℝ)^2 else 0

theorem sift_mul {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) {p : ℕ} (hp : p.Prime)
    (hn : p ∉ s) (n : ℕ) : sifted s (p*n) = (1/(p:ℝ)^2)*sifted s n := by
  have he : (∀ l ∈ s, ¬l ∣ p*n) ↔ ∀ l ∈ s, ¬l ∣ n := by
    constructor
    · exact fun h l hl hd => h l hl (dvd_mul_of_dvd_right hd _)
    intro h l hl hd
    rcases (hs l hl).dvd_mul.mp hd with h'|h'
    · exact hn ((Nat.prime_dvd_prime_iff_eq (hs l hl) hp).mp h' ▸ hl)
    exact h l hl h'
  simp only [sifted,he,Nat.cast_mul,mul_pow]
  split
  · rw [one_div_mul_one_div]
  rw [mul_zero]

theorem sifted_sum (s : Finset ℕ) (hs : ∀ p ∈ s, p.Prime) :
    HasSum (sifted s) (π^2 / 6 * primitiveFactor s) := by
  induction s using Finset.induction_on with
  | empty =>
    simp only [primitiveFactor,prod_empty,mul_one]
    exact hasSum_zeta_two.congr_fun fun n => by simp [sifted]
  | @insert p s hn ih =>
    have hp := hs p (mem_insert_self ..)
    have ht : ∀ l ∈ s, l.Prime := fun l hl => hs l (mem_insert_of_mem hl)
    have h := ih ht
    let f (n : ℕ) := if p ∣ n then sifted s n else 0
    have hf : HasSum f ((1/(p:ℝ)^2) * (π^2/6 * primitiveFactor s)) := by
      have hi : Function.Injective (fun i => p*i) :=
        fun _ _ he => Nat.mul_left_cancel hp.pos he
      apply (hi.hasSum_iff (fun n h => ite_eq_right (show ¬p ∣ n from
        fun ⟨i,he⟩ => h ⟨i,he.symm⟩))).mp
      apply (h.mul_left (1/(p:ℝ)^2)).congr_fun
      intro n
      change f (p*n) = _
      rw [show f (p*n) = sifted s (p*n) from ite_eq_left (dvd_mul_right p n),
        sift_mul ht hp hn]
    rw [show π^2 / 6 * primitiveFactor (insert p s) =
        π^2/6 * primitiveFactor s - (1/(p:ℝ)^2) * (π^2/6 * primitiveFactor s) by
      rw [primitiveFactor,prod_insert hn,primitiveFactor]; ring]
    apply (h.sub hf).congr_fun
    intro n
    by_cases hd : p ∣ n
    · simp [sifted,f,hd]
    simp [sifted,f,hd]

theorem primitive_lower (s : Finset ℕ) (hs : ∀ p ∈ s, p.Prime) (ho : 2 ∉ s) :
    8 ≤ π^2 * primitiveFactor s := by
  have ht : ∀ p ∈ insert 2 s, p.Prime := by
    intro p hp
    rcases mem_insert.mp hp with rfl|h
    · exact Nat.prime_two
    exact hs p h
  have h := sifted_sum _ ht
  have h₁ := h.summable.le_tsum 1 (fun i _ => by unfold sifted; split <;> positivity)
  rw [h.tsum_eq,sifted,ite_eq_left (fun p hp => (ht p hp).not_dvd_one),
    Nat.cast_one,one_pow,div_one,primitiveFactor,prod_insert ho,Nat.cast_ofNat] at h₁
  unfold primitiveFactor
  linarith

end AC.Quad
