import GaussianSynthesis

namespace GaussianSynthesisControl

open GaussianSynthesis
open GaussianExtract (pMinus pPlus)

theorem depth_family (h k : Nat) :
    ∃ K L : Int, Fixture 3 (-2) (5^(h+1)) (17^(k+1)) K L :=
  synthesize_power_family 3 (-2) 13 5 17
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide)
    ⟨2,by decide⟩ ⟨4,by decide⟩ (h+1) (k+1)

private theorem pow_gt (p h : Nat) (hp : 1<p) : h<p^(h+1) := by
  induction h with
  | zero => exact Nat.pow_pos (by omega)
  | succ h ih =>
    rw [Nat.pow_succ p (h+1)]
    have z := Nat.mul_le_mul_left (p^(h+1)) (show 2≤p by omega)
    omega

theorem arbitrarily_large_both (B : Nat) :
    ∃ D E : Nat, ∃ K L : Int, B<D ∧ B<E ∧ Fixture 3 (-2) D E K L :=
  let ⟨K,L,cert⟩ := depth_family B B
  ⟨5^(B+1),17^(B+1),K,L,pow_gt 5 B (by decide),pow_gt 17 B (by decide),cert⟩

theorem explicit_fixture : Fixture 3 (-2) 5 17 6852 7 :=
  verify_lifts 3 (-2) 13 5 17
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide)
    7 38 (by decide) (by decide) 6852 7
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

def pm := pMinus 3 (-2) (aAxis 5 17) (sAxis 5 17 6852) (dAxis 5 17) (tAxis 5 17 7)
def pp := pPlus 3 (-2) (aAxis 5 17) (sAxis 5 17 6852) (dAxis 5 17) (tAxis 5 17 7)
def flipped := pMinus 3 2 (aAxis 5 17) (sAxis 5 17 6852) (dAxis 5 17) (tAxis 5 17 7)

theorem exact_outputs :
    pm.re=63338 ∧ pm.im= -142486 ∧ pp.re=63386 ∧ pp.im= -142466 := by
  decide +kernel

theorem flipped_denominator : flipped.re.den=169 := by decide +kernel

theorem wrong_orientation : ¬ flipped.integral := by
  rintro ⟨⟨i,e⟩,_⟩
  have h := congrArg Rat.den e
  rw [Rat.den_intCast,flipped_denominator] at h
  omega

theorem no_three_denominator : ¬ ∃ K L : Int, Fixture 3 (-2) 3 5 K L := by
  intro h
  have roots := (synthesis_iff 3 (-2) 13 3 5 (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide)).mp h
  obtain ⟨r,rs⟩ := roots.1
  have e := Int.dvd_iff_emod_eq_zero.mp
    (Int.dvd_trans (show (3 : Int) ∣ (3 : Int)^2 by decide) rs)
  rw [Int.add_emod,Int.pow_succ,Int.pow_one,Int.mul_emod] at e
  have t : r%3=0 ∨ r%3=1 ∨ r%3=2 := by omega
  rcases t with t|t|t <;> simp [t] at e

#print axioms no_three_denominator
#print axioms depth_family
#print axioms arbitrarily_large_both
#print axioms explicit_fixture
#print axioms exact_outputs
#print axioms wrong_orientation

end GaussianSynthesisControl
