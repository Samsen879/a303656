import ClockTower
import ClockPower

namespace MovingOffset.ClockLift

theorem PairCongruent.reduceModulus {m M : Int} {x y : Int × Int}
    (h : PairCongruent M x y) (hd : m ∣ M) :
    PairCongruent m x y := ⟨h.1.reduceModulus hd,h.2.reduceModulus hd⟩

theorem pairRefl (m : Int) (x : Int × Int) : PairCongruent m x x :=
  ⟨Congruent.refl _ _,Congruent.refl _ _⟩

theorem power_mul (D : Int) (x : Int × Int) (n k : Nat) :
    power D x (n*k) = power D (power D x n) k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Nat.mul_succ,power_add,ih]
    rfl

def triangular : Nat → Int
  | 0 => 0
  | t+1 => triangular t+(t : Int)

theorem two_triangular (t : Nat) :
    2*triangular t=(t : Int)*((t : Int)-1) := by
  induction t with
  | zero => decide
  | succ t ih =>
    simp only [triangular,Int.natCast_succ]
    grind only

theorem triangular_dvd_odd (p : Nat) (hp : p%2=1) : (p : Int) ∣ triangular p := by
  have hp' : (p : Int)=2*((p/2 : Nat) : Int)+1 := by omega
  refine ⟨(p/2 : Nat),?_⟩
  apply (Int.mul_eq_mul_left_iff (by decide : (2 : Int)≠0)).mp
  have h := two_triangular p
  grind only

theorem power_secondOrder (D q r c : Int) (t : Nat) :
    PairCongruent (q^3) (power D (1+q*r,q*c) t)
      (1+(t : Int)*q*r+triangular t*q^2*(r^2+D*c^2),
        (t : Int)*q*c+triangular t*q^2*(2*r*c)) := by
  induction t with
  | zero => exact ⟨by simp [power,state,triangular,Congruent],
      by simp [power,state,triangular,Congruent]⟩
  | succ t ih =>
    change PairCongruent (q^3) (pairMul D (power D (1+q*r,q*c) t) (1+q*r,q*c)) _
    have h := pair_congr_mul D ih (pairRefl (q^3) (1+q*r,q*c))
    refine pair_congr_trans h ⟨?_,?_⟩
    · refine ⟨triangular t*((r^2+D*c^2)*r+D*(2*r*c)*c),?_⟩
      simp only [pairMul,triangular,Int.natCast_succ]
      grind only
    · refine ⟨triangular t*((r^2+D*c^2)*c+(2*r*c)*r),?_⟩
      simp only [pairMul,triangular,Int.natCast_succ]
      grind only

/-- The quadratic term vanishes at the requested modulus when p is odd and p divides q. -/
theorem raiseFirstOrder (p : Nat) (hp : p%2=1) (D q r c : Int) (hq : (p : Int)∣q) :
    PairCongruent ((p : Int)^2*q) (power D (1+q*r,q*c) p)
      (1+(p : Int)*q*r,(p : Int)*q*c) := by
  obtain ⟨s,hs⟩ := hq
  obtain ⟨u,hu⟩ := triangular_dvd_odd p hp
  have hd : (p : Int)^2*q∣q^3 := ⟨s^2,by rw [hs]; grind only⟩
  have h := (power_secondOrder D q r c p).reduceModulus hd
  refine pair_congr_trans h ⟨?_,?_⟩
  · refine ⟨u*s*(r^2+D*c^2),?_⟩
    change 1+(p : Int)*q*r+triangular p*q^2*(r^2+D*c^2)-
        (1+(p : Int)*q*r) = (p : Int)^2*q*(u*s*(r^2+D*c^2))
    rw [hs,hu]
    grind only
  · refine ⟨u*s*(2*r*c),?_⟩
    change (p : Int)*q*c+triangular p*q^2*(2*r*c)-(p : Int)*q*c =
      (p : Int)^2*q*(u*s*(2*r*c))
    rw [hs,hu]
    grind only

private theorem base_dvd_pow (p : Int) (e : Nat) : p∣p^(e+1) := by
  rw [Int.pow_succ]
  exact Int.dvd_mul_left _ _

theorem strideThrough (p : Nat) (hp : p%2=1) (D : Int) (g : Int × Int) (r c : Int)
    (seed : PairCongruent ((p : Int)^2) g (1+(p : Int)*r,(p : Int)*c)) (e : Nat) :
    PairCongruent ((p : Int)^(e+2)) (power D g (p^e))
      (1+(p : Int)^(e+1)*r,(p : Int)^(e+1)*c) := by
  induction e with
  | zero =>
    rw [Nat.pow_zero,power_one,Int.pow_one]
    exact seed
  | succ e ih =>
    let q : Int := (p : Int)^(e+1)
    let P := power D g (p^e)
    have hq : (p : Int)∣q := base_dvd_pow p e
    have he1 : (p : Int)^(e+2)=(p : Int)*q := by dsimp [q]; rw [Int.pow_succ,Int.mul_comm]
    have he2 : (p : Int)^((e+1)+2)=(p : Int)^2*q := by
      dsimp [q]
      rw [show e+1+2=2+(e+1) by omega,Int.pow_add]
    have hI : PairCongruent ((p : Int)*q) P (1+q*r,q*c) := by rw [← he1]; exact ih
    obtain ⟨a,ha⟩ := hI.1
    obtain ⟨b,hb⟩ := hI.2
    have hP : P = (1+q*(r+(p : Int)*a), q*(c+(p : Int)*b)) := by
      apply Prod.ext
      · change P.1=1+q*(r+(p : Int)*a)
        grind only
      · change P.2=q*(c+(p : Int)*b)
        grind only
    have hw := raiseFirstOrder p hp D q (r+(p : Int)*a) (c+(p : Int)*b) hq
    rw [← hP] at hw
    rw [Nat.pow_succ,power_mul,he2,he1]
    exact pair_congr_trans hw ⟨⟨a,by grind only⟩,⟨b,by grind only⟩⟩

private theorem state_mul_assoc (D : Int) (x y z : Int × Int) :
    pairMul D (pairMul D x y) z = pairMul D x (pairMul D y z) := by
  apply Prod.ext <;> simp only [pairMul] <;> grind only

private theorem stateAtAdd (D : Int) (base g : Int × Int) (m n : Nat) :
    state D base g (m+n) = state D (state D base g m) g n := by
  rw [state_eq_mul D base g (m+n),power_add,
      state_eq_mul D (state D base g m) g n, state_eq_mul D base g m,state_mul_assoc]

theorem state_clock_digit (p : Nat) (hp : p%2=1) (D : Int) (base g : Int × Int) (r c : Int)
    (seed : PairCongruent ((p : Int)^2) g (1+(p : Int)*r,(p : Int)*c)) (e t k : Nat) :
    let X := state D base g t
    let q := (p : Int)^(e+1)
    PairCongruent ((p : Int)^(e+2)) (state D base g (t+p^e*k))
       (X.1+q*(k : Int)*(r*X.1+D*c*X.2), X.2+q*(k : Int)*(r*X.2+c*X.1)) := by
  let X := state D base g t
  let q := (p : Int)^(e+1)
  let m := (p : Int)^(e+2)
  have hq : (p : Int)∣q := base_dvd_pow p e
  obtain ⟨a,ha⟩ := hq
  have hm : m=(p : Int)*q := by dsimp [m,q]; rw [Int.pow_succ,Int.mul_comm]
  have hd : m∣q^2 := by rw [hm]; exact ⟨a,by rw [ha]; grind only⟩
  have heq : state D base g (t+p^e*k) = state D X (power D g (p^e)) k := by
    rw [stateAtAdd]
    change state D X g (p^e*k) = state D X (power D g (p^e)) k
    rw [state_eq_mul D X g, state_eq_mul D X (power D g _),power_mul]
  rw [heq]
  have h := state_congr D (pairRefl m X) (strideThrough p hp D g r c seed e) k
  have h' := firstOrderState q D X (1+q*r,q*c) r c
    (Congruent.refl _ _) (Congruent.refl _ _) k
  have hmodel : PairCongruent (q^2) (state D X (1+q*r,q*c) k)
      (X.1+q*(k : Int)*(r*X.1+D*c*X.2),X.2+q*(k : Int)*(r*X.2+c*X.1)) := ⟨h'.1,h'.2⟩
  exact pair_congr_trans h (hmodel.reduceModulus hd)

private theorem state_fixed (D : Int) (base : Int × Int) (t : Nat) :
    state D base (1,0) t = base := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [state,ih]
    apply Prod.ext <;> simp [pairMul]

theorem state_modBase (p : Int) (D : Int) (base g : Int × Int) (r c : Int)
    (seed : PairCongruent (p^2) g (1+p*r,p*c)) (t : Nat) :
    PairCongruent p (state D base g t) base := by
  have hd : p∣p^2 := by rw [Int.pow_succ,Int.pow_one]; exact Int.dvd_mul_right _ _
  have hi : PairCongruent p (1+p*r,p*c) (1,0) :=
    ⟨⟨r,by grind only⟩,⟨c,by grind only⟩⟩
  have h := state_congr D (pairRefl p base) (pair_congr_trans (seed.reduceModulus hd) hi) t
  rwa [state_fixed] at h

def quarticClock (D A B C : Int) (base g : Int × Int) (t : Nat) : Int :=
  evenQuartic A B C (state D base g t).2

def quarticSlope (A B r c : Int) (X : Int × Int) : Int :=
  (r*X.2+c*X.1)*(4*A*X.2^3+2*B*X.2)

theorem quarticSlope_congr (A B r c : Int) {p : Int} {X Y : Int × Int}
    (h : PairCongruent p X Y) : Congruent p (quarticSlope A B r c X) (quarticSlope A B r c Y) := by
  have hh := ((Congruent.refl p r).mul h.2).add ((Congruent.refl p c).mul h.1)
  have h' := ((Congruent.refl p (4*A)).mul (h.2.raisePow 3)).add ((Congruent.refl p (2*B)).mul h.2)
  exact hh.mul h'

/-- The full Taylor hypothesis follows for the even-quartic quadratic clock
from a single first-order stride seed. It is uniform in the address and depth. -/
theorem quarticClock_taylor (p : Nat) (hp : p%2=1) (D A B C : Int)
    (base g : Int × Int) (r c : Int)
    (seed : PairCongruent ((p : Int)^2) g (1+(p : Int)*r,(p : Int)*c))
    (e : Nat) : TaylorAt (quarticClock D A B C base g) p 1 e (quarticSlope A B r c base) := by
  intro t k
  let X := state D base g t
  let q := (p : Int)^(e+1)
  let m := (p : Int)^(e+2)
  let h := (k : Int)*(r*X.2+c*X.1)
  have hm : m=(p : Int)*q := by dsimp [m,q]; rw [Int.pow_succ,Int.mul_comm]
  obtain ⟨a,ha⟩ := base_dvd_pow (p : Int) e
  have hqa : q=(p : Int)*a := ha
  have hd : m∣q^2 := by rw [hm]; exact ⟨a,by rw [hqa]; grind only⟩
  have hs := (state_clock_digit p hp D base g r c seed e t k).2
  have hy : Congruent m (state D base g (t+p^e*k)).2 (X.2+q*h) := by
    have he : X.2+q*h=X.2+q*(k : Int)*(r*X.2+c*X.1) := by dsimp [h]; grind only
    rw [he]
    exact hs
  have hmodel := (evenQuartic_congr hy A B C).trans ((firstOrderQuartic q A B C X.2 h).reduceModulus hd)
  have hslope := quarticSlope_congr A B r c (state_modBase (p : Int) D base g r c seed t)
  obtain ⟨d,hdiff⟩ := hslope
  have he : 1+e+1=e+2 := by omega
  have he' : 1+e=e+1 := by omega
  rw [he,he']
  change Congruent m (quarticClock D A B C base g (t+p^e*k))
    (evenQuartic A B C X.2 + q*quarticSlope A B r c base*(k : Int))
  apply hmodel.trans
  refine ⟨(k : Int)*d,?_⟩
  have heq : quarticSlope A B r c X-quarticSlope A B r c base=(p : Int)*d := hdiff
  rw [hm]
  change evenQuartic A B C X.2+q*h*(4*A*X.2^3+2*B*X.2)-
    (evenQuartic A B C X.2+q*quarticSlope A B r c base*(k : Int)) =
    (p : Int)*q*((k : Int)*d)
  dsimp only [h,quarticSlope] at heq ⊢
  grind only

theorem TaylorAt.changeSlope {F : Nat → Int} {p s e : Nat} {c c' : Int}
    (h : TaylorAt F p s e c) (hs : Congruent (p : Int) c c') :
    TaylorAt F p s e c' := by
  intro t k
  apply (h t k).trans
  obtain ⟨d,hd⟩ := hs
  refine ⟨d*(k : Int),?_⟩
  rw [Int.pow_succ]
  grind only

end MovingOffset.ClockLift
