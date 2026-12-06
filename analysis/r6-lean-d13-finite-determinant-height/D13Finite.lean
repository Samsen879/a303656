import Std

namespace D13Finite

def leftNorm (x Y : Int) : Int := (13*x)^2+Y^2
def rightNorm (J K : Int) : Int := J^2+K^2
def determinant (x J K Y : Int) : Int := (13*x)*J-Y*K

def headHeight (B U : Int) : Prop :=
  0<U ∧ 25+B^2<25+U^2 ∧ 25+U^2≤2*(25+B^2)

def ceiling (B V : Int) : Prop :=
  0≤V ∧ V^2≤2*B^2+25 ∧ 2*B^2+25<(V+1)^2

/-- The integer part of the physical trace after the two denominator divisions. -/
structure Columns (x J K Y : Int) (D E : Nat) (U L R : Int) : Prop where
  dpos : 0<D
  epos : 0<E
  left : leftNorm x Y=(D : Int)^2*L
  right : rightNorm J K=(E : Int)^2*R
  trace : 26*U=(D : Int)^2*R+(E : Int)^2*L

private theorem sq_ge (a : Int) : 0≤a^2 := Int.pow_nonneg_of_even (by decide)

private theorem sq_mono {a b : Int} (az : 0≤a) (le : a≤b) : a^2≤b^2 := by
  rw [Int.pow_succ,Int.pow_one,Int.pow_succ,Int.pow_one]
  exact Int.mul_le_mul le le az (by omega)

private theorem positive_row {a b D L : Int} (a0 : a≠0) (Dpos : 0<D)
    (eq : a^2+b^2=D^2*L) : 0<L := by
  have am : a^2≠0 := by
    rw [Int.pow_succ,Int.pow_one]
    intro h
    exact (Int.mul_eq_zero.mp h).elim a0 a0
  have n1 := sq_ge a
  have n2 := sq_ge b
  have r : 0<D^2*L := by omega
  exact Int.pos_of_mul_pos_right r (Int.pow_pos Dpos)

private theorem square_floor_nat (n : Nat) : ∃ v : Nat, v^2≤n ∧ n<(v+1)^2 := by
  induction n with
  | zero => exact ⟨0,by decide,by decide⟩
  | succ n ih =>
    obtain ⟨v,low,high⟩ := ih
    by_cases same : (v+1)^2=n+1
    · refine ⟨v+1,by omega,?_⟩
      have w := Nat.pow_lt_pow_left (show v+1<v+1+1 by omega) (show (2 : Nat)≠0 by decide)
      omega
    · exact ⟨v,by omega,by omega⟩

theorem ceiling_exists (B : Int) : ∃ V : Int, ceiling B V := by
  let n := 2*B^2+25
  have np : 0≤n := by have := sq_ge B; dsimp [n]; omega
  obtain ⟨v,lo,hi⟩ := square_floor_nat n.toNat
  have loi := Int.ofNat_le.mpr lo
  have hii := Int.ofNat_lt.mpr hi
  simp only [Int.natCast_pow,Int.natCast_add,Int.ofNat_one,Int.toNat_of_nonneg np] at loi hii
  exact ⟨v,by omega,loi,hii⟩

/-- Ordinary-height ceiling with exact integer endpoints. -/
theorem upper_from_physical {B U V : Int} (h : headHeight B U) (hv : ceiling B V) :
    U≤V := by
  have ⟨up,_,hu⟩ := h
  have ⟨v0,_,high⟩ := hv
  by_cases hle : U≤V
  · exact hle
  have n := sq_mono (by omega : 0≤V+1) (by omega : V+1≤U)
  omega

/-- The same P*Q identity works before any denominator is chosen. -/
theorem allocation_identity {A S x J K Y : Int}
    (a : x*K=A) (s : J*Y=13*S) :
    leftNorm x Y*rightNorm J K=(13*(A+S))^2+determinant x J K Y^2 := by
  have d : (13*x)*K+Y*J=13*(A+S) := by grind only
  calc
    _ = ((13*x)*K+Y*J)^2+determinant x J K Y^2 := by
      unfold leftNorm rightNorm determinant
      grind only
    _ = _ := by rw [d]

private theorem trace_bound {x J K Y U L R : Int} {D E : Nat}
    (h : Columns x J K Y D E U L R) :
    leftNorm x Y*rightNorm J K≤(13*U)^2 := by
  let p := (D : Int)^2*R
  let q := (E : Int)^2*L
  have s : p+q=2*(13*U) := by dsimp [p,q]; have r := h.trace; omega
  have m : leftNorm x Y*rightNorm J K=p*q := by
    rw [h.left,h.right]
    dsimp [p,q]
    grind only
  have e : (p-q)^2=4*((13*U)^2-p*q) := by
    calc
      _ = (p+q)^2-4*p*q := by grind only
      _ = _ := by rw [s]; grind only
  have n := sq_ge (p-q)
  omega

def determinantPass (A S x J K Y V : Int) : Bool :=
  decide ((13*(A+S))^2+determinant x J K Y^2≤(13*V)^2)

/-- A rejection excludes every pair, even before requiring it to be reduced. -/
theorem reject_all {A S x J K Y V : Int}
    (a : x*K=A) (s : J*Y=13*S) (v : ceiling (A+S) V)
    (bad : determinantPass A S x J K Y V=false) :
    ∀ (D E : Nat) (U L R : Int),
      Columns x J K Y D E U L R → ¬ headHeight (A+S) U := by
  intro D E U L R h height
  have h0 : 0<U := height.1
  have u := upper_from_physical height v
  have g := trace_bound h
  rw [allocation_identity a s] at g
  have k : (13*U)^2≤(13*V)^2 := sq_mono (by omega) (by omega)
  have t := Int.le_trans g k
  have yes : determinantPass A S x J K Y V=true := decide_eq_true t
  rw [yes] at bad
  contradiction

/-- Completeness for bounded denominator enumeration. The caller's original
phase, head, and marker predicate is carried through unchanged. -/
theorem finite_complete {A S x J K Y V : Int}
    (x0 : x≠0) (j0 : J≠0)
    (a : x*K=A) (s : J*Y=13*S) (v : ceiling (A+S) V)
    (original : Nat → Nat → Int → Prop) :
    (∃ D E : Nat, ∃ U L R : Int, Columns x J K Y D E U L R ∧
      headHeight (A+S) U ∧ original D E U) ↔
    determinantPass A S x J K Y V=true ∧
    ∃ D E : Nat, ∃ U L R : Int, (D : Int)^2<26*V ∧ (E : Int)^2<26*V ∧
      Columns x J K Y D E U L R ∧ headHeight (A+S) U ∧ original D E U := by
  constructor
  · rintro ⟨D,E,U,L,R,h,hU,orig⟩
    have u := upper_from_physical hU v
    have k : (13*U)^2≤(13*V)^2 := sq_mono (by have := hU.1; omega) (by omega)
    have g := trace_bound h
    rw [allocation_identity a s] at g
    have yes : determinantPass A S x J K Y V=true := decide_eq_true (Int.le_trans g k)
    have dp : 0<(D : Int) := by have := h.dpos; omega
    have ep : 0<(E : Int) := by have := h.epos; omega
    have lp : 0<L := positive_row (by omega : 13*x≠0) dp h.left
    have rp : 0<R := positive_row j0 ep h.right
    have c1 := Int.mul_le_mul_of_nonneg_left (show (1 : Int)≤R by omega) (sq_ge (D : Int))
    have c2 := Int.mul_le_mul_of_nonneg_left (show (1 : Int)≤L by omega) (sq_ge (E : Int))
    rw [Int.mul_one] at c1 c2
    have p1 : 0<(D : Int)^2 := Int.pow_pos dp
    have p2 : 0<(E : Int)^2 := Int.pow_pos ep
    have rr := h.trace
    exact ⟨yes,D,E,U,L,R,by omega,by omega,h,hU,orig⟩
  · rintro ⟨_,D,E,U,L,R,_,_,h,hh,orig⟩
    exact ⟨D,E,U,L,R,h,hh,orig⟩

/-- Remove the common coordinate square before any search for square divisors. -/
theorem strip {D g x y : Int} (cop : Int.gcd D g=1) (dx : g∣x) (dy : g∣y) :
    ∃ Q : Int, x^2+y^2=g^2*Q ∧ (D^2∣x^2+y^2 ↔ D^2∣Q) := by
  obtain ⟨s,hs⟩ := dx
  obtain ⟨t,ht⟩ := dy
  have hh : x^2+y^2=g^2*(s^2+t^2) := by rw [hs,ht]; grind only
  refine ⟨s^2+t^2,hh,?_⟩
  rw [hh,← Int.dvd_gcd_mul_iff_dvd_mul,
    Int.pow_gcd_pow_of_gcd_eq_one cop,Int.ofNat_one,Int.one_mul]

private theorem common_leaks {D g x y L : Int}
    (cop : Int.gcd D g=1) (dx : g∣x) (dy : g∣y) (h : x^2+y^2=D^2*L) :
    g^2∣L := by
  obtain ⟨q,hq,_⟩ := strip cop dx dy
  have cg : Int.gcd (g^2) (D^2)=1 :=
    Int.pow_gcd_pow_of_gcd_eq_one (Int.gcd_comm D g ▸ cop)
  have z : g^2∣D^2*L := ⟨q,h.symm.trans hq⟩
  have zz := Int.dvd_gcd_mul_iff_dvd_mul.mpr z
  rwa [cg,Int.ofNat_one,Int.one_mul] at zz

/-- The two diagonal common factors weight the opposite denominator
squares. The square and product bounds use the same integer ceiling. -/
theorem weighted_caps {x J K Y U V L R l r : Int} {D E : Nat}
    (h : Columns x J K Y D E U L R) (hh : U≤V) (x0 : x≠0) (j0 : J≠0)
    (cl : Int.gcd (D : Int) l=1) (cr : Int.gcd (E : Int) r=1)
    (l1 : l∣13*x) (l2 : l∣Y) (r1 : r∣J) (r2 : r∣K) :
    (r*(D : Int))^2+(l*(E : Int))^2≤26*V ∧ l*r*(D : Int)*(E : Int)≤13*V := by
  have left : (13*x)^2+Y^2=(D : Int)^2*L := h.left
  have right : J^2+K^2=(E : Int)^2*R := h.right
  have dp : 0<(D : Int) := by have := h.dpos; omega
  have ep : 0<(E : Int) := by have := h.epos; omega
  have lp := positive_row (by omega : 13*x≠0) dp left
  have rp := positive_row j0 ep right
  have w1 := Int.le_of_dvd lp (common_leaks cl l1 l2 left)
  have w2 := Int.le_of_dvd rp (common_leaks cr r1 r2 right)
  have m1 := Int.mul_le_mul_of_nonneg_left w2 (sq_ge (D : Int))
  have m2 := Int.mul_le_mul_of_nonneg_left w1 (sq_ge (E : Int))
  have e1 : (r*(D : Int))^2+(l*(E : Int))^2≤26*V := by
    rw [show (r*(D : Int))^2=(D : Int)^2*r^2 by grind only,
      show (l*(E : Int))^2=(E : Int)^2*l^2 by grind only]
    have t := h.trace
    omega
  have z := sq_ge (r*(D : Int)-l*(E : Int))
  rw [show (r*(D : Int)-l*(E : Int))^2=
    (r*(D : Int))^2+(l*(E : Int))^2-2*(l*r*(D : Int)*(E : Int)) by grind only] at z
  exact ⟨e1,by omega⟩

/-- Once the denominators are fixed, there is at most one integer trace
and one pair of exact square quotients. -/
theorem column_unique {x J K Y U L R U' L' R' : Int} {D E : Nat}
    (h : Columns x J K Y D E U L R) (h' : Columns x J K Y D E U' L' R') :
    U=U' ∧ L=L' ∧ R=R' := by
  have dp : 0<(D : Int) := by have := h.dpos; omega
  have ep : 0<(E : Int) := by have := h.epos; omega
  have dl : (D : Int)^2≠0 := Int.ne_of_gt (Int.pow_pos dp)
  have er : (E : Int)^2≠0 := Int.ne_of_gt (Int.pow_pos ep)
  have ell := Int.eq_of_mul_eq_mul_left dl (h.left.symm.trans h'.left)
  have rr := Int.eq_of_mul_eq_mul_left er (h.right.symm.trans h'.right)
  have t := h.trace
  rw [ell,rr,← h'.trace] at t
  exact ⟨by omega,ell,rr⟩

private theorem rat_cancel {n x y : Rat} (hn : n≠0) (h : n*x=n*y) : x=y := by
  have q := congrArg (fun k : Rat => n⁻¹*k) h
  simpa only [← Rat.mul_assoc,Rat.inv_mul_cancel n hn,Rat.one_mul] using q

private theorem rat_sq_scale (p q a b x y k : Rat) (pn : p≠0)
    (eq1 : p*a=q*x) (eq2 : p*b=q*y) (eq3 : x^2+y^2=p^2*k) :
    a^2+b^2=q^2*k := by
  apply rat_cancel (fun h => (Rat.mul_eq_zero.mp h).elim pn pn)
  calc
    _ = (p*a)^2+(p*b)^2 := by grind only
    _ = _ := by rw [eq1,eq2]; grind only

/-- Bridge from the exact reconstructed rational coordinates to the
integer columns. The trace on the input is the original D=13 trace. -/
theorem from_original_trace {x J K Y U L R : Int} {D E : Nat} {a s d t : Rat}
    (dp : 0<D) (ep : 0<E)
    (da : (D : Rat)*a=(((E : Int)*x : Int) : Rat))
    (es : (E : Rat)*s=(((D : Int)*K : Int) : Rat))
    (ed : (13 : Rat)*(E : Rat)*d=(((D : Int)*J : Int) : Rat))
    (dt : (D : Rat)*t=(((E : Int)*Y : Int) : Rat))
    (left : leftNorm x Y=(D : Int)^2*L) (right : rightNorm J K=(E : Int)^2*R)
    (tr : (26 : Rat)*(U : Rat)=(13*a)^2+s^2+(13*d)^2+t^2) :
    Columns x J K Y D E U L R := by
  have dz : (D : Rat)≠0 := by simp [Nat.ne_of_gt dp]
  have ez : (E : Rat)≠0 := by simp [Nat.ne_of_gt ep]
  have ax : (D : Rat)*(13*a)=(E : Rat)*(13*(x : Rat)) := by
    rw [Rat.intCast_mul,Rat.intCast_natCast] at da
    grind only
  have dj : (E : Rat)*(13*d)=(D : Rat)*(J : Rat) := by
    rw [Rat.intCast_mul,Rat.intCast_natCast] at ed
    grind only
  have lp := congrArg (fun k : Int => (k : Rat)) left
  have rp := congrArg (fun k : Int => (k : Rat)) right
  simp only [leftNorm,rightNorm,Rat.intCast_mul,Rat.intCast_add,Rat.intCast_pow,
    Rat.intCast_natCast,Rat.intCast_ofNat] at lp rp
  have ta := rat_sq_scale D E (13*a) t (13*(x : Rat)) Y L dz ax
    (by simpa only [Rat.intCast_mul,Rat.intCast_natCast] using dt) lp
  have td := rat_sq_scale E D (13*d) s J K R ez dj
    (by simpa only [Rat.intCast_mul,Rat.intCast_natCast] using es) rp
  refine ⟨dp,ep,left,right,?_⟩
  apply Rat.intCast_inj.mp
  simp only [Rat.intCast_add,Rat.intCast_mul,Rat.intCast_pow,Rat.intCast_natCast,Rat.intCast_ofNat]
  grind only

/-- The determinant filter depends only on T=xJ once the two products are fixed. -/
theorem product_only {A S x J K Y V : Int}
    (a : x*K=A) (s : J*Y=13*S) (xJ : x*J≠0) :
    determinantPass A S x J K Y V=true ↔
      ((x*J)^2-A*S)^2≤(x*J)^2*(V^2-(A+S)^2) := by
  let T := x*J
  let Z := determinant x J K Y
  have p : T*(Y*K)=13*A*S := by
    dsimp only [T]
    grind only
  have q : T*Z=13*(T^2-A*S) := by
    dsimp only [Z,determinant]
    grind only
  have qp : T^2*Z^2=169*(T^2-A*S)^2 := by
    calc
      _ = (T*Z)^2 := by grind only
      _ = _ := by rw [q]; grind only
  unfold determinantPass
  rw [decide_eq_true_eq]
  change (13*(A+S))^2+Z^2≤(13*V)^2 ↔ (T^2-A*S)^2≤T^2*(V^2-(A+S)^2)
  rw [← Int.mul_le_mul_left (positive_row (b := 0) (D := 1) xJ (by decide)
    (by grind only : T^2+0^2=1^2*T^2))]
  have eq0 : T^2*((13*(A+S))^2+Z^2)=169*(T^2*(A+S)^2+(T^2-A*S)^2) := by grind only
  have eq1 : T^2*(13*V)^2=169*(T^2*V^2) := by grind only
  rw [eq0,eq1,Int.mul_le_mul_left (by decide : (0 : Int)<169)]
  have e : T^2*(V^2-(A+S)^2)=T^2*V^2-T^2*(A+S)^2 := by grind only
  omega

private theorem floor_clip {n d z : Int}
    (p : 0≤d) (lo : d^2≤n) (hi : n<(d+1)^2) :
    z^2≤n ↔ -d≤z ∧ z≤d := by
  have negsq : (-z)^2=z^2 := by grind only
  constructor
  · intro h
    have zr : z≤d := by
      by_cases h' : z≤d
      · exact h'
      have contradiction1 := sq_mono (by omega : 0≤d+1) (by omega : d+1≤z)
      omega
    have zl : -d≤z := by
      by_cases h' : -d≤z
      · exact h'
      have contradiction2 := sq_mono (by omega : 0≤d+1) (by omega : d+1≤ -z)
      rw [negsq] at contradiction2
      omega
    exact ⟨zl,zr⟩
  · rintro ⟨l,r⟩
    by_cases sign : 0≤z
    · exact Int.le_trans (sq_mono sign r) lo
    · have q := sq_mono (by omega : 0≤ -z) (by omega : -z≤d)
      rw [negsq] at q
      exact Int.le_trans q lo

/-- The exact product band is an integer interval in 2*(xJ)².
A certified floor of the single discriminant suffices for both endpoints. -/
theorem product_clip {A S x J K Y V delta : Int}
    (a : x*K=A) (s : J*Y=13*S) (xJ : x*J≠0)
    (d0 : 0≤delta) :
    let M := V^2-(A+S)^2+2*A*S
    let disc := M^2-4*(A*S)^2
    delta^2≤disc → disc<(delta+1)^2 →
    (determinantPass A S x J K Y V=true ↔
      M-delta≤2*(x*J)^2 ∧ 2*(x*J)^2≤M+delta) := by
  let M := V^2-(A+S)^2+2*A*S
  let disc := M^2-4*(A*S)^2
  change delta^2≤disc → disc<(delta+1)^2 →
    (determinantPass A S x J K Y V=true ↔
      M-delta≤2*(x*J)^2 ∧ 2*(x*J)^2≤M+delta)
  intro dl dh
  have q : (2*(x*J)^2-M)^2-disc =
      4*(((x*J)^2-A*S)^2-(x*J)^2*(V^2-(A+S)^2)) := by
    dsimp [M,disc]
    grind only
  have e : ((x*J)^2-A*S)^2≤(x*J)^2*(V^2-(A+S)^2) ↔
      (2*(x*J)^2-M)^2≤disc := by omega
  change determinantPass A S x J K Y V=true ↔
      M-delta≤2*(x*J)^2 ∧ 2*(x*J)^2≤M+delta
  rw [product_only a s xJ,e,floor_clip d0 dl dh]
  omega

end D13Finite

#print axioms D13Finite.reject_all
#print axioms D13Finite.finite_complete
#print axioms D13Finite.from_original_trace
#print axioms D13Finite.column_unique
#print axioms D13Finite.weighted_caps
#print axioms D13Finite.product_only
#print axioms D13Finite.product_clip
