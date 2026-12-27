module

public import A303656lean.IntegerCRT
public import Mathlib.NumberTheory.Multiplicity

/-! R4 L1(c), used before the integer CRT corollary.
At depth two the tame representative of a residue a is a^p. A single
choice of output lift avoids every sum of two such representatives. -/

@[expose] public noncomputable section

namespace AC.IntCRT

open Local Grid Finset

variable (p : IP)

def tame (a : ZMod p.val) : ZMod (p.val^2) := (a.val : ZMod (p.val^2))^p.val

theorem raise_congr {a b : ℤ} (h : (a : ZMod p.val) = b) :
    (a : ZMod (p.val^2))^p.val = (b : ZMod (p.val^2))^p.val := by
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub] at h
  have ht := (pow_dvd_pow_of_dvd h 2).trans (sq_dvd_add_pow_sub_sub (b-a) a p.val)
  rw [add_sub_cancel] at ht
  have hh : (p.val:ℤ)^2 ∣ a^(p.val-1) * (b-a) * p.val := by
    rw [sq]
    exact mul_dvd_mul (dvd_mul_of_dvd_right h _) (dvd_refl _)
  rw [← Int.cast_pow,← Int.cast_pow,ZMod.intCast_eq_intCast_iff_dvd_sub,Nat.cast_pow]
  convert dvd_add ht hh using 1
  ring

theorem tame_nat (n : ℕ) :
    tame p n = (n : ZMod (p.val^2))^p.val := by
  have h := raise_congr p (a := (n:ZMod p.val).val) (b := n)
    (by rw [Int.cast_natCast,Int.cast_natCast,ZMod.natCast_zmod_val])
  simpa only [Int.cast_natCast,tame] using h

def forbidden (z : ZMod p.val) :=
  (univ.erase (0:ZMod p.val)).image fun a => tame p a + tame p (z-a)

def options (z : ZMod p.val) :=
  univ.filter (fun r : ZMod (p.val^2) => (r.val : ZMod p.val) = z)

theorem lift_counts (z : ZMod p.val) :
    (forbidden p z).card ≤ p.val - 1 ∧ (options p z).card = p.val := by
  constructor
  · refine card_image_le.trans ?_
    rw [card_erase_of_mem (mem_univ _),card_univ,ZMod.card]
  let h : p.val ∣ p.val^2 := dvd_pow_self _ (by decide)
  have hh := quotient_div (red h) (red_surj h) z
  simp only [red_val,ZMod.card] at hh
  exact hh.trans (by rw [sq,Nat.mul_div_cancel_left _ p.prime.pos])

theorem spare (z : ZMod p.val) :
    ∃ r : ZMod (p.val^2), (r.val : ZMod p.val) = z ∧
      ∀ a : ZMod p.val, a ≠ 0 → r ≠ tame p a + tame p (z-a) := by
  obtain ⟨hu,hv⟩ := lift_counts p z
  have h : (forbidden p z).card < (options p z).card := by have := p.ge_seven; omega
  obtain ⟨r,hr,he⟩ := exists_mem_notMem_of_card_lt_card h
  refine ⟨r,(mem_filter.mp hr).2,fun a ha h => he ?_⟩
  exact mem_image.mpr ⟨a,mem_erase.mpr ⟨ha,mem_univ _⟩,h.symm⟩

theorem exact_iff (r : ZMod (p.val^2)) (x y : ℕ) :
    Exact p.val 1 (residual r.val x y) ↔
      (3:ZMod p.val)^x + 5^y = r.val ∧ (3:ZMod (p.val^2))^x + 5^y ≠ r := by
  have he (m : ℕ) : (3:ZMod m)^x + 5^y = r.val ↔ (m:ℤ) ∣ residual r.val x y := by
    simpa only [Int.cast_natCast,Int.cast_add,Int.cast_pow,Int.cast_ofNat,residual]
      using (ZMod.intCast_eq_intCast_iff_dvd_sub ((3:ℤ)^x+5^y) r.val m)
  have he' := he (p.val^2)
  rw [ZMod.natCast_zmod_val,Nat.cast_pow] at he'
  rw [Exact,pow_one,he p.val,Ne,he']

theorem tame_test {z : ZMod p.val} {r : ZMod (p.val^2)} (hr : (r.val : ZMod p.val) = z)
    (ha : ∀ a : ZMod p.val, a ≠ 0 → r ≠ tame p a + tame p (z-a)) (x y : ℕ) :
    Exact p.val 1 (residual r.val (p.val*x) (p.val*y)) ↔ (3:ZMod p.val)^x + 5^y = z := by
  rw [exact_iff,hr,pow_mul,pow_mul (5:ZMod p.val),ZMod.pow_card,ZMod.pow_card]
  refine ⟨And.left,fun h => ⟨h,?_⟩⟩
  have hh := ha ((3:ZMod p.val)^x) (pow_ne_zero _ p.three_ne)
  rw [← h,add_sub_cancel_left] at hh
  have h₃ := tame_nat p (3^x)
  have h₅ := tame_nat p (5^y)
  simp only [Nat.cast_pow,Nat.cast_ofNat,← pow_mul] at h₃ h₅
  rw [h₃,h₅,Nat.mul_comm x,Nat.mul_comm y] at hh
  exact Ne.symm hh

theorem tame_lift (z : ZMod p.val) :
    ∃ r : ZMod (p.val^2), (r.val : ZMod p.val) = z ∧ ∀ x y : ℕ,
      Exact p.val 1 (residual r.val (p.val*x) (p.val*y)) ↔ (3:ZMod p.val)^x + 5^y = z := by
  obtain ⟨r,hr,ha⟩ := spare p z
  exact ⟨r,hr,tame_test p hr ha⟩

theorem scale_test {z : ZMod p.val} {r : ZMod (p.val^2)} (hr : (r.val : ZMod p.val) = z)
    (ha : ∀ a : ZMod p.val, a ≠ 0 → r ≠ tame p a + tame p (z-a)) {e : ℕ}
    (h₃ : (3:ZMod (p.val^2))^e = 3^p.val) (h₅ : (5:ZMod (p.val^2))^e = 5^p.val)
    (x y : ℕ) :
    Exact p.val 1 (residual r.val (e*x) (e*y)) ↔ (3:ZMod p.val)^x + 5^y = z := by
  refine Iff.trans ?_ (tame_test p hr ha x y)
  have hh : ((residual r.val (p.val*x) (p.val*y) : ℤ) : ZMod (p.val^2)) =
      (residual r.val (e*x) (e*y) : ℤ) := by
    simp only [residual,Int.cast_sub,Int.cast_add,Int.cast_pow,Int.cast_ofNat,
      pow_mul,h₃,h₅]
  rw [ZMod.intCast_eq_intCast_iff_dvd_sub,Nat.cast_pow] at hh
  exact ⟨fun h => h.move (by decide : 1 < 2) hh,
    fun h => h.move (by decide : 1 < 2) (dvd_sub_comm.mp hh)⟩

theorem L1_lift (hp : jointNR p) (z : ZMod p.val) :
    ∃ r : ZMod (p.val^2), (r.val : ZMod p.val) = z ∧ ∀ x y : ℕ,
      Exact p.val 1 (residual r.val x y) ↔ (3:ZMod p.val)^x + 5^y = z := by
  obtain ⟨r,hr,h⟩ := tame_lift p z
  have fix (a : ZMod (p.val^2)) (ha : a^(p.val-1) = 1) : a^p.val = a := by
    calc
      _ = a^(p.val-1+1) := by rw [Nat.sub_add_cancel p.prime.pos]
      _ = a := by rw [pow_succ a (p.val-1),ha,one_mul]
  refine ⟨r,hr,fun x y => ?_⟩
  have hh := h x y
  rw [exact_iff,hr,pow_mul,pow_mul (5:ZMod p.val),ZMod.pow_card,ZMod.pow_card,
    pow_mul,pow_mul (5:ZMod (p.val^2)),fix _ hp.1,fix _ hp.2] at hh
  rwa [exact_iff,hr]

end AC.IntCRT
