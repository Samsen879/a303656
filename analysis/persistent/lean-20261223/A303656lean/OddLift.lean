module

public import A303656lean.Beta
public import Mathlib.NumberTheory.LegendreSymbol.Basic

/-! Lifting a nonsingular norm representation one digit at a time. -/

@[expose] public noncomputable section

namespace AC.Local

variable {p : ℕ} [hp : Fact p.Prime]

theorem two_ne (ho : p ≠ 2) : (2 : ZMod p) ≠ 0 := by
  have hd : ¬ p ∣ 2 := by
    intro h
    exact ho ((Nat.le_of_dvd (by decide) h).antisymm hp.out.two_le)
  exact fun h => hd ((ZMod.natCast_eq_zero_iff 2 p).mp h)

theorem correct_digit (ho : p ≠ 2) (x z : ℤ) (hx : (x : ZMod p) ≠ 0) :
    ∃ t : ℤ, (p:ℤ) ∣ z - 2*x*t := by
  let u : ZMod p := (z : ZMod p) / (2*x)
  refine ⟨u.val,?_⟩
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd,Int.cast_sub,Int.cast_mul,Int.cast_mul,
    Int.cast_ofNat,Int.cast_natCast,ZMod.natCast_zmod_val,sub_eq_zero]
  exact (mul_div_cancel₀ (z:ZMod p) (mul_ne_zero (two_ne ho) hx)).symm

theorem lift_step (ho : p ≠ 2) {k : ℕ} (hk : 1 ≤ k) {a x y : ℤ}
    (hx : (x : ZMod p) ≠ 0) (h : (p:ℤ)^k ∣ a - (x^2 + y^2)) :
    ∃ x' : ℤ, (x' : ZMod p) ≠ 0 ∧ (p:ℤ)^(k+1) ∣ a - (x'^2 + y^2) := by
  obtain ⟨z,hz⟩ := h
  obtain ⟨t,ht⟩ := correct_digit ho x z hx
  have hd : (p:ℤ) ∣ (p:ℤ)^k := dvd_pow_self _ (by omega)
  refine ⟨x + p^k*t,?_,?_⟩
  · rw [Int.cast_add,Int.cast_mul,(ZMod.intCast_zmod_eq_zero_iff_dvd _ p).mpr hd,
      zero_mul,add_zero]
    exact hx
  · have e : a - ((x + p^k*t)^2 + y^2) =
        (p:ℤ)^k * (z - 2*x*t - p^k*t^2) := by
      calc
        _ = a - (x^2+y^2) - p^k*(2*x*t+p^k*t^2) := by ring
        _ = _ := by rw [hz]; ring
    rw [e,pow_succ]
    exact mul_dvd_mul_left _ (dvd_sub ht (dvd_mul_of_dvd_left hd _))

theorem lift_all (ho : p ≠ 2) {a x y : ℤ}
    (hx : (x : ZMod p) ≠ 0) (h : (p:ℤ) ∣ a - (x^2 + y^2)) (k : ℕ) :
    ∃ x' : ℤ, (x' : ZMod p) ≠ 0 ∧ (p:ℤ)^k ∣ a - (x'^2 + y^2) := by
  induction k with
  | zero => exact ⟨x,hx,by simp⟩
  | succ k ih =>
    by_cases hk : k = 0
    · subst k
      exact ⟨x,hx,by simpa⟩
    obtain ⟨x',hx',h'⟩ := ih
    exact lift_step ho (by omega : 1 ≤ k) hx' h'

theorem beta_lift (ho : p ≠ 2) {a : ℤ} {x y : ZMod p}
    (hx : x ≠ 0) (h : x^2+y^2 = a) (k : ℕ) :
    0 < beta (a : ZMod (p^k)) := by
  have hx' : ((x.val:ℤ) : ZMod p) ≠ 0 := by simpa
  have he : (p:ℤ) ∣ a - ((x.val:ℤ)^2+(y.val:ℤ)^2) := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd,Int.cast_sub,Int.cast_add,Int.cast_pow,
      Int.cast_pow,Int.cast_natCast,Int.cast_natCast,ZMod.natCast_zmod_val,
      ZMod.natCast_zmod_val,h,sub_self]
  obtain ⟨u,_,hu⟩ := lift_all ho hx' he k
  rw [beta_pos_iff,represents_iff_int,Nat.cast_pow]
  exact ⟨u,y.val,hu⟩

theorem beta_unit (ho : p ≠ 2) {a : ℤ} (ha : (a : ZMod p) ≠ 0) (k : ℕ) :
    0 < beta (a : ZMod (p^k)) := by
  obtain ⟨x,y,h⟩ := ZMod.sq_add_sq p (a:ZMod p)
  by_cases hx : x = 0
  · have hy : y ≠ 0 := by
      intro he
      exact ha (by rw [← h,hx,he]; simp)
    exact beta_lift ho hy (by rw [add_comm,h]) k
  exact beta_lift ho hx h k

theorem beta_split (ho : p ≠ 2) (hs : p % 4 ≠ 3) (a : ℤ) (k : ℕ) :
    0 < beta (a : ZMod (p^k)) := by
  by_cases ha : (a:ZMod p) = 0
  · obtain ⟨u,hu⟩ := ZMod.exists_sq_eq_neg_one_iff.mpr hs
    exact beta_lift ho (one_ne_zero (α := ZMod p)) (y := u)
      (by rw [one_pow,pow_two,← hu,add_neg_cancel,ha]) k
  exact beta_unit ho ha k

end AC.Local
