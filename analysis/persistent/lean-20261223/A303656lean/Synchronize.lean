module

public import A303656lean.Glue

/-! A single CRT witness is good at every prime power dividing q. -/

@[expose] public noncomputable section

namespace AC.Local

theorem factor_split {p : ℕ} (hp : p.Prime) (ho : p ≠ 2) (hs : p % 4 ≠ 3)
    (k : ℕ) (A : ℤ) (x y : ℕ) : 0 < factor p k A x y := by
  have : Fact p.Prime := ⟨hp⟩
  let a := (A:ZMod (p^k)) - term p k 3 x - term p k 5 y
  have h := beta_split ho hs (a.val:ℤ) k
  rw [Int.cast_natCast,ZMod.natCast_zmod_val] at h
  exact h

theorem factor2_parity (k : ℕ) (A : ℤ) (c : Parity) (a b : ℕ) :
    factor 2 k A (c.1.val+2*a) (c.2.val+2*b) =
      beta ((A:ZMod (2^k)) - value (2^k) c a b) := by
  rw [factor_two,value_exp,sub_sub]

theorem factor3_parity (k : ℕ) (A : ℤ) (c : Parity) (a b : ℕ) :
    factor 3 k A (c.1.val+2*a) (c.2.val+2*b) = threeBeta k A c.2 b := by
  rw [factor_three,threeBeta,Int.cast_sub,power5,Int.cast_pow,Int.cast_ofNat]

theorem factor_inert_parity (p : IP) (k : ℕ) (A : ℤ) (c : Parity) (a b : ℕ) :
    factor p.val k A (c.1.val+2*a) (c.2.val+2*b) =
      beta ((A:ZMod (p.val^k)) - value (p.val^k) c a b) := by
  rw [factor_inert,value_exp,sub_sub]

def Safe (A : ℤ) (c : Parity) := (∀ k, Supports2 k A c) ∧ ¬ Matches A c.2

theorem safe_exists (A : ℤ) : ∃ c : Parity, Safe A c := by
  obtain ⟨j,hj⟩ := choose_three A
  obtain ⟨i,hi⟩ := choose_two A j
  exact ⟨(i,j),hi,hj⟩

theorem safe_three {A : ℤ} {c : Parity} (h : Safe A c) (k a b : ℕ) :
    0 < factor 3 k A (c.1.val+2*a) (c.2.val+2*b) := by
  rw [factor3_parity]
  exact three_safe h.2 _ _

variable {q : ℕ} {A : ℤ} {c : Parity} {a b : ℕ}

theorem outside_fibres (hq : q ≠ 0)
    (he : ∀ p ∈ active q, value p.val c a b ≠ output A p) (p : IP) :
    0 < factor p.val (q.factorization p.val) A (c.1.val+2*a) (c.2.val+2*b) := by
  rw [factor_inert_parity]
  apply lt_of_le_of_ne (beta_nonneg _)
  intro hz
  obtain ⟨hd,hf⟩ := bad_fibre p _ A c a b hz.symm
  have hm := (mem_active hq).mpr ((p.prime.pow_dvd_iff_le_factorization hq).mpr hd)
  exact he p hm ((p.fibre_nat ..).mp hf)

theorem synchronize (hq : 0 < q) (ht : Supports2 (q.factorization 2) A c)
    (hs : ¬ Matches A c.2) (ha : Avoids c (active q) (output A)) :
    ∃ a b : ℕ, ∀ p ∈ q.primeFactors,
      0 < factor p (q.factorization p) A (c.1.val+2*a) (c.2.val+2*b) := by
  obtain ⟨a,b,h₂,he⟩ := glue ht ha
  refine ⟨a,b,fun p hp => ?_⟩
  have h := Nat.prime_of_mem_primeFactors hp
  by_cases h2 : p = 2
  · subst p
    rw [factor2_parity]
    exact h₂
  by_cases h3 : p = 3
  · subst p
    rw [factor3_parity]
    exact three_safe hs _ _
  by_cases hi : p % 4 = 3
  · have hc := h.two_le
    exact outside_fibres hq.ne' he ⟨p,h,by omega,hi⟩
  exact factor_split h h2 hi _ _ _ _

theorem P1_positive (hq : 0 < q) (hc : Safe A c) (ha : Avoids c (active q) (output A)) :
    0 < f q A := by
  obtain ⟨a,b,h⟩ := synchronize hq (hc.1 _) hc.2 ha
  exact (f_pos_iff ..).mpr ⟨_,_,h⟩

end AC.Local
