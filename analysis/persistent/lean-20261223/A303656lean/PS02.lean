module

public import A303656lean.Dickman
public import A303656lean.EulerBound
public import Mathlib.NumberTheory.Chebyshev
public import Mathlib.Analysis.Complex.ExponentialBounds

/-! Pomerance–Shparlinski (ANTS-V 2002), Theorem 3, printed pp. 344, 346.
Only the fixed integer base 5 is used. The radical includes log log x. -/

@[expose] public noncomputable section

namespace AC.Tail

open Finset Local Precision Real
open scoped Classical

/-- Primes counted by L₅(x,y) in the corrected (PS), lines 11–24 of
triage_packet/proofs/a2_agent__ps02_minimal_correction.md. -/
def psPrimes (x y : ℝ) := (Nat.primesLE ⌊x⌋₊).filter fun p =>
  ¬ p ∣ 5 ∧ ∀ l ∈ (orderOf (5 : ZMod p)).primeFactors, (l:ℝ) ≤ y

def psMain (x y : ℝ) : ℝ :=
  let u := log x / log y
  (u * Dickman.rho (u/2) / log (2*u)) * Nat.primeCounting ⌊x⌋₊

/-- Pomerance–Shparlinski, Smooth Orders and Cryptographic Applications,
LNCS 2369 (2002), Thm. 3 (p. 344), fixed base extension (p. 346).
Corrected (PS), a2_agent__ps02_minimal_correction.md, lines 7–27.
A and x₀ are uniform in the two real variables. -/
def PSBound (A x₀ : ℝ) : Prop :=
  ∀ x ≥ x₀, ∀ y ≥ (2:ℝ), exp (√(log x * log (log x))) ≤ y → y ≤ x →
    ((psPrimes x y).card : ℝ) ≤ A * psMain x y

/-- The fixed-base-5 instance of (PS), same citation and range as
PSBound. Pomerance–Shparlinski (2002), Thm. 3, pp. 344, 346. -/
def PS02 : Prop := ∃ A > 0, ∃ x₀ : ℝ, PSBound A x₀

theorem axis_prime {p : ℕ} (hp : p.Prime) (h : ¬p ∣ 5) :
    axis p 5 = orderOf (5 : ZMod p) := by
  have he : ¬5 ∣ p := fun hd => h (by rw [(Nat.prime_dvd_prime_iff_eq (by decide) hp).mp hd])
  have hc : ordCompl[5] p = p := by
    rw [Nat.factorization_eq_zero_of_not_dvd he,pow_zero,Nat.div_one]
  rw [Romanoff.axis_order hp.ne_zero,hc]

theorem mem_ps {x : ℝ} {p n : ℕ} (hx : 0 ≤ x) :
    p ∈ psPrimes x (↑(n+5:ℕ)) ↔
    p.Prime ∧ (p:ℝ) ≤ x ∧ ¬p ∣ 5 ∧ Smooth n (axis p 5) := by
  rw [psPrimes,mem_filter,Nat.mem_primesLE,Nat.le_floor_iff hx]
  constructor
  · rintro ⟨⟨hl,hp⟩,h,hs⟩
    refine ⟨hp,hl,h,?_⟩
    rw [axis_prime hp h]
    exact fun l he => primes_iff.mpr
      ⟨Nat.prime_of_mem_primeFactors he,Nat.cast_le.mp (hs l he)⟩
  rintro ⟨hp,hl,h,hs⟩
  rw [axis_prime hp h] at hs
  exact ⟨⟨hl,hp⟩,h,fun l he => Nat.cast_le.mpr (primes_iff.mp (hs he)).2⟩

theorem pi_upper {x : ℝ} (hx : 1 < x) :
    (Nat.primeCounting ⌊x⌋₊ : ℝ) ≤ 8*x/log x := by
  have hx' := zero_lt_one.trans hx
  have hl := log_pos hx
  have hs := Real.sqrt_pos.mpr hx'
  have h := log_le_sub_one_of_pos hs
  rw [log_sqrt hx'.le] at h
  have hu : √x * log x ≤ 2*x := by
    nlinarith [mul_le_mul_of_nonneg_left h hs.le,Real.sq_sqrt hx'.le]
  have hv := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 4)
  refine (Chebyshev.pi_le_log4_mul_div hx).trans ?_
  rw [log_sqrt hx'.le]
  field_simp
  linarith [mul_le_mul_of_nonneg_right hv hx'.le]

theorem psMain_upper {x y : ℝ} (hy : 1 < y) (hxy : y ≤ x) :
    psMain x y ≤ 256 * x * log y / (log x)^2 := by
  let u := log x / log y
  have hy' := log_pos hy
  have hx := hy.trans_le hxy
  have hx' := zero_lt_one.trans hx
  have hl := log_pos hx
  have hu : 1 ≤ u := (one_le_div hy').mpr (log_le_log (zero_lt_one.trans hy) hxy)
  have hu' : 0 < u := zero_lt_one.trans_le hu
  have hm := Dickman.decay hu
  have he : 1/2 ≤ log (2*u) :=
    le_trans (by linarith [log_two_gt_d9] : (1:ℝ)/2 ≤ log 2)
      (log_le_log (by norm_num) (by linarith))
  have h₁ : u * Dickman.rho (u/2) / log (2*u) ≤ 32/u := by
    rw [div_le_div_iff₀ (by linarith : 0 < log (2*u)) hu']
    linarith
  refine (mul_le_mul h₁ (pi_upper hx) (Nat.cast_nonneg _) (by positivity)).trans_eq ?_
  dsimp only [u]
  field_simp
  ring

end AC.Tail
