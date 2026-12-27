module

public import A303656lean.Criterion
public import Mathlib.FieldTheory.Finite.Basic

/-! The local norm density used in src/model.py. beta is defined by
counting ordered pairs, before any evaluation by local rules. -/

@[expose] public noncomputable section

namespace AC.Local

open Finset Grid

def solutions {n : ℕ} (a : ZMod n) :=
  {w : ZMod n × ZMod n // w.1^2 + w.2^2 = a}

def beta {n : ℕ} (a : ZMod n) : ℝ := (Nat.card (solutions a) : ℝ) / n

def represents {n : ℕ} (a : ZMod n) : Prop :=
  ∃ x y : ZMod n, x^2 + y^2 = a

theorem beta_nonneg {n : ℕ} (a : ZMod n) : 0 ≤ beta a := by
  rw [beta]
  positivity

variable {n : ℕ} [NeZero n]

theorem beta_count (a : ZMod n) :
    beta a = ((univ.filter (fun w : ZMod n × ZMod n => w.1^2 + w.2^2 = a)).card : ℝ) / n := by
  rw [beta,solutions,Nat.card_eq_fintype_card,Fintype.card_subtype]

theorem beta_pos_iff (a : ZMod n) : 0 < beta a ↔ represents a := by
  have hn : 0 < (n:ℝ) := Nat.cast_pos.mpr (NeZero.pos n)
  rw [beta_count,lt_div_iff₀ hn,zero_mul,Nat.cast_pos,card_pos,filter_nonempty_iff,represents]
  exact ⟨fun ⟨w,_,h⟩ => ⟨w.1,w.2,h⟩,fun ⟨x,y,h⟩ => ⟨(x,y),mem_univ _,h⟩⟩

theorem beta_zero_iff (a : ZMod n) : beta a = 0 ↔ ¬ represents a := by
  rw [← beta_pos_iff,not_lt]
  exact ⟨fun h => h.le,fun h => h.antisymm (beta_nonneg a)⟩

theorem beta_zero_residue : 0 < beta (0 : ZMod n) :=
  (beta_pos_iff _).mpr ⟨0,0,by simp⟩

theorem beta_prime {p : ℕ} [Fact p.Prime] (a : ZMod p) : 0 < beta a := by
  exact (beta_pos_iff _).mpr (ZMod.sq_add_sq p a)

theorem beta_avg (a : ZMod n) :
    beta a = n * avg (fun x : ZMod n => avg (fun y : ZMod n => bit (x^2 + y^2 = a))) := by
  rw [avg_prod',avg_bit,beta_count,Fintype.card_prod,ZMod.card,Nat.cast_mul]
  have h : (n:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  rw [← mul_div_assoc,mul_div_mul_left _ _ h]

theorem represents_iff_int (a : ℤ) :
    represents (a : ZMod n) ↔ ∃ x y : ℤ, (n:ℤ) ∣ a - (x^2 + y^2) := by
  constructor
  · rintro ⟨x,y,e⟩
    refine ⟨x.val,y.val,(ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp ?_⟩
    simpa only [Int.cast_add,Int.cast_pow,Int.cast_natCast,ZMod.natCast_zmod_val] using e
  · rintro ⟨x,y,h⟩
    refine ⟨x,y,?_⟩
    simpa only [Int.cast_add,Int.cast_pow] using
      ((ZMod.intCast_eq_intCast_iff_dvd_sub _ _ n).mpr h)

omit [NeZero n] in
theorem lower_rep {m : ℕ} (h : m ∣ n) {a : ZMod n} (ha : represents a) :
    represents (red h a) := by
  obtain ⟨x,y,rfl⟩ := ha
  let f := ZMod.castHom h (ZMod m)
  exact ⟨f x,f y,by change _ = f _; rw [map_add,map_pow,map_pow]⟩

omit [NeZero n] in
@[simp] theorem red_int {m : ℕ} (h : m ∣ n) (a : ℤ) :
    red h (a : ZMod n) = (a : ZMod m) := map_intCast (ZMod.castHom h (ZMod m)) a

end AC.Local
