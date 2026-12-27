module

public import A303656lean.IntegerExample

/-! Two qualifications already identified in the R4 card.
These are tests of local inference, not a global reverse implication. -/

@[expose] public noncomputable section

namespace AC.Local

open IntCRT

theorem depth_three (p : IP) {a : ℤ} (h : (p.val:ℤ)^2 ∣ a) (k : ℕ) (hk : k ≤ 3) :
    0 < beta (a : ZMod (p.val^k)) := by
  refine lt_of_le_of_ne (beta_nonneg _) ?_
  intro he
  obtain ⟨t,ht,ho,ha⟩ := (beta_inert p.mod4 a k).mp he.symm
  have ht' : t = 1 := by rw [Nat.odd_iff] at ho; omega
  exact ha.2 (by rw [ht']; exact h)

theorem depth_four (p : IP) (k : ℕ) (hk : 4 ≤ k) :
    let A : ℤ := 2 + (p.val:ℤ)^3
    (A : ZMod (p.val^2)) = 3^0 + 5^0 ∧
    0 < beta ((residual A 0 0 : ℤ) : ZMod (p.val^3)) ∧
    beta ((residual A 0 0 : ℤ) : ZMod (p.val^k)) = 0 := by
  intro A
  have he : residual A 0 0 = (p.val:ℤ)^3 := by simp [residual,A]
  have hd : (p.val:ℤ)^2 ∣ residual A 0 0 := by rw [he]; exact pow_dvd_pow _ (by decide)
  refine ⟨?_,depth_three p hd 3 le_rfl,(beta_inert p.mod4 _ _).mpr ⟨3,hk,by decide,?_⟩⟩
  · have h := (ZMod.intCast_zmod_eq_zero_iff_dvd (residual A 0 0) (p.val^2)).mpr
      (by rw [Nat.cast_pow]; exact hd)
    simpa only [residual,Int.cast_sub,Int.cast_add,Int.cast_pow,Int.cast_ofNat,sub_eq_zero] using h
  rw [he,Exact]
  refine ⟨dvd_refl _,?_⟩
  rw [← Nat.cast_pow,← Nat.cast_pow,Int.natCast_dvd_natCast]
  exact Nat.not_dvd_of_pos_of_lt (pow_pos p.prime.pos _) (pow_lt_pow_right₀ p.prime.one_lt
    (by decide))

end AC.Local

namespace AC.Small

open Local IntCRT Finset

theorem precision7 :
    residual 345 0 0 = 343 ∧
    (345:ZMod 49) = 3^0+5^0 ∧
    0 < beta (343:ZMod 49) ∧ 0 < beta (343:ZMod 343) ∧
    beta (343:ZMod 2401) = 0 := by
  have h := depth_four p7 4 le_rfl
  have hu := depth_three p7 (a := 343) (by decide) 2 (by decide)
  change (345:ZMod 49) = 3^0+5^0 ∧
    0 < beta ((343:ℤ):ZMod 343) ∧ beta ((343:ℤ):ZMod 2401) = 0 at h
  simp only [Int.cast_ofNat] at h hu
  exact ⟨by decide,h.1,hu,h.2⟩

def phase3 (b : ℕ) := beta ((5:ZMod 81) - 5^b)

theorem shared_phase :
    (∀ b ∈ ({1,19,37}:Finset ℕ), 0 < phase3 b ↔ b = 1) ∧
    (∀ b ∈ ({1,19,37}:Finset ℕ), (3:ZMod 271)^19 + 5^b = 195 ↔ b = 1) ∧
    (∀ b ∈ ({1,19,37}:Finset ℕ), 0 < phase3 b → (3:ZMod 271)^19 + 5^b = 195) := by
  have : Fact (Nat.Prime 3) := ⟨by decide⟩
  have hh : ∀ b ∈ ({1,19,37}:Finset ℕ), 0 < phase3 b ↔ b = 1 := by
    have h₁ : 0 < phase3 1 := by rw [phase3,pow_one,sub_self]; exact beta_zero_residue
    have h₂ : phase3 19 = 0 := by
      have he : (5:ZMod 81) - 5^19 = ((54:ℤ) : ZMod (3^4)) := by decide
      rw [phase3,he,beta_inert (by decide : 3%4 = 3)]
      exact ⟨3,by decide,by decide,by decide⟩
    have h₃ : phase3 37 = 0 := by
      have he : (5:ZMod 81) - 5^37 = ((27:ℤ) : ZMod (3^4)) := by decide
      rw [phase3,he,beta_inert (by decide : 3%4 = 3)]
      exact ⟨3,by decide,by decide,by decide⟩
    simp [h₁,h₂,h₃]
  have hv : ∀ b ∈ ({1,19,37}:Finset ℕ), (3:ZMod 271)^19 + 5^b = 195 ↔ b = 1 := by
    simp only [forall_mem_insert,mem_singleton,forall_eq]
    decide
  exact ⟨hh,hv,fun b hb h => (hv b hb).mpr ((hh b hb).mp h)⟩

theorem shared_numbers :
    ((5:ZMod 81) - 5^1 = 0 ∧ (3:ZMod 271)^19 + 5^1 = 195) ∧
    ((5:ZMod 81) - 5^19 = 54 ∧ (3:ZMod 271)^19 + 5^19 = 45) ∧
    ((5:ZMod 81) - 5^37 = 27 ∧ (3:ZMod 271)^19 + 5^37 = 59) ∧
    0 < phase3 1 ∧ ¬ 0 < phase3 19 ∧ ¬ 0 < phase3 37 := by
  exact ⟨by decide,by decide,by decide,(shared_phase.1 1 (by decide)).mpr rfl,
    mt (shared_phase.1 19 (by decide)).mp (by decide),
    mt (shared_phase.1 37 (by decide)).mp (by decide)⟩

end AC.Small
