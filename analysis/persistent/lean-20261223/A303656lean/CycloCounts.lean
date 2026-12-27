module

public import A303656lean.NativeCounts
public import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots

/-! Exact orders from cyclotomic gcds after excluding primes dividing the indices.
Taking absolute values only removes the choice of sign of an integer gcd. -/

@[expose] public noncomputable section

namespace AC

open Finset Grid Polynomial

def cycloAbs (n a : ℕ) := (eval (a : ℤ) (cyclotomic n ℤ)).natAbs

theorem cycloAbs_ne {n a : ℕ} (hn : 0 < n) (ha : 1 < a) : cycloAbs n a ≠ 0 := by
  rw [cycloAbs,Int.natAbs_ne_zero]
  intro h
  have hd := eval_dvd (x := (a : ℤ)) (cyclotomic.dvd_X_pow_sub_one n ℤ)
  rw [h,zero_dvd_iff,eval_sub,eval_pow,eval_X,eval_one, sub_eq_zero] at hd
  exact (Nat.one_lt_pow hn.ne' ha).ne' (by exact_mod_cast hd)

theorem dvd_cyclo_iff (p : IP) {n : ℕ} (hn : ¬p.val ∣ n) (a : ℕ) :
    p.val ∣ cycloAbs n a ↔ orderOf (a : ZMod p.val) = n := by
  have : NeZero (n : ZMod p.val) :=
    ⟨fun h => hn ((ZMod.natCast_eq_zero_iff ..).mp h)⟩
  have he := cyclotomic.eval_apply (a : ℤ) n (Int.castRingHom (ZMod p.val))
  simp only [Int.coe_castRingHom, Int.cast_natCast] at he
  have he' : p.val ∣ cycloAbs n a ↔ (cyclotomic n (ZMod p.val)).IsRoot (a : ZMod p.val) := by
    rw [cycloAbs,IsRoot.def,he,ZMod.intCast_zmod_eq_zero_iff_dvd,
      ← Int.natAbs_dvd_natAbs,Int.natAbs_natCast]
  rw [he',isRoot_cyclotomic_iff]
  exact ⟨fun h => h.eq_orderOf.symm,fun h => h ▸ IsPrimitiveRoot.orderOf _⟩

theorem IP.not_dvd_periods (p : IP) : ¬p.val ∣ p.h * p.g := by
  have h := p.ge_seven
  have hp : 0 < (p.val - 1)/2 := by omega
  have hh := Nat.le_of_dvd hp p.h_dvd
  have hg := Nat.le_of_dvd hp p.g_dvd
  exact fun hd => (p.prime.dvd_mul.mp hd).elim
    (Nat.not_dvd_of_pos_of_lt p.h_pos (by omega)) (Nat.not_dvd_of_pos_of_lt p.g_pos (by omega))

def cycloGcd (h g : ℕ) := Nat.gcd (cycloAbs h 9) (cycloAbs g 25)

theorem cycloGcd_pos {h : ℕ} (hh : 0 < h) (g : ℕ) : 0 < cycloGcd h g :=
  Nat.gcd_pos_of_pos_left _ (Nat.pos_of_ne_zero (cycloAbs_ne hh (by decide)))

def cycloCell (L h g : ℕ) :=
  (inertFactors L (cycloGcd h g)).filter (fun p => ¬p.val ∣ h*g)

theorem cycloCell_eq (L : ℕ) {h : ℕ} (hh : 0 < h) (g : ℕ) :
    cycloCell L h g = exactOrders L h g := by
  ext p
  rw [cycloCell,mem_filter,mem_inertFactors (cycloGcd_pos hh g).ne',
    cycloGcd,Nat.dvd_gcd_iff,mem_exactOrders hh]
  by_cases hd : p.val ∣ h*g
  · simp only [not_true_eq_false,hd,and_false,false_iff]
    rintro ⟨_,rfl,rfl⟩
    exact p.not_dvd_periods hd
  · rw [dvd_cyclo_iff p (fun e => hd (dvd_mul_of_dvd_left e g)) 9,
        dvd_cyclo_iff p (fun e => hd (dvd_mul_of_dvd_right e h)) 25,
        and_iff_left hd]
    simp only [Nat.cast_ofNat,IP.h,IP.g]

theorem E1_cyclo (L : ℕ) (A : Grid) :
    E1 L A = ((cycloCell L A.h A.g).card : ℝ) := by
  rw [E1_eq,native_eq_orders,cycloCell_eq L A.hpos,countOrders]

end AC
