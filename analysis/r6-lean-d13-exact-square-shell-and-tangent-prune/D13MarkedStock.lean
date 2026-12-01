import D13SquareShell

namespace D13MarkedStock

open D13SquareShell

set_option exponentiation.threshold 200000
set_option maxRecDepth 35000
set_option maxHeartbeats 0

def B : Int := 3^92378
def C : Int := 3^22610
def A : Int := (B-C)/2
def S : Int := (B+C)/2
def p : Int := 1181

def material (x d K t : Int) : Int :=
  ((13*x)^2+t^2)*((13*d)^2+K^2)

private theorem kernelTable : ∀ r : Fin 1181,
    ((r.val : Int)*(r.val : Int))%1181=0 → r.val=0 := by decide +kernel

private theorem kernel1181 (z : Int) (h : p∣z^2) : p∣z := by
  unfold p at h ⊢
  rw [Int.dvd_iff_emod_eq_zero, Int.pow_succ, Int.pow_one, Int.mul_emod] at h
  rw [Int.dvd_iff_emod_eq_zero]
  let r : Fin 1181 := ⟨(z%1181).toNat, by omega⟩
  have hr : (r.val : Int)=z%1181 := Int.toNat_of_nonneg (by omega)
  have zero := kernelTable r (by rw [hr]; exact h)
  omega

private theorem stock_constants :
    S-A=C ∧ p∣A*S+169*422^2 := by
  unfold A S B C p
  decide +kernel

/-- Applies to every allocation with the two indicated un-oriented product
residues. The obstruction itself is attached to the original plus endpoint. -/
theorem allocation_tangent {x d K t : Int} (left : x*K=A) (right : d*t=S)
    (cls : x*d%p=422 ∨ x*d%p=759) :
    p^2∣material x d K t-169*C^2 := by
  have cl : p∣(x*d)^2-422^2 := by
    rcases cls with h|h
    · have q := Int.dvd_mul_of_dvd_left (c := x*d+422) (residue_dvd h)
      rwa [show (x*d-422)*(x*d+422)=(x*d)^2-422^2 by grind only] at q
    · have e : p∣x*d+422 := by
        obtain ⟨b,hb⟩ := residue_dvd h
        exact ⟨b+1,by unfold p at *; omega⟩
      have q := Int.dvd_mul_of_dvd_left (c := x*d-422) e
      rwa [show (x*d+422)*(x*d-422)=(x*d)^2-422^2 by grind only] at q
  have unit : p.gcd (x*d)=1 := by
    rcases cls with h|h
    · simpa only [Int.pow_one] using unit_lift (k := 1) (residue_dvd h)
        (by decide : p.gcd 422=1)
    · simpa only [Int.pow_one] using unit_lift (k := 1) (residue_dvd h)
        (by decide : p.gcd 759=1)
  have div : p∣K*t+169*x*d := by
    apply (cancel unit).mp
    have e : (x*d)*(K*t+169*x*d)=A*S+169*(x*d)^2 := by grind only
    rw [e]
    have sum := Int.dvd_add stock_constants.2 (Int.dvd_mul_of_dvd_right (b := 169) cl)
    rwa [show A*S+169*422^2+169*((x*d)^2-422^2)=A*S+169*(x*d)^2 by grind only] at sum
  have id : material x d K t = 169*(S-A)^2+(K*t+169*x*d)^2 := by
    unfold material
    rw [← left,← right]
    grind only
  rw [id,stock_constants.1,show ∀ z : Int, 169*C^2+z-169*C^2=z by omega]
  exact (Int.pow_dvd_pow_iff (by decide : (2:Nat)≠0)).mpr div

/-- The original mark at 1181 requires valuation exactly one at e=45220. -/
theorem reject_original_row {x d K t X Y U : Int}
    (left : x*K=A) (right : d*t=S) (cl : x*d%p=422 ∨ x*d%p=759)
    (pair : X*Y=material x d K t) (trace : X+Y=26*U) :
    ¬ Shell 1181 1 (U^2-(3:Int)^45220) := by
  have diff : (3:Int)^45220=C^2 := by unfold C; rw [← Int.pow_mul]
  rw [diff]
  exact tangent_reject pair trace kernel1181 (by decide : p.gcd 26=1)
    (allocation_tangent left right cl)

theorem small_literal :
    42536*(A/42536)=A ∧ 97*(S/97)=S ∧
    (42536*97)%p=759 ∧ (material 42536 97 (A/42536) (S/97))%1394761=419424 := by
  unfold A S B C p material
  decide +kernel

/-- Previous tag 3368738971 gives the input cyclotomic products for a fixed
exchange. This definition uses only a forward divisor-product recursion. -/
def stock : List Nat :=
  [1,2,3,4,6,8,9,12,16,17,18,19,24,27,34,36,38,48,51,54,57,68,72,76,
   102,108,114,136,144,152,153,171,204,216,228,272,304,306,323,342,408,
   432,456,459,513,612,646,684,816,912,918,969,1026,1224,1292,1368,1836,
   1938,2052,2448,2584,2736,2907,3672,3876,4104,5168,5814,7344,7752,
   8208,8721,11628,15504,17442,23256,34884,46512,69768,139536]

def prod (xs : List Nat) : Nat := xs.foldl (· * ·) 1

def rows : List (Nat × Nat) :=
  stock.foldl (fun previous n =>
    let den := prod ((previous.filter (fun r => n % r.1 == 0)).map Prod.snd)
    (n,(3^n-1)/den)::previous) []

def phi (n : Nat) : Nat :=
  ((rows.find? (fun e => e.1==n)).getD (0,0)).2

def aur (n : Nat) : Nat :=
  Nat.gcd (phi n) (3^(n/6)+1+3^((n/6+1)/2))

def origA : Nat :=
  8*((prod ([3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,
    2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342].map phi)*
    aur 918*aur 1026)/(4*19*19441*25480398173*647*806238245474547206594600647))

def origD : Nat :=
  (3^13*23676985187207678801*prod ([272,304,816,2448,2736,8208,139536].map phi))/
    (1155979998277555969873265235621575441*5641553)

def x : Int := (origA : Int)*31621/75961
def d : Int := origD
def K : Int := A/x
def t : Int := S/d
def M : Int := material x d K t
def I : Int := 2*(K*t-169*x*d)

def combined : Int :=
  9916739671282203558080504146943400666258839747871858951229671208387429343616

def readCombined : Int :=
  7026681438641166352879925666374575673604272574206991517869414827628263358781

theorem near_literal :
    x*75961=(origA:Int)*31621 ∧ x*K=A ∧ d*t=S ∧ x*d%p=422 ∧
    M%combined=readCombined ∧ I%338=270 ∧ M%(53^3)=115434 ∧
    0≤7*B/5 ∧ (7*B/5)^2≤2*B^2+25 ∧ M≤169*(7*B/5)^2 := by
  decide +kernel

theorem reject_near {X Y U : Int} (pair : X*Y=M) (trace : X+Y=26*U) :
    ¬ Shell 1181 1 (U^2-(3:Int)^45220) :=
  reject_original_row near_literal.2.1 near_literal.2.2.1
    (Or.inl near_literal.2.2.2.1) pair trace

end D13MarkedStock

#print axioms D13MarkedStock.small_literal
#print axioms D13MarkedStock.allocation_tangent
#print axioms D13MarkedStock.reject_original_row
#print axioms D13MarkedStock.near_literal
#print axioms D13MarkedStock.reject_near
