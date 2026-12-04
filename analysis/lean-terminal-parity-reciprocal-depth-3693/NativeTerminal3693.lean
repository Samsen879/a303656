import ReciprocalDepth
import PellPeriodLocks

namespace NativeTerminal3693

open SplitReflection3557 PellBinary3557 PellPeriodLocks NestedSplit3557
open TerminalParity ReciprocalDepth

set_option maxRecDepth 8192
set_option maxHeartbeats 5000000

def sqrt15 : Int := 855
def sqrtMinus13 : Int := 2340
def lambdaLift : Int := 859
def gLift : Int := 3390
def betaLift : Int := 1328
def betaInvLift : Int := 1654
def etaLift : Int := 1197
def etaInvOrientation : Int := 2251
def U : Int := 473
def X : Int := 3422
def Y : Int := 3068
def primitive29 : Int := 4606540547135903708365964603059937363810861957101

theorem split_reciprocal_inputs :
    sqrt15^2%3481=15 ∧ sqrtMinus13^2%3481=3468 ∧
    lambdaLift=4+sqrt15 ∧ lambdaLift^2%3481=gLift ∧
    (7*betaLift)%3481=(sqrtMinus13-6)%3481 ∧
    (betaLift*betaInvLift)%3481=1 ∧
    (etaLift*lambdaLift)%3481=betaLift ∧
    (etaInvOrientation*lambdaLift)%3481=betaInvLift := by decide

theorem literal_power_reads :
    gLift^8%59=etaLift%59 ∧ gLift^20%59=etaInvOrientation%59 ∧
    gLift^29%3481=U ∧ etaLift^29%3481=1+X ∧ etaInvOrientation^29%3481=1+Y ∧
    (U*(1+X)*(1+Y))%3481=1 := by decide

def tracePair (c : Int) : Nat → Int×Int
  | 0 => (2,c)
  | n+1 => let v := tracePair c n; (v.2,c*v.2-49*v.1)

def traceDifference (n : Nat) : Int := (tracePair 56 n).1-(tracePair (-12) n).1

theorem literal_primitive_trace :
    traceDifference 1=68 ∧ traceDifference 29=traceDifference 1*primitive29 ∧
    Depth 59 2 primitive29 := by decide

theorem native_depth_data :
    Depth 59 1 (U-1) ∧ Depth 59 1 X ∧ Depth 59 1 Y ∧
      (59:Int)^2∣U*(1+X)*(1+Y)-1 := by decide

/-- The orientation depths agree with the native reciprocal formula.
    The literal rational trace has exponent two. -/
theorem native_reciprocal_comparison {a b : Nat} (ha : 0<a) (hb : 0<b)
    (hx : Depth 59 a X) (hy : Depth 59 b Y) (hD : 2=a+b) :
    a=1 ∧ b=1 :=
  (reciprocal_two_depths (D:=2) ha hb hx hy native_depth_data.1
    native_depth_data.2.2.2 hD).1 (by decide)

theorem native_both_marked_odd : Depth 59 1 X ∧ Depth 59 1 Y ∧ Depth 59 2 primitive29 :=
  ⟨native_depth_data.2.1,native_depth_data.2.2.1,literal_primitive_trace.2.2⟩

def holdStep : Nat := 3422
def residual (j : Nat) : Int := height (orbit j)-6

theorem holding_return : MatrixReturn 3481 holdStep :=
  matrix_return_of_coeff (fuel:=12) (by decide) (by decide)

theorem literal_seed_digits :
    (472:Nat)%29=8 ∧ (1180:Nat)%29=20 ∧ 59∣(472:Nat) ∧ 59∣(1180:Nat) ∧
    residual 472%3481=21*59 ∧ residual 1180%3481=30*59 := by
  refine ⟨by decide,by decide,by decide,by decide,?_,?_⟩
  · exact height_read (m:=3481) (s:=6) (n:=472) (fuel:=9)
      (a:=348) (b:=1584) (by decide) (by decide)
  · exact height_read (m:=3481) (s:=6) (n:=1180) (fuel:=11)
      (a:=3227) (b:=135) (by decide) (by decide)

private theorem held_digit {seed : Nat} {u : Int} (hseed : residual seed%3481=u)
    (t : Nat) : residual (seed+holdStep*t)%3481=u :=
  (height_residue_of_index_congr (s:=6) holding_return
    (Nat.add_mul_mod_self_left seed holdStep t)).trans hseed

private theorem held_depth {seed : Nat} {u : Int} (hseed : residual seed%3481=u)
    (hcanon : u%3481=u) (hunit : Depth 59 1 u) (t : Nat) :
    Depth 59 1 (residual (seed+holdStep*t)) := by
  exact depth_of_same_residue (e:=1) ((held_digit hseed t).trans hcanon.symm) hunit

theorem both_phases_frozen (t : Nat) :
    Depth 59 1 (residual (472+holdStep*t)) ∧ Depth 59 1 (residual (1180+holdStep*t)) :=
  ⟨held_depth literal_seed_digits.2.2.2.2.1 (by decide) (by decide) t,
    held_depth literal_seed_digits.2.2.2.2.2 (by decide) (by decide) t⟩

private theorem held_phase {m seed : Nat} (hd : m∣holdStep) (t : Nat) :
    (seed+holdStep*t)%m=seed%m := by
  obtain ⟨q,hq⟩ := hd
  rw [hq,Nat.mul_assoc,Nat.add_mul_mod_self_left]

theorem both_phases_locked (t : Nat) :
    (472+holdStep*t)%29=8 ∧ (1180+holdStep*t)%29=20 ∧
      59∣472+holdStep*t ∧ 59∣1180+holdStep*t ∧
      Depth 59 1 (residual (472+holdStep*t)) ∧ Depth 59 1 (residual (1180+holdStep*t)) := by
  have hd (seed : Nat) (hs : 59∣seed) : 59∣seed+holdStep*t :=
    Nat.dvd_add hs (Nat.dvd_trans (by decide : 59∣holdStep) (Nat.dvd_mul_right _ _))
  exact ⟨(held_phase (by decide) t).trans literal_seed_digits.1,
    (held_phase (by decide) t).trans literal_seed_digits.2.1,
    hd 472 literal_seed_digits.2.2.1,hd 1180 literal_seed_digits.2.2.2.1,
    both_phases_frozen t⟩

private theorem terminal_application {seed : Nat} {u : Int} (hseed : residual seed%3481=u)
    (hcanon : u%3481=u) (hunit : Depth 59 1 u) :
    ∃ t e : Nat, 0<t ∧ 0<seed+holdStep*t ∧ e%2=1 ∧ Depth 59 e (residual (seed+holdStep*t)) := by
  apply (terminal_odd_iff (p:=59) (s:=2) (τ:=1) (c:=u) (R:=residual) (start:=seed)
    (stride:=holdStep) (by decide) (by decide) hunit ?_ ?_).mpr (Or.inl (by decide))
  · intro t
    exact Int.dvd_of_emod_eq_zero
      (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp ((held_digit hseed t).trans hcanon.symm))
  · intro h
    omega

theorem positive_phase8 :
    ∃ t e : Nat, 0<t ∧ 0<472+holdStep*t ∧ e%2=1 ∧ Depth 59 e (residual (472+holdStep*t)) :=
  terminal_application literal_seed_digits.2.2.2.2.1 (by decide) (by decide)

theorem positive_phase20 :
    ∃ t e : Nat, 0<t ∧ 0<1180+holdStep*t ∧ e%2=1 ∧ Depth 59 e (residual (1180+holdStep*t)) :=
  terminal_application literal_seed_digits.2.2.2.2.2 (by decide) (by decide)

end NativeTerminal3693

#print axioms NativeTerminal3693.literal_primitive_trace
#print axioms NativeTerminal3693.native_reciprocal_comparison
#print axioms NativeTerminal3693.native_both_marked_odd
#print axioms NativeTerminal3693.both_phases_frozen
#print axioms NativeTerminal3693.positive_phase8
#print axioms NativeTerminal3693.positive_phase20
#print axioms NativeTerminal3693.both_phases_locked
