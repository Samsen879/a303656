import LocalObstruction

namespace MovingOffset

def TwoSquares (N : Int) : Prop := ∃ x y : Int, x^2+y^2=N

def centeredQuot (x : Int) (z : Nat) : Int := (x-x.bmod z)/(z : Int)

theorem centered_split (x : Int) (z : Nat) :
    x = (z : Int)*centeredQuot x z + x.bmod z := by
  have h := Int.mul_ediv_cancel_of_dvd (Int.dvd_self_sub_bmod (x := x) (m := z))
  dsimp [centeredQuot]
  omega

theorem centered_bound (x : Int) {z : Nat} (hz : 0 < z) :
    -(z : Int) ≤ 2*x.bmod z ∧ 2*x.bmod z ≤ (z : Int) := by
  have hl := Int.le_bmod (x := x) hz
  have hu := Int.bmod_lt (x := x) hz
  omega

private theorem centered_square_bound (x : Int) {z : Nat} (hz : 0 < z) :
    4*(x.bmod z)^2 ≤ (z : Int)^2 := by
  have ⟨hl, hu⟩ := centered_bound x hz
  have h := Int.mul_nonneg (a := (z : Int)-2*x.bmod z) (b := (z : Int)+2*x.bmod z)
    (by omega) (by omega)
  have he : ((z : Int)-2*x.bmod z)*((z : Int)+2*x.bmod z) =
      (z : Int)^2-4*(x.bmod z)^2 := by grind only
  rw [he] at h
  omega

def descentDigit (x y : Int) (z : Nat) : Int :=
  ((x.bmod z)^2+(y.bmod z)^2)/(z : Int)

def descentPoint (N x y : Int) (z : Nat) : Int × Int :=
  let u := centeredQuot x z
  let v := centeredQuot y z
  let t := descentDigit x y z
  let C := u^2+v^2-N
  (u*t+x.bmod z*C,v*t+y.bmod z*C)

/-- Construct an integer solution by well-founded recursion on a positive denominator. -/
def descendTwoSquares (N x y : Int) (z : Nat) (hz : 0 < z)
    (hs : x^2+y^2=N*(z : Int)^2) : {uv : Int × Int // uv.1^2+uv.2^2=N} := by
  let u := centeredQuot x z
  let v := centeredQuot y z
  let a := x.bmod z
  let b := y.bmod z
  let t := descentDigit x y z
  let C := u^2+v^2-N
  let Z : Int := z
  have hZ : 0 < Z := by dsimp [Z]; omega
  have hZ0 : Z ≠ 0 := by omega
  have hx : x = Z*u+a := centered_split x z
  have hy : y = Z*v+b := centered_split y z
  have hexp : (Z*u+a)^2+(Z*v+b)^2=N*Z^2 := by
    rw [← hx, ← hy]
    exact hs
  have hmass : a^2+b^2=Z*t := by
    have hr : a^2+b^2 = Z*(N*Z-Z*(u^2+v^2)-2*(u*a+v*b)) := by grind only
    have hd : Z ∣ a^2+b^2 := ⟨_, hr⟩
    exact (Int.mul_ediv_cancel_of_dvd hd).symm
  have hlin : Z*C+2*(u*a+v*b)+t=0 := by
    apply (Int.mul_eq_mul_left_iff hZ0).mp
    dsimp only [C]
    grind only
  have hsa : 0 ≤ a^2 := Int.pow_nonneg_of_even (by decide)
  have hsb : 0 ≤ b^2 := Int.pow_nonneg_of_even (by decide)
  by_cases ht : t = 0
  · have hsquares : a^2+b^2=0 := by rw [hmass, ht, Int.mul_zero]
    have ha : a = 0 := by
      by_cases he : a = 0
      · exact he
      · exact False.elim (Int.pow_ne_zero he (by omega : a^2=0))
    have hb : b = 0 := by
      by_cases he : b = 0
      · exact he
      · exact False.elim (Int.pow_ne_zero he (by omega : b^2=0))
    refine ⟨(u,v), ?_⟩
    have hC : C = 0 := by
      apply (Int.mul_eq_mul_left_iff hZ0).mp
      rw [ha, hb, ht] at hlin
      grind only
    dsimp [C] at hC
    change u^2+v^2=N
    omega
  · have hmassNonneg : 0 ≤ Z*t := by rw [← hmass]; omega
    have ht0 : 0 < t := by
      have ht1 : 0 ≤ t := Int.nonneg_of_mul_nonneg_right hmassNonneg hZ
      omega
    have hsaBound : 4*a^2 ≤ Z^2 := centered_square_bound x hz
    have hsbBound : 4*b^2 ≤ Z^2 := centered_square_bound y hz
    have hbnd : 0 ≤ Z*(Z-2*t) := by
      have hsum : 4*(a^2+b^2) ≤ 2*Z^2 := by omega
      rw [hmass] at hsum
      have hrewrite : Z*(Z-2*t)=Z^2-2*(Z*t) := by grind only
      rw [hrewrite]
      omega
    have hhalf : 2*t ≤ Z := by
      have hd := Int.nonneg_of_mul_nonneg_right hbnd hZ
      omega
    have hpos : 0 < t.toNat := by omega
    have hlt : t.toNat < z := by dsimp [Z] at hhalf; omega
    have heq : (u*t+a*C)^2+(v*t+b*C)^2 = N*(t.toNat : Int)^2 := by
      rw [Int.toNat_of_nonneg (by omega)]
      have hlinear : 2*(u*a+v*b)+Z*C = -t := by omega
      calc
        _ = t^2*(u^2+v^2)+t*C*(2*(u*a+v*b)+Z*C) := by grind only
        _ = _ := by rw [hlinear]; dsimp only [C]; grind only
    exact descendTwoSquares N (descentPoint N x y z).1 (descentPoint N x y z).2 t.toNat hpos heq
termination_by z

/-- An integer with a representation by two rational squares has an integer representation. -/
theorem rationalSquares_to_integer {N : Int} {x y : Rat} (h : x^2+y^2=(N : Rat)) :
    TwoSquares N := by
  have hn : Norm (-1 : Rat) (N : Rat) x y := by unfold Norm; grind only
  obtain ⟨X,Y,z,hz,he⟩ := clearDenominators (-1) N hn
  have hclear : X^2+Y^2=N*(z : Int)^2 := by grind only
  let out := descendTwoSquares N X Y z hz hclear
  exact ⟨out.val.1,out.val.2,out.property⟩

theorem rationalSquares_iff_integer (N : Int) :
    (∃ x y : Rat, x^2+y^2=(N : Rat)) ↔ TwoSquares N := by
  constructor
  · rintro ⟨x,y,h⟩
    exact rationalSquares_to_integer h
  · rintro ⟨x,y,h⟩
    refine ⟨(x : Rat),(y : Rat),?_⟩
    exact_mod_cast h

end MovingOffset
