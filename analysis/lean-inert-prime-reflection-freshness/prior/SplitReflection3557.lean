import Std

namespace SplitReflection3557

abbrev Pair := Int × Int

def pell (p : Pair) : Prop := 5*(p.1*p.1)-3*(p.2*p.2)=2
def height (p : Pair) : Int := 70*(p.1*p.1)+4
def left (a b : Int) (p : Pair) : Int := b*p.2-a*p.1
def right (a b : Int) (p : Pair) : Int := b*p.2+a*p.1

structure Split (s c a b : Int) : Prop where
  c_pos : 0<c
  a_pos : 0<a
  b_pos : 0<b
  coeff_x : 3*(s-4)=c*(b*b)
  coeff_y : 5*(s-32)=c*(a*a)

theorem gcd_of_dvd {p x y : Int} (h : x∣y) (hg : Int.gcd p y=1) : Int.gcd p x=1 := by
  have h' := Int.gcd_dvd_gcd_of_dvd_right p h
  rw [hg] at h'
  exact Nat.dvd_one.mp h'

/-- Coprime positive factors of an integer square are positive squares.
    The witness in the product may have either sign. -/
theorem coprime_square_parts {x y r : Int} (hx : 0<x) (hy : 0<y)
    (hg : Int.gcd x y=1) (hr : x*y=r*r) :
    ∃ a b : Int, 0<a ∧ 0<b ∧ x=a*a ∧ y=b*b := by
  have hrdiv : r ∣ x*y := by rw [hr]; exact Int.dvd_mul_right r r
  obtain ⟨d,e,hd,he,hr'⟩ := Int.dvd_mul.mp hrdiv
  have hprod : x*y=(d*d)*(e*e) := by
    rw [hr,← hr']
    ac_rfl
  have hnd : d≠0 := by
    intro hz
    rw [hz,Int.zero_mul,Int.zero_mul] at hprod
    exact (Int.ne_of_gt (Int.mul_pos hx hy)) hprod
  have hne : e≠0 := by
    intro hz
    rw [hz,Int.zero_mul,Int.mul_zero] at hprod
    exact (Int.ne_of_gt (Int.mul_pos hx hy)) hprod
  have gs : Int.gcd x (e*e)=1 := by
    have h : Int.gcd x (e^2)=1 := Int.gcd_pow_right_of_gcd_eq_one (gcd_of_dvd he hg)
    simpa [Int.pow_succ] using h
  have gt : Int.gcd (d*d) y=1 := by
    have g : Int.gcd y d=1 := gcd_of_dvd hd (by rw [Int.gcd_comm,hg])
    rw [Int.gcd_comm]
    have g' : Int.gcd y (d^2)=1 := Int.gcd_pow_right_of_gcd_eq_one g
    simpa [Int.pow_succ] using g'
  have hxd : x∣d*d := by
    have h : x∣(d*d)*(e*e) := by rw [← hprod]; exact Int.dvd_mul_right x y
    have hh := (Int.dvd_mul_gcd_iff_dvd_mul (k:=x) (n:=d*d) (m:=e*e)).mpr h
    simpa [gs] using hh
  have hdx : d*d∣x := by
    have h : d*d∣x*y := by rw [hprod]; exact Int.dvd_mul_right _ _
    have hh := (Int.dvd_mul_gcd_iff_dvd_mul (k:=d*d) (n:=x) (m:=y)).mpr h
    simpa [gt] using hh
  have dp : 0<d*d := by
    by_cases hh : 0<d
    · exact Int.mul_pos hh hh
    · exact Int.mul_pos_of_neg_of_neg (by omega) (by omega)
  have ep : 0<e*e := by
    by_cases hh : 0<e
    · exact Int.mul_pos hh hh
    · exact Int.mul_pos_of_neg_of_neg (by omega) (by omega)
  have hex : x=d*d := Int.le_antisymm (Int.le_of_dvd dp hxd) (Int.le_of_dvd hx hdx)
  have hey : y=e*e := by
    apply Int.eq_of_mul_eq_mul_left (Int.ne_of_gt dp)
    calc
      _ = x*y := congrArg (fun t : Int => t*y) hex.symm
      _ = _ := hprod
  let d' : Int := if 0<d then d else -d
  let e' : Int := if 0<e then e else -e
  refine ⟨d',e',?_,?_,?_,?_⟩
  · unfold d'
    split <;> omega
  · unfold e'
    split <;> omega
  · unfold d'
    split <;> simpa only [Int.neg_mul_neg] using hex
  · unfold e'
    split <;> simpa only [Int.neg_mul_neg] using hey

/-- The actual ordinary gcd and the positive square-factor normalization. -/
theorem split_of_square {s r : Int} (hs : 32<s) (hr : r*r=15*(s-4)*(s-32)) :
    ∃ c a b : Int, c=(Int.gcd (3*(s-4)) (5*(s-32)):Int) ∧ Split s c a b := by
  let x := 3*(s-4)
  let y := 5*(s-32)
  let g := Int.gcd x y
  let c : Int := g
  have hx : 0<x := by dsimp [x]; omega
  have hy : 0<y := by dsimp [y]; omega
  have hc : 0<c := by
    have hp := Int.gcd_pos_of_ne_zero_left y (Int.ne_of_gt hx)
    change 0 < (Int.gcd x y : Int)
    exact_mod_cast hp
  have dx : c∣x := Int.gcd_dvd_left x y
  have dy : c∣y := Int.gcd_dvd_right x y
  have sq : r*r=x*y := by dsimp [x,y]; grind
  have hp : (c*c)∣(r*r) := by
    rw [sq]
    obtain ⟨m,hm⟩ := dx
    obtain ⟨n,hn⟩ := dy
    exact ⟨m*n,by rw [hm,hn]; ac_rfl⟩
  have dr : c∣r := (Int.pow_dvd_pow_iff (n:=2) (by decide)).mp (by
    simpa only [Int.pow_succ,Int.pow_zero,Int.one_mul] using hp)
  have ex := Int.mul_ediv_cancel' dx
  have ey := Int.mul_ediv_cancel' dy
  have er := Int.mul_ediv_cancel' dr
  have he : (x/c)*(y/c)=(r/c)*(r/c) := by
    apply Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero (Int.ne_of_gt hc) (Int.ne_of_gt hc))
    calc
      _ = (c*(x/c))*(c*(y/c)) := by ac_rfl
      _ = r*r := by rw [ex,ey,← sq]
      _ = (c*(r/c))*(c*(r/c)) := congrArg (fun t : Int => t*t) er.symm
      _ = _ := by ac_rfl
  have hg : Int.gcd (x/c) (y/c)=1 :=
    Int.gcd_ediv_gcd_ediv_gcd_of_ne_zero_left (Int.ne_of_gt hx)
  have px := Int.ediv_pos_of_pos_of_dvd hx (Int.le_of_lt hc) dx
  have py := Int.ediv_pos_of_pos_of_dvd hy (Int.le_of_lt hc) dy
  obtain ⟨b,a,hb,ha,eb,ea⟩ := coprime_square_parts px py hg he
  rw [eb] at ex
  rw [ea] at ey
  exact ⟨c,a,b,rfl,⟨hc,ha,hb,ex.symm,ey.symm⟩⟩

theorem factor_identity {s c a b : Int} {p : Pair} (sp : Split s c a b) (hp : pell p) :
    2*(height p-s)=c*(left a b p*right a b p) := by
  have hx := sp.coeff_x
  have hy := sp.coeff_y
  unfold pell at hp
  unfold height left right
  have he : c*((b*p.2-a*p.1)*(b*p.2+a*p.1)) =
      (c*(b*b))*(p.2*p.2)-(c*(a*a))*(p.1*p.1) := by grind
  rw [he,← hx,← hy]
  grind

theorem right_pos {s c a b : Int} {p : Pair} (sp : Split s c a b)
    (hu : 0<p.1) (hv : 0<p.2) : 0<right a b p :=
  Int.add_pos (Int.mul_pos sp.b_pos hv) (Int.mul_pos sp.a_pos hu)

theorem left_pos_iff {s c a b : Int} {p : Pair} (sp : Split s c a b) (hp : pell p)
    (hu : 0<p.1) (hv : 0<p.2) : 0<left a b p ↔ s<height p := by
  have hr := right_pos sp hu hv
  have h := factor_identity sp hp
  have he : 2*(height p-s)=(c*right a b p)*left a b p := by
    rw [h]
    ac_rfl
  have hg : 0<c*right a b p := Int.mul_pos sp.c_pos hr
  constructor
  · intro hl
    have := Int.mul_pos hg hl
    omega
  · intro hh
    have hv' : 0<(c*right a b p)*left a b p := by omega
    by_cases hd : 0<left a b p
    · exact hd
    · have hs := Int.mul_nonpos_of_nonneg_of_nonpos (Int.le_of_lt hg)
          (show left a b p≤0 by omega)
      omega

/-- Every common ordinary integer divisor of the two factors divides 2ab. -/
theorem common_dvd {a b d : Int} {p : Pair} (hp : Int.gcd p.1 p.2=1)
    (hL : d∣left a b p) (hR : d∣right a b p) : d∣2*a*b := by
  have hu : d∣(2*a*b)*p.1 := by
    have hu' := Int.dvd_mul_of_dvd_left (Int.dvd_sub hR hL) (c:=b)
    have e : (right a b p-left a b p)*b=(2*a*b)*p.1 := by unfold right left; grind
    rwa [e] at hu'
  have hv : d∣(2*a*b)*p.2 := by
    have hv' := Int.dvd_mul_of_dvd_left (Int.dvd_add hR hL) (c:=a)
    have e : (right a b p+left a b p)*a=(2*a*b)*p.2 := by unfold right left; grind
    rwa [e] at hv'
  have hd := Int.dvd_coe_gcd hu hv
  rw [Int.gcd_mul_left,hp,Nat.mul_one] at hd
  exact Int.dvd_natAbs.mp hd

def step (p : Pair) : Pair := (4*p.1+3*p.2,5*p.1+4*p.2)
def back (p : Pair) : Pair := (4*p.1-3*p.2,4*p.2-5*p.1)
def flip (p : Pair) : Pair := (p.1,-p.2)

theorem back_step (p : Pair) : back (step p)=p := by
  apply Prod.ext <;> simp only [step,back] <;> omega

theorem step_back (p : Pair) : step (back p)=p := by
  apply Prod.ext <;> simp only [step,back] <;> omega

theorem flip_step (p : Pair) : flip (step p)=back (flip p) := by
  apply Prod.ext <;> simp only [step,back,flip] <;> omega

theorem step_pell {p : Pair} (h : pell p) : pell (step p) := by
  simp only [pell,step] at *
  grind

theorem back_pell {p : Pair} (h : pell p) : pell (back p) := by
  simp only [pell,back] at *
  grind

theorem step_primitive {p : Pair} (h : Int.gcd p.1 p.2=1) : Int.gcd (step p).1 (step p).2=1 := by
  apply Int.gcd_eq_one_iff.mpr
  intro d h1 h2
  apply Int.gcd_eq_one_iff.mp h d
  · have h0 : d∣(back (step p)).1 :=
      Int.dvd_sub (Int.dvd_mul_of_dvd_right h1 (b:=4)) (Int.dvd_mul_of_dvd_right h2 (b:=3))
    simpa only [back_step] using h0
  · have h0 : d∣(back (step p)).2 :=
      Int.dvd_sub (Int.dvd_mul_of_dvd_right h2 (b:=4)) (Int.dvd_mul_of_dvd_right h1 (b:=5))
    simpa only [back_step] using h0

def walk (f : α → α) : Nat → α → α
  | 0,p => p
  | n+1,p => f (walk f n p)

theorem walk_add (f : α → α) (a b : Nat) (p : α) :
    walk f (a+b) p=walk f b (walk f a p) := by
  induction b with
  | zero => rfl
  | succ b ih => rw [Nat.add_succ,walk,walk,ih]

def orbit (j : Nat) : Pair := walk step j (1,1)

def signedOrbit : Int → Pair
  | .ofNat j => orbit j
  | .negSucc t => walk back (t+1) (1,1)

/-- Reflection is at -t-1, not at -t. -/
theorem signed_reflection (t : Nat) :
    signedOrbit (Int.negSucc t)=flip (orbit t) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    change back (signedOrbit (Int.negSucc t))=flip (step (orbit t))
    rw [ih,flip_step]

theorem reflected_left (a b : Int) (t : Nat) :
    left a b (signedOrbit (Int.negSucc t))= -right a b (orbit t) := by
  rw [signed_reflection]
  simp only [left,right,flip]
  grind

theorem native_state (t : Nat) :
    pell (orbit t) ∧ Int.gcd (orbit t).1 (orbit t).2=1 ∧
    0<(orbit t).1 ∧ 0<(orbit t).2 := by
  induction t with
  | zero => unfold pell orbit; decide
  | succ t ih =>
    change pell (step (orbit t)) ∧ Int.gcd (step (orbit t)).1 (step (orbit t)).2=1 ∧
      0<(step (orbit t)).1 ∧ 0<(step (orbit t)).2
    obtain ⟨hp,hg,hu,hv⟩ := ih
    exact ⟨step_pell hp,step_primitive hg,by unfold step; omega,by unfold step; omega⟩

/-- The reflection congruence implies an exact positive ordinary quotient. -/
theorem reflected_quotient {l d F : Int} (hd : 0<d) (hl : 0<l)
    (h : (4*d*F)∣(l+d)) : d∣l ∧ 0<l/d ∧ (4*F)∣(l/d+1) := by
  obtain ⟨k,hk⟩ := h
  have hh : l=d*(4*F*k-1) := by grind
  have hD : d∣l := ⟨_,hh⟩
  have hQ : l/d=4*F*k-1 := by
    rw [hh,Int.mul_comm d,Int.mul_ediv_cancel _ (Int.ne_of_gt hd)]
  exact ⟨hD,Int.ediv_pos_of_pos_of_dvd hl (Int.le_of_lt hd) hD,⟨k,by rw [hQ];omega⟩⟩

#print axioms coprime_square_parts
#print axioms split_of_square
#print axioms factor_identity
#print axioms left_pos_iff
#print axioms common_dvd
#print axioms signed_reflection
#print axioms reflected_left
#print axioms native_state
#print axioms reflected_quotient

end SplitReflection3557
