module

public import A303656lean.Obstruction
public import Mathlib.RingTheory.Coprime.Lemmas

/-! Integer CRT. Each target is one class modulo p squared. The
combined class is characterized for arbitrary signed integers. -/

@[expose] public noncomputable section

namespace AC.IntCRT

open Finset Function Local

abbrev Lifts := ∀ p : IP, ZMod (p.val^2)

def modulus (V : Panel) : ℕ := ∏ p ∈ V, p.val^2

theorem coprime (V : Panel) :
    (↑V : Set IP).Pairwise (Nat.Coprime on (fun p : IP => p.val^2)) := by
  intro p _ r _ h
  exact ((Nat.coprime_primes p.prime r.prime).mpr
    (fun he => h (Subtype.ext he))).pow 2 2

theorem modulus_ne (V : Panel) : modulus V ≠ 0 :=
  prod_ne_zero_iff.mpr (fun p _ => pow_ne_zero _ p.prime.ne_zero)

def crtRep (V : Panel) (z : Lifts) : ℕ :=
  Nat.chineseRemainderOfFinset (fun p => (z p).val) (fun p => p.val^2)
    V (fun p _ => pow_ne_zero _ p.prime.ne_zero) (coprime V)

theorem rep_lt (V : Panel) (z : Lifts) : crtRep V z < modulus V :=
  Nat.chineseRemainderOfFinset_lt_prod (fun p => (z p).val) (fun p => p.val^2)
    (t := V) (fun p _ => pow_ne_zero _ p.prime.ne_zero) (coprime V)

theorem rep_matches (V : Panel) (z : Lifts) {p : IP} (hp : p ∈ V) :
    (crtRep V z : ZMod (p.val^2)) = z p := by
  have e := (Nat.chineseRemainderOfFinset (fun p => (z p).val) (fun p => p.val^2)
    V (fun p _ => pow_ne_zero _ p.prime.ne_zero) (coprime V)).property p hp
  exact ((ZMod.natCast_eq_natCast_iff ..).mpr e).trans (ZMod.natCast_zmod_val _)

theorem crt_class (V : Panel) (z : Lifts) (n : ℤ) :
    (n : ZMod (modulus V)) = crtRep V z ↔
      ∀ p ∈ V, (n : ZMod (p.val^2)) = z p := by
  constructor
  · intro h p hp
    have hd : p.val^2 ∣ modulus V := dvd_prod_of_mem _ hp
    have he := congrArg (Grid.red hd) h
    rw [red_int,Grid.red_nat,rep_matches V z hp] at he
    exact he
  · intro h
    rw [← Int.cast_natCast,ZMod.intCast_eq_intCast_iff_dvd_sub,modulus,Nat.cast_prod]
    apply prod_dvd_of_coprime
    · exact fun p hp r hr hn => Nat.isCoprime_iff_coprime.mpr (coprime V hp hr hn)
    intro p hp
    rw [← ZMod.intCast_eq_intCast_iff_dvd_sub,Int.cast_natCast,rep_matches V z hp,h p hp]

theorem unique_class (V : Panel) (z : Lifts) :
    ∃! c : ZMod (modulus V), ∀ n : ℤ, (n : ZMod (modulus V)) = c ↔
      ∀ p ∈ V, (n : ZMod (p.val^2)) = z p := by
  refine ⟨crtRep V z,crt_class V z,fun c h => ?_⟩
  have e := (h (crtRep V z)).mpr (by
    intro p hp
    rw [Int.cast_natCast,rep_matches V z hp])
  rw [Int.cast_natCast] at e
  exact e.symm

end AC.IntCRT
