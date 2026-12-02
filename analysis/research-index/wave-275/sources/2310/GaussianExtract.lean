import Descent

namespace GaussianExtract

open D13Descent (Gaussian Integral product2 integral_monic integral_square_root)

def nrm (u v : Int) : Int := u^2 + v^2

def center (u v : Int) (a s d t : Rat) : Gaussian :=
  let n : Rat := nrm u v
  ⟨(u*(s-n*a)-v*(t-n*d))/(2*n), (v*(s-n*a)+u*(t-n*d))/(2*n)⟩

def pMinus (u v : Int) (a s d t : Rat) : Gaussian :=
  let w := center u v a s d t
  product2 w.re w.im (w.re+u*a-v*d) (w.im+v*a+u*d)

def pPlus (u v : Int) (a s d t : Rat) : Gaussian :=
  let w := center u v a s d t
  product2 (w.re+u*a) (w.im+v*a) (w.re-v*d) (w.im+u*d)

def trace (u v : Int) (a s d t : Rat) : Rat :=
  let n : Rat := nrm u v
  ((n*a)^2+s^2+(n*d)^2+t^2)/(2*n)

local macro "push_casts" : tactic =>
  `(tactic| simp only [Rat.intCast_add, Rat.intCast_sub, Rat.intCast_mul,
    Rat.intCast_pow, Rat.intCast_natCast, Rat.intCast_ofNat, Rat.intCast_neg] at *)

private theorem rational_norm (u v : Int) :
    (nrm u v : Rat) = (u : Rat)^2 + (v : Rat)^2 := by
  simp [nrm, Rat.intCast_add, Rat.intCast_pow]

private theorem mul_ne_zero {x y : Rat} (hx : x ≠ 0) (hy : y ≠ 0) :
    x*y ≠ 0 := fun h => (Rat.mul_eq_zero.mp h).elim hx hy

private theorem cancel {n x y : Rat} (hn : n ≠ 0) (h : n*x = n*y) : x = y := by
  have eq := congrArg (fun q : Rat => n⁻¹*q) h
  simpa only [← Rat.mul_assoc, Rat.inv_mul_cancel n hn, Rat.one_mul] using eq

private theorem scale (u v : Int) (h : nrm u v ≠ 0) (x : Rat) :
    (2*(nrm u v : Rat))*(x/(2*(nrm u v : Rat))) = x := by
  rw [Rat.mul_comm, Rat.div_mul_cancel]
  exact mul_ne_zero (by decide) (by simpa using h)

private theorem center_balance (u v : Int) (hn : nrm u v ≠ 0) (a s d t : Rat) :
    let w := center u v a s d t
    2*(u*w.re+v*w.im)=s-(nrm u v : Rat)*a ∧
    2*(u*w.im-v*w.re)=t-(nrm u v : Rat)*d := by
  let n : Rat := nrm u v
  let w := center u v a s d t
  have hx : (2*n)*w.re = u*(s-n*a)-v*(t-n*d) := scale u v hn _
  have hy : (2*n)*w.im = v*(s-n*a)+u*(t-n*d) := scale u v hn _
  change 2*(u*w.re+v*w.im)=s-n*a ∧ 2*(u*w.im-v*w.re)=t-n*d
  have hn' : n ≠ 0 := by simpa [n] using hn
  constructor
  · apply (cancel (n := n) hn')
    calc
      n*(2*(u*w.re+v*w.im)) = u*((2*n)*w.re)+v*((2*n)*w.im) := by grind only
      _ = n*(s-n*a) := by rw [hx,hy]; grind only [rational_norm u v]
  · apply (cancel (n := n) hn')
    calc
      n*(2*(u*w.im-v*w.re)) = u*((2*n)*w.im)-v*((2*n)*w.re) := by grind only
      _ = n*(t-n*d) := by rw [hx,hy]; grind only [rational_norm u v]

/-- The normalization uses the actual norm of the chosen oriented Gaussian factor. -/
theorem minus_norm (u v : Int) (hn : nrm u v ≠ 0) (a s d t : Rat) :
    (pMinus u v a s d t).norm = (trace u v a s d t)^2-(a*s+d*t)^2 := by
  let n : Rat := nrm u v
  let w := center u v a s d t
  let x := w.re
  let y := w.im
  let X : Rat := x+u*a-v*d
  let Y : Rat := y+v*a+u*d
  have rb : 2*(u*x+v*y)=s-n*a := (center_balance u v hn a s d t).1
  have ib : 2*(u*y-v*x)=t-n*d := (center_balance u v hn a s d t).2
  have nr : (u : Rat)^2 + (v : Rat)^2 = n := (rational_norm u v).symm
  have tr : (2*n)*trace u v a s d t = (n*a)^2+s^2+(n*d)^2+t^2 := scale u v hn _
  have hnn : (2*n) ≠ 0 := mul_ne_zero (by decide) (by simpa [n] using hn)
  have low : 2*(x^2+y^2) = trace u v a s d t-(a*s+d*t) := by
    apply (cancel (n := 2*n) hnn)
    calc
      (2*n)*(2*(x^2+y^2)) = (2*(u*x+v*y))^2+(2*(u*y-v*x))^2 := by grind only
      _ = (2*n)*(trace u v a s d t-(a*s+d*t)) := by rw [rb,ib]; grind only
  have incr : X^2+Y^2 = x^2+y^2+a*(2*(u*x+v*y))+d*(2*(u*y-v*x))+n*(a^2+d^2) := by
    dsimp [X,Y]
    grind only
  have high : 2*(X^2+Y^2) = trace u v a s d t+(a*s+d*t) := by rw [incr,rb,ib]; grind only
  change (2*(x*X-y*Y))^2+(2*(x*Y+y*X))^2 = _
  calc
    _ = (2*(x^2+y^2))*(2*(X^2+Y^2)) := by grind only
    _ = _ := by rw [low,high]; grind only

theorem orientation_difference (u v : Int) (a s d t : Rat) :
    (pPlus u v a s d t).re-(pMinus u v a s d t).re = ((-4*u*v : Int) : Rat)*a*d ∧
    (pPlus u v a s d t).im-(pMinus u v a s d t).im = ((2*(u^2-v^2) : Int) : Rat)*a*d := by
  simp only [pMinus,pPlus,product2]
  push_casts
  constructor <;> grind only

theorem scale_integral_iff (a : Rat) (k : Int) :
    Integral ((k : Rat)*a) ↔ (a.den : Int) ∣ k := by
  have frac := Rat.num_divInt_den a
  rw [Rat.divInt_eq_div, Rat.intCast_natCast] at frac
  have nz : (a.den : Rat) ≠ 0 := by simp [a.den_nz]
  have mul : a*(a.den : Rat) = (a.num : Rat) := by
    conv => lhs; lhs; rw [← frac]
    exact Rat.div_mul_cancel nz
  constructor
  · rintro ⟨m,hm⟩
    have eq : k*a.num=m*(a.den : Int) := by
      apply Rat.intCast_inj.mp
      push_casts
      grind only
    have dvd : (a.den : Int) ∣ a.num*k := ⟨m, by grind only⟩
    have reduced : Int.gcd a.num (a.den : Int) = 1 := a.reduced
    have cut := Int.dvd_gcd_mul_iff_dvd_mul.mpr dvd
    rwa [Int.gcd_comm, reduced, Int.ofNat_one, Int.one_mul] at cut
  · rintro ⟨m,hm⟩
    refine ⟨m*a.num,?_⟩
    have hk := congrArg (fun j : Int => (j : Rat)) hm
    push_casts
    grind only

/-- P- alone detects the norm-scaled real factor and the paired real factor. -/
theorem norm_scaled_support (u v : Int) (hn : nrm u v ≠ 0)
    (a s : Rat) (d t A : Int) (ha : a*s=(A : Rat))
    (hm : (pMinus u v a s d t).integral) :
    Integral (trace u v a s d t) ∧ Integral ((nrm u v : Rat)*a) ∧ Integral s := by
  let n := nrm u v
  obtain ⟨⟨b,hb⟩,⟨c,hc⟩⟩ := hm
  have hnrm := minus_norm u v hn a s d t
  unfold Gaussian.norm at hnrm
  rw [← hb,← hc,ha] at hnrm
  have hU : Integral ((trace u v a s d t)^2) := by
    refine ⟨b^2+c^2+(A+d*t)^2,?_⟩
    push_casts
    grind only
  obtain ⟨j,hj⟩ := integral_square_root hU
  have tr : (2*(n : Rat))*trace u v a s d t =
      ((n : Rat)*a)^2+s^2+((n : Rat)*(d : Rat))^2+(t : Rat)^2 := scale u v hn _
  have sumsq : Integral (((n : Rat)*a+s)^2) := by
    refine ⟨2*n*j-(n*d)^2-t^2+2*n*A,?_⟩
    push_casts
    grind only
  obtain ⟨l,hl⟩ := integral_square_root sumsq
  have f : ((n : Rat)*a)^2-(l : Rat)*((n : Rat)*a)+(n*A : Int) = 0 := by
    push_casts
    grind only
  have g : s^2-(l : Rat)*s+(n*A : Int) = 0 := by
    push_casts
    grind only
  exact ⟨⟨j,hj⟩,integral_monic _ l (n*A) f,integral_monic _ l (n*A) g⟩

/-- The prime-independent bound before canceling the orientation coefficients. -/
theorem raw_denominator_bound (u v : Int) (hn : nrm u v ≠ 0)
    (a s : Rat) (d t A : Int) (ha : a*s=(A : Rat))
    (hm : (pMinus u v a s d t).integral) (hp : (pPlus u v a s d t).integral) :
    ∃ si : Int, (si : Rat) = s ∧ a.den ∣ si.natAbs ∧
      a.den ∣ Int.gcd (nrm u v) (2*(u^2-v^2)*d) := by
  obtain ⟨_,hNa,⟨si,hs⟩⟩ := norm_scaled_support u v hn a s d t A ha hm
  obtain ⟨⟨m,hm⟩,⟨p,hp⟩⟩ := hm.2, hp.2
  have e := (orientation_difference u v a s d t).2
  rw [← hm,← hp] at e
  have hi : Integral (((2*(u^2-v^2)*d : Int) : Rat)*a) := by
    refine ⟨p-m,?_⟩
    push_casts
    grind only
  have hsprod : Integral ((si : Rat)*a) := by
    refine ⟨A,?_⟩
    rw [hs,Rat.mul_comm,ha]
  exact ⟨si,hs,Int.ofNat_dvd_left.mp ((scale_integral_iff a si).mp hsprod),
    Int.dvd_gcd ((scale_integral_iff ..).mp hNa) ((scale_integral_iff ..).mp hi)⟩

/-- A direct square-divisor definition sufficient for the squarefree corollary. -/
def SquareFree (n : Int) : Prop := ∀ k : Nat, (k : Int)^2 ∣ n → k = 1

theorem primitive_of_squarefree (u v : Int) (h : SquareFree (nrm u v)) :
    Int.gcd u v = 1 := by
  apply h
  obtain ⟨b,hb⟩ := Int.gcd_dvd_left u v
  obtain ⟨c,hc⟩ := Int.gcd_dvd_right u v
  exact ⟨b^2+c^2,by unfold nrm; rw [hb,hc]; grind only⟩

theorem orientation_unit (u v : Int) (hpr : Int.gcd u v = 1) (hodd : nrm u v % 2 = 1) :
    Int.gcd (nrm u v) (2*(u^2-v^2)) = 1 := by
  let n := nrm u v
  have htwo : Int.gcd n 2 = 1 := by
    have h : n=2*(n/2)+1 := by omega
    conv => lhs; lhs; rw [h]
    rw [Int.gcd_mul_left_add_left]
    decide
  rw [Int.gcd_mul_right_right_of_gcd_eq_one htwo]
  apply Int.gcd_eq_one_iff.mpr
  intro k kn kb
  have hk2 : Int.gcd k 2 = 1 := by
    have e := Int.gcd_dvd_gcd_of_dvd_left 2 kn
    change Int.gcd k 2 ∣ Int.gcd n 2 at e
    rwa [htwo,Nat.dvd_one] at e
  have drop {m : Int} (hm : k ∣ 2*m) : k ∣ m := by
    have h := Int.dvd_gcd_mul_iff_dvd_mul.mpr hm
    rwa [hk2,Int.ofNat_one,Int.one_mul] at h
  have kv : k ∣ v^2 := drop (by
    have h := Int.dvd_sub kn kb
    rwa [show n-(u^2-v^2)=2*v^2 by dsimp [n,nrm]; grind only] at h)
  have ku : k ∣ u^2 := by
    have h := Int.dvd_add kb kv
    rwa [show u^2-v^2+v^2=u^2 by grind only] at h
  have h := Int.dvd_coe_gcd ku kv
  rwa [Int.pow_gcd_pow,hpr] at h

/-- For two rational axes the two outputs still pin the cross product.
This fact does not imply a bound on either factor's separate denominator. -/
theorem cross_product_integral (u v : Int) (hp : Int.gcd u v = 1)
    (ho : nrm u v%2=1) (a s d t : Rat)
    (hm : (pMinus u v a s d t).integral) (hq : (pPlus u v a s d t).integral) :
    Integral (2*(a*d)) := by
  let R : Int := -2*u*v
  let I : Int := u^2-v^2
  have hcop : Int.gcd (nrm u v) I=1 := by
    have h := orientation_unit u v hp ho
    have sub := Int.gcd_dvd_gcd_of_dvd_right (nrm u v) (show I ∣ 2*I from ⟨2,by grind only⟩)
    change Int.gcd (nrm u v) I ∣ Int.gcd (nrm u v) (2*I) at sub
    rwa [h,Nat.dvd_one] at sub
  have ri : Int.gcd R I=1 := by
    apply Int.gcd_eq_one_iff.mpr
    intro k kr ki
    have hh : nrm u v^2 = R^2+I^2 := by dsimp [nrm,R,I]; grind only
    obtain ⟨rr,hr⟩ := kr
    obtain ⟨ii,hi⟩ := ki
    have kn : k ∣ nrm u v^2 := ⟨k*(rr^2+ii^2),by rw [hh,hr,hi]; grind only⟩
    have both := Int.dvd_coe_gcd kn (show k ∣ I from ⟨ii,hi⟩)
    rwa [Int.gcd_pow_left_of_gcd_eq_one (k := 2) hcop,Int.ofNat_one] at both
  obtain ⟨⟨mr,hmr⟩,⟨mi,hmi⟩⟩ := hm
  obtain ⟨⟨pr,hpr⟩,⟨pi,hpi⟩⟩ := hq
  have ⟨re,im⟩ := orientation_difference u v a s d t
  rw [← hmr,← hpr] at re
  rw [← hmi,← hpi] at im
  let b : Rat := 2*(a*d)
  have br : Integral ((R : Rat)*b) := by
    refine ⟨pr-mr,?_⟩
    dsimp [R,b]
    push_casts
    grind only
  have bi : Integral ((I : Rat)*b) := by
    refine ⟨pi-mi,?_⟩
    dsimp [I,b]
    push_casts
    grind only
  have bd := Int.dvd_gcd ((scale_integral_iff b R).mp br) ((scale_integral_iff b I).mp bi)
  have bd1 : b.den ∣ 1 := ri ▸ bd
  have h := (scale_integral_iff b 1).mpr (Int.ofNat_dvd.mpr bd1)
  simpa only [Rat.intCast_one,Rat.one_mul] using h

/-- All reduced denominator primes lie among the common divisors of the
chosen Gaussian norm, the other first factor, and the recovered partner. -/
theorem denominator_support (u v : Int) (hn : nrm u v ≠ 0)
    (hpr : Int.gcd u v = 1) (hodd : nrm u v % 2 = 1)
    (a s : Rat) (d t A : Int) (ha : a*s=(A : Rat))
    (hm : (pMinus u v a s d t).integral) (hp : (pPlus u v a s d t).integral) :
    ∃ si : Int, (si : Rat) = s ∧ a.den ∣ si.natAbs ∧ a.den ∣ Int.gcd (nrm u v) d := by
  obtain ⟨si,hs,ds,dd⟩ := raw_denominator_bound u v hn a s d t A ha hm hp
  rw [Int.gcd_mul_right_right_of_gcd_eq_one (orientation_unit u v hpr hodd)] at dd
  exact ⟨si,hs,ds,dd⟩

/-- A rational Gaussian number whose square is Gaussian integral is itself integral. -/
theorem gaussian_square_integral (x y : Rat)
    (re : Integral (x^2-y^2)) (im : Integral (2*x*y)) :
    Integral x ∧ Integral y := by
  obtain ⟨r,hr⟩ := re
  obtain ⟨i,hi⟩ := im
  have nn : Integral ((x^2+y^2)^2) := by
    refine ⟨r^2+i^2,?_⟩
    push_casts
    grind only
  obtain ⟨n,hn⟩ := integral_square_root nn
  have small (q : Rat) (h : Integral (2*q^2)) : Integral q := by
    have hd := (scale_integral_iff (q^2) 2).mp h
    rw [Rat.den_pow] at hd
    have dl : q.den^2 ≤ 2 := Nat.le_of_dvd (by decide) (Int.ofNat_dvd.mp hd)
    have notlarge : ¬ 2 ≤ q.den := fun large =>
      (by decide : ¬ (4 : Nat) ≤ 2) (Nat.le_trans (Nat.pow_le_pow_left large 2) dl)
    have pos := q.den_pos
    have hd1 : q.den=1 := by omega
    exact ⟨q.num,Rat.ext rfl hd1.symm⟩
  constructor <;> apply small
  · refine ⟨n+r,?_⟩
    push_casts
    grind only
  · refine ⟨n-r,?_⟩
    push_casts
    grind only

private theorem square_mod2 (x : Int) : x^2 % 2 = x%2 := by
  rw [show x^2=x*x by grind only, Int.mul_emod]
  have h : x%2=0 ∨ x%2=1 := by omega
  rcases h with h|h <;> simp [h]

/-- After both first factors are integral, square-root descent leaves only
a parity gate. No squarefreeness assumption is used here. -/
theorem center_parity_gate (u v : Int) (hn : nrm u v ≠ 0) (hodd : nrm u v % 2 = 1)
    (a s d t : Int) (hm : (pMinus u v a s d t).integral) :
    (center u v a s d t).integral ↔ d%2=t%2 := by
  let w := center u v a s d t
  let X : Int := u*a-v*d
  let Y : Int := v*a+u*d
  have ib : 2*(u*w.im-v*w.re)=t-(nrm u v : Rat)*d :=
    (center_balance u v hn a s d t).2
  have oddDiff : (t-nrm u v*d)%2=(t-d)%2 := by
    rw [Int.sub_emod t (nrm u v*d) 2, Int.mul_emod (nrm u v) d 2, hodd]
    simp [Int.sub_emod]
  have opposite : u%2+v%2=1 := by
    unfold nrm at hodd
    rw [Int.add_emod, square_mod2, square_mod2] at hodd
    omega
  constructor
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
    change (x : Rat)=w.re at hx
    change (y : Rat)=w.im at hy
    rw [← hx,← hy] at ib
    have he : 2*(u*y-v*x)=t-nrm u v*d := by
      apply Rat.intCast_inj.mp
      push_casts
      exact ib
    have div : (t-nrm u v*d)%2=0 := by rw [← he]; omega
    rw [oddDiff] at div
    omega
  · intro same
    obtain ⟨⟨m,hm⟩,⟨n,hn'⟩⟩ := hm
    have hmr : (m : Rat)=2*(w.re*(w.re+(X : Rat))-w.im*(w.im+(Y : Rat))) := by
      change (m : Rat)=2*(w.re*(w.re+u*a-v*d)-w.im*(w.im+v*a+u*d)) at hm
      dsimp [X,Y]
      push_casts
      grind only
    have hni : (n : Rat)=2*(w.re*(w.im+(Y : Rat))+w.im*(w.re+(X : Rat))) := by
      change (n : Rat)=2*(w.re*(w.im+v*a+u*d)+w.im*(w.re+u*a-v*d)) at hn'
      dsimp [X,Y]
      push_casts
      grind only
    obtain ⟨⟨b,hb⟩,⟨c,hc⟩⟩ :=
      gaussian_square_integral (2*w.re+(X : Rat)) (2*w.im+(Y : Rat))
        ⟨2*m+X^2-Y^2,by push_casts; grind only⟩ ⟨2*n+2*X*Y,by push_casts; grind only⟩
    let x := b-X
    let y := c-Y
    have hx : (x : Rat)=2*w.re := by dsimp [x]; push_casts; grind only
    have hy : (y : Rat)=2*w.im := by dsimp [y]; push_casts; grind only
    have p : x^2-y^2+2*(x*X-y*Y)=2*m := by
      apply Rat.intCast_inj.mp
      push_casts
      rw [hx,hy]
      grind only
    have hxy : x%2=y%2 := by
      have h : x^2-y^2=2*(m-(x*X-y*Y)) := by grind only
      have e : (x^2-y^2)%2=0 := by rw [h]; omega
      exact (square_mod2 x).symm.trans
        ((Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr e).trans (square_mod2 y))
    have phase : u*y-v*x=t-nrm u v*d := by
      apply Rat.intCast_inj.mp
      push_casts
      rw [hx,hy]
      grind only
    have e : (u*y-v*x)%2=0 := by rw [phase,oddDiff]; omega
    rw [Int.sub_emod, Int.mul_emod u y, Int.mul_emod v x, hxy] at e
    have hx2 : x%2=0 := by
      by_cases h : x%2=0
      · exact h
      have oddY : y%2=1 := by omega
      rw [oddY, Int.mul_one, Int.mul_one] at e
      omega
    have hy2 : y%2=0 := by omega
    refine ⟨⟨x/2,?_⟩,⟨y/2,?_⟩⟩
    · have half : (x/2)*2=x := by omega
      have h := congrArg (fun z : Int => (z : Rat)) half
      push_casts
      grind only
    · have half : (y/2)*2=y := by omega
      have h := congrArg (fun z : Int => (z : Rat)) half
      push_casts
      grind only

/-- Extraction with the other first factor a unit modulo the odd primitive
norm.  The parity hypothesis is exactly what supplies the integral center. -/
theorem integral_outputs_iff (u v : Int) (hn : nrm u v ≠ 0)
    (hpr : Int.gcd u v = 1) (hodd : nrm u v % 2 = 1)
    (a s : Rat) (d t A : Int) (ha : a*s=(A : Rat)) (pa : 0 < a)
    (hunit : Int.gcd (nrm u v) d=1) (hpar : d%2=t%2) :
    (pMinus u v a s d t).integral ∧ (pPlus u v a s d t).integral ↔
      ∃ ai si : Int, 0 < ai ∧ ai*si=A ∧ (ai : Rat)=a ∧ (si : Rat)=s ∧
        (center u v a s d t).integral := by
  constructor
  · rintro ⟨hm,hp⟩
    obtain ⟨si,hs,_,hd⟩ := denominator_support u v hn hpr hodd a s d t A ha hm hp
    rw [hunit] at hd
    obtain ⟨ai,aa⟩ := (scale_integral_iff a 1).mpr (Int.ofNat_dvd.mpr hd)
    rw [Rat.intCast_one, Rat.one_mul] at aa
    have ip : ai*si=A := by
      apply Rat.intCast_inj.mp
      simpa only [Rat.intCast_mul, aa, hs] using ha
    refine ⟨ai,si,Rat.intCast_pos.mp (aa.symm ▸ pa),ip,aa,hs,?_⟩
    rw [← aa,← hs] at hm ⊢
    exact (center_parity_gate u v hn hodd ai si d t hm).mpr hpar
  · rintro ⟨ai,si,_,_,aa,_,⟨⟨x,hx⟩,⟨y,hy⟩⟩⟩
    simp only [pMinus,pPlus]
    rw [← hx,← hy,← aa]
    refine ⟨⟨⟨2*(x*(x+u*ai-v*d)-y*(y+v*ai+u*d)),?_⟩,
             ⟨2*(x*(y+v*ai+u*d)+y*(x+u*ai-v*d)),?_⟩⟩,
            ⟨⟨2*((x+u*ai)*(x-v*d)-(y+v*ai)*(y+u*d)),?_⟩,
             ⟨2*((x+u*ai)*(y+u*d)+(y+v*ai)*(x-v*d)),?_⟩⟩⟩
    all_goals simp only [product2,Rat.intCast_add,Rat.intCast_sub,
      Rat.intCast_mul,Rat.intCast_ofNat]

/-- Squarefree norms automatically provide primitive orientation, with no
factorization of the norm used by the extraction proof. -/
theorem squarefree_outputs_iff (u v : Int) (hsf : SquareFree (nrm u v))
    (hodd : nrm u v%2=1) (a s : Rat) (d t A : Int) (ha : a*s=(A : Rat))
    (pa : 0<a) (hunit : Int.gcd (nrm u v) d=1) (hpar : d%2=t%2) :
    (pMinus u v a s d t).integral ∧ (pPlus u v a s d t).integral ↔
      ∃ ai si : Int, 0 < ai ∧ ai*si=A ∧ (ai : Rat)=a ∧ (si : Rat)=s ∧
        (center u v a s d t).integral :=
  integral_outputs_iff u v (by omega) (primitive_of_squarefree u v hsf)
    hodd a s d t A ha pa hunit hpar

end GaussianExtract

#print axioms GaussianExtract.primitive_of_squarefree
#print axioms GaussianExtract.cross_product_integral
#print axioms GaussianExtract.denominator_support
#print axioms GaussianExtract.gaussian_square_integral
#print axioms GaussianExtract.center_parity_gate
#print axioms GaussianExtract.integral_outputs_iff

#print axioms GaussianExtract.squarefree_outputs_iff
