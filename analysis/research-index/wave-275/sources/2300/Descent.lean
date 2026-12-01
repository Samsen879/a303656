import D13

namespace D13Descent

def Integral (x : Rat) : Prop := ∃ k : Int, (k : Rat) = x

private theorem integral_of_den {x : Rat} (h : x.den = 1) : Integral x :=
  ⟨x.num, Rat.ext rfl h.symm⟩

theorem integral_square_root {x : Rat} (h : Integral (x^2)) : Integral x := by
  obtain ⟨z, eq⟩ := h
  have ds := congrArg Rat.den eq
  simp only [Rat.den_intCast, Rat.den_pow] at ds
  apply integral_of_den
  have le : x.den ≤ 1 :=
    (Nat.pow_le_pow_iff_left (by decide : (2 : Nat) ≠ 0)).mp (by rw [← ds]; decide)
  have pos := x.den_pos
  omega

private theorem numerator_equation (x : Rat) : x*(x.den : Rat) = (x.num : Rat) := by
  have frac := Rat.num_divInt_den x
  rw [Rat.divInt_eq_div, Rat.intCast_natCast] at frac
  calc
    _ = ((x.num : Rat)/(x.den : Rat))*(x.den : Rat) :=
      congrArg (fun z : Rat => z*(x.den : Rat)) frac.symm
    _ = _ := Rat.div_mul_cancel (by simp [x.den_nz])

theorem integral_monic (x : Rat) (S P : Int)
    (root : x^2-(S : Rat)*x+P = 0) : Integral x := by
  have m := numerator_equation x
  have cleared :
      ((x.num : Rat)^2-(S : Rat)*(x.num : Rat)*(x.den : Rat)+
        (P : Rat)*(x.den : Rat)^2) = (x^2-S*x+P)*(x.den : Rat)^2 := by
    rw [← m]
    grind only
  rw [root, Rat.zero_mul] at cleared
  have eq : x.num^2-S*x.num*(x.den : Int)+P*(x.den : Int)^2 = 0 := by
    apply Rat.intCast_inj.mp
    simpa only [Rat.intCast_add, Rat.intCast_sub, Rat.intCast_mul,
      Rat.intCast_pow, Rat.intCast_natCast, Rat.intCast_ofNat] using cleared
  have dvd : (x.den : Int) ∣ x.num^2 := ⟨S*x.num-P*x.den, by grind only⟩
  have dvdN : x.den ∣ x.num.natAbs^2 :=
    by simpa only [Int.natAbs_pow] using Int.ofNat_dvd_left.mp dvd
  have gcd1 := Nat.gcd_pow_left_of_gcd_eq_one (k := 2) x.reduced
  have dd : x.den ∣ 1 := by
    rw [← gcd1]
    exact Nat.dvd_gcd dvdN (Nat.dvd_refl _)
  exact integral_of_den (Nat.eq_one_of_dvd_one dd)

private theorem prime13_product {x y : Int} (h : (13 : Int) ∣ x*y) :
    (13 : Int) ∣ x ∨ (13 : Int) ∣ y := by
  obtain ⟨k,l,hk,hl,kl⟩ := Int.dvd_mul.mp h
  have check : ∀ j : Fin 14, j.val ∣ 13 → j.val = 1 ∨ j.val = 13 := by decide
  have k13 : k ∣ 13 := ⟨l, kl.symm⟩
  have dk : k.natAbs ∣ 13 := by
    simpa only [Int.natAbs_natCast] using Int.natAbs_dvd_natAbs.mpr k13
  have kn := Nat.le_of_dvd (by decide : (0 : Nat) < 13) dk
  rcases check ⟨k.natAbs, by omega⟩ dk with one | thirteen
  · change k.natAbs = 1 at one
    have klN := congrArg Int.natAbs kl
    simp only [Int.natAbs_mul] at klN
    change k.natAbs*l.natAbs = 13 at klN
    rw [one, Nat.one_mul] at klN
    have hd := Int.natAbs_dvd_natAbs.mpr hl
    rw [klN] at hd
    exact Or.inr (Int.ofNat_dvd_left.mpr hd)
  · change k.natAbs = 13 at thirteen
    have hd := Int.natAbs_dvd_natAbs.mpr hk
    rw [thirteen] at hd
    exact Or.inl (Int.ofNat_dvd_left.mpr hd)

private theorem mul_congr {a b c d : Rat} (h : a = b) (k : c = d) : a*c = b*d := by rw [h,k]

structure Gaussian where
  re : Rat
  im : Rat

def Gaussian.norm (p : Gaussian) : Rat := p.re^2+p.im^2
def Gaussian.integral (p : Gaussian) : Prop := Integral p.re ∧ Integral p.im

def product2 (x y v w : Rat) : Gaussian := ⟨2*(x*v-y*w),2*(x*w+y*v)⟩

def wRe (a s d t : Rat) : Rat := (3*s+2*t-13*(3*a+2*d))/26
def wIm (a s d t : Rat) : Rat := (-2*s+3*t-13*(-2*a+3*d))/26
def center (a s d t : Rat) : Gaussian := ⟨wRe a s d t, wIm a s d t⟩
def trace (a s d t : Rat) : Rat := (169*a^2+s^2+169*d^2+t^2)/26

def pMinus (a s d t : Rat) : Gaussian :=
  let x := wRe a s d t
  let y := wIm a s d t
  product2 x y (x+3*a+2*d) (y-2*a+3*d)

def pPlus (a s d t : Rat) : Gaussian :=
  let x := wRe a s d t
  let y := wIm a s d t
  product2 (x+3*a) (y-2*a) (x+2*d) (y+3*d)

private theorem div26 (v : Rat) : 26*(v/26) = v := by
  rw [Rat.mul_comm, Rat.div_mul_cancel (by decide)]

private theorem center_balance (a s d t : Rat) :
    2*(3*wRe a s d t-2*wIm a s d t)=s-13*a ∧
    2*(2*wRe a s d t+3*wIm a s d t)=t-13*d := by
  have x := div26 (3*s+2*t-13*(3*a+2*d))
  have y := div26 (-2*s+3*t-13*(-2*a+3*d))
  change 26*wRe a s d t = _ at x
  change 26*wIm a s d t = _ at y
  constructor <;> grind only

theorem original_minus_norm (a s d t : Rat) :
    (pMinus a s d t).norm = (trace a s d t)^2-(a*s+d*t)^2 := by
  let x := wRe a s d t
  let y := wIm a s d t
  have ⟨real,imag⟩ : 2*(3*x-2*y)=s-13*a ∧ 2*(2*x+3*y)=t-13*d :=
    center_balance a s d t
  have tr : 26*trace a s d t = 169*a^2+s^2+169*d^2+t^2 := div26 _
  have sq :
      (2*(3*x-2*y))^2+(2*(2*x+3*y))^2 = 52*(x^2+y^2) := by grind only
  rw [real,imag] at sq
  have lo : 2*(x^2+y^2) = trace a s d t-(a*s+d*t) := by grind only
  have upper : (x+3*a+2*d)^2+(y-2*a+3*d)^2 =
      x^2+y^2+a*(2*(3*x-2*y))+13*a^2+d*(2*(2*x+3*y))+13*d^2 := by grind only
  rw [real,imag] at upper
  have hi : 2*((x+3*a+2*d)^2+(y-2*a+3*d)^2) = trace a s d t+(a*s+d*t) := by
    rw [upper]
    grind only
  have mult := mul_congr lo hi
  change (2*(x*(x+3*a+2*d)-y*(y-2*a+3*d)))^2+
    (2*(x*(y-2*a+3*d)+y*(x+3*a+2*d)))^2 = _
  grind only

theorem output_difference (a s d t : Rat) :
    (pPlus a s d t).re - (pMinus a s d t).re = 24*a*d ∧
    (pPlus a s d t).im - (pMinus a s d t).im = 10*a*d := by
  unfold pPlus pMinus product2
  constructor <;> grind only

private theorem numerator_identity (a s d t : Rat) :
    10*(pMinus a s d t).re-24*(pMinus a s d t).im = s^2-t^2-169*(a^2-d^2) ∧
    24*(pMinus a s d t).re+10*(pMinus a s d t).im = 2*s*t-338*a*d := by
  let x := wRe a s d t
  let y := wIm a s d t
  have ⟨r,i⟩ : 2*(3*x-2*y)=s-13*a ∧ 2*(2*x+3*y)=t-13*d :=
    center_balance a s d t
  let v := x+3*a+2*d
  let w := y-2*a+3*d
  have rv : 2*(3*v-2*w)=s+13*a := by dsimp [v,w]; grind only
  have iw : 2*(2*v+3*w)=t+13*d := by dsimp [v,w]; grind only
  have p := mul_congr r rv
  have q := mul_congr i iw
  have m := mul_congr r iw
  have n := mul_congr i rv
  change 10*(2*(x*v-y*w))-24*(2*(x*w+y*v)) = _ ∧
    24*(2*(x*v-y*w))+10*(2*(x*w+y*v)) = _
  constructor <;> grind only

private theorem bit (n : Int) : n%2 = 0 ∨ n%2 = 1 := by omega

private theorem square_mod2 (n : Int) : n^2%2 = n%2 := by
  rw [show n^2 = n*n by grind only, Int.mul_emod]
  rcases bit n with h | h <;> simp [h]

private theorem trace_parity (a s d t A S U : Int)
    (minus : a*s=A) (plus : d*t=S) (even : A%2=0) (odd : S%2=1)
    (traceEq : 26*U=169*a^2+s^2+169*d^2+t^2) :
    a%2=s%2 ∧ d%2=t%2 := by
  have ap := congrArg (fun k : Int => k%2) minus
  have dp := congrArg (fun k : Int => k%2) plus
  change (a*s)%2=A%2 at ap
  change (d*t)%2=S%2 at dp
  rw [even,Int.mul_emod] at ap
  rw [odd,Int.mul_emod] at dp
  have m (q : Int) : (169*q^2)%2 = q%2 := by
    rw [Int.mul_emod, square_mod2]
    rcases bit q with h|h <;> simp [h]
  have h := congrArg (fun k : Int => k%2) traceEq
  change (26*U)%2 = ((169*a^2+s^2)+169*d^2+t^2)%2 at h
  rw [Int.mul_emod 26 U, Int.add_emod _ (t^2), Int.add_emod _ (169*d^2),
    Int.add_emod (169*a^2) (s^2), m, m, square_mod2, square_mod2] at h
  rcases bit d with hd|hd <;> rcases bit t with ht|ht <;> simp [hd,ht] at dp
  rcases bit a with ha|ha <;> rcases bit s with hs|hs <;> simp [ha,hs,hd,ht] at h ap ⊢

private theorem center_integral (a s d t A S U m n : Int)
    (minus : a*s=A) (plus : d*t=S) (even : A%2=0) (odd : S%2=1)
    (traceEq : 26*U=169*a^2+s^2+169*d^2+t^2)
    (nr : 10*m-24*n = s^2-t^2-169*(a^2-d^2))
    (ni : 24*m+10*n = 2*s*t-338*a*d) :
    (center a s d t).integral := by
  have ⟨pa,pd⟩ := trace_parity a s d t A S U minus plus even odd traceEq
  have dvdSq : (13 : Int) ∣ (s+5*t)^2 :=
    ⟨10*m+2*n+2*t^2+13*(a^2-d^2)+130*a*d, by grind only⟩
  have divPair : (13 : Int) ∣ (s+5*t)*(s+5*t) := by
    simpa only [show (s+5*t)^2 = (s+5*t)*(s+5*t) by grind only] using dvdSq
  have line := (prime13_product divPair).elim id id
  have divPhase : (13 : Int) ∣ s-8*t := by
    have v := Int.dvd_sub line (Int.dvd_mul_right 13 t)
    simpa only [show (s+5*t)-13*t = s-8*t by grind only] using v
  have phase := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.dvd_iff_emod_eq_zero.mp divPhase)
  obtain ⟨⟨x,hx⟩,⟨y,hy⟩⟩ := (OriginalD13.coordinate_gate a s d t).mpr ⟨pa,pd,phase⟩
  have hx' := congrArg (fun z : Int => (z : Rat)) hx
  have hy' := congrArg (fun z : Int => (z : Rat)) hy
  simp only [OriginalD13.xNumerator, Rat.intCast_add, Rat.intCast_mul, Rat.intCast_sub,
    Rat.intCast_ofNat] at hx'
  simp only [OriginalD13.yNumerator, Rat.intCast_add, Rat.intCast_mul, Rat.intCast_sub,
    Rat.intCast_neg, Rat.intCast_ofNat] at hy'
  refine ⟨⟨x,?_⟩,⟨y,?_⟩⟩
  · change (x : Rat) = wRe a s d t
    have div := div26 (3*(s : Rat)+2*t-13*(3*a+2*d))
    change 26*wRe a s d t = _ at div
    grind only
  · change (y : Rat) = wIm a s d t
    have div := div26 (-2*(s : Rat)+3*t-13*(-2*a+3*d))
    change 26*wIm a s d t = _ at div
    grind only

private theorem integral_axes (a s : Rat) (A S d t m n : Int)
    (plus : d*t=S) (minus : a*s = (A : Rat))
    (mr : (m : Rat) = (pMinus a s d t).re)
    (mi : (n : Rat) = (pMinus a s d t).im) :
    Integral (trace a s d t) ∧ Integral (13*a) ∧ Integral s := by
  have hU : Integral ((trace a s d t)^2) := by
    refine ⟨m^2+n^2+(A+S)^2,?_⟩
    have hn := original_minus_norm a s d t
    unfold Gaussian.norm at hn
    rw [← mr,← mi,minus] at hn
    have plus' := congrArg (fun z : Int => (z : Rat)) plus
    simp only [Rat.intCast_mul] at plus'
    simp only [Rat.intCast_add,Rat.intCast_pow]
    grind only
  obtain ⟨u,hu⟩ := integral_square_root hU
  have tr : 26*trace a s d t = 169*a^2+s^2+169*(d : Rat)^2+(t : Rat)^2 := div26 _
  have sumsq : Integral ((13*a+s)^2) := by
    refine ⟨26*u-169*d^2-t^2+26*A,?_⟩
    simp only [Rat.intCast_add,Rat.intCast_sub,Rat.intCast_mul,
      Rat.intCast_pow,Rat.intCast_ofNat]
    grind only
  obtain ⟨sum, hs⟩ := integral_square_root sumsq
  have ma : (13*a)^2-(sum : Rat)*(13*a)+(13*A : Int) = 0 := by
    simp only [Rat.intCast_mul, Rat.intCast_ofNat]
    grind only
  have ms : s^2-(sum : Rat)*s+(13*A : Int) = 0 := by
    simp only [Rat.intCast_mul, Rat.intCast_ofNat]
    grind only
  exact ⟨⟨u,hu⟩, integral_monic _ sum (13*A) ma, integral_monic s sum (13*A) ms⟩

theorem integral_outputs_iff (a s : Rat) (A S d t : Int)
    (positive : 0 < a) (minus : a*s = (A : Rat)) (plus : d*t=S)
    (unit : ¬ (13 : Int) ∣ S) (even : A%2=0) (odd : S%2=1) :
    (pMinus a s d t).integral ∧ (pPlus a s d t).integral ↔
      ∃ ai si : Int, 0 < ai ∧ ai*si=A ∧ (ai : Rat)=a ∧ (si : Rat)=s ∧
        (center a s d t).integral := by
  constructor
  · rintro ⟨⟨⟨m,mr⟩,⟨n,mi⟩⟩,⟨⟨p,pr⟩,⟨q,qi⟩⟩⟩
    obtain ⟨⟨u,hu⟩,⟨alpha,ha⟩,⟨si,hs⟩⟩ := integral_axes a s A S d t m n plus minus mr mi
    have ⟨xr,yi⟩ := output_difference a s d t
    rw [← pr,← mr] at xr
    rw [← qi,← mi] at yi
    let v : Int := 5*(q-n)-2*(p-m)
    have vv : (v : Rat) = 2*a*(d : Rat) := by
      simp only [v, Rat.intCast_mul, Rat.intCast_sub, Rat.intCast_ofNat]
      grind only
    have coeff : 2*d*alpha = 13*v := by
      apply Rat.intCast_inj.mp
      simp only [Rat.intCast_mul, Rat.intCast_ofNat]
      grind only
    have unitD : ¬ (13 : Int) ∣ d := by
      intro h
      apply unit
      rw [← plus]
      exact Int.dvd_trans h (Int.dvd_mul_right d t)
    have unit2D : ¬ (13 : Int) ∣ 2*d := by
      intro h
      exact (prime13_product h).elim (by decide) unitD
    have da : (13 : Int) ∣ alpha := by
      have prf : (13 : Int) ∣ (2*d)*alpha := ⟨v,coeff⟩
      exact (prime13_product prf).resolve_left unit2D
    obtain ⟨ai,eq⟩ := da
    have aa : (ai : Rat) = a := by
      have eq' := congrArg (fun z : Int => (z : Rat)) eq
      simp only [Rat.intCast_mul, Rat.intCast_ofNat] at eq'
      grind only
    have iprod : ai*si = A := by
      apply Rat.intCast_inj.mp
      simpa only [Rat.intCast_mul,aa,hs] using minus
    have tr : 26*u = 169*ai^2+si^2+169*d^2+t^2 := by
      have h := div26 (169*a^2+s^2+169*(d : Rat)^2+(t : Rat)^2)
      change 26*trace a s d t = _ at h
      apply Rat.intCast_inj.mp
      simpa only [Rat.intCast_mul, Rat.intCast_pow, Rat.intCast_add,
        Rat.intCast_ofNat, aa, hs, hu] using h
    have ⟨nr,ni⟩ := numerator_identity a s d t
    rw [← mr,← mi,← aa,← hs] at nr ni
    have hr : 10*m-24*n = si^2-t^2-169*(ai^2-d^2) := by
      apply Rat.intCast_inj.mp
      simpa only [Rat.intCast_add,Rat.intCast_sub,Rat.intCast_mul,Rat.intCast_pow,
        Rat.intCast_ofNat] using nr
    have hi : 24*m+10*n = 2*si*t-338*ai*d := by
      apply Rat.intCast_inj.mp
      simpa only [Rat.intCast_add,Rat.intCast_sub,Rat.intCast_mul,Rat.intCast_ofNat] using ni
    have pos : 0 < ai := Rat.intCast_pos.mp (aa.symm ▸ positive)
    refine ⟨ai,si,pos,iprod,aa,hs,?_⟩
    rw [← aa,← hs]
    exact center_integral ai si d t A S u m n iprod plus even odd tr hr hi
  · rintro ⟨ai,si,_,_,aa,_,⟨⟨x,hx⟩,⟨y,hy⟩⟩⟩
    change (x : Rat) = wRe a s d t at hx
    change (y : Rat) = wIm a s d t at hy
    simp only [pMinus,pPlus]
    rw [← hx,← hy,← aa]
    refine ⟨⟨⟨2*(x*(x+3*ai+2*d)-y*(y-2*ai+3*d)),?_⟩,
             ⟨2*(x*(y-2*ai+3*d)+y*(x+3*ai+2*d)),?_⟩⟩,
            ⟨⟨2*((x+3*ai)*(x+2*d)-(y-2*ai)*(y+3*d)),?_⟩,
             ⟨2*((x+3*ai)*(y+3*d)+(y-2*ai)*(x+2*d)),?_⟩⟩⟩
    all_goals simp only [product2, Rat.intCast_add, Rat.intCast_sub,
      Rat.intCast_mul, Rat.intCast_ofNat]

theorem divide13_integral (n : Int) :
    Integral ((n : Rat)/13) ↔ (13 : Int) ∣ n := by
  have eq := Rat.div_mul_cancel (a := (n : Rat)) (b := 13) (by decide)
  constructor
  · rintro ⟨k,hk⟩
    refine ⟨k,?_⟩
    apply Rat.intCast_inj.mp
    simp only [Rat.intCast_mul, Rat.intCast_ofNat]
    grind only
  · rintro ⟨k,hk⟩
    refine ⟨k,?_⟩
    have h := congrArg (fun i : Int => (i : Rat)) hk
    simp only [Rat.intCast_mul, Rat.intCast_ofNat] at h
    grind only

/-- Swapping the two summands of the minus trace may create a rational
    non-divisor without changing the trace or the product. -/
theorem swap_trace (a s d t : Rat) :
    trace (s/13) (13*a) d t = trace a s d t ∧ (s/13)*(13*a) = a*s := by
  unfold trace
  have eq := Rat.div_mul_cancel (a := s) (b := 13) (by decide)
  constructor <;> grind

end D13Descent

#print axioms D13Descent.integral_outputs_iff
#print axioms D13Descent.swap_trace
