module

public import A303656lean.StepPeriod

/-! Common strides for a finite set of primes, as in A2 Proposition 13.
The choice 2 ∏(p−1) suffices. Outside p = 5 we move the base-5 exponent,
at p = 5 we move the base-3 exponent. -/

@[expose] public noncomputable section

namespace AC.Precision

open Local Grid Finset

variable {p b m : ℕ} {P : Finset ℕ}

def tame (P : Finset ℕ) := ∏ p ∈ P, (p-1)
def stride (P : Finset ℕ) := 2 * tame P
def base (p : ℕ) : ℕ := if p = 5 then 3 else 5

def depth (P : Finset ℕ) (p : ℕ) :=
  if p = 2 then 3 + (tame P).factorization p
  else (base p ^ stride P - 1).factorization p

theorem tame_pos (hP : ∀ p ∈ P, Nat.Prime p) : 0 < tame P :=
  prod_pos (fun p hp => Nat.sub_pos_of_lt (hP p hp).one_lt)

theorem stride_pos (hP : ∀ p ∈ P, Nat.Prime p) : 0 < stride P :=
  Nat.mul_pos (by decide) (tame_pos hP)

theorem tame_dvd (hp : p ∈ P) : p-1 ∣ stride P :=
  (dvd_prod_of_mem (fun r : ℕ => r-1) hp).trans (dvd_mul_left _ _)

theorem base_coprime (hp : p.Prime) : Nat.Coprime (base p) p := by
  by_cases h : p = 5
  · subst p
    decide
  rw [base,ite_eq_right h,Nat.coprime_comm,hp.coprime_iff_not_dvd,
    Nat.prime_dvd_prime_iff_eq hp (by decide)]
  exact h

theorem period_dvd (hp : p.Prime) {k : ℕ} (hk : 0 < k) (b : ℕ) :
    termPeriod p k b ∣ p^k * (p-1) := by
  unfold termPeriod
  split
  · exact one_dvd _
  next h =>
    have hc := Nat.ModEq.pow_totient ((hp.coprime_iff_not_dvd.mpr h).symm.pow_right k)
    rw [← ZMod.natCast_eq_natCast_iff,Nat.cast_pow,Nat.cast_one] at hc
    refine (orderOf_dvd_iff_pow_eq_one.mpr hc).trans ?_
    rw [Nat.totient_prime_pow hp hk]
    exact Nat.mul_dvd_mul (Nat.pow_dvd_pow _ (Nat.sub_le ..)) (dvd_refl _)

theorem axis_stride (hs : m.primeFactors ⊆ P) (b : ℕ) :
    axis m b ∣ stride P * m := by
  apply Finset.lcm_dvd
  intro p hp
  obtain ⟨h,d,n⟩ := Nat.mem_primeFactors.mp hp
  refine (period_dvd h (h.factorization_pos_of_dvd n d) b).trans ?_
  rw [mul_comm (stride P)]
  exact Nat.mul_dvd_mul (Nat.ordProj_dvd m p) (tame_dvd (hs hp))

theorem odd_period (hp : p.Prime) (ho : Odd p) (hb : 1 < b)
    (hd : p ∣ b-1) (hu : b.Coprime p) :
    OrbitPeriod p b ((b-1).factorization p) := by
  have hd' : (p:ℤ) ∣ (b:ℤ)-1 := by
    rw [← Int.natCast_one,← Int.ofNat_sub hb.le]
    exact_mod_cast hd
  have hu' : ¬(p:ℤ) ∣ (b:ℤ) := by exact_mod_cast hp.coprime_iff_not_dvd.mp hu.symm
  have he : emultiplicity (p:ℤ) ((b:ℤ)-1) = (((b-1).factorization p:ℕ):ℕ∞) := by
    rw [← Int.natCast_one,← Int.ofNat_sub hb.le,Int.natCast_emultiplicity]
    apply emultiplicity_eq_of_dvd_of_not_dvd (Nat.ordProj_dvd (b-1) p)
    rw [hp.pow_dvd_iff_le_factorization (Nat.sub_pos_of_lt hb).ne']
    exact Nat.not_succ_le_self _
  intro k a
  rw [cast_pow_iff,Int.emultiplicity_pow_sub_pow hp ho hd' hu' a,
    he,shift_enat,← pow_dvd_iff_le_emultiplicity]

theorem local_period (hP : ∀ r ∈ P, Nat.Prime r) (h : p ∈ P) :
    OrbitPeriod p (base p ^ stride P) (depth P p) := by
  by_cases hp₂ : p = 2
  · subst p
    rw [stride,pow_mul,show base 2 ^ 2 = 25 by decide,depth,ite_eq_left rfl]
    exact period25_two.step Nat.prime_two (tame_pos hP).ne'
  have hp := hP p h
  have hu := base_coprime hp
  have hb : 1 < base p := by unfold base; split <;> decide
  have h₁ : 1 < base p ^ stride P := one_lt_pow₀ hb (stride_pos hP).ne'
  rw [depth,ite_eq_right hp₂]
  refine odd_period hp (hp.odd_of_ne_two hp₂) h₁ ?_ (hu.pow_left _)
  rw [← Nat.modEq_iff_dvd' h₁.le]
  obtain ⟨d,hd⟩ := tame_dvd h
  have hm := Nat.ModEq.pow_totient hu
  rw [Nat.totient_prime hp] at hm
  rw [hd,pow_mul]
  simpa only [one_pow] using (hm.pow d).symm

end AC.Precision
