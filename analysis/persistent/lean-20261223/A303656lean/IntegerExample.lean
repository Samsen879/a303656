module

public import A303656lean.IntegerCRT
public import A303656lean.Prices

/-! Two actual lifts with a nontrivial combined class. They obstruct
the displayed pairs only. An explicit missed pair is included. -/

@[expose] public noncomputable section

namespace AC.Small

open Finset IntCRT Local

def sampleLifts : Lifts := fun p => if p.val = 7 then 9 else 23

theorem crt_numbers :
    modulus both = 17689 ∧ crtRep both sampleLifts = 7604 ∧
    (∀ n : ℤ, (n : ZMod 17689) = 7604 ↔
      (n:ZMod 49) = 9 ∧ (n:ZMod 361) = 23) := by
  have hm : modulus both = 17689 := by
    rw [modulus,both,prod_insert (by simp [ne719]),prod_singleton]
    rfl
  have e (n : ℤ) : (∀ p ∈ both, (n:ZMod (p.val^2)) = sampleLifts p) ↔
      (n:ZMod 49) = 9 ∧ (n:ZMod 361) = 23 := by
    simp only [both,forall_mem_insert,mem_singleton,forall_eq]
    exact Iff.rfl
  have hc := (crt_class both sampleLifts (7604:ℕ)).mpr ((e _).mpr (by decide))
  have hlt := rep_lt both sampleLifts
  rw [hm] at hlt
  rw [hm,Int.cast_natCast,ZMod.natCast_eq_natCast_iff] at hc
  have hr := (hc.eq_of_lt_of_lt (by decide) hlt).symm
  refine ⟨hm,hr,fun n => ?_⟩
  have h := (crt_class both sampleLifts n).trans (e n)
  rw [hm,hr,Nat.cast_ofNat] at h
  exact h

def firstTwo (x y : ℕ) : Prop := (x = 0 ∧ y = 0) ∨ (x = 1 ∧ y = 0)

theorem two_obstructions :
    (∀ x y, firstTwo x y → ∃ p ∈ both, obstructs p sampleLifts x y) ∧
    (∀ p ∈ both, ¬ obstructs p sampleLifts 0 1) := by
  constructor
  · rintro x y (⟨rfl,rfl⟩|⟨rfl,rfl⟩)
    · exact ⟨p7,by simp [both],by unfold obstructs; decide⟩
    exact ⟨p19,by simp [both],by unfold obstructs; decide⟩
  simp only [both,forall_mem_insert,mem_singleton,forall_eq,obstructs]
  decide

theorem integer_pairs :
    ∃ r : ℕ, r < modulus both ∧ (∀ p ∈ both, (r:ZMod (p.val^2)) = sampleLifts p) ∧
      ∀ n : ℤ, (n : ZMod (modulus both)) = r → ∀ x y : ℕ, firstTwo x y →
        ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^x + 5^y := by
  exact integer_CRT_for both sampleLifts firstTwo two_obstructions.1

theorem integer_pair_at_7604 :
    (∀ a b : ℤ, 7604 ≠ a^2+b^2+3^0+5^0) ∧
    (∀ a b : ℤ, 7604 ≠ a^2+b^2+3^1+5^0) := by
  have e : ((7604:ℤ) : ZMod (modulus both)) = crtRep both sampleLifts := by
    rw [crt_numbers.2.1,Int.cast_ofNat,Nat.cast_ofNat]
  exact ⟨integer_point e (two_obstructions.1 0 0 (Or.inl ⟨rfl,rfl⟩)),
    integer_point e (two_obstructions.1 1 0 (Or.inr ⟨rfl,rfl⟩))⟩

end AC.Small
