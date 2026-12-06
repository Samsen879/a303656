import TerminalParity

namespace ReciprocalDepth

open TerminalParity

private theorem depth_le_of_dvd {p z : Int} {a w : Nat}
    (h : Depth p w z) (ha : p^a∣z) : a≤w := by
  by_cases hx : a≤w
  · exact hx
  · exact False.elim (h.2 (Int.dvd_trans (pow_dvd_of_le p (by omega)) ha))

private theorem lower_depth_of_unequal {p x y : Int} {a b : Nat} (hab : a<b)
    (hx : Depth p a x) (hy : Depth p b y) : Depth p a (x+y+x*y) := by
  have hy' := Int.dvd_trans (pow_dvd_of_le p (show a+1≤b by omega)) hy.1
  have hh := Int.dvd_add hy' (Int.dvd_mul_of_dvd_right hy' (b:=x))
  have he : x+y+x*y-x=y+x*y := by omega
  exact (depth_transfer (show p^(a+1)∣x+y+x*y-x by rwa [he])).mpr hx

/-- If the product increment has depth w, a sum D of the two marked
    depths determines the two depths up to their orientation. -/
theorem two_depth_formula {p x y : Int} {a b w D : Nat}
    (hx : Depth p a x) (hy : Depth p b y) (hp : Depth p w (x+y+x*y))
    (hD : D=a+b) :
    (D≤2*w → a=D/2 ∧ b=D/2) ∧
    (2*w<D → (a=w ∧ b=D-w) ∨ (b=w ∧ a=D-w)) := by
  by_cases hab : a=b
  · have hy' : p^a∣y := hab.symm ▸ hy.1
    have hd := Int.dvd_add (Int.dvd_add hx.1 hy') (Int.dvd_mul_of_dvd_left hx.1 (c:=y))
    have hw := depth_le_of_dvd hp hd
    constructor <;> omega
  · by_cases hlt : a<b
    · have hw := depth_unique (lower_depth_of_unequal hlt hx hy) hp
      constructor
      · intro h
        omega
      · intro _
        exact Or.inl ⟨hw,by omega⟩
    · have hgt : b<a := by omega
      have h := lower_depth_of_unequal hgt hy hx
      rw [show y+x+y*x=x+y+x*y by ac_rfl] at h
      have hw := depth_unique h hp
      constructor
      · intro h
        omega
      · intro _
        exact Or.inr ⟨hw,by omega⟩

/-- The inverse relation only needs to hold modulo p^(w+1), so this
    links ordinary integer residue representatives to the exact rule. -/
theorem depth_of_reciprocal_product {p U x y : Int} {a b w : Nat}
    (ha : 0<a) (hb : 0<b) (hx : Depth p a x) (hy : Depth p b y)
    (hU : Depth p w (U-1)) (hrecip : p^(w+1)∣ U*(1+x)*(1+y)-1) :
    Depth p w (x+y+x*y) := by
  have hxp : p∣x := by
    simpa only [Int.pow_one] using Int.dvd_trans (pow_dvd_of_le p (show 1≤a by omega)) hx.1
  have hyp : p∣y := by
    simpa only [Int.pow_one] using Int.dvd_trans (pow_dvd_of_le p (show 1≤b by omega)) hy.1
  have hS := Int.dvd_add (Int.dvd_add hxp hyp) (Int.dvd_mul_of_dvd_left hxp (c:=y))
  have hmul : p^(w+1)∣(U-1)*(x+y+x*y) := by
    rw [Int.pow_succ]
    exact Int.mul_dvd_mul hU.1 hS
  have h := Int.dvd_sub hrecip hmul
  have he : U*(1+x)*(1+y)-1-(U-1)*(x+y+x*y)=(x+y+x*y)-(-(U-1)) := by grind
  rw [he] at h
  apply (depth_transfer h).mpr
  simpa only [Depth,Int.dvd_neg] using hU

/-- The elementary valuation step used by the reciprocal terminal test. -/
theorem reciprocal_two_depths {p U x y : Int} {a b w D : Nat}
    (ha : 0<a) (hb : 0<b) (hx : Depth p a x) (hy : Depth p b y)
    (hU : Depth p w (U-1)) (hrecip : p^(w+1)∣U*(1+x)*(1+y)-1) (hD : D=a+b) :
    (D≤2*w → a=D/2 ∧ b=D/2) ∧
    (2*w<D → (a=w ∧ b=D-w) ∨ (b=w ∧ a=D-w)) :=
  two_depth_formula hx hy (depth_of_reciprocal_product ha hb hx hy hU hrecip) hD

example : (1:Nat)=1 ∧ (2:Nat)=3-1 ∨ (2:Nat)=1 ∧ (1:Nat)=3-1 :=
  (reciprocal_two_depths (p:=3) (U:=7) (x:=3) (y:=9) (a:=1) (b:=2)
    (w:=1) (D:=3) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide)).2 (by decide)

end ReciprocalDepth

#print axioms ReciprocalDepth.two_depth_formula
#print axioms ReciprocalDepth.depth_of_reciprocal_product
#print axioms ReciprocalDepth.reciprocal_two_depths
