module

public import A303656lean.Limit

/-! Lane V §7.1. Count ordered, signed pairs, including (0,0), over the whole admissible exponent domain. -/

@[expose] public noncomputable section

namespace AC.Limit

open MeasureTheory Filter Topology
open scoped Classical

open Finset

def pairs (m : ℕ) := ((Icc (-(m:ℤ)) m) ×ˢ (Icc (-(m:ℤ)) m)).filter
  (fun p => p.1^2+p.2^2 = (m:ℤ))

def r2 (m : ℕ) := (pairs m).card

theorem mem_pairs {m : ℕ} {p : ℤ × ℤ} : p ∈ pairs m ↔ p.1^2 + p.2^2 = (m:ℤ) := by
  rw [pairs,mem_filter,and_iff_right_of_imp]
  intro h
  have hu (a : ℤ) (ha : a^2 ≤ (m:ℤ)) : a ∈ Icc (-(m:ℤ)) m := by
    rw [mem_Icc]
    have hb : (a.natAbs:ℤ) ≤ (m:ℤ) := by
      apply le_trans _ (show (a.natAbs:ℤ)^2 ≤ (m:ℤ) by rw [Int.natAbs_sq]; exact ha)
      exact_mod_cast Nat.le_self_pow (by decide : 2 ≠ 0) a.natAbs
    omega
  exact mem_product.mpr ⟨hu _ (by nlinarith [sq_nonneg p.2]),
    hu _ (by nlinarith [sq_nonneg p.1])⟩

theorem r2_pos (m : ℕ) : 0 < r2 m ↔ ∃ a b : ℕ, a^2+b^2 = m := by
  rw [r2,card_pos]
  constructor
  · rintro ⟨⟨a,b⟩,h⟩
    refine ⟨a.natAbs,b.natAbs,?_⟩
    apply Nat.cast_injective (R := ℤ)
    rw [Nat.cast_add,Nat.cast_pow,Nat.cast_pow,Int.natAbs_sq,Int.natAbs_sq]
    exact mem_pairs.mp h
  rintro ⟨a,b,he⟩
  refine ⟨(a,b),mem_pairs.mpr ?_⟩
  change (a:ℤ)^2+(b:ℤ)^2 = m
  exact_mod_cast he

def shift (t : ℕ × ℕ) := 3^t.1 + 5^t.2

def domain (n : ℕ) := (range (n+1) ×ˢ range (n+1)).filter (fun t => shift t ≤ n)

theorem mem_domain {n : ℕ} {t : ℕ × ℕ} : t ∈ domain n ↔ shift t ≤ n := by
  rw [domain,mem_filter,mem_product,mem_range,mem_range]
  unfold shift
  have hu := Nat.lt_pow_self (n := t.1) (by decide : 1 < 3)
  have hv := Nat.lt_pow_self (n := t.2) (by decide : 1 < 5)
  omega

def totalR (n : ℕ) := ∑ t ∈ domain n, r2 (n-shift t)

def W (n : ℕ) : ℝ := (totalR n : ℝ) / (domain n).card

theorem W_nonneg (n : ℕ) : 0 ≤ W n := by unfold W; positivity

theorem W_pos {n : ℕ} (hn : 1 < n) :
    0 < W n ↔ ∃ a b x y : ℕ, n = a^2+b^2+3^x+5^y := by
  have hd : 0 < ((domain n).card:ℝ) := by
    apply Nat.cast_pos.mpr
    refine card_pos.mpr ⟨(0,0),mem_domain.mpr ?_⟩
    change 3^0+5^0 ≤ n
    omega
  rw [W,div_pos_iff_of_pos_right hd,Nat.cast_pos,totalR,sum_pos_iff_of_nonneg (fun _ _ => Nat.zero_le _)]
  constructor
  · rintro ⟨⟨x,y⟩,ht,hr⟩
    obtain ⟨a,b,he⟩ := (r2_pos _).mp hr
    refine ⟨a,b,x,y,?_⟩
    have hx := mem_domain.mp ht
    unfold shift at he hx
    dsimp at he hx
    omega
  rintro ⟨a,b,x,y,he⟩
  refine ⟨(x,y),mem_domain.mpr ?_,(r2_pos _).mpr ⟨a,b,?_⟩⟩
  · change 3^x+5^y ≤ n
    omega
  change a^2 + b^2 = n - (3^x + 5^y)
  omega

theorem W_zero {n : ℕ} (hn : 1 < n) : W n = 0 ↔ IntCRT.exceptional n := by
  rw [IntCRT.exceptional,and_iff_right hn,← W_pos hn,not_lt]
  exact ⟨le_of_eq,fun h => le_antisymm h (W_nonneg _)⟩

end AC.Limit
