import D13Finite

namespace D13Original

open D13Finite

private theorem sq_mono {a b : Int} (az : 0≤a) (le : a≤b) : a^2≤b^2 := by
  rw [Int.pow_succ,Int.pow_one,Int.pow_succ,Int.pow_one]
  exact Int.mul_le_mul le le az (by omega)

private theorem square_neg (x : Int) : (-x)^2=x^2 := by grind only

private theorem gap_fails {B V Z : Int} (Bpos : 10≤B)
    (hv : ceiling B V) (gap : 91*B≤6*Z) :
    (13*V)^2<(13*B)^2+Z^2 := by
  have w := sq_mono (by omega : 0≤91*B) gap
  have n := sq_mono (by decide : (0 : Int)≤10) Bpos
  have v := hv.2.1
  rw [show (91*B)^2=8281*B^2 by grind only,show (6*Z)^2=36*Z^2 by grind only] at w
  rw [show (13*V)^2=169*V^2 by grind only,show (13*B)^2=169*B^2 by grind only]
  have m : (10 : Int)^2=100 := by decide
  rw [m] at n
  omega

/-- Uniform strict rejection of the two tails of T=xJ. The constants only
use a conservative stock ratio C/B≤1/3 and the true height ceiling. -/
theorem tail_rejected {A S x J K Y V : Int}
    (a : x*K=A) (s : J*Y=13*S) (qp : 0≤Y*K)
    (Bpos : 10≤A+S) (cp : 0≤S-A) (near : 3*(S-A)≤A+S)
    (hv : ceiling (A+S) V)
    (tail : 6*(x*J)≤A+S ∨ 3*(A+S)≤2*(x*J)) :
    determinantPass A S x J K Y V=false := by
  let B := A+S
  let C := S-A
  let T := x*J
  let Q := Y*K
  change 0≤Q at qp
  let Z := determinant x J K Y
  have mult : T*Q=13*A*S := by dsimp [T,Q]; grind only
  have norm : B^2-C^2=4*(A*S) := by dsimp [B,C]; grind only
  have Z_eq : Z=13*T-Q := by dsimp [Z,T,Q,determinant]; grind only
  have bb : 0<B := by dsimp [B]; omega
  have fail : (13*V)^2<(13*B)^2+Z^2 := by
    rcases tail with lo|hi
    · have cc := sq_mono (by omega : 0≤3*C) near
      rw [show (3*C)^2=9*C^2 by grind only] at cc
      change 9*C^2≤B^2 at cc
      have lowAS : 2*B^2≤9*(A*S) := by omega
      have lo' : 6*T≤B := lo
      have L := Int.mul_le_mul_of_nonneg_right lo' qp
      rw [show (6*T)*Q=78*(A*S) by grind only] at L
      have s1 : 52*B^2≤(3*Q)*B := by
        have LL : 234*(A*S)≤3*(B*Q) := by omega
        have eq : (3*Q)*B=3*(B*Q) := by grind only
        omega
      have ss : (52*B)*B≤(3*Q)*B := by
        rw [show (52*B)*B=52*B^2 by grind only]
        exact s1
      have qlow : 52*B≤3*Q := (Int.mul_le_mul_right bb).mp ss
      have zlow : 91*B≤6*(-Z) := by rw [Z_eq]; omega
      have ret := gap_fails Bpos hv zlow
      simpa only [square_neg] using ret
    · have cu : 0≤C^2 := Int.pow_nonneg_of_even (by decide)
      have hiAS : 4*(A*S)≤B^2 := by omega
      have hi' : 3*B≤2*T := hi
      have L := Int.mul_le_mul_of_nonneg_right hi' qp
      rw [show (2*T)*Q=26*(A*S) by grind only] at L
      have s1 : (6*Q)*B≤13*B^2 := by
        have eq : (6*Q)*B=2*((3*B)*Q) := by grind only
        omega
      have ss : (6*Q)*B≤(13*B)*B := by
        rw [show (13*B)*B=13*B^2 by grind only]
        exact s1
      have qhigh : 6*Q≤13*B := (Int.mul_le_mul_right bb).mp ss
      have zhigh : 91*B≤6*Z := by rw [Z_eq]; omega
      exact gap_fails Bpos hv zhigh
  exact decide_eq_false (fun h => (Int.not_le_of_gt fail) h)

def B : Int := 3^92378
def C : Int := 3^22610
def A : Int := (B-C)/2
def S : Int := (B+C)/2

private theorem int_pow_mono3 {m n : Nat} (h : m≤n) : (3 : Int)^m≤3^n := by
  have e := Nat.pow_le_pow_right (by decide : 0 < (3 : Nat)) h
  exact_mod_cast e

private theorem pow_odd3 (k : Nat) : ((3 : Int)^k)%2=1 := by
  induction k with
  | zero => decide
  | succ k ih => rw [Int.pow_succ,Int.mul_emod,ih]; decide

/-- Literal power identities. No gigantic products or factorizations are
evaluated by the theorem. -/
theorem real_stock : A+S=B ∧ S-A=C ∧ 10≤B ∧ 0<C ∧
    3*C≤B ∧ 78*C^2≤B ∧ C∣A ∧ C∣S := by
  have cp : 0<C := Int.pow_pos (by decide)
  have bp : 10≤B := by
    have e := int_pow_mono3 (by decide : 3≤92378)
    have f : (10 : Int)≤3^3 := by decide
    exact Int.le_trans f e
  have factor : B=C*3^69768 := by
    unfold B C
    rw [← Int.pow_add]
  have huge : B=(3 : Int)^47158*C^2 := by
    unfold B C
    rw [← Int.pow_mul,← Int.pow_add]
  have near : 3*C≤B := by
    have e := int_pow_mono3 (by decide : 1≤69768)
    rw [Int.pow_one] at e
    rw [factor,Int.mul_comm 3 C]
    exact Int.mul_le_mul_of_nonneg_left e (by omega)
  have very : 78*C^2≤B := by
    have e := int_pow_mono3 (by decide : 4≤47158)
    have f : (78 : Int)≤3^4 := by decide
    rw [huge]
    exact Int.mul_le_mul_of_nonneg_right (Int.le_trans f e) (Int.pow_nonneg (by omega))
  have ev : (3 : Int)^69768=2*((3 : Int)^69768/2)+1 := by
    have v := pow_odd3 69768
    omega
  let r := (3 : Int)^69768/2
  have bForm : B=C*(2*r+1) := by rw [factor]; exact congrArg (fun x : Int => C*x) ev
  have p : A=C*r := by
    unfold A
    have q : B-C=2*(C*r) := by grind only
    rw [q]
    omega
  have q : S=C*(r+1) := by
    unfold S
    have q : B+C=2*(C*(r+1)) := by grind only
    rw [q]
    omega
  exact ⟨by grind only,by grind only,bp,cp,near,very,⟨r,p⟩,⟨r+1,q⟩⟩

/-- The whole two boxes of original positive stock factors can be rejected.
One is small in the first factors, the other small in their complements. -/
theorem stock_boxes_rejected {x J K Y : Int}
    (a : x*K=A) (s : J*Y=13*S)
    (_xp : 0<x) (jp : 0<J) (kp : 0<K) (yp : 0<Y)
    (box : (x≤C ∧ J≤13*C) ∨ (K≤C ∧ Y≤C)) :
    ∀ (D E : Nat) (U L R : Int),
      Columns x J K Y D E U L R → ¬ headHeight B U := by
  obtain ⟨sum,diff,b10,cp,near,very,_,_⟩ := real_stock
  obtain ⟨V,hv⟩ := ceiling_exists B
  have hvs : ceiling (A+S) V := by rw [sum]; exact hv
  have b0 : (0 : Int)<B := by omega
  have yk0 : 0≤Y*K := Int.mul_nonneg (by omega) (by omega)
  have tail : 6*(x*J)≤A+S ∨ 3*(A+S)≤2*(x*J) := by
    rw [sum]
    rcases box with ⟨h1,h2⟩ | ⟨h1,h2⟩
    · left
      have q := Int.mul_le_mul h1 h2 (by omega) (by omega : 0≤C)
      have z : C*(13*C)=13*C^2 := by grind only
      omega
    · right
      by_cases he : 3*B≤2*(x*J)
      · exact he
      have eq : 2*(x*J)*(Y*K)=26*(A*S) := by grind only
      have yk : Y*K≤B := by
        have p := Int.mul_le_mul h2 h1 (by omega) (by omega : 0≤C)
        have q : C*C=C^2 := by grind only
        omega
      have ub := Int.mul_le_mul (show 2*(x*J)≤3*B by omega) yk yk0 (by omega : 0≤3*B)
      have bf : (3*B)*B=3*B^2 := by grind only
      rw [eq,bf] at ub
      have prod : B^2-C^2=4*(A*S) := by rw [← sum,← diff]; grind only
      have cc := sq_mono (by omega : 0≤3*C) near
      rw [show (3*C)^2=9*C^2 by grind only] at cc
      have bn := sq_mono (by decide : (0 : Int)≤10) b10
      omega
  have cut := tail_rejected a s yk0 (by omega) (by omega) (by omega) hvs tail
  intro D E U L R cols physical
  apply reject_all a s hvs cut D E U L R cols
  rwa [sum]

private theorem primary_dvd (i : Nat) (h : i≤22610) : (3 : Int)^i ∣ C := by
  refine ⟨3^(22610-i),?_⟩
  unfold C
  rw [← Int.pow_add,show i+(22610-i)=22610 by omega]

/-- Both primary endpoint boxes contain a genuine allocation for every
pair of independent exponent depths. A stored search ledger is unnecessary. -/
theorem primary_low (i j : Nat) (hi : i≤22610) (hj : j≤22610) :
    ∃ K Y : Int, (3 : Int)^i*K=A ∧ (13*3^j)*Y=13*S ∧
      ∀ (D E : Nat) (U L R : Int),
        Columns (3^i) (13*3^j) K Y D E U L R → ¬ headHeight B U := by
  obtain ⟨bs,cs,_,cp,near,_,ca,cd⟩ := real_stock
  obtain ⟨K,hK⟩ := Int.dvd_trans (primary_dvd i hi) ca
  obtain ⟨Y,hY⟩ := Int.dvd_trans (primary_dvd j hj) cd
  have ap : 0<A := by omega
  have sp : 0<S := by omega
  have ki : 0<(3 : Int)^i := Int.pow_pos (by decide)
  have yj : 0<(3 : Int)^j := Int.pow_pos (by decide)
  have Kp : 0<K := by rw [hK] at ap; exact Int.pos_of_mul_pos_right ap ki
  have Yp : 0<Y := by rw [hY] at sp; exact Int.pos_of_mul_pos_right sp yj
  have s : (13*3^j)*Y=13*S := by rw [hY]; grind only
  refine ⟨K,Y,hK.symm,s,stock_boxes_rejected hK.symm s ki (by omega) Kp Yp (Or.inl ⟨?_,?_⟩)⟩
  · exact int_pow_mono3 hi
  · exact (Int.mul_le_mul_left (by decide : (0 : Int)<13)).mpr (int_pow_mono3 hj)

theorem primary_high (i j : Nat) (hi : i≤22610) (hj : j≤22610) :
    ∃ x J : Int, x*3^i=A ∧ J*3^j=13*S ∧
      ∀ (D E : Nat) (U L R : Int),
        Columns x J (3^i) (3^j) D E U L R → ¬ headHeight B U := by
  obtain ⟨bs,cs,_,cp,near,_,ca,cd⟩ := real_stock
  obtain ⟨x,hx⟩ := Int.dvd_trans (primary_dvd i hi) ca
  obtain ⟨j0,hj0⟩ := Int.dvd_trans (primary_dvd j hj) cd
  have ap : 0<A := by omega
  have sp : 0<S := by omega
  have ki : 0<(3 : Int)^i := Int.pow_pos (by decide)
  have yj : 0<(3 : Int)^j := Int.pow_pos (by decide)
  have xp : 0<x := by rw [hx] at ap; exact Int.pos_of_mul_pos_right ap ki
  have jp : 0<j0 := by rw [hj0] at sp; exact Int.pos_of_mul_pos_right sp yj
  have s : (13*j0)*3^j=13*S := by rw [hj0]; grind only
  have a : x*3^i=A := by rw [Int.mul_comm,← hx]
  exact ⟨x,13*j0,a,s,stock_boxes_rejected a s xp (by omega) ki yj
    (Or.inr ⟨int_pow_mono3 hi,int_pow_mono3 hj⟩)⟩

end D13Original

#print axioms D13Original.real_stock
#print axioms D13Original.tail_rejected
#print axioms D13Original.stock_boxes_rejected
#print axioms D13Original.primary_low
#print axioms D13Original.primary_high
