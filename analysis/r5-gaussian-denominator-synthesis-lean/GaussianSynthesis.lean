import GaussianCoupled

namespace GaussianSynthesis

open D13Descent (Integral Gaussian product2)
open GaussianExtract (nrm center pMinus pPlus scale_integral_iff)

local macro "push_casts" : tactic =>
  `(tactic| simp only [Rat.intCast_add, Rat.intCast_sub, Rat.intCast_mul,
    Rat.intCast_pow, Rat.intCast_natCast, Rat.intCast_ofNat, Rat.intCast_neg] at *)

private theorem bezout (m n : Nat) :
    ∃ x y : Int, (m.gcd n : Int)=(m : Int)*x+(n : Int)*y := by
  induction m using Nat.strongRecOn generalizing n with
  | ind m ih =>
    by_cases hm : m=0
    · subst m
      exact ⟨0,1,by simp⟩
    obtain ⟨x,y,eq⟩ := ih (n%m) (Nat.mod_lt _ (by omega)) m
    have emod : (n%m : Nat) + m*(n/m)=n := Nat.mod_add_div n m
    have emod' := congrArg (fun k : Nat => (k : Int)) emod
    simp only [Int.natCast_add,Int.natCast_mul] at emod'
    refine ⟨y-(n/m : Nat)*x,x,?_⟩
    rw [Nat.gcd_rec m n,eq]
    grind only

/-- Constructive CRT. A full extra period makes the representative positive. -/
theorem positive_crt (m n : Nat) (hm : 0<m) (hn : 0<n) (hc : m.gcd n=1) (a b : Int) :
    ∃ r : Int, 0<r ∧ (m : Int) ∣ r-a ∧ (n : Int) ∣ r-b := by
  obtain ⟨x,y,e⟩ := bezout m n
  rw [hc] at e
  let z := a*(n : Int)*y+b*(m : Int)*x
  let M := (m : Int)*(n : Int)
  let r := z%M+M
  have hM : 0<M := Int.mul_pos (by omega) (by omega)
  have h1 : (m : Int) ∣ z-a := ⟨x*(b-a),by dsimp [z]; grind only⟩
  have h2 : (n : Int) ∣ z-b := ⟨y*(a-b),by dsimp [z]; grind only⟩
  have h3 : M ∣ r-z := by
    have h := Int.dvd_add (Int.dvd_emod_sub_self (x := z) (m := M)) (Int.dvd_refl M)
    rwa [show z%M-z+M=r-z by dsimp [r]; grind only] at h
  have h4 (j k : Int) (hj : j ∣ M) (hk : j ∣ z-k) : j ∣ r-k := by
    have h := Int.dvd_add (Int.dvd_trans hj h3) hk
    rwa [show r-z+(z-k)=r-k by grind only] at h
  exact ⟨r,by have := Int.emod_nonneg z (by omega : M≠0); dsimp [r]; omega,
    h4 _ _ ⟨n,rfl⟩ h1,h4 _ _ ⟨m,by dsimp [M]; grind only⟩ h2⟩

private theorem gcd_odd_two (p : Int) (h : p%2=1) : Int.gcd p 2=1 := by
  have hp : p=2*(p/2)+1 := by omega
  conv => lhs; lhs; rw [hp]
  rw [Int.gcd_mul_left_add_left]
  decide

private theorem square_cong (m k r b : Int) (h : m ∣ r^2+1) (hb : m ∣ b-k*r) :
    m ∣ b^2+k^2 := by
  obtain ⟨x,hx⟩ := h
  obtain ⟨y,hy⟩ := hb
  exact ⟨k^2*x+y*(b+k*r),by grind only⟩

/-- An explicitly lifted square root of -1 at every power of an odd base.
Neither primality nor any distribution theorem is used in the lift. -/
theorem minusOne_power (p : Int) (odd : p%2=1)
    (seed : ∃ r : Int, p ∣ r^2+1) (h : Nat) :
    ∃ r : Int, p^h ∣ r^2+1 := by
  cases h with
  | zero => exact ⟨0,by simp⟩
  | succ h =>
    induction h with
    | zero =>
      change ∃ r : Int, p^1 ∣ r^2+1
      rwa [Int.pow_one]
    | succ h ih =>
      obtain ⟨r,b,hb⟩ := ih
      let c := (p+1)/2
      let e := r^2+1
      let H := p^(h+1)
      let w := r*(1+c*e)
      have cc : 1-2*c= -p := by dsimp [c]; omega
      have he : e=H*b := hb
      have hp : H=p^h*p := Int.pow_succ p h
      have poly : w^2+1=(1-2*c)*e+e^2*(2*c-c^2+c^2*e) := by
        dsimp [w,e]
        grind only
      refine ⟨w,-b+p^h*b^2*(2*c-c^2+c^2*e),?_⟩
      rw [Int.pow_succ p (h+1),poly,cc]
      change _ = (H*p)*_
      grind only

private theorem gcd_coord (u v : Int) (h : Int.gcd u v=1) :
    Int.gcd (nrm u v) u=1 ∧ Int.gcd (nrm u v) v=1 := by
  constructor
  · unfold nrm
    rw [Int.pow_succ u 1,Int.pow_one, Int.gcd_mul_left_add_left,Int.gcd_pow_left_of_gcd_eq_one]
    rw [Int.gcd_comm,h]
  · unfold nrm
    rw [Int.pow_succ v 1,Int.pow_one, Int.gcd_add_mul_right_left,Int.gcd_pow_left_of_gcd_eq_one h]

private theorem cancel {n x y : Rat} (hn : n ≠ 0) (h : n*x=n*y) : x=y := by
  have eq := congrArg (fun q : Rat => n⁻¹*q) h
  simpa only [← Rat.mul_assoc,Rat.inv_mul_cancel n hn,Rat.one_mul] using eq

private theorem prod_nz {x y : Rat} (hx : x ≠ 0) (hy : y ≠ 0) : x*y≠0 :=
  fun h => (Rat.mul_eq_zero.mp h).elim hx hy

private theorem scaled_fraction (p : Int) (q : Rat) (hq : q≠0) :
    q*((p : Rat)/q)=(p : Rat) := by rw [Rat.mul_comm,Rat.div_mul_cancel hq]

private theorem den_value (p : Int) (q : Nat) (hn : q≠0)
    (h : Int.gcd (q : Int) p=1) : (((p : Rat)/(q : Rat)).den)=q := by
  rw [← Rat.intCast_natCast,← Rat.divInt_eq_div,Rat.den_divInt,
    if_neg (by omega : (q : Int) ≠ 0),h,Int.natAbs_natCast,Nat.div_one]

private theorem integral_of_scales (r : Rat) (m n : Int) (h : Int.gcd m n=1)
    (hm : Integral ((m : Rat)*r)) (hn : Integral ((n : Rat)*r)) : Integral r := by
  have d := Int.dvd_gcd ((scale_integral_iff r m).mp hm) ((scale_integral_iff r n).mp hn)
  rw [h] at d
  have i := (scale_integral_iff r 1).mpr (Int.ofNat_dvd.mpr d)
  simpa only [Rat.intCast_one,Rat.one_mul] using i

/-- The two CRT conditions modulo 2N clear the center with scale D*E.
These signed residues work for both coordinates and either orientation. -/
private theorem oriented_center (u v D E K L : Int)
    (oddD : D%2=1) (oddE : E%2=1)
    (hk : 2*nrm u v ∣ K-2*v*E^2) (hl : 2*nrm u v ∣ L-(2*u*D^2+nrm u v)) :
    let N := nrm u v
    let X := K*D^2-N*(2*E^2)
    let Y := L*E^2-N*D^2
    (2*N ∣ u*X-v*Y) ∧ (2*N ∣ v*X+u*Y) := by
  let N := nrm u v
  let X := K*D^2-N*(2*E^2)
  let Y := L*E^2-N*D^2
  have hn : N=u^2+v^2 := rfl
  obtain ⟨k,hk⟩ := hk
  obtain ⟨l,hl⟩ := hl
  have ee (h : Int) (odd : h%2=1) : h^2%2=1 := by
    rw [Int.pow_succ h 1,Int.pow_one,Int.mul_emod,odd]
    decide
  have ev : (2 : Int) ∣ E^2-D^2 := by
    apply Int.dvd_iff_emod_eq_zero.mpr
    rw [Int.sub_emod,ee _ oddE,ee _ oddD]
    decide
  obtain ⟨b,hb⟩ := ev
  let c := k*D^2-E^2
  let f := l*E^2+b
  have x : X=2*v*(D*E)^2+(2*N)*c := by dsimp only [X,c]; grind only
  have y : Y=2*u*(D*E)^2+(2*N)*f := by dsimp only [Y,f]; grind only
  change (2*N ∣ u*X-v*Y) ∧ (2*N ∣ v*X+u*Y)
  exact ⟨⟨u*c-v*f,by rw [x,y]; grind only⟩,⟨(D*E)^2+v*c+u*f,by rw [x,y]; grind only⟩⟩

private theorem phase_scaling (u v : Int) (hn : nrm u v≠0) (a s d t : Rat)
    (C I : Int)
    (hc : (C : Rat)=(s^2+((nrm u v : Rat)*d)^2)-(t^2+((nrm u v : Rat)*a)^2))
    (hi : (I : Rat)=2*(s*t-((nrm u v : Rat)*a)*((nrm u v : Rat)*d))) :
    Integral (((2*nrm u v^2 : Int) : Rat)*(pMinus u v a s d t).re) ∧
      Integral (((2*nrm u v^2 : Int) : Rat)*(pMinus u v a s d t).im) := by
  have ⟨rr,ii⟩ := GaussianCoupled.signed_diagonals u v hn a s d t
  rw [← hc] at rr
  rw [← hi] at ii
  refine ⟨⟨(u^2-v^2)*C-2*u*v*I,?_⟩,⟨2*u*v*C+(u^2-v^2)*I,?_⟩⟩
  all_goals
    have nr : (nrm u v : Rat)=(u : Rat)^2+(v : Rat)^2 := by
      simp only [nrm,Rat.intCast_add,Rat.intCast_pow]
    push_casts
    grind only

/-- The two positive lifts can be chosen independently. Their respective
moduli are E²,2N and D²,2N. -/
private theorem select_lifts (u v : Int) (N D E : Nat)
    (hN : 0<N) (hD : 0<D) (hE : 0<E)
    (dM : D.gcd (2*N)=1) (eM : E.gcd (2*N)=1)
    (rD rE : Int) :
    ∃ K L : Int, 0<K ∧ 0<L ∧
      (E : Int)^2 ∣ K-(N : Int)*rE ∧
      (D : Int)^2 ∣ L-2*(N : Int)*rD ∧
      2*(N : Int) ∣ K-2*v*(E : Int)^2 ∧
      2*(N : Int) ∣ L-(2*u*(D : Int)^2+(N : Int)) := by
  obtain ⟨K,pk,kr,kp⟩ := positive_crt (E^2) (2*N) (Nat.pow_pos hE) (by omega)
    (Nat.gcd_pow_left_of_gcd_eq_one eM) (N*rE) (2*v*(E : Int)^2)
  obtain ⟨L,pl,lr,lp⟩ := positive_crt (D^2) (2*N) (Nat.pow_pos hD) (by omega)
    (Nat.gcd_pow_left_of_gcd_eq_one dM) (2*(N : Int)*rD) (2*u*(D : Int)^2+N)
  simp only [Int.natCast_pow,Int.natCast_mul] at kr kp lr lp
  exact ⟨K,L,pk,pl,kr,lr,kp,lp⟩

private theorem product_scale (F r i R I : Int) (x y X Y : Rat)
    (hr : (F : Rat)*x=(r : Rat)) (hi : (F : Rat)*y=(i : Rat))
    (hR : (F : Rat)*X=(R : Rat)) (hI : (F : Rat)*Y=(I : Rat)) :
    Integral (((F^2 : Int) : Rat)*(product2 x y X Y).re) ∧
      Integral (((F^2 : Int) : Rat)*(product2 x y X Y).im) := by
  refine ⟨⟨2*(r*R-i*I),?_⟩,⟨2*(r*I+i*R),?_⟩⟩
  all_goals
    simp only [product2]
    push_casts
    grind only

private theorem oriented_scaling (u v D E K L : Int) (hN : nrm u v≠0)
    (oddD : D%2=1) (oddE : E%2=1)
    (hk : 2*nrm u v ∣ K-2*v*E^2) (hl : 2*nrm u v ∣ L-(2*u*D^2+nrm u v))
    (a s d t : Rat)
    (ha : (D : Rat)*a=(2*E : Int)) (hs : (E : Rat)*s=(K*D : Int))
    (hd : (E : Rat)*d=(D : Rat)) (ht : (D : Rat)*t=(L*E : Int)) :
    Integral ((((D*E)^2 : Int) : Rat)*(pMinus u v a s d t).re) ∧
      Integral ((((D*E)^2 : Int) : Rat)*(pMinus u v a s d t).im) := by
  let N := nrm u v
  let F := D*E
  let U := K*D^2-N*(2*E^2)
  let V := L*E^2-N*D^2
  let W := center u v a s d t
  obtain ⟨⟨r,hr⟩,⟨i,hi⟩⟩ := oriented_center u v D E K L oddD oddE hk hl
  have hr0 : u*U-v*V=(2*N)*r := hr
  have hi0 : v*U+u*V=(2*N)*i := hi
  have nz : (2*(N : Rat))≠0 := prod_nz (by decide) (by simpa [N] using hN)
  have wr0 : 2*(N : Rat)*W.re=u*(s-(N : Rat)*a)-v*(t-(N : Rat)*d) := by
    dsimp only [W,center]
    rw [Rat.mul_comm,Rat.div_mul_cancel nz]
  have wi0 : 2*(N : Rat)*W.im=v*(s-(N : Rat)*a)+u*(t-(N : Rat)*d) := by
    dsimp only [W,center]
    rw [Rat.mul_comm,Rat.div_mul_cancel nz]
  have Fa : (F : Rat)*a=(2*E^2 : Int) := by dsimp [F]; push_casts; grind only
  have Fs : (F : Rat)*s=(K*D^2 : Int) := by dsimp [F]; push_casts; grind only
  have Fd : (F : Rat)*d=(D^2 : Int) := by dsimp [F]; push_casts; grind only
  have Ft : (F : Rat)*t=(L*E^2 : Int) := by dsimp [F]; push_casts; grind only
  have wr : (F : Rat)*W.re=(r : Rat) := by
    apply cancel nz
    have e := congrArg (fun z : Int => (z : Rat)) hr0
    dsimp [U,V] at e
    push_casts
    grind only
  have wi : (F : Rat)*W.im=(i : Rat) := by
    apply cancel nz
    have e := congrArg (fun z : Int => (z : Rat)) hi0
    dsimp [U,V] at e
    push_casts
    grind only
  have xr : (F : Rat)*(W.re+u*a-v*d)=(r+u*(2*E^2)-v*D^2 : Int) := by
    push_casts
    grind only
  have xi : (F : Rat)*(W.im+v*a+u*d)=(i+v*(2*E^2)+u*D^2 : Int) := by
    push_casts
    grind only
  exact product_scale F r i _ _ W.re W.im _ _ wr wi xr xi

private theorem cast_gcd_nat (d n : Nat) : Int.gcd (d : Int) (n : Int)=d.gcd n := by simp

private theorem quotient_diagonals (N D E K L : Int) (nD : (D : Rat)≠0)
    (nE : (E : Rat)≠0) (a s d t : Rat)
    (ha : (D : Rat)*a=(2*E : Int)) (hs : (E : Rat)*s=(K*D : Int))
    (hd : (E : Rat)*d=(D : Rat)) (ht : (D : Rat)*t=(L*E : Int))
    (rd : D^2 ∣ L^2+(2*N)^2) (re : E^2 ∣ K^2+N^2) :
    ∃ C I : Int, (C : Rat)=(s^2+((N : Rat)*d)^2)-(t^2+((N : Rat)*a)^2) ∧
      (I : Rat)=2*(s*t-((N : Rat)*a)*((N : Rat)*d)) := by
  obtain ⟨g,hg⟩ := rd
  obtain ⟨h,hh⟩ := re
  have left : s^2+((N : Rat)*d)^2=(D^2*h : Int) := by
    apply cancel (prod_nz nE nE)
    have eq := congrArg (fun j : Int => (j : Rat)) hh
    push_casts
    grind only
  have right : t^2+((N : Rat)*a)^2=(E^2*g : Int) := by
    apply cancel (prod_nz nD nD)
    have eq := congrArg (fun j : Int => (j : Rat)) hg
    push_casts
    grind only
  have sts : s*t=(K*L : Int) := by
    apply cancel (prod_nz nD nE)
    push_casts
    grind only
  have ad : a*d=2 := by
    apply cancel (prod_nz nD nE)
    push_casts
    grind only
  refine ⟨D^2*h-E^2*g,2*(K*L-2*N^2),?_,?_⟩
  · push_casts
    rw [left,right]
  · push_casts
    grind only

private theorem coprime_factor (a b m : Int) (h : Int.gcd a m=1) (d : b ∣ m) :
    Int.gcd a b=1 := by
  have g := Int.gcd_dvd_gcd_of_dvd_right a d
  rwa [h,Nat.dvd_one] at g

def aAxis (D E : Nat) : Rat := ((2*(E : Int) : Int) : Rat)/(D : Rat)
def dAxis (D E : Nat) : Rat := (D : Rat)/(E : Rat)
def sAxis (D E : Nat) (K : Int) : Rat := ((K*(D : Int) : Int) : Rat)/(E : Rat)
def tAxis (D E : Nat) (L : Int) : Rat := ((L*(E : Int) : Int) : Rat)/(D : Rat)

structure Fixture (u v : Int) (D E : Nat) (K L : Int) : Prop where
  positive : 0<K ∧ 0<L
  products : aAxis D E*sAxis D E K=(2*K : Int) ∧ dAxis D E*tAxis D E L=(L : Rat)
  coprime_products : Int.gcd (nrm u v) (2*K)=1 ∧ Int.gcd (nrm u v) L=1
  product_parity : (2*K)%2=0 ∧ L%2=1
  denominators : (aAxis D E).den=D ∧ (tAxis D E L).den=D ∧
    (dAxis D E).den=E ∧ (sAxis D E K).den=E
  scaled_denominators : ((nrm u v : Rat)*aAxis D E).den=D ∧
    ((nrm u v : Rat)*dAxis D E).den=E
  outputs : (pMinus u v (aAxis D E) (sAxis D E K) (dAxis D E) (tAxis D E L)).integral ∧
    (pPlus u v (aAxis D E) (sAxis D E K) (dAxis D E) (tAxis D E L)).integral

/-- Any positive choices satisfying the two CRT prescriptions realize the chart. -/
theorem verify_lifts (u v : Int) (N D E : Nat)
    (norm : nrm u v=(N : Int)) (primitive : Int.gcd u v=1) (oddN : (N : Int)%2=1)
    (hD : 0<D) (hE : 0<E)
    (oddD : (D : Int)%2=1) (oddE : (E : Int)%2=1)
    (dM : D.gcd (2*N)=1) (eM : E.gcd (2*N)=1) (de : D.gcd E=1)
    (rD rE : Int) (sd : (D : Int)^2 ∣ rD^2+1) (se : (E : Int)^2 ∣ rE^2+1)

    (K L : Int) (hK : 0<K) (hL : 0<L)
    (kR : (E : Int)^2 ∣ K-(N : Int)*rE) (lR : (D : Int)^2 ∣ L-2*(N : Int)*rD)
    (kP : 2*(N : Int) ∣ K-2*v*(E : Int)^2)
    (lP : 2*(N : Int) ∣ L-(2*u*(D : Int)^2+(N : Int))) :
    Fixture u v D E K L := by
  let M : Int := nrm u v
  have mN : M=(N : Int) := norm
  have m0 : M≠0 := by rw [mN]; omega
  have mOdd : M%2=1 := mN.symm ▸ oddN
  have nD : (D : Rat)≠0 := by simp [Nat.ne_of_gt hD]
  have nE : (E : Rat)≠0 := by simp [Nat.ne_of_gt hE]
  let a := aAxis D E
  let s := sAxis D E K
  let d := dAxis D E
  let t := tAxis D E L
  have aD : (D : Rat)*a=(2*(E : Int) : Int) := scaled_fraction _ _ nD
  have sE : (E : Rat)*s=(K*(D : Int) : Int) := scaled_fraction _ _ nE
  have dE : (E : Rat)*d=(D : Rat) := by dsimp [d,dAxis]; rw [Rat.mul_comm,Rat.div_mul_cancel nE]
  have tD : (D : Rat)*t=(L*(E : Int) : Int) := scaled_fraction _ _ nD
  have aP : a*s=(2*K : Int) := by
    apply cancel (prod_nz nD nE)
    push_casts
    grind only
  have dP : d*t=(L : Rat) := by
    apply cancel (prod_nz nD nE)
    push_casts
    grind only
  have cr : a*d=2 := by
    apply cancel (prod_nz nD nE)
    push_casts
    grind only
  rw [← mN] at kR lR kP lP
  have DC : Int.gcd (D : Int) (2*M)=1 := by
    rw [mN]
    have g : Int.gcd (D : Int) ((2*N : Nat) : Int)=1 :=
      (cast_gcd_nat D (2*N)).trans dM
    simpa only [Int.natCast_mul] using g
  have EC : Int.gcd (E : Int) (2*M)=1 := by
    rw [mN]
    have g : Int.gcd (E : Int) ((2*N : Nat) : Int)=1 :=
      (cast_gcd_nat E (2*N)).trans eM
    simpa only [Int.natCast_mul] using g
  have DM : Int.gcd (D : Int) M=1 := coprime_factor _ _ _ DC ⟨2,by grind only⟩
  have EM : Int.gcd (E : Int) M=1 := coprime_factor _ _ _ EC ⟨2,by grind only⟩
  have fC : Int.gcd ((D : Int)*(E : Int)) (2*M)=1 := by
    rw [Int.gcd_mul_right_left_of_gcd_eq_one DC,EC]
  have fsN : Int.gcd (((D : Int)*(E : Int))^2) (2*M^2)=1 := by
    have f2 : Int.gcd ((D : Int)*(E : Int)) 2=1 :=
      coprime_factor _ _ _ fC ⟨M,rfl⟩
    have fn : Int.gcd ((D : Int)*(E : Int)) M=1 :=
      coprime_factor _ _ _ fC ⟨2,by grind only⟩
    rw [Int.gcd_mul_right_right_of_gcd_eq_one (Int.gcd_pow_left_of_gcd_eq_one (k := 2) f2)]
    exact Int.pow_gcd_pow_of_gcd_eq_one fn
  obtain ⟨C,I,hC,hI⟩ := quotient_diagonals M D E K L
    (by simpa using nD) (by simpa using nE) a s d t
    (by simpa using aD) (by simpa using sE) (by simpa using dE) (by simpa using tD)
    (square_cong _ _ _ _ sd lR) (square_cong _ _ _ _ se kR)
  have ⟨pR,pI⟩ := phase_scaling u v m0 a s d t C I hC hI
  have ⟨fR,fI⟩ := oriented_scaling u v D E K L m0 oddD oddE kP lP a s d t
    (by simpa using aD) (by simpa using sE) (by simpa using dE) (by simpa using tD)
  have oMinus : (pMinus u v a s d t).integral :=
    ⟨integral_of_scales _ _ _ fsN fR pR,integral_of_scales _ _ _ fsN fI pI⟩
  have oPlus : (pPlus u v a s d t).integral := by
    obtain ⟨⟨r,hr⟩,⟨i,hi⟩⟩ := oMinus
    have ⟨er,ei⟩ := GaussianExtract.orientation_difference u v a s d t
    rw [← hr] at er
    rw [← hi] at ei
    refine ⟨⟨r-8*u*v,?_⟩,⟨i+4*(u^2-v^2),?_⟩⟩ <;> push_casts <;> grind only
  have DM' : Int.gcd M (D : Int)=1 := by rw [Int.gcd_comm,DM]
  have EM' : Int.gcd M (E : Int)=1 := by rw [Int.gcd_comm,EM]
  have UV := gcd_coord u v primitive
  have M2 := gcd_odd_two M mOdd
  have Kunit : Int.gcd M K=1 := by
    obtain ⟨b,hb⟩ := kP
    change K-2*v*(E : Int)^2= (2*M)*b at hb
    have h : K=(2*v)*(E : Int)^2+M*(2*b) := by grind only
    rw [h,Int.gcd_add_mul_left_right,Int.gcd_mul_right_right_of_gcd_eq_one]
    · exact Int.gcd_pow_right_of_gcd_eq_one EM'
    · rw [Int.gcd_mul_right_right_of_gcd_eq_one M2,UV.2]
  have Lunit : Int.gcd M L=1 := by
    obtain ⟨b,hb⟩ := lP
    change L-(2*u*(D : Int)^2+M)=(2*M)*b at hb
    have h : L=(2*u)*(D : Int)^2+M*(1+2*b) := by grind only
    rw [h,Int.gcd_add_mul_left_right,Int.gcd_mul_right_right_of_gcd_eq_one]
    · exact Int.gcd_pow_right_of_gcd_eq_one DM'
    · rw [Int.gcd_mul_right_right_of_gcd_eq_one M2,UV.1]
  have parity : L%2=1 := by
    obtain ⟨b,hb⟩ := lP
    have h : L=2*(u*(D : Int)^2+M*b)+M := by change L-(2*u*(D : Int)^2+M)=2*M*b at hb; grind only
    rw [h]
    omega
  have d2 : Int.gcd (D : Int) 2=1 := gcd_odd_two _ oddD
  have dE' : Int.gcd (D : Int) (E : Int)=1 := by rw [cast_gcd_nat,de]
  have aunit : Int.gcd (D : Int) (2*(E : Int))=1 := by
    rw [Int.gcd_mul_right_right_of_gcd_eq_one d2,dE']
  have dunit : Int.gcd (E : Int) (D : Int)=1 := by rw [Int.gcd_comm,dE']
  have da : a.den=D := den_value _ _ (Nat.ne_of_gt hD) aunit
  have dd : d.den=E := den_value _ _ (Nat.ne_of_gt hE) dunit
  have sa : ((M : Rat)*a).den=D := by
    have eq : (M : Rat)*a=(((M*(2*(E : Int)) : Int) : Rat)/(D : Rat)) := by
      apply cancel nD
      rw [scaled_fraction _ _ nD]
      push_casts
      grind only
    rw [eq]
    apply den_value _ _ (Nat.ne_of_gt hD)
    rw [Int.gcd_mul_right_right_of_gcd_eq_one DM,aunit]
  have sd' : ((M : Rat)*d).den=E := by
    have eq : (M : Rat)*d=(((M*(D : Int) : Int) : Rat)/(E : Rat)) := by
      apply cancel nE
      rw [scaled_fraction _ _ nE]
      push_casts
      grind only
    rw [eq]
    apply den_value _ _ (Nat.ne_of_gt hE)
    rw [Int.gcd_mul_right_right_of_gcd_eq_one EM,dunit]
  have coupling := GaussianCoupled.minus_forces_coupling u v m0 a s d t
    ⟨2*K,aP.symm⟩ ⟨L,dP.symm⟩ oMinus
  refine ⟨⟨hK,hL⟩,⟨aP,dP⟩,⟨?_,Lunit⟩,⟨by omega,parity⟩,
    ⟨da,coupling.left_eq.symm.trans sa,dd,coupling.right_eq.symm.trans sd'⟩,⟨sa,sd'⟩,⟨oMinus,oPlus⟩⟩
  rw [Int.gcd_mul_right_right_of_gcd_eq_one M2,Kunit]

/-- Every pair of positive coprime off-norm denominator moduli with square
roots of -1 at the required exact depths has an oriented realization. -/
theorem synthesize (u v : Int) (N D E : Nat)
    (norm : nrm u v=(N : Int)) (primitive : Int.gcd u v=1) (oddN : (N : Int)%2=1)
    (hN : 0<N) (hD : 0<D) (hE : 0<E)
    (oddD : (D : Int)%2=1) (oddE : (E : Int)%2=1)
    (dM : D.gcd (2*N)=1) (eM : E.gcd (2*N)=1) (de : D.gcd E=1)
    (rD rE : Int) (sd : (D : Int)^2 ∣ rD^2+1) (se : (E : Int)^2 ∣ rE^2+1) :
    ∃ K L : Int, Fixture u v D E K L := by
  obtain ⟨K,L,hK,hL,kR,lR,kP,lP⟩ := select_lifts u v N D E hN hD hE dM eM rD rE
  exact ⟨K,L,verify_lifts u v N D E norm primitive oddN hD hE oddD oddE
    dM eM de rD rE sd se K L hK hL kR lR kP lP⟩

private theorem odd_pow (p : Int) (h : p%2=1) (k : Nat) : p^k%2=1 := by
  induction k with
  | zero => simp [Int.pow_zero]
  | succ k ih =>
    rw [Int.pow_succ,Int.mul_emod,ih,h]
    decide

/-- Power depths on the two off-norm axes vary independently. -/
theorem synthesize_power_family (u v : Int) (N p q : Nat)
    (norm : nrm u v=(N : Int)) (primitive : Int.gcd u v=1) (oddN : (N : Int)%2=1)
    (hN : 0<N) (hp : 0<p) (hq : 0<q) (op : (p : Int)%2=1) (oq : (q : Int)%2=1)
    (pN : p.gcd (2*N)=1) (qN : q.gcd (2*N)=1) (pq : p.gcd q=1)
    (rp : ∃ r : Int, (p : Int) ∣ r^2+1) (rq : ∃ r : Int, (q : Int) ∣ r^2+1)
    (h k : Nat) :
    ∃ K L : Int, Fixture u v (p^h) (q^k) K L := by
  obtain ⟨rh,rh0⟩ := minusOne_power (p : Int) op rp (h*2)
  obtain ⟨rk,rk0⟩ := minusOne_power (q : Int) oq rq (k*2)
  rw [Int.pow_mul,← Int.natCast_pow] at rh0 rk0
  exact synthesize u v N (p^h) (q^k) norm primitive oddN hN
    (Nat.pow_pos hp) (Nat.pow_pos hq)
    (by rw [Int.natCast_pow]; exact odd_pow p op h)
    (by rw [Int.natCast_pow]; exact odd_pow q oq k)
    (Nat.gcd_pow_left_of_gcd_eq_one pN) (Nat.gcd_pow_left_of_gcd_eq_one qN)
    (Nat.gcd_pow_left_of_gcd_eq_one (Nat.gcd_pow_right_of_gcd_eq_one pq))
    rh rk rh0 rk0

/-- A reduced numerator is a unit modulo the full square of its denominator.
This converts the diagonal square cancellation into an actual root. -/
theorem root_from_diagonal (x y : Rat)
    (h : (x.den : Int)^2 ∣ x.num^2+y.num^2) :
    ∃ r : Int, (x.den : Int)^2 ∣ r^2+1 := by
  let M := (x.den : Int)^2
  let U : Int := x.num.natAbs
  obtain ⟨a,b,e⟩ := bezout x.num.natAbs (x.den^2)
  have cp : x.num.natAbs.gcd (x.den^2)=1 := Nat.gcd_pow_right_of_gcd_eq_one x.reduced
  rw [cp] at e
  simp only [Int.ofNat_one,Int.natCast_pow] at e
  change 1=U*a+M*b at e
  have eq : U^2=x.num^2 := by
    dsimp only [U]
    rcases Int.eq_nat_or_neg x.num with ⟨n,hh|hh⟩ <;> rw [hh] <;> simp [Int.pow_succ] <;> grind only
  obtain ⟨c,hc⟩ := h
  change x.num^2+y.num^2=M*c at hc
  refine ⟨a*y.num,a^2*c+b*(1+a*U),?_⟩
  calc
    _ = a^2*(x.num^2+y.num^2)+(1-a*U)*(1+a*U) := by grind only
    _ = _ := by grind only

/-- Necessary root data for any simultaneous fixture, using the minus
output alone and the actual reduced denominators after norm scaling. -/
theorem required_roots (u v : Int) (hn : nrm u v≠0) (a s d t : Rat)
    (ha : Integral (a*s)) (hd : Integral (d*t)) (hm : (pMinus u v a s d t).integral) :
    (∃ r : Int, (((nrm u v : Rat)*a).den : Int)^2 ∣ r^2+1) ∧
    (∃ r : Int, (((nrm u v : Rat)*d).den : Int)^2 ∣ r^2+1) := by
  have p := GaussianCoupled.minus_forces_coupling u v hn a s d t ha hd hm
  exact ⟨root_from_diagonal _ _ p.left_square,root_from_diagonal _ _ p.right_square⟩

/-- Exact off-norm denominator feasibility for the constructed shape.
The necessary implications actually hold for any rational shape by required_roots. -/
theorem synthesis_iff (u v : Int) (N D E : Nat)
    (norm : nrm u v=(N : Int)) (primitive : Int.gcd u v=1) (oddN : (N : Int)%2=1)
    (hN : 0<N) (hD : 0<D) (hE : 0<E)
    (oddD : (D : Int)%2=1) (oddE : (E : Int)%2=1)
    (dM : D.gcd (2*N)=1) (eM : E.gcd (2*N)=1) (de : D.gcd E=1) :
    (∃ K L : Int, Fixture u v D E K L) ↔
      (∃ r : Int, (D : Int)^2 ∣ r^2+1) ∧ (∃ r : Int, (E : Int)^2 ∣ r^2+1) := by
  constructor
  · rintro ⟨K,L,h⟩
    have hn : nrm u v≠0 := by rw [norm]; omega
    have rs := required_roots u v hn (aAxis D E) (sAxis D E K) (dAxis D E) (tAxis D E L)
      ⟨2*K,h.products.1.symm⟩ ⟨L,h.products.2.symm⟩ h.outputs.1
    rwa [h.scaled_denominators.1,h.scaled_denominators.2] at rs
  · rintro ⟨⟨r,sr⟩,⟨q,sq⟩⟩
    exact synthesize u v N D E norm primitive oddN hN hD hE oddD oddE dM eM de r q sr sq

end GaussianSynthesis

#print axioms GaussianSynthesis.positive_crt
#print axioms GaussianSynthesis.minusOne_power
#print axioms GaussianSynthesis.synthesize
#print axioms GaussianSynthesis.verify_lifts
#print axioms GaussianSynthesis.synthesize_power_family
#print axioms GaussianSynthesis.required_roots
#print axioms GaussianSynthesis.synthesis_iff
