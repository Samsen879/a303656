import ClockPower

namespace MovingOffset.ClockLift

theorem Congruent.symm {m x y : Int} (h : Congruent m x y) : Congruent m y x := by
  have hd := Int.dvd_sub (Int.dvd_zero m) h
  rwa [show 0-(x-y)=y-x by omega] at hd

theorem Congruent.neg {m x y : Int} (h : Congruent m x y) : Congruent m (-x) (-y) := by
  have hd := Int.dvd_sub (Int.dvd_zero m) h
  rwa [show 0-(x-y)=(-x)-(-y) by omega] at hd

theorem Congruent.sub {m x y z w : Int} (h : Congruent m x y) (h' : Congruent m z w) :
    Congruent m (x-z) (y-w) := by
  have hd := h.add h'.neg
  rwa [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg] at hd

theorem congruent_iff_emod {m x y : Int} : Congruent m x y ↔ x % m = y % m :=
  Int.dvd_iff_emod_eq_zero.trans Int.emod_eq_emod_iff_emod_sub_eq_zero.symm

theorem Congruent.pow {m x y : Int} (h : Congruent m x y) (e : Nat) :
    Congruent m (x^e) (y^e) := by
  induction e with
  | zero => simpa only [Int.pow_zero] using Congruent.refl m 1
  | succ e ih => simpa only [Int.pow_succ] using ih.mul h

theorem Congruent.weaken {m M x y : Int} (h : Congruent M x y) (hd : m ∣ M) :
    Congruent m x y := Int.dvd_trans hd h

theorem PairCongruent.weaken {m M : Int} {x y : Int × Int}
    (h : PairCongruent M x y) (hd : m ∣ M) :
    PairCongruent m x y := ⟨h.1.weaken hd,h.2.weaken hd⟩

theorem pairNorm_congr (D : Int) {m : Int} {x y : Int × Int}
    (h : PairCongruent m x y) :
    Congruent m (pairNorm D x) (pairNorm D y) :=
  (h.1.pow 2).sub ((Congruent.refl m D).mul (h.2.pow 2))

theorem finResidue (x : Int) {m : Nat} (hm : 0 < m) :
    ∃ r : Fin m, (r.val : Int) = x % (m : Int) := by
  have h0 := Int.emod_nonneg x (by omega : (m : Int) ≠ 0)
  have h1 := Int.emod_lt_of_pos x (by omega : (0 : Int) < m)
  exact ⟨⟨(x % (m : Int)).toNat, by omega⟩, Int.toNat_of_nonneg h0⟩

theorem pow31_dvd (e : Nat) (he : 0 < e) : (31 : Int) ∣ (31 : Int)^e := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : e ≠ 0)
  rw [Int.pow_succ]
  exact Int.dvd_mul_left _ _

theorem inverse31 (x : Int) (hx : ¬ (31 : Int) ∣ x) :
    ∃ k : Int, Congruent 31 (x*k) 1 := by
  obtain ⟨r, hr⟩ := finResidue x (by decide : 0 < 31)
  have hne : r.val ≠ 0 := by
    intro he
    apply hx
    apply Int.dvd_of_emod_eq_zero
    simpa [he] using hr.symm
  have table : ∀ r : Fin 31, r.val ≠ 0 →
      ∃ k : Fin 31, Congruent 31 ((r.val : Int)*(k.val : Int)) 1 := by decide +kernel
  obtain ⟨k,hk⟩ := table r hne
  have hmod : Congruent 31 x (r.val : Int) :=
    congruent_iff_emod.mpr (by
      rw [hr]
      change x % (31 : Int) = (x % (31 : Int)) % (31 : Int)
      simp only [Int.emod_emod])
  exact ⟨k.val,(hmod.mul (Congruent.refl 31 (k.val : Int))).trans hk⟩

theorem inverse31_power (x : Int) (hx : ¬ (31 : Int) ∣ x) (e : Nat) :
    ∃ k : Int, Congruent ((31 : Int)^e) (x*k) 1 := by
  obtain ⟨v, hv⟩ := inverse31 x hx
  induction e with
  | zero => exact ⟨0,by simp [Congruent, Int.pow_zero]⟩
  | succ e ih =>
    obtain ⟨k, r, hr⟩ := ih
    let q : Int := (31 : Int)^e
    have hr' : x*k-1=q*r := hr
    obtain ⟨j,hj⟩ := hv
    refine ⟨k-q*v*r, ?_⟩
    unfold Congruent
    rw [Int.pow_succ]
    exact ⟨-j*r, by grind only⟩

/-- One Hensel step for a square. inv is the inverse of the derivative 2*y. -/
def squareLiftStep31 (F y inv : Int) (e : Nat) : Int :=
  let q : Int := (31 : Int)^e
  y+q*((inv*((F-y^2)/q)) % 31)

theorem squareLiftStep31_spec (F y inv : Int) (e : Nat) (he : 0 < e)
    (hroot : Congruent ((31 : Int)^e) (y^2) F)
    (hinv : Congruent 31 (2*y*inv) 1) :
    Congruent ((31 : Int)^(e+1)) ((squareLiftStep31 F y inv e)^2) F ∧
    Congruent 31 (squareLiftStep31 F y inv e) y := by
  let q : Int := (31 : Int)^e
  let s := (F-y^2)/q
  let t := (inv*s)%31
  have hd : (31 : Int) ∣ q := pow31_dvd e he
  have hs : F-y^2=q*s := (Int.mul_ediv_cancel_of_dvd hroot.symm).symm
  have ht : Congruent 31 (2*y*t) s := by
    have hh : Congruent 31 t (inv*s) :=
      Congruent.symm (Int.dvd_self_sub_emod (x := inv*s) (m := 31))
    have hh' := (Congruent.refl 31 (2*y)).mul hh
    have h := hinv.mul (Congruent.refl 31 s)
    rw [Int.mul_assoc, Int.one_mul] at h
    exact hh'.trans h
  have hh : (31 : Int) ∣ (2*y*t-s)+q*t^2 :=
    Int.dvd_add ht (Int.dvd_mul_of_dvd_left hd)
  change Congruent ((31 : Int)^(e+1)) ((y+q*t)^2) F ∧ Congruent 31 (y+q*t) y
  constructor
  · unfold Congruent
    rw [Int.pow_succ]
    have hpoly : (y+q*t)^2-F=q*((2*y*t-s)+q*t^2) := by grind only
    rw [hpoly]
    exact Int.mul_dvd_mul_left q hh
  · unfold Congruent
    rw [show y+q*t-y=q*t by omega]
    exact Int.dvd_mul_of_dvd_left hd

theorem squareLift31 (F y₀ : Int)
    (hroot : Congruent 31 (y₀^2) F)
    (hinv : ∃ inv : Int, Congruent 31 (2*y₀*inv) 1) (k : Nat) :
    ∃ y : Int, Congruent ((31 : Int)^(k+1)) (y^2) F ∧ Congruent 31 y y₀ := by
  obtain ⟨iv,hiv⟩ := hinv
  induction k with
  | zero =>
    exact ⟨y₀,by simpa only [Int.pow_one] using hroot,Congruent.refl _ _⟩
  | succ k ih =>
    obtain ⟨y,hy,hy₀⟩ := ih
    have hi : Congruent 31 (2*y*iv) 1 :=
      (((Congruent.refl 31 2).mul hy₀).mul (Congruent.refl 31 iv)).trans hiv
    obtain ⟨hnew, hsame⟩ := squareLiftStep31_spec F y iv (k+1) (by omega) hy hi
    exact ⟨_,hnew,hsame.trans hy₀⟩

end MovingOffset.ClockLift
