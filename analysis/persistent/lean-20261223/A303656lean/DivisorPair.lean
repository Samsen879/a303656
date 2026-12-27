module

public import A303656lean.SingleCoeff

/-! The bilinear divisor sum over a finite set closed under divisors.
No limit or signed infinite rearrangement is involved. -/

@[expose] public noncomputable section

namespace AC.Ratio

open Finset

def Z (D : Finset ℕ) (W : ℕ → ℝ) (d : ℕ) :=
  ∑ z ∈ D with d ∣ z, W z

def ClosedDiv (D : Finset ℕ) := ∀ x ∈ D, 0 < x ∧ ∀ d : ℕ, d ∣ x → d ∈ D

theorem clean_closed (M S q : ℕ) : ClosedDiv (clean M S q) := by
  intro x hx
  obtain ⟨ho,hm,hc⟩ := mem_clean.mp hx
  exact ⟨odd_pos ho,fun d hd => mem_clean.mpr ⟨ho.of_dvd_nat hd,
    (Nat.le_of_dvd (odd_pos ho) hd).trans hm,Nat.Coprime.of_dvd_left hd hc⟩⟩

theorem lows_closed (M q : ℕ) : ClosedDiv (lows M q) := by
  intro x hx
  obtain ⟨ho,hm,hc⟩ := mem_lows.mp hx
  exact ⟨odd_pos ho,fun d hd => mem_lows.mpr ⟨ho.of_dvd_nat hd,
    (Nat.le_of_dvd (odd_pos ho) hd).trans hm,fun h => hc (h.trans hd)⟩⟩

theorem common_divisors {D : Finset ℕ} (hd : ClosedDiv D) {x : ℕ} (hx : x ∈ D) (y : ℕ) :
    D.filter (· ∣ x.gcd y) = (x.gcd y).divisors := by
  ext d
  rw [mem_filter,Nat.mem_divisors]
  exact ⟨fun h => ⟨h.2,(Nat.gcd_pos_of_pos_left _ (hd x hx).1).ne'⟩,
    fun h => ⟨(hd x hx).2 d (h.1.trans (Nat.gcd_dvd_left ..)),h.1⟩⟩

theorem one_pair {D : Finset ℕ} (hd : ClosedDiv D) (K f g : ℕ → ℝ)
    {x : ℕ} (hx : x ∈ D) (y : ℕ) :
    (∑ d ∈ D, invDiv K d * (if d ∣ x then f x else 0) * (if d ∣ y then g y else 0)) =
      K (x.gcd y) * f x * g y := by
  have step (d : ℕ) : invDiv K d * (if d ∣ x then f x else 0) *
      (if d ∣ y then g y else 0) =
      if d ∣ x.gcd y then invDiv K d * f x * g y else 0 := by
    simp only [Nat.dvd_gcd_iff]
    by_cases h : d ∣ x <;> by_cases h' : d ∣ y <;> simp [h,h']
  simp_rw [step]
  rw [← sum_filter,common_divisors hd hx,← sum_mul,← sum_mul,
    sum_invDiv K (Nat.gcd_pos_of_pos_left _ (hd x hx).1)]

theorem divisor_pair_sum {D : Finset ℕ} (hd : ClosedDiv D) (K f g : ℕ → ℝ) :
    (∑ d ∈ D, invDiv K d * Z D f d * Z D g d) =
       ∑ x ∈ D, ∑ y ∈ D, K (x.gcd y) * f x * g y := by
  simp only [Z,sum_filter]
  rw [sum_interchange D D D (invDiv K) (fun d x => if d ∣ x then f x else 0)
    (fun d y => if d ∣ y then g y else 0)]
  exact sum_congr rfl fun _ hx => sum_congr rfl fun _ _ => one_pair hd K f g hx _

def X (M q : ℕ) (C : Shape → ℕ → ℝ) (s : Shape) (S u d : ℕ) :=
  Z (clean M S q) (fun z => W M q C s (u*z)) d

theorem X_expansion (M q : ℕ) (C : Shape → ℕ → ℝ) (s t : Shape) (S u v : ℕ) :
    (∑ d ∈ clean M S q, J d * X M q C s S u d * X M q C t S v d) =
      ∑ z ∈ clean M S q, ∑ w ∈ clean M S q,
        ((z.gcd w : ℝ) / I (z.gcd w)) * W M q C s (u*z) * W M q C t (v*w) := by
  exact divisor_pair_sum (clean_closed M S q) (fun n => (n:ℝ) / I n) _ _

theorem X_nonneg {M q S u : ℕ} {s : Shape} {c : Grid → ℝ} (hs : s.reduced)
    (hq : q ∈ heads M) (hf : ¬q ∣ S) (hu : u ∈ smooth M S) (hc : ∀ A, 0 ≤ c A) (d : ℕ) :
    0 ≤ X M q (count c) s S u d := by
  unfold X Z
  apply sum_nonneg
  intro z hz
  by_cases h : u*z ≤ M
  · exact W_nonneg hs hq (join_low (mem_heads.mp hq).1 hf hu (mem_filter.mp hz).1 h) hc
  · exact (W_outside (count c) s (mem_heads.mp hq).1 (lt_of_not_ge h)).ge

end AC.Ratio
