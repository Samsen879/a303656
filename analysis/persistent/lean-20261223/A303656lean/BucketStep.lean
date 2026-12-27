module

public import A303656lean.Bucket

/-! The subtraction in one prime pass. Works over exact real weights or
integer labels; the true intermediate sums have no negative terms. -/

@[expose] public noncomputable section

namespace AC.Sieve

open Finset

def keep (P : Finset ℕ) (r l y : ℕ) :=
  l ∣ y ∧ ∀ p ∈ P, p*l ∣ r → ¬p*l ∣ y

instance (P : Finset ℕ) (r l y : ℕ) : Decidable (keep P r l y) := by
  unfold keep
  infer_instance

theorem keep_insert {P : Finset ℕ} {r l y p : ℕ} :
    keep (insert p P) r l y ↔ keep P r l y ∧ (p*l ∣ r → ¬p*l ∣ y) := by
  simp only [keep,forall_mem_insert]
  tauto

theorem joint_test {p q l n : ℕ} (hpq : p.Coprime q) (h : q*l ∣ n) :
    p*(q*l) ∣ n ↔ p*l ∣ n := by
  refine ⟨fun e => (mul_dvd_mul_left p (dvd_mul_left l q)).trans e,fun e => ?_⟩
  have hl : l ∣ n := (dvd_mul_left l q).trans h
  rw [← mul_assoc,mul_comm _ l,← Nat.dvd_div_iff_mul_dvd hl]
  apply hpq.mul_dvd_of_dvd_of_dvd
  · rw [Nat.dvd_div_iff_mul_dvd hl,mul_comm]
    exact e
  · rw [Nat.dvd_div_iff_mul_dvd hl,mul_comm]
    exact h

theorem keep_shift {P : Finset ℕ} {r l y q : ℕ} (hp : P ⊆ r.primeFactors)
    (hq : q.Prime) (hn : q ∉ P) (hl : q*l ∣ r) :
    keep P r (q*l) y ↔ keep P r l y ∧ q*l ∣ y := by
  have hc (p : ℕ) (h : p ∈ P) : p.Coprime q :=
    (Nat.coprime_primes (Nat.prime_of_mem_primeFactors (hp h)) hq).mpr
      (fun e => hn (e ▸ h))
  constructor
  · rintro ⟨hy,hy'⟩
    refine ⟨⟨(dvd_mul_left _ _).trans hy,fun p h e f => ?_⟩,hy⟩
    exact hy' p h ((joint_test (hc p h) hl).mpr e) ((joint_test (hc p h) hy).mpr f)
  · rintro ⟨⟨_,h⟩,hy⟩
    exact ⟨hy,fun p h' e f => h p h' ((joint_test (hc p h') hl).mp e)
      ((joint_test (hc p h') hy).mp f)⟩

theorem keep_all {r l : ℕ} (hl : l ∈ r.divisors) (y : ℕ) :
    keep r.primeFactors r l y ↔ y.gcd r = l := by
  have lp := Nat.pos_of_mem_divisors hl
  obtain ⟨hd,hr⟩ := Nat.mem_divisors.mp hl
  constructor
  · rintro ⟨hy,h⟩
    have hg := Nat.dvd_gcd hy hd
    by_contra he
    have hn : y.gcd r / l ≠ 1 := fun e => he (by
      rw [← Nat.div_mul_cancel hg,e,one_mul])
    obtain ⟨p,hp,hp'⟩ := Nat.exists_prime_and_dvd hn
    have ha : p*l ∣ y.gcd r := by rw [mul_comm]; exact (Nat.dvd_div_iff_mul_dvd hg).mp hp'
    obtain ⟨hy',hr'⟩ := Nat.dvd_gcd_iff.mp ha
    exact h p (Nat.mem_primeFactors.mpr ⟨hp,(dvd_mul_right ..).trans hr',hr⟩) hr' hy'
  · intro e
    refine ⟨e ▸ Nat.gcd_dvd_left y r,fun p hp h₁ h₂ => ?_⟩
    have hd' : p*l ∣ l := (Nat.dvd_gcd h₂ h₁).trans (dvd_of_eq e)
    exact (lt_mul_of_one_lt_left lp (Nat.prime_of_mem_primeFactors hp).one_lt).not_ge
      (Nat.le_of_dvd lp hd')

variable {R : Type*} [AddCommGroup R]

def batch (D : Finset ℕ) (w : ℕ → R) (r : ℕ) (P : Finset ℕ) (l : ℕ) :=
  ∑ y ∈ D with keep P r l y, w y

theorem batch_empty (D : Finset ℕ) (w : ℕ → R) (r l : ℕ) :
    batch D w r ∅ l = ∑ y ∈ D with l ∣ y, w y := by
  simp [batch,keep]

theorem batch_full (D : Finset ℕ) (w : ℕ → R) {r l : ℕ} (hl : l ∈ r.divisors) :
    batch D w r r.primeFactors l = ∑ y ∈ D with y.gcd r = l, w y := by
  simp only [batch,keep_all hl]

theorem batch_insert (D : Finset ℕ) (w : ℕ → R) {r q : ℕ} {P : Finset ℕ}
    (hp : P ⊆ r.primeFactors) (hq : q.Prime) (hn : q ∉ P) (l : ℕ) :
    batch D w r (insert q P) l =
      if q*l ∣ r then batch D w r P l - batch D w r P (q*l) else batch D w r P l := by
  split
  next hl =>
    simp only [batch,sum_filter,keep_insert,keep_shift hp hq hn hl,hl,true_implies,
      ← sum_sub_distrib]
    exact sum_congr rfl fun y _ => by
      by_cases h : keep P r l y <;> by_cases h' : q*l ∣ y <;> simp [h,h']
  next hl => simp [batch,keep_insert,hl]

theorem batch_nonneg [PartialOrder R] [IsOrderedAddMonoid R] {D : Finset ℕ} {w : ℕ → R}
    (h : ∀ y ∈ D, 0 ≤ w y) (r : ℕ) (P : Finset ℕ) (l : ℕ) :
    0 ≤ batch D w r P l := by
  exact sum_nonneg fun y hy => h y (mem_filter.mp hy).1

end AC.Sieve
