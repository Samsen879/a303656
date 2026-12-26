module

public import A303656lean.ThreeMass

/-! L2 in the matching parity. At each precision the congruence
of powers tests exactly one fewer 3-adic digit of the half-exponent. -/

@[expose] public noncomputable section

namespace AC.Local

open Grid

def shell (t b b₀ : ℕ) : Prop :=
  b ≡ b₀ [MOD 3^t] ∧ ¬ b ≡ b₀ [MOD 3^(t+1)]

def diff5 (j : Fin 2) (b b₀ : ℕ) : ℤ :=
  ((j.val + 2*b : ℕ) : ℤ) - ((j.val + 2*b₀ : ℕ) : ℤ)

theorem diff5_dvd (j : Fin 2) (b b₀ t : ℕ) :
    (3:ℤ)^t ∣ diff5 j b b₀ ↔ b ≡ b₀ [MOD 3^t] := by
  rw [diff5,← show ((3^t:ℕ):ℤ) = 3^t by simp, dvd_sub_comm,← Nat.modEq_iff_dvd]
  have hc : Nat.Coprime (3^t) 2 := (by decide : Nat.Coprime 3 2).pow_left _
  exact ⟨fun he => Nat.ModEq.cancel_left_of_coprime hc (he.add_left_cancel' _),
    fun he => (he.mul_left 2).add_left _⟩

theorem diff5_exact (j : Fin 2) (b b₀ t : ℕ) :
    Exact 3 t (diff5 j b b₀) ↔ shell t b b₀ := by
  simp only [Exact,Nat.cast_ofNat,diff5_dvd,shell]

variable {k : ℕ} {A : ℤ} {j : Fin 2} {b₀ : ℕ}

theorem three_digit (he : (power5 j b₀ : ZMod (3^k)) = A)
    (b t : ℕ) (ht : t+1 ≤ k) :
    (3:ℤ)^(t+1) ∣ A - power5 j b ↔ b ≡ b₀ [MOD 3^t] := by
  have he' := congrArg (red (Nat.pow_dvd_pow 3 ht)) he
  rw [red_int,red_int] at he'
  have hu : IsUnit ((5 : ZMod (3^(t+1)))^j.val) :=
    (cast_unit (by decide : Nat.Coprime 5 3) (t+1)).pow _
  have hf : IsOfFinOrder (25 : ZMod (3^(t+1))) :=
    (cast_unit (by decide : Nat.Coprime 25 3) (t+1)).isOfFinOrder
  have ho : orderOf (25 : ZMod (3^(t+1))) = 3^t := by
    exact (period25_three.order (t+1)).trans (by rw [Nat.add_sub_cancel])
  rw [← show ((3^(t+1):ℕ):ℤ) = 3^(t+1) by simp,← ZMod.intCast_zmod_eq_zero_iff_dvd,
    Int.cast_sub,sub_eq_zero,← he',power5_cast,power5_cast,eq_comm]
  exact (show _ ↔ (25 : ZMod (3^(t+1)))^b = 25^b₀ from
    ⟨fun h => hu.mul_left_cancel h,fun h => by rw [h]⟩).trans
      (by rw [hf.pow_eq_pow_iff_modEq,ho])

theorem three_exact (he : (power5 j b₀ : ZMod (3^k)) = A)
    (b t : ℕ) (ht : t+2 ≤ k) :
    Exact 3 (t+1) (A - power5 j b) ↔ shell t b b₀ := by
  simp only [Exact,Nat.cast_ofNat,three_digit he b t (by omega),three_digit he b (t+1) ht,shell]

theorem three_shells (he : (power5 j b₀ : ZMod (3^k)) = A) (b : ℕ) :
    threeBeta k A j b = 0 ↔ ∃ i : ℕ, i < k/2 ∧ shell (2*i) b b₀ := by
  rw [threeBeta,beta_inert (by decide : 3 % 4 = 3)]
  constructor
  · rintro ⟨t,ht,⟨i,rfl⟩,e⟩
    exact ⟨i,by omega,(three_exact he b (2*i) (by omega)).mp e⟩
  · rintro ⟨i,hi,e⟩
    exact ⟨2*i+1,by omega,⟨i,rfl⟩,(three_exact he b (2*i) (by omega)).mpr e⟩

theorem three_point (he : (power5 j b₀ : ZMod (3^k)) = A) (b : ℕ) :
    threeBeta k A j b = 0 ↔
      ∃ t : ℕ, t+2 ≤ k ∧ Even t ∧ Exact 3 t (diff5 j b b₀) := by
  rw [three_shells he]
  constructor
  · rintro ⟨i,hi,e⟩
    exact ⟨2*i,by omega,⟨i,by omega⟩,(diff5_exact ..).mpr e⟩
  · rintro ⟨t,ht,⟨i,rfl⟩,e⟩
    exact ⟨i,by omega,by rw [two_mul]; exact (diff5_exact ..).mp e⟩

end AC.Local
