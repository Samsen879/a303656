import SquareDepth

namespace D13AllDepth

open D13Eligibility D13Gaussian.Native

set_option maxRecDepth 7000
set_option maxHeartbeats 5500000

private abbrev Cong (q x y : Nat) : Prop := x%q=y%q

private theorem mul_cong {q a b c d : Nat} (h : Cong q a b) (k : Cong q c d) :
    Cong q (a*c) (b*d) := by
  change (a*c)%q=(b*d)%q
  rw [Nat.mul_mod a c q,Nat.mul_mod b d q,h,k]

private theorem add_cong {q a b c d : Nat} (h : Cong q a b) (k : Cong q c d) :
    Cong q (a+c) (b+d) := by
  change (a+c)%q=(b+d)%q
  rw [Nat.add_mod a c q,Nat.add_mod b d q,h,k]

private theorem cancel_cong {q a inv x y : Nat} (unit : Cong q (a*inv) 1)
    (h : Cong q (a*x) (a*y)) : Cong q x y := by
  have hx : Cong q (inv*(a*x)) x := by
    rw [←Nat.mul_assoc,Nat.mul_comm inv a]
    simpa only [Nat.one_mul] using mul_cong unit (rfl : Cong q x x)
  have hy : Cong q (inv*(a*y)) y := by
    rw [←Nat.mul_assoc,Nat.mul_comm inv a]
    simpa only [Nat.one_mul] using mul_cong unit (rfl : Cong q y y)
  exact hx.symm.trans ((mul_cong (rfl : Cong q inv inv) h).trans hy)

def complement (q a b : Nat) : Nat := (a%q+q-b%q)%q

private theorem mod_small_high {x q : Nat} (lo : q≤x) (hi : x<q+q) :
    x%q=x-q := by
  rw [Nat.mod_eq_sub_mod lo,Nat.mod_eq_of_lt (by omega : x-q<q)]

/-- Modular subtraction expressed by an exact sum, with all
representatives nonnegative. -/
theorem sum_complement_iff {q x a b : Nat} (pos : 0<q) :
    (x+b)%q=a%q ↔ x%q=complement q a b := by
  unfold complement
  rw [Nat.add_mod x b q]
  have hx := Nat.mod_lt x pos
  have ha := Nat.mod_lt a pos
  have hb := Nat.mod_lt b pos
  by_cases hab : b%q≤a%q
  · rw [mod_small_high (by omega : q≤a%q+q-b%q) (by omega : a%q+q-b%q<q+q)]
    by_cases hSum : x%q+b%q<q
    · rw [Nat.mod_eq_of_lt hSum]
      omega
    · rw [mod_small_high (by omega : q≤x%q+b%q) (by omega : x%q+b%q<q+q)]
      omega
  · rw [Nat.mod_eq_of_lt (by omega : a%q+q-b%q<q)]
    by_cases hSum : x%q+b%q<q
    · rw [Nat.mod_eq_of_lt hSum]
      omega
    · rw [mod_small_high (by omega : q≤x%q+b%q) (by omega : x%q+b%q<q+q)]
      omega

private theorem scale_sum (a x T : Nat) :
    a*a*(x*x+T*T)=(a*x)*(a*x)+(a*T)*(a*T) := by
  rw [Nat.mul_add]
  congr 1 <;> ac_rfl

def markTwoBias : Nat := C*N0
def markTwoCoeff : Nat := 289*(13*H)
def traceRead (q a : Nat) : Nat := complement q markTwoBias (markTwoCoeff*a*a)

def lowerRead (q a : Nat) : Nat :=
  complement q (sigma*a*a) (traceRead q a * traceRead q a)

def upperRead (q a : Nat) : Nat :=
  complement q (upperSigma*a*a) (traceRead q a * traceRead q a)

private theorem trace_after_quotient {q a k T : Nat} (pos : 0<q)
    (quotient : Cong q (a*k) N0) (height : Cong q (T+13*H*(289*a)) (C*k)) :
    (a*T)%q=traceRead q a := by
  have h := mul_cong (rfl : Cong q a a) height
  have he : a*(T+13*H*(289*a))=a*T+markTwoCoeff*a*a := by
    unfold markTwoCoeff
    rw [Nat.mul_add]
    congr 1
    ac_rfl
  have hr : a*(C*k)=C*(a*k) := by ac_rfl
  rw [he,hr] at h
  have hBias := mul_cong (rfl : Cong q C C) quotient
  exact (sum_complement_iff pos).mp (h.trans hBias)

private theorem has_scaled_read {q a T x constant : Nat} (pos : 0<q)
    (trace : (a*T)%q=traceRead q a) (h : Cong q (x*x+T*T) constant) :
    ((a*x)*(a*x))%q=complement q (constant*a*a) (traceRead q a*traceRead q a) := by
  have hb : traceRead q a < q := Nat.mod_lt _ pos
  have hT : Cong q (a*T) (traceRead q a) := trace.trans (Nat.mod_eq_of_lt hb).symm
  have h0 := mul_cong (rfl : Cong q (a*a) (a*a)) h
  rw [scale_sum] at h0
  have h1 := add_cong (rfl : Cong q ((a*x)*(a*x)) ((a*x)*(a*x))) (mul_cong hT hT)
  apply (sum_complement_iff pos).mp
  exact h1.symm.trans (h0.trans (by congr 1; ac_rfl))

private theorem unscale_read {q a inv T x constant : Nat} (pos : 0<q)
    (unit : Cong q (a*inv) 1) (trace : (a*T)%q=traceRead q a)
    (square : (x*x)%q=complement q (constant*a*a) (traceRead q a*traceRead q a)) :
    Cong q ((inv*x)*(inv*x)+T*T) constant := by
  have hX : Cong q (a*(inv*x)) x := by
    rw [←Nat.mul_assoc]
    simpa only [Nat.one_mul] using mul_cong unit (rfl : Cong q x x)
  have hT : Cong q (a*T) (traceRead q a) :=
    trace.trans (Nat.mod_eq_of_lt (Nat.mod_lt _ pos)).symm
  have h := add_cong (mul_cong hX hX) (mul_cong hT hT)
  have h0 : Cong q ((a*(inv*x))*(a*(inv*x))+(a*T)*(a*T)) (a*a*constant) := by
    refine h.trans (((sum_complement_iff pos).mpr square).trans ?_)
    congr 1
    ac_rfl
  rw [←scale_sum] at h0
  rw [Nat.mul_assoc a a ((inv*x)*(inv*x)+T*T),Nat.mul_assoc a a constant] at h0
  exact cancel_cong unit (cancel_cong unit h0)

private theorem first_of_cong {q a b : Nat} (divisor : 17∣q) (h : Cong q a b) :
    a%17=b%17 := by
  have hh := congrArg (·%17) h
  change ((a%q)%17)=((b%q)%17) at hh
  simpa only [Nat.mod_mod_of_dvd _ divisor] using hh

theorem native_upper_always_lifts {d : Nat} (depth : 0<d) (a : Nat) :
    SquareAt d (upperRead (17^d) a) := by
  let q := 17^d
  have hp : 0<q := Nat.pow_pos (by decide)
  have h17 : 17∣q := Nat.pow_dvd_pow 17 (m := 1) (n := d) depth
  have hC : (C*N0)%17=9 := by
    rw [Nat.mul_mod,native_mark_constants.2.2.1,native_mark_constants.2.1]
  have hB : (markTwoCoeff*a*a)%17=0 := by
    exact Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_right_of_dvd
      (Nat.dvd_mul_right_of_dvd
        (Nat.dvd_mul_right_of_dvd (by decide : 17∣289) (13*H)) a) a)
  have hT : (traceRead q a)%17=9 := by
    have hh : Cong q (traceRead q a+markTwoCoeff*a*a) markTwoBias :=
      (sum_complement_iff hp).mpr (Nat.mod_eq_of_lt (Nat.mod_lt _ hp))
    have hs := first_of_cong h17 hh
    change (traceRead q a+markTwoCoeff*a*a)%17=(C*N0)%17 at hs
    rwa [Nat.add_mod,hB,Nat.add_zero,Nat.mod_mod,hC] at hs
  have hU : (upperRead q a)%17=4 := by
    have hh : Cong q (upperRead q a+traceRead q a*traceRead q a) (upperSigma*a*a) :=
      (sum_complement_iff hp).mpr (Nat.mod_eq_of_lt (Nat.mod_lt _ hp))
    have hs := first_of_cong h17 hh
    have hR : (upperSigma*a*a)%17=0 := by
      rw [Nat.mul_mod (upperSigma*a) a 17,Nat.mul_mod upperSigma a 17,
        native_mark_constants.2.2.2.2.2.1,Nat.zero_mul,Nat.zero_mod,Nat.zero_mul,Nat.zero_mod]
    have h2 : (traceRead q a*traceRead q a)%17=13 := by
      rw [Nat.mul_mod,hT]
    rw [Nat.add_mod,h2,hR] at hs
    have hb : (upperRead q a)%17<17 := Nat.mod_lt _ (by decide)
    omega
  exact unit_square_at_each_depth (by rw [hU]; decide) (by rw [hU]; decide +kernel) d

/-- The normalized quotient represents the original quotient at two
additional digits. Signed height and the two square reads use d digits. -/
def LocalMarkTwo (d a : Nat) : Prop :=
  ∃ k T L M, Cong (17^d) (a*k) N0 ∧ Cong (17^d) (T+13*H*(289*a)) (C*k) ∧
     Cong (17^d) (L*L+T*T) sigma ∧ Cong (17^d) (M*M+T*T) upperSigma

theorem mark_two_quotient_at_depth (d a k : Nat) :
    (289*a*k)%17^(d+2)=originalN%17^(d+2) ↔ (a*k)%17^d=N0%17^d := by
  have hs : 17^(d+2)=289*17^d := by rw [Nat.pow_add,Nat.mul_comm]
  rw [native_mark_constants.1,hs,Nat.mul_assoc,Nat.mul_mod_mul_left,Nat.mul_mod_mul_left]
  exact Nat.mul_left_cancel_iff (by decide)

theorem native_mark_two_every_depth {d a : Nat} (depth : 0<d) (unit : a%17≠0) :
    LocalMarkTwo d a ↔ squareGate d (lowerRead (17^d) a) := by
  let q := 17^d
  have hp : 0<q := Nat.pow_pos (by decide)
  constructor
  · rintro ⟨k,T,L,_,hQ,hT,hL,_⟩
    have tr := trace_after_quotient hp hQ hT
    apply (square_gate_iff d _).mp
    refine ⟨a*L,?_⟩
    have h := has_scaled_read hp tr hL
    exact h.trans (Nat.mod_eq_of_lt (Nat.mod_lt _ hp)).symm
  · intro gate
    obtain ⟨inv,hInv⟩ := unit_inverse_every_depth unit d
    let k := inv*N0
    let T := complement q (C*k) (13*H*(289*a))
    have hQ : Cong q (a*k) N0 := by
      change Cong q (a*(inv*N0)) N0
      rw [←Nat.mul_assoc]
      simpa only [Nat.one_mul] using mul_cong hInv (rfl : Cong q N0 N0)
    have hT : Cong q (T+13*H*(289*a)) (C*k) :=
      (sum_complement_iff hp).mpr (Nat.mod_eq_of_lt (Nat.mod_lt _ hp))
    have tr := trace_after_quotient hp hQ hT
    obtain ⟨x,hx⟩ := (square_gate_iff d _).mpr gate
    obtain ⟨y,hy⟩ := native_upper_always_lifts depth a
    have hX := hx.trans (Nat.mod_eq_of_lt (Nat.mod_lt (sigma*a*a%q+q-traceRead q a*traceRead q a%q) hp))
    have hY := hy.trans (Nat.mod_eq_of_lt (Nat.mod_lt (upperSigma*a*a%q+q-traceRead q a*traceRead q a%q) hp))
    exact ⟨k,T,inv*x,inv*y,hQ,hT,unscale_read hp hInv tr hX,unscale_read hp hInv tr hY⟩

/-- Exact source equations imply the local criterion at every depth. -/
theorem exact_source_implies_every_depth {e k T L M : Nat}
    (raw : RawEquations e k T L M) (marked : 289∣e) {d : Nat} (depth : 0<d) :
    squareGate d (lowerRead (17^d) (e/289)) := by
  let a := e/289
  have he : 289*a=e := Nat.mul_div_cancel' marked
  have hProd : a*k=N0 := by
    apply Nat.mul_left_cancel (by decide : 0<289)
    rw [←Nat.mul_assoc,he,raw.quotient,←native_mark_constants.1]
  have hu : a%17≠0 := by
    intro hz
    have h : N0%17=0 := by rw [←hProd,Nat.mul_mod a k 17,hz,Nat.zero_mul,Nat.zero_mod]
    exact (by decide : (1:Nat)≠0) (native_mark_constants.2.1.symm.trans h)
  apply (native_mark_two_every_depth (a := a) depth hu).mp
  exact ⟨k,T,L,M,congrArg (·%17^d) hProd,
    congrArg (·%17^d) (by rw [he]; exact raw.height),
    congrArg (·%17^d) raw.left,congrArg (·%17^d) raw.right⟩

end D13AllDepth
