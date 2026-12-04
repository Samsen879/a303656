import MatrixPowerLift

namespace NativePellOrder

open MatrixPowerLift

/-- Any return predicate invariant under adding an already known return
    has the exact multiple law once the first half of a period is excluded. -/
theorem half_period_exact {Returns : Nat → Prop}
    (hzero : Returns 0) (hshift : ∀ a b, Returns a → (Returns (a+b) ↔ Returns b))
    {m : Nat} (hm : 0<m) (hfull : Returns (2*m))
    (hsmall : ∀ v, 0<v → v≤m → ¬ Returns v) (v : Nat) :
    Returns v ↔ 2*m∣v := by
  have multiples {d : Nat} (hd : Returns d) (t : Nat) : Returns (d*t) := by
    induction t with
    | zero => simpa only [Nat.mul_zero] using hzero
    | succ t ih =>
      rw [Nat.mul_succ,Nat.add_comm]
      exact (hshift d (d*t) hd).mpr ih
  have mod_return {d : Nat} (hd : Returns d) (n : Nat) :
      Returns n ↔ Returns (n%d) := by
    have he : d*(n/d)+n%d=n :=
      (Nat.add_comm _ _).trans (Nat.mod_add_div n d)
    have h := hshift (d*(n/d)) (n%d) (multiples hd _)
    rw [he] at h
    exact h
  constructor
  · intro hv
    apply Nat.dvd_of_mod_eq_zero
    let r := v%(2*m)
    change r=0
    by_cases hz : r=0
    · exact hz
    have hr : Returns r := (mod_return hfull v).mp hv
    have hlt : r<2*m := Nat.mod_lt _ (by omega)
    have hrp : 0<r := by omega
    by_cases hle : r≤m
    · exact False.elim (hsmall r hrp hle hr)
    · have hsub : (2*m)%r=2*m-r :=
        (Nat.mod_eq_sub_mod (by omega)).trans (Nat.mod_eq_of_lt (by omega))
      have hcomp : Returns ((2*m)%r) := (mod_return hr (2*m)).mp hfull
      rw [hsub] at hcomp
      exact False.elim (hsmall (2*m-r) (by omega) (by omega) hcomp)
  · rintro ⟨t,rfl⟩
    exact multiples hfull t

/-- Adding an integral multiple of the modulus to every matrix entry
    preserves the identity-congruence test. -/
private theorem add_scaled_identity (m : Int) (A B : Mat2) :
    Mat2.ModIdentity m (Mat2.add A (Mat2.scale m B)) ↔ Mat2.ModIdentity m A := by
  constructor
  · rintro ⟨C,hC⟩
    refine ⟨Mat2.add C (Mat2.scale (-1) B),?_⟩
    have ha := congrArg Mat2.a hC
    have hb := congrArg Mat2.b hC
    have hc := congrArg Mat2.c hC
    have hd := congrArg Mat2.d hC
    apply Mat2.eq_of_entries <;> simp only [Mat2.add,Mat2.scale,Mat2.ident] at * <;> grind
  · rintro ⟨C,hC⟩
    refine ⟨Mat2.add C B,?_⟩
    rw [hC]
    apply Mat2.eq_of_entries <;> simp only [Mat2.add,Mat2.scale,Mat2.ident] <;> grind

def Returns (T : Mat2) (m : Int) (n : Nat) : Prop :=
  Mat2.ModIdentity m (Mat2.power T n)

theorem returns_zero (T : Mat2) (m : Int) : Returns T m 0 := by
  refine ⟨Mat2.zero,?_⟩
  apply Mat2.eq_of_entries <;> simp [Mat2.power,Mat2.zero,Mat2.ident,Mat2.add,Mat2.scale]

/-- A verified return gives a period for the full entrywise return predicate.
    Cancellation here needs no inverse or determinant assumption. -/
theorem returns_shift {T : Mat2} {m : Int} {i : Nat} (hi : Returns T m i) (j : Nat) :
    Returns T m (i+j) ↔ Returns T m j := by
  obtain ⟨B,hB⟩ := hi
  unfold Returns
  rw [Mat2.power_add,hB]
  have h (A : Mat2) : Mat2.mul A (Mat2.add Mat2.ident (Mat2.scale m B)) =
      Mat2.add A (Mat2.scale m (Mat2.mul A B)) := by
    apply Mat2.eq_of_entries <;> simp only [Mat2.mul,Mat2.add,Mat2.scale,Mat2.ident] <;> grind
  rw [h]
  exact add_scaled_identity _ _ _

/-- The actual coefficients of (4 + sqrt(15))^n in the integer basis. -/
def coeff : Nat → Int × Int
  | 0 => (1,0)
  | n+1 => let p := coeff n; (4*p.1+15*p.2,p.1+4*p.2)

def x (n : Nat) : Int := (coeff n).1
def y (n : Nat) : Int := (coeff n).2

theorem x_succ (n : Nat) : x (n+1)=4*x n+15*y n := rfl
theorem y_succ (n : Nat) : y (n+1)=x n+4*y n := rfl

def T : Mat2 := ⟨4,3,5,4⟩

def chart (n : Nat) : Mat2 := ⟨x n,3*y n,5*y n,x n⟩

theorem matrix_power (n : Nat) : Mat2.power T n=chart n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Mat2.power,ih]
    apply Mat2.eq_of_entries <;> simp only [Mat2.mul,T,chart,x_succ,y_succ] <;> grind

theorem norm_one (n : Nat) : x n*x n-15*(y n*y n)=1 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [x_succ,y_succ]; grind

theorem signs (n : Nat) : 1≤x n ∧ 0≤y n := by
  induction n with
  | zero => decide
  | succ n ih => rw [x_succ,y_succ]; omega

theorem y_step_strict (n : Nat) : y n<y (n+1) := by
  have h := signs n
  rw [y_succ]
  omega

theorem y_strict {i j : Nat} (h : i<j) : y i<y j := by
  have hstep (t : Nat) : y i<y (i+1+t) := by
    induction t with
    | zero => exact y_step_strict i
    | succ t ih => exact Int.lt_trans ih (y_step_strict (i+1+t))
  obtain ⟨t,ht⟩ := Nat.exists_eq_add_of_le (show i+1≤j by omega)
  rw [ht]
  exact hstep t

theorem y_positive {n : Nat} (hn : 0<n) : 0<y n :=
  y_strict (show 0<n from hn)

/-- At every m>=2 the diagonal offset lies between consecutive
    integer multiples of the positive native modulus. -/
theorem diagonal_bounds {m : Nat} (hm : 2≤m) :
    3*y m<x m-1 ∧ x m-1<4*y m := by
  cases m with
  | zero => omega
  | succ n =>
    have hx : 4≤x n := by
      cases n with
      | zero => omega
      | succ k =>
        have h := signs k
        rw [x_succ]
        omega
    have hy := (signs n).2
    rw [x_succ,y_succ]
    omega

/-- The norm identity gives exact integral entry witnesses for the return
    at 2m, without computing either enormous coefficient. -/
theorem double_returns (m : Nat) : Returns T (y m) (2*m) := by
  unfold Returns
  rw [show 2*m=m*2 by omega,Mat2.power_mul,matrix_power]
  change Mat2.ModIdentity (y m)
    (Mat2.mul (chart m) (Mat2.mul (chart m) Mat2.ident))
  rw [Mat2.mul_ident]
  refine ⟨⟨30*y m,6*x m,10*x m,30*y m⟩,?_⟩
  have hn := norm_one m
  apply Mat2.eq_of_entries <;> simp only [chart,Mat2.mul,Mat2.add,Mat2.ident,Mat2.scale] <;> grind

/-- The two off-diagonal entries recover divisibility by y itself. -/
theorem return_divisibilities {m : Int} {v : Nat} (hv : Returns T m v) :
    m∣y v ∧ m∣x v-1 := by
  obtain ⟨B,hB⟩ := hv
  rw [matrix_power] at hB
  have h1 := congrArg Mat2.b hB
  have h2 := congrArg Mat2.c hB
  have h3 := congrArg Mat2.a hB
  change 3*y v=0+m*B.b at h1
  change 5*y v=0+m*B.c at h2
  change x v=1+m*B.a at h3
  refine ⟨⟨2*B.b-B.c,?_⟩,⟨B.a,by omega⟩⟩
  grind

theorem no_return_first_half {m v : Nat} (hm : 2≤m) (hv : 0<v) (hle : v≤m) :
    ¬ Returns T (y m) v := by
  intro h
  obtain ⟨hy,hx⟩ := return_divisibilities h
  by_cases hlt : v<m
  · exact (Int.not_le_of_gt (y_strict hlt)) (Int.le_of_dvd (y_positive hv) hy)
  · have he : v=m := by omega
    subst v
    obtain ⟨z,hz⟩ := hx
    have hp := y_positive hv
    obtain ⟨hlo,hhi⟩ := diagonal_bounds hm
    by_cases hz3 : z≤3
    · have hmul := Int.mul_le_mul_of_nonneg_left hz3 (Int.le_of_lt hp)
      rw [Int.mul_comm (y m) 3] at hmul
      omega
    · have hz4 : 4≤z := by omega
      have hmul := Int.mul_le_mul_of_nonneg_left hz4 (Int.le_of_lt hp)
      rw [Int.mul_comm (y m) 4] at hmul
      omega

/-- Full return at the native modulus occurs exactly at multiples of 2m. -/
theorem exact_return {m : Nat} (hm : 2≤m) (v : Nat) :
    Returns T (y m) v ↔ 2*m∣v :=
  half_period_exact (returns_zero _ _) (fun _ j hi => returns_shift hi j)
    (by omega) (double_returns m) (fun _ hv hle => no_return_first_half hm hv hle) v

def FundamentalOrder (T : Mat2) (modulus : Int) (k : Nat) : Prop :=
  0<k ∧ Returns T modulus k ∧ ∀ j, 0<j → Returns T modulus j → k≤j

theorem fundamental_order {m : Nat} (hm : 2≤m) : FundamentalOrder T (y m) (2*m) :=
  ⟨by omega,double_returns m,fun j hj h => Nat.le_of_dvd hj ((exact_return hm j).mp h)⟩

/-- At m=1 the native modulus is 1, and the strict lower bound fails. -/
theorem depth_one_control : y 1=1 ∧ x 1-1=3*y 1 ∧ Returns T (y 1) 1 := by
  exact ⟨rfl,rfl,⟨⟨3,3,5,3⟩,rfl⟩⟩

end NativePellOrder

#print axioms NativePellOrder.half_period_exact
#print axioms NativePellOrder.returns_shift
#print axioms NativePellOrder.matrix_power
#print axioms NativePellOrder.norm_one
#print axioms NativePellOrder.y_strict
#print axioms NativePellOrder.diagonal_bounds
#print axioms NativePellOrder.double_returns
#print axioms NativePellOrder.return_divisibilities
#print axioms NativePellOrder.no_return_first_half
#print axioms NativePellOrder.exact_return
#print axioms NativePellOrder.fundamental_order
#print axioms NativePellOrder.depth_one_control
