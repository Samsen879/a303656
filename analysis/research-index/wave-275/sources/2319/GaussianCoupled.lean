import GaussianExtract

namespace GaussianCoupled

open D13Descent (Gaussian Integral integral_square_root)
open GaussianExtract (nrm center pMinus pPlus trace minus_norm scale_integral_iff)

local macro "push_casts" : tactic =>
  `(tactic| simp only [Rat.intCast_add, Rat.intCast_sub, Rat.intCast_mul,
    Rat.intCast_pow, Rat.intCast_natCast, Rat.intCast_ofNat, Rat.intCast_neg] at *)

private theorem add_i {x y : Rat} (hx : Integral x) (hy : Integral y) : Integral (x+y) := by
  obtain ⟨r,hr⟩ := hx
  obtain ⟨s,hs⟩ := hy
  exact ⟨r+s,by rw [Rat.intCast_add,hr,hs]⟩

private theorem sub_i {x y : Rat} (hx : Integral x) (hy : Integral y) : Integral (x-y) := by
  obtain ⟨r,hr⟩ := hx
  obtain ⟨s,hs⟩ := hy
  exact ⟨r-s,by rw [Rat.intCast_sub,hr,hs]⟩

private theorem mul_i {x y : Rat} (hx : Integral x) (hy : Integral y) : Integral (x*y) := by
  obtain ⟨r,hr⟩ := hx
  obtain ⟨s,hs⟩ := hy
  exact ⟨r*s,by rw [Rat.intCast_mul,hr,hs]⟩

private theorem cast_i (n : Int) : Integral (n : Rat) := ⟨n,rfl⟩

private theorem one_iff (x : Rat) : x.den=1 ↔ Integral x := by
  constructor
  · intro h
    exact ⟨x.num,Rat.ext rfl h.symm⟩
  · rintro ⟨z,h⟩
    rw [← h,Rat.den_intCast]

private theorem scaled_num (x : Rat) : (x.den : Rat)*x = (x.num : Rat) := by
  have frac := Rat.num_divInt_den x
  rw [Rat.divInt_eq_div,Rat.intCast_natCast] at frac
  conv => lhs; rhs; rw [← frac]
  rw [Rat.mul_comm,Rat.div_mul_cancel (by simp [x.den_nz])]

private theorem two_square (x : Rat) (h : Integral (2*x^2)) : Integral x := by
  have hd := (scale_integral_iff (x^2) 2).mp h
  rw [Rat.den_pow] at hd
  have dl : x.den^2 ≤ 2 := Nat.le_of_dvd (by decide) (Int.ofNat_dvd.mp hd)
  have notlarge : ¬ 2 ≤ x.den := fun large =>
    (by decide : ¬ (4 : Nat) ≤ 2) (Nat.le_trans (Nat.pow_le_pow_left large 2) dl)
  exact (one_iff x).mp (by have := x.den_pos; omega)

/-- Twice a sum of two rational squares can be integral only if the reduced
denominators coincide. This includes the prime 2. -/
theorem equal_denominators (x y : Rat) (h : Integral (2*(x^2+y^2))) : x.den=y.den := by
  have side (b c : Rat) (ht : Integral (2*(b^2+c^2))) : (b.den : Int) ∣ (c.den : Int) := by
    have sc : Integral (((c.den : Int)^2 : Int) : Rat) := cast_i _
    have hh := mul_i sc ht
    have rm : Integral (2*((c.num : Rat)^2)) :=
      ⟨2*c.num^2,by push_casts⟩
    have req := sub_i hh rm
    have eq : (c.den : Rat)^2*(2*(b^2+c^2))-2*(c.num : Rat)^2 =
        2*((c.den : Rat)*b)^2 := by grind only [scaled_num c]
    push_casts
    rw [eq] at req
    exact (scale_integral_iff b (c.den : Int)).mp (two_square _ req)
  have a := side x y h
  have b := side y x (by rw [Rat.add_comm]; exact h)
  exact Nat.dvd_antisymm (Int.ofNat_dvd.mp a) (Int.ofNat_dvd.mp b)

/-- An integral product forces each reduced denominator into the opposite numerator. -/
theorem denominator_crosses (x y : Rat) (h : Integral (x*y)) :
    (x.den : Int) ∣ y.num ∧ (y.den : Int) ∣ x.num := by
  have side (b c : Rat) (hh : Integral (b*c)) : (b.den : Int) ∣ c.num := by
    have sp := mul_i (cast_i (c.den : Int)) hh
    have e : (c.den : Rat)*(b*c)=(c.num : Rat)*b := by grind only [scaled_num c]
    rw [Rat.intCast_natCast,e] at sp
    exact (scale_integral_iff b c.num).mp sp
  exact ⟨side x y h,side y x (by rwa [Rat.mul_comm])⟩

private theorem product_coprime (x y : Rat) (h : Integral (x*y)) :
    x.den.gcd y.den=1 := by
  have dxy := Int.ofNat_dvd_left.mp (denominator_crosses x y h).1
  have gd := Nat.gcd_dvd_gcd_of_dvd_left y.den dxy
  rwa [y.reduced, Nat.dvd_one] at gd

private theorem cancel {n x y : Rat} (hn : n ≠ 0) (h : n*x = n*y) : x=y := by
  have eq := congrArg (fun q : Rat => n⁻¹*q) h
  simpa only [← Rat.mul_assoc,Rat.inv_mul_cancel n hn,Rat.one_mul] using eq

private theorem nrm_cast (u v : Int) : (nrm u v : Rat)=(u : Rat)^2+(v : Rat)^2 := by
  simp only [nrm,Rat.intCast_add,Rat.intCast_pow]

private theorem clear_center (u v : Int) (hn : nrm u v ≠ 0) (a s d t : Rat) :
    let w := center u v a s d t
    2*(u*w.re+v*w.im)=s-(nrm u v : Rat)*a ∧
    2*(u*w.im-v*w.re)=t-(nrm u v : Rat)*d := by
  let n : Rat := nrm u v
  let c := center u v a s d t
  have hn' : n ≠ 0 := by simpa [n] using hn
  have h2 : 2*n ≠ 0 := fun h => (Rat.mul_eq_zero.mp h).elim (by decide) hn'
  have sc (x : Rat) : (2*n)*(x/(2*n))=x := by rw [Rat.mul_comm,Rat.div_mul_cancel h2]
  have hx : (2*n)*c.re=u*(s-n*a)-v*(t-n*d) := sc _
  have hy : (2*n)*c.im=v*(s-n*a)+u*(t-n*d) := sc _
  have hr : (u : Rat)^2+(v : Rat)^2=n := (nrm_cast u v).symm
  change 2*(u*c.re+v*c.im)=s-n*a ∧ 2*(u*c.im-v*c.re)=t-n*d
  constructor
  · apply cancel hn'
    calc
      _ = u*((2*n)*c.re)+v*((2*n)*c.im) := by grind only
      _ = _ := by rw [hx,hy]; grind only
  · apply cancel hn'
    calc
      _ = u*((2*n)*c.im)-v*((2*n)*c.re) := by grind only
      _ = _ := by rw [hx,hy]; grind only

/-- Both coordinates of 2*conj(z)^2*P-, without coprimality inputs. -/
theorem signed_diagonals (u v : Int) (hn : nrm u v ≠ 0) (a s d t : Rat) :
    let p := pMinus u v a s d t
    let n : Rat := nrm u v
    2*((u : Rat)^2-(v : Rat)^2)*p.re+4*(u : Rat)*(v : Rat)*p.im
      = (s^2+(n*d)^2)-(t^2+(n*a)^2) ∧
    2*((u : Rat)^2-(v : Rat)^2)*p.im-4*(u : Rat)*(v : Rat)*p.re
      = 2*(s*t-(n*a)*(n*d)) := by
  let n : Rat := nrm u v
  let c := center u v a s d t
  let x := c.re
  let y := c.im
  let X : Rat := x+u*a-v*d
  let Y : Rat := y+v*a+u*d
  have ⟨r,i⟩ : 2*(u*x+v*y)=s-n*a ∧ 2*(u*y-v*x)=t-n*d :=
    clear_center u v hn a s d t
  have vr : 2*(u*X+v*Y)=s+n*a := by
    dsimp only [X,Y]
    grind only [nrm_cast u v]
  have vi : 2*(u*Y-v*X)=t+n*d := by
    dsimp only [X,Y]
    grind only [nrm_cast u v]
  constructor
  · change 2*((u : Rat)^2-(v : Rat)^2)*(2*(x*X-y*Y))+
      4*(u : Rat)*(v : Rat)*(2*(x*Y+y*X)) = _
    calc
      _ = (2*(u*x+v*y))*(2*(u*X+v*Y))-(2*(u*y-v*x))*(2*(u*Y-v*X)) := by
        grind only
      _ = _ := by rw [r,i,vr,vi]; grind only
  · change 2*((u : Rat)^2-(v : Rat)^2)*(2*(x*Y+y*X))-
      4*(u : Rat)*(v : Rat)*(2*(x*X-y*Y)) = _
    calc
      _ = (2*(u*x+v*y))*(2*(u*Y-v*X))+(2*(u*y-v*x))*(2*(u*X+v*Y)) := by
        grind only
      _ = _ := by rw [r,i,vr,vi]; grind only

private theorem diagonal_data (u v : Int) (hn : nrm u v ≠ 0) (a s d t : Rat)
    (ha : Integral (a*s)) (hd : Integral (d*t)) (hm : (pMinus u v a s d t).integral) :
    let n : Rat := nrm u v
    Integral ((s^2+(n*d)^2)-(t^2+(n*a)^2)) ∧
      Integral ((s^2+(n*d)^2)+(t^2+(n*a)^2)) := by
  let n : Int := nrm u v
  obtain ⟨A,hA⟩ := ha
  obtain ⟨S,hS⟩ := hd
  obtain ⟨⟨r,hr⟩,⟨i,hi⟩⟩ := hm
  have diff := (signed_diagonals u v hn a s d t).1
  rw [← hr,← hi] at diff
  have norm := minus_norm u v hn a s d t
  unfold Gaussian.norm at norm
  rw [← hr,← hi,← hA,← hS] at norm
  have tr2 : Integral ((trace u v a s d t)^2) := by
    refine ⟨r^2+i^2+(A+S)^2,?_⟩
    push_casts
    grind only
  obtain ⟨j,hj⟩ := integral_square_root tr2
  have h2 : 2*(n : Rat) ≠ 0 := fun h =>
    (Rat.mul_eq_zero.mp h).elim (by decide) (by simpa [n] using hn)
  have tr : (2*(n : Rat))*trace u v a s d t =
      ((n : Rat)*a)^2+s^2+((n : Rat)*d)^2+t^2 := by
    unfold trace
    dsimp only
    rw [Rat.mul_comm,Rat.div_mul_cancel h2]
  refine ⟨⟨2*(u^2-v^2)*r+4*u*v*i,?_⟩,⟨2*n*j,?_⟩⟩
  · push_casts
    exact diff
  · push_casts
    grind only

private theorem scaled_squares (x y : Rat) (he : x.den=y.den) :
    ((x.den : Rat)^2)*(x^2+y^2)=((x.num^2+y.num^2 : Int) : Rat) := by
  have sx := scaled_num x
  have sy := scaled_num y
  rw [← he] at sy
  push_casts
  grind only

private theorem sum_scaled_integral (x y : Rat) (he : x.den=y.den) :
    Integral ((((x.den : Int)^2 : Int) : Rat)*(x^2+y^2)) := by
  refine ⟨x.num^2+y.num^2,?_⟩
  push_casts
  simpa only [Rat.intCast_add,Rat.intCast_pow] using (scaled_squares x y he).symm

private theorem sum_modulus (x y : Rat) (he : x.den=y.den) (hi : Integral (x^2+y^2)) :
    (x.den : Int)^2 ∣ x.num^2+y.num^2 := by
  obtain ⟨h,hh⟩ := hi
  refine ⟨h,?_⟩
  apply Rat.intCast_inj.mp
  push_casts
  rw [hh]
  simpa only [Rat.intCast_add,Rat.intCast_pow] using (scaled_squares x y he).symm

private theorem odd_from_square_modulus (x y : Rat) (he : x.den=y.den)
    (h : (x.den : Int)^2 ∣ x.num^2+y.num^2) : ¬ 2 ∣ x.den := by
  intro even
  have reduced_odd (b : Rat) (eh : 2 ∣ b.den) : b.num%2=1 := by
    by_cases odd : b.num%2=1
    · exact odd
    have mn : b.num%2=0 := by omega
    have hn : (2 : Int) ∣ b.num := Int.dvd_iff_emod_eq_zero.mpr mn
    have bad : 2 ∣ Int.gcd b.num (b.den : Int) := Int.dvd_gcd hn (Int.ofNat_dvd.mpr eh)
    have r : Int.gcd b.num (b.den : Int)=1 := b.reduced
    rw [r] at bad
    exact (by decide : ¬ 2 ∣ (1 : Nat)) bad |>.elim
  have square (n : Int) (h : n%2=1) : n^2%4=1 := by
    have expand : n=2*(n/2)+1 := by omega
    have t : n^2=4*((n/2)^2+n/2)+1 := by grind only
    rw [t]
    omega
  have hx := square x.num (reduced_odd x even)
  have hy := square y.num (reduced_odd y (he ▸ even))
  obtain ⟨j,hj⟩ := even
  have pow : (4 : Int) ∣ (x.den : Int)^2 := by
    refine ⟨(j : Int)^2,?_⟩
    have eq := congrArg (fun k : Nat => (k : Int)) hj
    simp only [Int.natCast_mul] at eq
    grind only
  have h4 := Int.dvd_iff_emod_eq_zero.mp (Int.dvd_trans pow h)
  rw [Int.add_emod,hx,hy] at h4
  contradiction

/-- The two actual reduced denominators and exact cancellation constraints.
The input order is (N*a, t, N*d, s). -/
structure Coupling (x y j k : Rat) : Prop where
  left_eq : x.den=y.den
  right_eq : j.den=k.den
  coprime : x.den.gcd j.den=1
  left_cross : (x.den : Int) ∣ j.num ∧ (x.den : Int) ∣ k.num
  right_cross : (j.den : Int) ∣ x.num ∧ (j.den : Int) ∣ y.num
  left_sum : Integral (x^2+y^2)
  right_sum : Integral (j^2+k^2)
  left_square : (x.den : Int)^2 ∣ x.num^2+y.num^2
  right_square : (j.den : Int)^2 ∣ j.num^2+k.num^2
  left_odd : ¬ 2 ∣ x.den
  right_odd : ¬ 2 ∣ j.den

/-- A single integral minus output forces both diagonal pairs. No primitive,
odd-norm, or coprime-product assumption is used. -/
theorem minus_forces_coupling (u v : Int) (hn : nrm u v ≠ 0) (a s d t : Rat)
    (ha : Integral (a*s)) (hd : Integral (d*t)) (hm : (pMinus u v a s d t).integral) :
    Coupling ((nrm u v : Rat)*a) t ((nrm u v : Rat)*d) s := by
  let n : Rat := nrm u v
  let x := n*a
  let j := n*d
  let L := x^2+t^2
  let R := j^2+s^2
  have ⟨diff0, sum0⟩ := diagonal_data u v hn a s d t ha hd hm
  have diff : Integral (R-L) := by
    have e : R-L=(s^2+((nrm u v : Rat)*d)^2)-(t^2+((nrm u v : Rat)*a)^2) := by
      dsimp [R,L,x,j,n]
      grind only
    exact e.symm ▸ diff0
  have sum : Integral (R+L) := by
    have e : R+L=(s^2+((nrm u v : Rat)*d)^2)+(t^2+((nrm u v : Rat)*a)^2) := by
      dsimp [R,L,x,j,n]
      grind only
    exact e.symm ▸ sum0
  have left2 : Integral (2*L) := by
    rw [show 2*L=(R+L)-(R-L) by grind only]
    exact sub_i sum diff
  have right2 : Integral (2*R) := by
    rw [show 2*R=(R+L)+(R-L) by grind only]
    exact add_i sum diff
  have dL : x.den=t.den := equal_denominators x t left2
  have dR : j.den=s.den := equal_denominators j s right2
  have ax : Integral (x*s) := by
    have h := mul_i (cast_i (nrm u v)) ha
    change Integral (n*(a*s)) at h
    simpa only [← Rat.mul_assoc] using h
  have dj : Integral (j*t) := by
    have h := mul_i (cast_i (nrm u v)) hd
    change Integral (n*(d*t)) at h
    simpa only [← Rat.mul_assoc] using h
  have divA := denominator_crosses x s ax
  have divD := denominator_crosses j t dj
  have cp : x.den.gcd j.den=1 := by rw [dR]; exact product_coprime x s ax
  have sc : Integral ((((j.den : Int)^2 : Int) : Rat)*R) := sum_scaled_integral j s dR
  have dsc : Integral ((((j.den : Int)^2 : Int) : Rat)*(R-L)) :=
    mul_i (cast_i _) diff
  have scL : Integral ((((j.den : Int)^2 : Int) : Rat)*L) := by
    have h := sub_i sc dsc
    rw [show (((j.den : Int)^2 : Int) : Rat)*R-(((j.den : Int)^2 : Int) : Rat)*(R-L)
          = (((j.den : Int)^2 : Int) : Rat)*L by grind only] at h
    exact h
  have dvdE := (scale_integral_iff L ((j.den : Int)^2)).mp scL
  have dvdD := (scale_integral_iff L ((x.den : Int)^2)).mp (sum_scaled_integral x t dL)
  have bound : L.den ∣ x.den^2 ∧ L.den ∣ j.den^2 := by
    exact ⟨Int.ofNat_dvd.mp dvdD,Int.ofNat_dvd.mp dvdE⟩
  have gd := Nat.dvd_gcd bound.1 bound.2
  rw [Nat.pow_gcd_pow, cp] at gd
  have il : Integral L := (one_iff L).mp (Nat.eq_one_of_dvd_one (by simpa using gd))
  have ir : Integral R := by
    rw [show R=(R-L)+L by grind only]
    exact add_i diff il
  have ls := sum_modulus x t dL il
  have rs := sum_modulus j s dR ir
  exact ⟨dL,dR,cp,⟨dL.symm ▸ divD.2,divA.1⟩,⟨dR.symm ▸ divA.2,divD.1⟩,
    il,ir,ls,rs,odd_from_square_modulus x t dL ls,odd_from_square_modulus j s dR rs⟩

/-- One separately integral twice-axis trace eliminates both cancellation
denominators. This is an equivalence within the coupled chart. -/
theorem axis_trace_gate {x y j k : Rat} (h : Coupling x y j k) :
    Integral (2*(x^2+k^2)) ↔ Integral x ∧ Integral y ∧ Integral j ∧ Integral k := by
  constructor
  · intro tr
    have e := equal_denominators x k tr
    rw [← h.right_eq] at e
    have hd : x.den=1 := by
      have z := h.coprime
      rwa [← e,Nat.gcd_self] at z
    have hj := e ▸ hd
    exact ⟨(one_iff x).mp hd,(one_iff y).mp (h.left_eq ▸ hd),
      (one_iff j).mp hj,(one_iff k).mp (h.right_eq ▸ hj)⟩
  · rintro ⟨hx,_,_,hk⟩
    obtain ⟨a,ha⟩ := hx
    obtain ⟨b,hb⟩ := hk
    refine ⟨2*(a^2+b^2),?_⟩
    push_casts
    rw [ha,hb]

/-- Denominators can move through an integer scale only at primes of the scale. -/
theorem scale_den_support (a : Rat) (n : Int) :
    ((n : Rat)*a).den ∣ a.den ∧ (a.den : Int) ∣ n*((((n : Rat)*a).den : Nat) : Int) := by
  let x := (n : Rat)*a
  have f : Integral ((a.den : Rat)*x) := by
    refine ⟨a.num*n,?_⟩
    push_casts
    dsimp [x]
    grind only [scaled_num a]
  have g : Integral (((n*(x.den : Int) : Int) : Rat)*a) := by
    refine ⟨x.num,?_⟩
    push_casts
    grind only [scaled_num x]
  exact ⟨Int.ofNat_dvd.mp ((scale_integral_iff x (a.den : Int)).mp f),
    (scale_integral_iff a (n*(x.den : Int))).mp g⟩

private theorem integral_cross_product (x y : Rat) (hx : (x.den : Int) ∣ y.num)
    (hy : (y.den : Int) ∣ x.num) : Integral (x*y) := by
  obtain ⟨a,ha⟩ := hx
  obtain ⟨b,hb⟩ := hy
  have ha' := congrArg (fun z : Int => (z : Rat)) ha
  have hb' := congrArg (fun z : Int => (z : Rat)) hb
  have nx : (x.den : Rat) ≠ 0 := by simp [x.den_nz]
  have ny : (y.den : Rat) ≠ 0 := by simp [y.den_nz]
  refine ⟨a*b,cancel (fun h => (Rat.mul_eq_zero.mp h).elim nx ny) ?_⟩
  have X := scaled_num x
  have Y := scaled_num y
  push_casts
  grind only

/-- Once the two diagonals and opposite numerator divisibilities hold,
the two signed phase coordinates are actual integers. -/
theorem signed_coordinates_integral {x y j k : Rat} (h : Coupling x y j k) :
    Integral ((k^2+j^2)-(y^2+x^2)) ∧ Integral (2*(k*y-x*j)) := by
  have cp := integral_cross_product x j h.left_cross.1 h.right_cross.1
  have cs := integral_cross_product k y (h.right_eq ▸ h.right_cross.2)
    (h.left_eq ▸ h.left_cross.2)
  refine ⟨?_,mul_i (cast_i 2) (sub_i cs cp)⟩
  rw [Rat.add_comm (k^2), Rat.add_comm (y^2)]
  exact sub_i h.right_sum h.left_sum

/-- The extra same-axis trace is exactly the test for both first
denominators to divide the actual norm. It also forces both partners integral. -/
theorem axis_trace_norm_bound (u v : Int) (a s d t : Rat)
    (h : Coupling ((nrm u v : Rat)*a) t ((nrm u v : Rat)*d) s) :
    Integral (2*(((nrm u v : Rat)*a)^2+s^2)) ↔
      (a.den : Int) ∣ nrm u v ∧ (d.den : Int) ∣ nrm u v := by
  constructor
  · intro tr
    have f := (axis_trace_gate h).mp tr
    exact ⟨(scale_integral_iff a (nrm u v)).mp f.1,
      (scale_integral_iff d (nrm u v)).mp f.2.2.1⟩
  · rintro ⟨da,dd⟩
    have ia := (scale_integral_iff a (nrm u v)).mpr da
    have id := (scale_integral_iff d (nrm u v)).mpr dd
    have ds := h.right_eq
    have dt := h.left_eq
    rw [(one_iff _).mpr id] at ds
    rw [(one_iff _).mpr ia] at dt
    exact (axis_trace_gate h).mpr ⟨ia,(one_iff t).mp dt.symm,id,(one_iff s).mp ds.symm⟩

/-- A constructive test after clearing the two signed coordinates to integers.
The last gate is needed only for the second output. -/
theorem simultaneous_phase_test (u v : Int) (hn : nrm u v ≠ 0)
    (hp : Int.gcd u v=1) (ho : nrm u v%2=1) (a s d t : Rat) (c i : Int)
    (hc : (c : Rat)=(s^2+((nrm u v : Rat)*d)^2)-(t^2+((nrm u v : Rat)*a)^2))
    (hi : (i : Rat)=2*(s*t-((nrm u v : Rat)*a)*((nrm u v : Rat)*d))) :
    (pMinus u v a s d t).integral ∧ (pPlus u v a s d t).integral ↔
      (2*nrm u v^2 ∣ (u^2-v^2)*c-2*u*v*i) ∧
      (2*nrm u v^2 ∣ 2*u*v*c+(u^2-v^2)*i) ∧ Integral (2*(a*d)) := by
  let n := nrm u v
  let r := u^2-v^2
  let j := 2*u*v
  let m := 2*n^2
  let p := pMinus u v a s d t
  let q := pPlus u v a s d t
  have b : (n : Rat)^2=(r : Rat)^2+(j : Rat)^2 := by
    dsimp [r,j,n]
    push_casts
    grind only [nrm_cast u v]
  have rr : (m : Rat)*p.re=((r*c-j*i : Int) : Rat) := by
    have ⟨x,y⟩ := signed_diagonals u v hn a s d t
    change 2*((u : Rat)^2-(v : Rat)^2)*p.re+4*(u : Rat)*(v : Rat)*p.im = _ at x
    change 2*((u : Rat)^2-(v : Rat)^2)*p.im-4*(u : Rat)*(v : Rat)*p.re = _ at y
    rw [← hc] at x
    rw [← hi] at y
    dsimp only [m,r,j] at b ⊢
    push_casts
    grind only
  have ii : (m : Rat)*p.im=((j*c+r*i : Int) : Rat) := by
    have ⟨x,y⟩ := signed_diagonals u v hn a s d t
    change 2*((u : Rat)^2-(v : Rat)^2)*p.re+4*(u : Rat)*(v : Rat)*p.im = _ at x
    change 2*((u : Rat)^2-(v : Rat)^2)*p.im-4*(u : Rat)*(v : Rat)*p.re = _ at y
    rw [← hc] at x
    rw [← hi] at y
    dsimp only [m,r,j] at b ⊢
    push_casts
    grind only
  have nz : (m : Rat)≠0 := by
    have nn : (n : Rat)≠0 := by simpa [n] using hn
    dsimp [m]
    push_casts
    grind only
  have phase (f : Rat) (k : Int) (e : (m : Rat)*f=(k : Rat)) :
      Integral f ↔ m ∣ k := by
    constructor
    · rintro ⟨h,hh⟩
      refine ⟨h,?_⟩
      apply Rat.intCast_inj.mp
      push_casts
      rw [hh,e]
    · rintro ⟨h,hh⟩
      refine ⟨h,cancel nz ?_⟩
      calc
        _ = ((m*h : Int) : Rat) := (Rat.intCast_mul m h).symm
        _ = (k : Rat) := congrArg (fun z : Int => (z : Rat)) hh.symm
        _ = _ := e.symm
  constructor
  · rintro ⟨hm,hq⟩
    exact ⟨(phase _ _ rr).mp hm.1,(phase _ _ ii).mp hm.2,
      GaussianExtract.cross_product_integral u v hp ho a s d t hm hq⟩
  · rintro ⟨br,bi,bc⟩
    have hpr := (phase _ _ rr).mpr br
    have hpi := (phase _ _ ii).mpr bi
    have ⟨dr,di⟩ := GaussianExtract.orientation_difference u v a s d t
    have hr : q.re=p.re+((-j : Int) : Rat)*(2*(a*d)) := by
      change q.re-p.re = _ at dr
      dsimp [j]
      push_casts
      grind only
    have hj : q.im=p.im+(r : Rat)*(2*(a*d)) := by
      change q.im-p.im = _ at di
      dsimp [r]
      push_casts
      grind only
    exact ⟨⟨hpr,hpi⟩,
      ⟨hr ▸ add_i hpr (mul_i (cast_i (-j)) bc),hj ▸ add_i hpi (mul_i (cast_i r) bc)⟩⟩

end GaussianCoupled

#print axioms GaussianCoupled.minus_forces_coupling
#print axioms GaussianCoupled.axis_trace_gate
#print axioms GaussianCoupled.scale_den_support
#print axioms GaussianCoupled.axis_trace_norm_bound
#print axioms GaussianCoupled.signed_coordinates_integral
#print axioms GaussianCoupled.simultaneous_phase_test
