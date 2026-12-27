module

public import A303656lean.OddNorm

/-! The pointwise part of L1 needed for the forward implication of P1. -/

@[expose] public noncomputable section

namespace AC.Local

theorem OddBelow.dvd {p k : ℕ} {a : ℤ} (h : OddBelow p k a) : (p:ℤ) ∣ a := by
  obtain ⟨t,_,⟨n,rfl⟩,e⟩ := h
  exact (dvd_pow_self _ (by omega : 2*n+1 ≠ 0)).trans e.1

theorem OddBelow.deep {p k : ℕ} {a : ℤ} (h : OddBelow p k a) : 2 ≤ k := by
  obtain ⟨t,ht,⟨n,rfl⟩,_⟩ := h
  omega

theorem OddBelow.mono {p k l : ℕ} {a : ℤ} (h : OddBelow p k a) (hl : k ≤ l) :
    OddBelow p l a := by
  obtain ⟨t,ht,ho,e⟩ := h
  exact ⟨t,ht.trans_le hl,ho,e⟩

theorem OddBelow.trim {p k : ℕ} {a : ℤ} (hk : Even k) :
    OddBelow p (k+1) a ↔ OddBelow p k a := by
  refine ⟨?_,fun h => h.mono (by omega)⟩
  rintro ⟨t,ht,ho,e⟩
  have hne : t ≠ k := fun h => (Nat.not_odd_iff_even.mpr hk) (h ▸ ho)
  exact ⟨t,by omega,ho,e⟩

def total (c : Parity) (a b : ℕ) : ℤ :=
  3 ^ (c.1.val + 2*a) + 5 ^ (c.2.val + 2*b)

@[simp] theorem total_cast (n : ℕ) (c : Parity) (a b : ℕ) :
    (total c a b : ZMod n) = value n c a b := by
  rw [value_exp,total,Int.cast_add,Int.cast_pow,Int.cast_pow,Int.cast_ofNat,Int.cast_ofNat]

theorem bad_fibre (p : IP) (k : ℕ) (A : ℤ) (c : Parity) (a b : ℕ)
    (hz : beta ((A : ZMod (p.val^k)) - value (p.val^k) c a b) = 0) :
    2 ≤ k ∧ p.fibre c A (a,b) := by
  rw [← total_cast,← Int.cast_sub,beta_inert p.mod4] at hz
  refine ⟨hz.deep,(p.fibre_nat _ _ _ _).mpr ?_⟩
  have h := (ZMod.intCast_zmod_eq_zero_iff_dvd _ p.val).mpr hz.dvd
  rw [Int.cast_sub,total_cast,sub_eq_zero] at h
  exact h.symm

end AC.Local
