import ClockLift

namespace MovingOffset.ClockLift

theorem Congruent.reverse {m x y : Int} (h : Congruent m x y) : Congruent m y x := by
  have hd := Int.dvd_sub (Int.dvd_zero m) h
  rwa [show 0-(x-y)=y-x by omega] at hd

theorem Congruent.negate {m x y : Int} (h : Congruent m x y) : Congruent m (-x) (-y) := by
  have hd := Int.dvd_sub (Int.dvd_zero m) h
  rwa [show 0-(x-y)=(-x)-(-y) by omega] at hd

theorem Congruent.subtract {m x y z w : Int} (h : Congruent m x y) (h' : Congruent m z w) :
    Congruent m (x-z) (y-w) := by
  have hd := h.add h'.negate
  rwa [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg] at hd

theorem Congruent.raisePow {m x y : Int} (h : Congruent m x y) (e : Nat) :
    Congruent m (x^e) (y^e) := by
  induction e with
  | zero => simpa only [Int.pow_zero] using Congruent.refl m 1
  | succ e ih => simpa only [Int.pow_succ] using ih.mul h

theorem Congruent.reduceModulus {m M x y : Int} (h : Congruent M x y) (hd : m ∣ M) :
    Congruent m x y := Int.dvd_trans hd h

theorem congruent_iff_remainder {m x y : Int} : Congruent m x y ↔ x % m = y % m :=
  Int.dvd_iff_emod_eq_zero.trans Int.emod_eq_emod_iff_emod_sub_eq_zero.symm

theorem power_dvd_succ (p : Int) (e : Nat) : p^e ∣ p^(e+1) := by
  rw [Int.pow_succ]
  exact Int.dvd_mul_right _ _

/-- Taylor data at one clock depth. The clock index is natural, but values,
the slope and its inverse are integers. -/
def TaylorAt (F : Nat → Int) (p s e : Nat) (c : Int) : Prop :=
  ∀ r k : Nat, Congruent ((p : Int)^(s+e+1)) (F (r+p^e*k))
    (F r+(p : Int)^(s+e)*c*(k : Int))

def TaylorThrough (F : Nat → Int) (p s depth : Nat) (c : Int) : Prop :=
  ∀ e < depth, TaylorAt F p s e c

/-- All addresses surviving a given depth are one canonical class. -/
structure RootClass (F : Nat → Int) (p s e r : Nat) : Prop where
  canonical : r < p^e
  divides_iff : ∀ t : Nat, (p : Int)^(s+e) ∣ F t ↔ t%p^e=r

def liftDigit (p : Nat) (inv a : Int) : Nat := ((-(inv*a)) % (p : Int)).toNat

theorem liftDigit_lt (p : Nat) (hp : 0 < p) (inv a : Int) : liftDigit p inv a < p := by
  have h := Int.emod_lt_of_pos (-(inv*a)) (by omega : (0 : Int)<p)
  unfold liftDigit
  omega

theorem liftDigit_iff (p : Nat) (hp : 0 < p) (inv a : Int) (k : Nat) :
    (p : Int) ∣ (k : Int)+inv*a ↔ k%p=liftDigit p inv a := by
  have hi : ((liftDigit p inv a : Nat) : Int) = (-(inv*a)) % (p : Int) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have hmod : Congruent (p : Int) (k : Int) (-(inv*a)) ↔ k%p=liftDigit p inv a := by
    rw [congruent_iff_remainder, ← Int.natCast_emod, ← hi]
    exact Int.natCast_inj
  simpa only [Congruent, Int.sub_neg] using hmod

theorem RootClass.unique {F : Nat → Int} {p s e r u : Nat}
    (hr : RootClass F p s e r) (hu : RootClass F p s e u) : r=u := by
  have hd := (hr.divides_iff r).mpr (Nat.mod_eq_of_lt hr.canonical)
  have he := (hu.divides_iff r).mp hd
  rwa [Nat.mod_eq_of_lt hr.canonical] at he

theorem RootClass.compatible {F : Nat → Int} {p s e r u : Nat}
    (hr : RootClass F p s e r) (hu : RootClass F p s (e+1) u) : u%p^e=r := by
  have hn := (hu.divides_iff u).mpr (Nat.mod_eq_of_lt hu.canonical)
  exact (hr.divides_iff u).mp (Int.dvd_trans (power_dvd_succ (p : Int) (s+e)) hn)

/-- One explicit digit of the induction, usable with a checked residue
of F(r) rather than the exact (potentially very large) value. -/
theorem RootClass.lift {F : Nat → Int} {p s e r : Nat} {c inv a : Int}
    (hp : 1 < p) (unit : Congruent (p : Int) (c*inv) 1)
    (hr : RootClass F p s e r)
    (htaylor : ∀ k : Nat, Congruent ((p : Int)^(s+e+1)) (F (r+p^e*k))
      (F r+(p : Int)^(s+e)*c*(k : Int)))
    (hvalue : Congruent ((p : Int)^(s+e+1)) (F r) ((p : Int)^(s+e)*a)) :
    RootClass F p s (e+1) (r+p^e*liftDigit p inv a) := by
  let d := liftDigit p inv a
  have hp0 : 0 < p := by omega
  have he : 0 < p^e := Nat.pow_pos hp0
  have hd : d < p := liftDigit_lt p hp0 inv a
  have hcanon : r+p^e*d < p^(e+1) := by
    rw [Nat.pow_succ]
    calc
      r+p^e*d < p^e+p^e*d := Nat.add_lt_add_right hr.canonical _
      _ = p^e*(d+1) := by rw [Nat.mul_succ, Nat.add_comm]
      _ ≤ p^e*p := Nat.mul_le_mul_left _ (by omega)
  have hdigit (k : Nat) :
      (p : Int)^(s+e+1) ∣ F (r+p^e*k) ↔ k%p=d := by
    have h := (htaylor k).trans (hvalue.add (Congruent.refl _ ((p : Int)^(s+e)*c*(k : Int))))
    rw [show (p : Int)^(s+e)*a+(p : Int)^(s+e)*c*(k : Int) =
      (p : Int)^(s+e)*(a+c*(k : Int)) by grind only] at h
    exact (nextDigit p (s+e) hp a c inv k _ unit h).trans (liftDigit_iff p hp0 inv a k)
  refine ⟨hcanon,?_⟩
  intro t
  have hdecomp (ht : t%p^e=r) : t=r+p^e*(t/p^e) := by
    have h := Nat.mod_add_div t (p^e)
    rwa [ht,eq_comm] at h
  have hcast : s+(e+1)=s+e+1 := by omega
  rw [hcast]
  constructor
  · intro hn
    have hprev := (hr.divides_iff t).mp (Int.dvd_trans (power_dvd_succ (p : Int) (s+e)) hn)
    have hrem := Nat.mod_mul (a := p^e) (b := p) (x := t)
    rw [hprev] at hrem
    have hq := hn
    rw [hdecomp hprev] at hq
    rw [Nat.pow_succ,hrem,(hdigit _).mp hq]
  · intro hn
    have hprev : t%p^e=r := by
      have h := congrArg (fun n : Nat => n%(p^e)) hn
      change ((t%p^(e+1))%p^e) = (r+p^e*liftDigit p inv a)%p^e at h
      rw [Nat.pow_succ,Nat.mod_mul_right_mod,Nat.add_mul_mod_self_left,
        Nat.mod_eq_of_lt hr.canonical] at h
      exact h
    have hh := hn
    rw [Nat.pow_succ,Nat.mod_mul,hprev] at hh
    have hq := Nat.mul_left_cancel he (Nat.add_left_cancel hh)
    rw [hdecomp hprev]
    exact (hdigit _).mpr hq

/-- A depth-D proof uses Taylor rows only for e<D. -/
theorem rootClassThrough (F : Nat → Int) (p s depth : Nat) (c inv : Int)
    (hp : 1 < p) (unit : Congruent (p : Int) (c*inv) 1)
    (base : ∀ t : Nat, (p : Int)^s ∣ F t)
    (law : TaylorThrough F p s depth c) :
    ∀ e ≤ depth, ∃ r, RootClass F p s e r := by
  intro e
  induction e with
  | zero =>
    intro _
    refine ⟨0,by simp,?_⟩
    intro t
    simp [base t, Nat.mod_one]
  | succ e ih =>
    intro he
    obtain ⟨r,hr⟩ := ih (by omega)
    obtain ⟨a,ha⟩ := (hr.divides_iff r).mpr (Nat.mod_eq_of_lt hr.canonical)
    have hv : Congruent ((p : Int)^(s+e+1)) (F r) ((p : Int)^(s+e)*a) := by
      rw [ha]
      exact Congruent.refl _ _
    exact ⟨_,hr.lift hp unit (law e (by omega) r) hv⟩

/-- For positive depth the base row needs only one closed check at t=0. -/
theorem baseFromOrigin {F : Nat → Int} {p s : Nat} {c : Int}
    (h0 : (p : Int)^s ∣ F 0) (law : TaylorAt F p s 0 c) :
    ∀ t : Nat, (p : Int)^s ∣ F t := by
  intro t
  have h := law 0 t
  rw [Nat.pow_zero,Nat.one_mul,Nat.zero_add,Nat.add_zero] at h
  have h' := h.reduceModulus (power_dvd_succ (p : Int) s)
  apply h'.dvd_iff.mpr
  exact Int.dvd_add h0 (Int.dvd_mul_of_dvd_left (Int.dvd_mul_right _ _))

theorem rootClassThroughFromOrigin (F : Nat → Int) (p s depth : Nat) (c inv : Int)
    (hp : 1 < p) (hd : 0 < depth) (unit : Congruent (p : Int) (c*inv) 1)
    (origin : (p : Int)^s ∣ F 0) (law : TaylorThrough F p s depth c) :
    ∀ e ≤ depth, ∃ r, RootClass F p s e r :=
  rootClassThrough F p s depth c inv hp unit (baseFromOrigin origin (law 0 hd)) law

/-- Missing the next residue after surviving the parent fixes the exact
valuation at the parent power, even if the value itself is huge. -/
theorem RootClass.exactAtWrongDigit {F : Nat → Int} {p s e r u : Nat}
    (hr : RootClass F p s e r) (hu : RootClass F p s (e+1) u)
    (t : Nat) (parent : t%p^e=r) (wrong : t%p^(e+1)≠u) :
    (p : Int)^(s+e) ∣ F t ∧ ¬ (p : Int)^(s+e+1) ∣ F t := by
  exact ⟨(hr.divides_iff t).mpr parent, fun h => wrong ((hu.divides_iff t).mp h)⟩

end MovingOffset.ClockLift
