module

public import A303656lean.OddLift

/-! Exact failure at p = 3 or an inert prime. We use consecutive
divisibilities, so zero never has a finite exact valuation. -/

@[expose] public noncomputable section

namespace AC.Local

def Exact (p t : ℕ) (a : ℤ) := (p:ℤ)^t ∣ a ∧ ¬ (p:ℤ)^(t+1) ∣ a

def OddBelow (p k : ℕ) (a : ℤ) := ∃ t : ℕ, t < k ∧ Odd t ∧ Exact p t a

instance (p t : ℕ) (a : ℤ) : Decidable (Exact p t a) := by unfold Exact; infer_instance

variable {p k t : ℕ} {a a' : ℤ}

theorem Exact.move (h : Exact p t a) (hk : t < k) (hd : (p:ℤ)^k ∣ a-a') :
    Exact p t a' := by
  have h₁ := (pow_dvd_pow (p:ℤ) hk.le).trans hd
  have h₂ := (pow_dvd_pow (p:ℤ) (show t+1 ≤ k from hk)).trans hd
  exact ⟨(dvd_sub_right h.1).mp h₁,fun e => h.2 ((dvd_sub_left e).mp h₂)⟩

theorem Exact.unique {t' : ℕ} (h : Exact p t a) (h' : Exact p t' a) : t = t' := by
  rcases lt_trichotomy t t' with hlt|he|hlt
  · exact (h.2 ((pow_dvd_pow (p:ℤ) (show t+1 ≤ t' from hlt)).trans h'.1)).elim
  · exact he
  exact (h'.2 ((pow_dvd_pow (p:ℤ) (show t'+1 ≤ t from hlt)).trans h.1)).elim

theorem finite_or_exact (p k : ℕ) (a : ℤ) :
    (p:ℤ)^k ∣ a ∨ ∃ t, t < k ∧ Exact p t a := by
  by_cases hd : (p:ℤ)^k ∣ a
  · exact Or.inl hd
  let P := fun n : ℕ => ¬ (p:ℤ)^n ∣ a
  have he : ∃ n, P n := ⟨k,hd⟩
  have hn := Nat.find_spec he
  have hu := Nat.find_min' he hd
  have hz : Nat.find he ≠ 0 := by
    intro hz
    apply hn
    rw [hz,pow_zero]
    exact one_dvd _
  refine Or.inr ⟨Nat.find he - 1,by omega,?_,?_⟩
  · exact not_not.mp (Nat.find_min he (by omega : Nat.find he - 1 < Nat.find he))
  · rw [Nat.sub_add_cancel (by omega : 1 ≤ Nat.find he)]
    exact hn

variable [hp : Fact p.Prime]

theorem inert_dvd (hi : p % 4 = 3) {x y : ℤ} (h : (p:ℤ) ∣ x^2+y^2) :
    (p:ℤ) ∣ x ∧ (p:ℤ) ∣ y := by
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd,Int.cast_add,Int.cast_pow,Int.cast_pow,
    ← eq_neg_iff_add_eq_zero] at h
  rw [← ZMod.intCast_zmod_eq_zero_iff_dvd,← ZMod.intCast_zmod_eq_zero_iff_dvd]
  exact ⟨by_contra fun hx => (ZMod.mod_four_ne_three_of_sq_eq_neg_sq hx h) hi,
    by_contra fun hy => (ZMod.mod_four_ne_three_of_sq_eq_neg_sq' hy h) hi⟩

theorem no_odd_norm (hi : p % 4 = 3) (ht : Odd t) (x y : ℤ) :
    ¬ Exact p t (x^2+y^2) := by
  obtain ⟨i,rfl⟩ := ht
  induction i generalizing x y with
  | zero =>
    rintro ⟨h,h'⟩
    obtain ⟨⟨u,rfl⟩,⟨v,rfl⟩⟩ := inert_dvd hi (x := x) (y := y) (by simpa using h)
    exact h' ⟨u^2+v^2,by ring⟩
  | succ i ih =>
    intro h
    have hd := (dvd_pow_self (p:ℤ) (by omega : 2*(i+1)+1 ≠ 0)).trans h.1
    obtain ⟨⟨u,rfl⟩,⟨v,rfl⟩⟩ := inert_dvd hi hd
    have hn : (p:ℤ)^2 ≠ 0 := pow_ne_zero _ (Int.natCast_ne_zero.mpr hp.out.ne_zero)
    rw [show ((p:ℤ)*u)^2 + (p*v)^2 = (p:ℤ)^2*(u^2+v^2) by ring,Exact,
      show 2*(i+1)+1 = 2+(2*i+1) by omega,add_assoc 2 (2*i+1) 1,
      pow_add,pow_add (p:ℤ) 2 (2*i+1+1),mul_dvd_mul_iff_left hn,
      mul_dvd_mul_iff_left hn] at h
    exact ih u v h

theorem beta_even (ho : p ≠ 2) (he : Even t) (ha : Exact p t a) (k : ℕ) :
    0 < beta (a : ZMod (p^k)) := by
  obtain ⟨i,rfl⟩ := he
  obtain ⟨⟨b,rfl⟩,hb⟩ := ha
  have hb' : (b:ZMod p) ≠ 0 := by
    rw [Ne, ZMod.intCast_zmod_eq_zero_iff_dvd]
    intro h
    exact hb (by rw [pow_succ]; exact mul_dvd_mul_left _ h)
  obtain ⟨x,y,h⟩ := (beta_pos_iff _).mp (beta_unit ho hb' k)
  apply (beta_pos_iff _).mpr
  refine ⟨p^i*x,p^i*y,?_⟩
  rw [Int.cast_mul,Int.cast_pow,Int.cast_natCast,← h,pow_add]
  ring

theorem beta_inert (hi : p % 4 = 3) (a : ℤ) (k : ℕ) :
    beta (a : ZMod (p^k)) = 0 ↔ OddBelow p k a := by
  constructor
  · intro hz
    rcases finite_or_exact p k a with hd|⟨t,ht,h⟩
    · have e : (a : ZMod (p^k)) = 0 := by
        rw [ZMod.intCast_zmod_eq_zero_iff_dvd,Nat.cast_pow]
        exact hd
      rw [e] at hz
      exact (beta_zero_residue.ne' hz).elim
    rcases Nat.even_or_odd t with he|ho
    · exact ((beta_even (by omega) he h k).ne' hz).elim
    exact ⟨t,ht,ho,h⟩
  · rintro ⟨t,ht,ho,h⟩
    rw [beta_zero_iff,represents_iff_int,Nat.cast_pow]
    rintro ⟨x,y,hd⟩
    exact no_odd_norm hi ho x y (h.move ht hd)

end AC.Local
